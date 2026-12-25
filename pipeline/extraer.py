"""Paso 1: extrae líneas de texto del PDF, separadas por columna, con sub/superíndices.

Salida: trabajo/extraccion.json  (lista de páginas)
El PDF se reparte entre varios procesos (buscar tablas es lo lento).
"""
import json
import os
import re
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

import pymupdf

from comun import Norma, norma_de_argumentos, normalizar_texto

PROCESOS = min(4, max(1, (os.cpu_count() or 2) - 2))
LOTE = 20  # páginas por tarea


def unir_pdfs(N, base):
    """Une los PDF de `pdfs` (norma.yaml) en trabajo/unido.pdf. Las páginas se cuentan sobre el conjunto."""
    N.trabajo.mkdir(parents=True, exist_ok=True)
    with pymupdf.open() as total:
        for f in N.cfg["pdfs"]:
            with pymupdf.open(base / f) as doc:
                total.insert_pdf(doc, links=False)
        total.save(N.pdf, garbage=3, deflate=True)


def limite_columnas(page_dict, N):
    """Coordenada x que separa Reglamento (izq.) de Comentario (der.)."""
    for b in page_dict["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t == "COMENTARIO" and l["bbox"][1] < N.maqueta["margen_sup"]:
                centro = (l["bbox"][0] + l["bbox"][2]) / 2
                return centro - N.maqueta["comentario_a_limite"]
    return None


def recuadros_comentario(page, N):
    """Franjas verticales con el fondo gris del Comentario, cuando va intercalado en la misma columna que el
    Reglamento (`fondo_comentario` en norma.yaml: nivel de gris, de 0 a 1)."""
    gris = N.maqueta["fondo_comentario"]
    franjas = []
    for r in sorted((g["rect"] for g in page.get_drawings() if g.get("fill") and all(abs(v - gris) < 0.03 for v in g["fill"])
                     and g["rect"].width > page.rect.width / 2), key=lambda r: r.y0):
        if franjas and r.y0 <= franjas[-1][1] + 1:
            franjas[-1][1] = round(max(franjas[-1][1], r.y1), 1)
        else:
            franjas.append([round(r.y0, 1), round(r.y1, 1)])
    return franjas


def texto_linea(spans):
    """Texto de una línea con subíndices `_x`/`_{xy}` y superíndices `^x`."""
    spans = [s for s in spans if s["text"]]
    if not spans:
        return ""
    # línea base: origen y del span más grande con más caracteres
    peso = Counter()
    tam_max = max(s["size"] for s in spans)
    for s in spans:
        if s["size"] >= tam_max * 0.9 and s["text"].strip():
            peso[round(s["origin"][1], 1)] += len(s["text"].strip())
    base = peso.most_common(1)[0][0] if peso else spans[0]["origin"][1]
    out = []
    for s in spans:
        t = normalizar_texto(s["text"], s["font"])
        if not t:
            continue
        dy = s["origin"][1] - base
        menor = s["size"] < tam_max * 0.93
        tst = t.strip()
        if tst and menor and dy > 0.7:
            out.append(("_", tst, t))
        elif tst and dy < -1.2 and (menor or len(tst) <= 3):
            out.append(("^", tst, t))
        else:
            out.append(("", t, t))
    res = ""
    for tipo, tst, t in out:
        if tipo:
            if tst in ("′", "´", "'"):
                res = res.rstrip() + "'"
                continue
            envuelto = tst if len(tst) == 1 else "{" + tst + "}"
            res = res.rstrip() + tipo + envuelto
            if t.endswith(" "):
                res += " "
        else:
            res += t
    res = res.replace("´", "'").replace("′", "'")
    return res


def prefijo_negrita(spans):
    """Texto en negrita al inicio de la línea (número de artículo, título)."""
    out = ""
    for s in spans:
        if not s["text"].strip():
            out += s["text"]
            continue
        if "Bold" in s["font"] and s.get("size", 0) > 0:
            out += normalizar_texto(s["text"], s["font"])
        else:
            break
    return re.sub(r"\s+", " ", out).strip()


def lineas_pagina(d, limite, N, columna="U", franjas=None):
    """Agrupa los fragmentos de una página en líneas físicas por columna. `columna` es la de las páginas que
    tienen una sola: U, o bien R o C si el Reglamento y el Comentario están en PDF separados."""
    frag = []
    for b in d["blocks"]:
        if b["type"] != 0:
            continue
        for l in b["lines"]:
            if l["dir"][0] < 0.9:      # texto rotado
                continue
            x0, y0, x1, y1 = l["bbox"]
            if N.maqueta.get("corregir_altura"):
                # cada fuente declara otra altura (Cambria Math, 60 puntos): sale del tamaño de la letra
                letras = [s for s in l["spans"] if s["text"].strip()]
                mayor = max((s["size"] for s in letras), default=0)
                letras = [s for s in letras if s["size"] > 0.75 * mayor]  # sin contar subíndices
                if letras:
                    y0 = min(s["origin"][1] - 0.77 * s["size"] for s in letras)
                    y1 = max(s["origin"][1] + 0.23 * s["size"] for s in letras)
            txt_crudo = "".join(s["text"] for s in l["spans"])
            if N.re_sello and N.re_sello.search(txt_crudo):
                continue
            if y1 < N.maqueta["margen_sup"] or y0 > N.maqueta["margen_inf"]:
                continue
            if franjas is not None:
                col = "C" if any(a <= (y0 + y1) / 2 <= b for a, b in franjas) else "R"
            elif limite is None:
                col = columna
            else:
                col = "R" if x0 < limite - 3 else "C"
            negrita = any(("Bold" in s["font"]) for s in l["spans"] if s["text"].strip())
            fuentes = Counter()
            for s in l["spans"]:
                fuentes[s["font"].split("+")[-1]] += len(s["text"].strip())
            frag.append({
                "col": col, "x0": x0, "y0": y0, "x1": x1, "y1": y1,
                "base": max((s["origin"][1] for s in l["spans"]), default=y1),
                "spans": l["spans"], "negrita": negrita,
                "fuente": fuentes.most_common(1)[0][0] if fuentes else "",
                "tam": max((s["size"] for s in l["spans"]), default=0),
            })
    # unir fragmentos de la misma línea física (misma columna, línea base similar)
    frag.sort(key=lambda f: (f["col"], round(f["y0"]), f["x0"]))
    lineas = []
    for f in sorted(frag, key=lambda f: (f["col"], f["y0"], f["x0"])):
        prev = None
        for l in reversed(lineas[-6:]):
            if l["col"] == f["col"] and abs(l["ymed"] - (f["y0"] + f["y1"]) / 2) < 3.2 \
                    and (f["y1"] - f["y0"]) < 30 and (l["y1"] - l["y0"]) < 30:
                prev = l
                break
        if prev:
            prev["partes"].append(f)
            prev["x0"] = min(prev["x0"], f["x0"]); prev["x1"] = max(prev["x1"], f["x1"])
            prev["y0"] = min(prev["y0"], f["y0"]); prev["y1"] = max(prev["y1"], f["y1"])
        else:
            lineas.append({"col": f["col"], "x0": f["x0"], "y0": f["y0"], "x1": f["x1"],
                           "y1": f["y1"], "ymed": (f["y0"] + f["y1"]) / 2, "partes": [f]})
    res = []
    for l in lineas:
        partes = sorted(l["partes"], key=lambda f: f["x0"])
        spans = []
        for p in partes:
            if spans and p["spans"]:
                # espacio entre fragmentos separados horizontalmente
                spans.append({"text": " ", "size": 0, "origin": (0, partes[0]["base"]), "font": ""})
            spans.extend(p["spans"])
        txt = texto_linea([s for s in spans if s.get("size", 0) > 0 or s["text"] == " "])
        txt = re.sub(r"[ \t ]+", " ", txt).strip()
        primero = next((s for s in spans if s["text"].strip()), None)
        res.append({
            "col": l["col"], "x0": round(l["x0"], 1), "y0": round(l["y0"], 1),
            "x1": round(l["x1"], 1), "y1": round(l["y1"], 1),
            "t": txt,
            "neg": bool(primero and "Bold" in primero["font"]),
            "negtodo": all("Bold" in s["font"] for s in spans if s["text"].strip() and s.get("size", 0) > 0),
            "prefneg": prefijo_negrita(spans),
            "f": (primero["font"].split("+")[-1] if primero else ""),
            "tam": round(max((s["size"] for s in spans), default=0), 1),
        })
    res.sort(key=lambda r: (r["col"], r["y0"], r["x0"]))
    return res


def extraer_paginas(id_norma, desde, hasta):
    """Extrae las páginas [desde, hasta] (desde 1). Corre en un proceso aparte."""
    N = Norma(id_norma)
    doc = pymupdf.open(N.pdf)
    paginas = []
    for n in range(desde, hasta + 1):
        page = doc[n - 1]
        d = page.get_text("dict", flags=pymupdf.TEXT_PRESERVE_WHITESPACE)
        sec = N.seccion_de(n)
        columna = sec.get("columna", "U")
        limite = limite_columnas(d, N) if sec["tipo"] == "cuerpo" and columna == "U" else None
        franjas = recuadros_comentario(page, N) if sec["tipo"] == "cuerpo" and "fondo_comentario" in N.maqueta else None
        lineas = lineas_pagina(d, limite, N, columna, franjas)
        imagenes = [[round(v, 1) for v in i["bbox"]] for i in page.get_image_info()]
        tablas = []
        if sec["tipo"] != "omitir":
            try:
                tablas = [[round(v, 1) for v in t.bbox] for t in page.find_tables().tables]
            except Exception as e:  # noqa
                print("find_tables falló en", n, e, flush=True)
        fuentes = sorted({f[3].split("+")[-1] for f in page.get_fonts()})
        paginas.append({
            "n": n, "sec": sec["nombre"], "limite": limite, "lineas": lineas,
            "imagenes": imagenes, "tablas": tablas, **({} if franjas is None else {"franjas": franjas}),
            "matematica": any(("Cambria Math" in f or "MT Extra" in f) for f in fuentes),
        })
    return paginas


def main(N):
    if N.es_libro:
        import libro
        return libro.extraer(N)
    if N.cfg.get("pdfs"):
        unir_pdfs(N, N.carpeta)
    with pymupdf.open(N.pdf) as doc:
        total = len(doc)
    desde = range(1, total + 1, LOTE)
    hasta = [min(a + LOTE - 1, total) for a in desde]
    paginas = []
    with ProcessPoolExecutor(PROCESOS) as grupo:
        for lote in grupo.map(extraer_paginas, [N.id] * len(hasta), desde, hasta):
            paginas.extend(lote)
            if len(paginas) % 100 == 0:
                print("pág.", len(paginas), flush=True)
    N.trabajo.mkdir(parents=True, exist_ok=True)
    (N.trabajo / "extraccion.json").write_text(json.dumps(paginas, ensure_ascii=False, indent=0),
                                               encoding="utf-8")
    print("páginas", len(paginas))


if __name__ == "__main__":
    main(norma_de_argumentos())
