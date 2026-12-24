"""Ejemplos y manuales (norma.yaml con `tipo: libro`): texto corrido por capítulos, sin artículos ni Comentario.

No se ejecuta directamente: extraer.py y segmentar.py derivan aquí. Usa los mismos archivos intermedios y de
transcripción que los reglamentos, así que recortar, huellas y buscar_recorte funcionan igual.
"""
import json
import re
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

import pymupdf

from extraer import LOTE, PROCESOS, lineas_pagina, unir_pdfs

MIN_FIGURA = 32       # puntos: imágenes o dibujos más chicos son símbolos o subrayados
PIEZAS = re.compile("[\uf0e6-\uf0ef\uf0f3-\uf0fe]")  # trozos de paréntesis y llaves grandes de la fuente Symbol


# ---------- extracción ----------
def leer_marcas(d, fuente, ele=None):
    """Quita el texto de la fuente oculta. Las llamadas a nota (TP n PT) pasan a [^n] y la l manuscrita a _ℓ."""
    for b in d["blocks"]:
        for l in b.get("lines", []):
            spans, nota = [], False
            for s in l["spans"]:
                if fuente in s["font"]:
                    nota = "TP" in s["text"] or (nota and "PT" not in s["text"])
                    continue
                if ele and ele in s["font"]:
                    s = {**s, "text": re.sub("l", "_ℓ", s["text"])}
                if nota and re.fullmatch(r"\s*\d+\s*", s["text"]):
                    s = {**s, "text": f"[^{s['text'].strip()}]", "llamada": True}
                spans.append(s)
            grande = max((s["size"] for s in spans if not s.get("llamada")), default=8)
            base = next((s["origin"] for s in spans if s["size"] == grande and not s.get("llamada")), None)
            for s in spans:
                if s.get("llamada") and base:  # que no se tome como superíndice
                    s["size"], s["origin"] = grande, (s["origin"][0], base[1])
            l["spans"] = spans
        if "lines" in b:
            b["lines"] = [l for l in b["lines"] if l["spans"]]


def plano(t):
    from verificar import plano
    return plano(t)


def juntar(rects, margen):
    """Une los rectángulos que se tocan o están a menos de `margen`."""
    rects = [pymupdf.Rect(r) for r in rects]
    k = 0
    while k < len(rects):
        for j in range(k + 1, len(rects)):
            if (rects[k] + (-margen, -margen, margen, margen)).intersects(rects[j]):
                rects[k] |= rects.pop(j)
                k = -1
                break
        k += 1
    return rects


def separar_trazos(trazado):
    """Un mismo trazo puede traer varias barras y raíces sueltas: deja una por trazo."""
    out = []
    for g in trazado:
        grupos = []
        if g["type"] == "s" and all(i[0] == "l" for i in g["items"]):
            for i in g["items"]:
                if grupos and abs(grupos[-1][-1][2] - i[1]) < 0.1:
                    grupos[-1].append(i)
                else:
                    grupos.append([i])
        if len(grupos) < 2:
            out.append(g)
            continue
        for it in grupos:
            r = pymupdf.Rect(it[0][1], it[0][1])
            for i in it:
                r |= pymupdf.Rect(i[1], i[1]) | pymupdf.Rect(i[2], i[2])
            out.append({**g, "items": it, "rect": r})
    return out


def trazos_formula(trazado, renglones):
    """Barras de fracción y raíces dibujadas por el editor de ecuaciones (norma.yaml: `formulas_dibujadas`).
    Devuelve los números de los trazos y la lista [tipo, x0, y0, x1, y1]; en las raíces, la caja que abarcan."""
    usados, out = set(), []
    for k, g in enumerate(trazado):
        it = g["items"]
        if g["type"] != "s" or any(i[0] != "l" for i in it) or (g["width"] or 0) > 1.1:
            continue
        a, b = it[-1][1], it[-1][2]
        plano_ = abs(a.y - b.y) < 0.5 and b.x - a.x > 3
        sube = it[-2] if 2 <= len(it) <= 4 else None  # la V de la raíz puede venir en el mismo trazo
        if sube and plano_ and sube[1].y > a.y + 4 and abs(sube[2].x - a.x) < 1 and (len(it) == 2 or sube[2].x - it[0][1].x < 12):
            out.append(["raiz", sube[1].x, a.y, b.x, sube[1].y])
            usados.add(k)
        elif len(it) == 1 and plano_:
            cerca = [r for r in renglones if r.x0 < b.x and r.x1 > a.x]
            if any(-3 < a.y - r.y1 < 9 or r.y0 < a.y - 6 < r.y1 for r in cerca) and any(-3 < r.y0 - a.y < 9 or r.y0 < a.y + 6 < r.y1 for r in cerca):
                out.append(["barra", a.x, a.y, b.x, a.y])
                usados.add(k)
        elif len(it) == 1 and abs(a.x - b.x) < 4 and abs(a.y - b.y) < 90:  # la V de la raíz
            sig = next((h for h in trazado[k + 1:k + 3] if len(h["items"]) == 2), None)
            if sig and abs(sig["items"][0][1].x - b.x) < 5:
                usados.add(k)
    return usados, out


def extraer_pagina(page, N):
    d = page.get_text("dict", flags=pymupdf.TEXT_PRESERVE_WHITESPACE)
    if N.cfg.get("marcas_ocultas"):
        leer_marcas(d, N.cfg["marcas_ocultas"], N.cfg.get("fuente_ele"))
    for b in d["blocks"]:  # los espacios iniciales corren el borde izquierdo del renglón
        for l in b.get("lines", []):
            s0 = l["spans"][0]
            blancos = len(s0["text"]) - len(s0["text"].lstrip())
            if blancos > 2 and s0["text"].strip():
                x0 = min(s0["bbox"][0] + blancos * 0.278 * s0["size"], s0["bbox"][2])
                s0.update(text=s0["text"].lstrip(), bbox=(x0, *s0["bbox"][1:]), origin=(x0, s0["origin"][1]))
                l["bbox"] = (x0, *l["bbox"][1:])
    trazado = page.get_drawings()
    if N.cfg.get("formulas_dibujadas"):
        trazado = separar_trazos(trazado)
    # find_tables es lo más lento de la extracción: sin líneas dibujadas no hay tabla que buscar
    hay = sum(len(g["items"]) for g in trazado) >= 4
    tablas = [pymupdf.Rect(t.bbox) for t in page.find_tables().tables if t.row_count > 1 and t.col_count > 1] if hay else []
    grande = lambda r: r.width >= MIN_FIGURA and r.height >= MIN_FIGURA
    renglones = [pymupdf.Rect(l["bbox"]) for b in d["blocks"] for l in b.get("lines", [])
                 if "".join(s["text"] for s in l["spans"]).strip()]
    propios, formula = trazos_formula(trazado, renglones) if N.cfg.get("formulas_dibujadas") else (set(), [])
    dibujos = [r for r in (page.cluster_drawings(drawings=[g for k, g in enumerate(trazado) if k not in propios])
                           if propios else page.cluster_drawings()) if grande(r)]
    tablas = [t for t in tablas if grande(t)]
    imagenes = [pymupdf.Rect(i["bbox"]) & page.rect for i in page.get_image_info()]
    figuras = juntar([r for r in imagenes if grande(r)] +
                     [r for r in dibujos if not any(abs(r & t) > 0.5 * abs(r) for t in tablas)], 6)
    # llaves sueltas de varias cuentas agrupadas como un solo dibujo: el texto corrido lo atraviesa
    figuras = [f for f in figuras if any(abs(f & i) > 0.5 * abs(f) for i in imagenes)
               or sum(l.x0 < f.x0 + 5 and l.x1 > f.x1 + 20 and f.y0 < (l.y0 + l.y1) / 2 < f.y1 for l in renglones) < 3]
    # una "tabla" casi toda dentro de una figura son líneas del dibujo
    tablas = [t for t in tablas if not any(abs(t & f) > 0.6 * abs(t) for f in figuras)]
    # las tablas suelen detectarse recortadas: se completan con el dibujo de sus bordes
    tablas = juntar(tablas + [r for r in dibujos if any(abs(r & t) > 0.5 * abs(r) for t in tablas)], 0) if tablas else []
    zonas = [("figura", r) for r in figuras] + [("tabla", r) for r in tablas]
    de_imagen = [any(abs(f & i) > 0.5 * abs(f) for i in imagenes) for f in figuras]
    # raíces y barras de fracción: trazos de línea fuera de las figuras (los subrayados son rectángulos)
    trazos = [g["rect"] for g in trazado if g["items"][0][0] == "l"
              and not any((z + (-3, -3, 3, 3)).contains(g["rect"].tl) for _, z in zonas)]
    dentro = {k: [] for k in range(len(zonas))}
    for b in d["blocks"]:
        quedan = []
        for l in b.get("lines", []):
            r = pymupdf.Rect(l["bbox"])
            centro = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
            texto = "".join(s["text"] for s in l["spans"]).strip()
            for k, (tipo, z) in enumerate(zonas):
                # los rótulos de una figura suelen quedar apenas fuera del dibujo
                m = 14 if tipo == "figura" and len(texto) < 14 else 1
                rotulo = tipo == "figura" and re.fullmatch(r"(?:\d+(?:,\d+)? ?)?(?:mm|cm|m)", texto)  # cota
                if tipo == "figura" and de_imagen[k] and (len(texto) > 14 or texto.endswith(":") or "=" in texto):
                    continue  # párrafo sobre el margen blanco de una imagen: sus rótulos son parte de la imagen
                if texto and centro in z + ((-45, 0, 45, 0) if rotulo and z.y0 < centro.y < z.y1 else (-m, -m, m, m)) and (tipo == "tabla" or r.width < z.width + 2 * m):
                    dentro[k].append(l)
                    break
            else:
                quedan.append(l)
        if "lines" in b:
            b["lines"] = quedan
    lineas = lineas_pagina(d, None, N)
    crudo = [(l["bbox"], "".join(s["text"] for s in l["spans"] if not (formula and "Wing" in s["font"]))) for b in d["blocks"] for l in b.get("lines", [])]
    for l in lineas:
        l["piezas"] = any(PIEZAS.search(t) or "√" in t or "\uf0d6" in t for bb, t in crudo
                          if bb[1] < l["y1"] - 2 and bb[3] > l["y0"] + 2) \
            or any(l["y0"] - 1 < (t.y0 + t.y1) / 2 < l["y1"] + 1 for t in trazos)
    regiones = []
    for k, (tipo, z) in enumerate(zonas):
        r = pymupdf.Rect(z)
        for l in dentro[k]:
            r |= pymupdf.Rect(l["bbox"])
        propias = lineas_pagina({"blocks": [{"type": 0, "lines": dentro[k]}]}, None, N)
        regiones.append({"tipo": tipo, "caja": [round(v, 1) for v in r], "texto": "\n".join(l["t"] for l in propias if l["t"])})
        if N.cfg.get("devolver_texto"):
            regiones[-1]["lineas"] = [l for l in propias if l["t"]]
    pag = {"n": page.number + 1, "lineas": lineas, "regiones": regiones}
    if N.cfg.get("formulas_dibujadas"):
        pag["trazos"] = [t for t in formula if not any((z + (-3, -3, 3, 3)).contains(pymupdf.Point(t[1], t[2])) for _, z in zonas)]
    return pag


def extraer_lote(N, desde):
    with pymupdf.open(N.pdf) as doc:
        return [extraer_pagina(doc[n - 1], N) for n in range(desde, min(desde + LOTE - 1, N.cfg["fin"]) + 1)]


def extraer(N):
    unir_pdfs(N, N.carpeta.parent)
    desde = range(N.cfg["capitulos"][0]["desde"], N.cfg["fin"] + 1, LOTE)
    paginas = []
    with ProcessPoolExecutor(PROCESOS) as grupo:
        for lote in grupo.map(extraer_lote, [N] * len(desde), desde):
            paginas += lote
    if any("hasta" in c for c in N.cfg["capitulos"]):  # selección de páginas: el resto no se digitaliza
        paginas = [p for p in paginas if any(c["desde"] <= p["n"] < h for c, h in rangos(N))]
    (N.trabajo / "extraccion.json").write_text(json.dumps(paginas, ensure_ascii=False, indent=0), encoding="utf-8")
    print("páginas", len(paginas))


# ---------- segmentación ----------
def formulas(lineas, trazos=()):
    """Grupos de líneas que se pisan en vertical: fracciones, raíces, llaves. Devuelve listas de índices.
    trazos: barras y raíces de la página; juntan lo que tienen arriba, abajo y adentro."""
    con_texto = [i for i, l in enumerate(lineas) if l["t"]]
    grupos = []
    for i in con_texto:
        l = lineas[i]
        pisa = [g for g in grupos if any(min(l["y1"], lineas[j]["y1"]) - max(l["y0"], lineas[j]["y0"]) > 4 for j in g)]
        nuevo = sorted({i}.union(*pisa)) if pisa else [i]
        grupos = [g for g in grupos if g not in pisa] + [nuevo]
    for tipo, x0, y0, x1, y1 in trazos:
        toca = lambda l: l["x0"] < x1 and l["x1"] > x0 and (
            min(l["y1"], y1) - max(l["y0"], y0) > 2 if tipo == "raiz" else -5 < y0 - l["y1"] < 6 or -5 < l["y0"] - y0 < 6 or l["y0"] < y0 < l["y1"])
        pisa = [g for g in grupos if any(toca(lineas[j]) for j in g)]
        if len(pisa) > 1:
            grupos = [g for g in grupos if g not in pisa] + [sorted({i for g in pisa for i in g})]
    return [g for g in grupos if len(g) > 1 or lineas[g[0]]["piezas"]]


def unir_formulas(regs):
    """Las raíces y fracciones están dibujadas y pueden parecer figuras: pasan a ecuación y se unen con el
    resto de su fórmula (lo que se pisa en vertical)."""
    for r in regs:
        if r["tipo"] == "figura" and r["y1"] - r["y0"] < 90 and re.search("[⎛⎜⎝⋅]", r["texto"]):
            r["tipo"], r["dibujada"] = "ecuacion", True
    out = []
    for r in sorted(regs, key=lambda r: r["y0"]):
        previa = next((o for o in out if o["tipo"] == r["tipo"] == "ecuacion" and (o.get("dibujada") or r.get("dibujada"))
                       and min(o["y1"], r["y1"]) - max(o["y0"], r["y0"]) > 0.5 * min(o["y1"] - o["y0"], r["y1"] - r["y0"])), None)
        if previa is None:
            out.append(r)
            continue
        previa.update(x0=min(previa["x0"], r["x0"]), y0=min(previa["y0"], r["y0"]), x1=max(previa["x1"], r["x1"]),
                      y1=max(previa["y1"], r["y1"]), lin=sorted(set(previa["lin"]) | set(r["lin"])),
                      texto=previa["texto"] + "\n" + r["texto"], dibujada=True)
        if r.get("lineas"):
            previa["lineas"] = previa.get("lineas", []) + r["lineas"]
    for r in out:
        r.pop("dibujada", None)
    return out


def devolver_texto(regs, ajustes, L):
    """Los renglones que el detector dejó dentro de una figura y que su ajuste deja afuera (o los de una
    figura eliminada) vuelven al texto: se agregan al final de L, para no mover los índices."""
    devueltas = []
    for r in regs:
        aj, propias = ajustes.get(r["id"], {}), r.pop("lineas", [])
        if not propias or not (aj.get("eliminar") or any(c in aj for c in ("x0", "y0", "x1", "y1"))):
            continue
        x0, y0, x1, y1 = (aj.get(c, r[c]) for c in ("x0", "y0", "x1", "y1"))
        fuera = [l for l in propias if aj.get("eliminar") or not (
            x0 - 3 <= (l["x0"] + l["x1"]) / 2 <= x1 + 3 and y0 - 1 <= (l["y0"] + l["y1"]) / 2 <= y1 + 1)]
        r["texto"] = "\n".join(l["t"] for l in propias if l not in fuera)
        r["propio"] = r["texto"]
        devueltas += fuera
    L += devueltas
    return devueltas


def segmentar(N):
    paginas = json.loads((N.trabajo / "extraccion.json").read_text(encoding="utf-8"))
    f = N.manual / "ajustes.json"
    ajustes = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    todas, devueltas = [], {}
    for p in paginas:
        L = p["lineas"]
        regs = [{**({"lineas": r["lineas"]} if "lineas" in r else {}), "tipo": r["tipo"], "x0": r["caja"][0], "y0": r["caja"][1], "x1": r["caja"][2], "y1": r["caja"][3],
                 "lin": [], "texto": r["texto"]} for r in p["regiones"]]
        for g in formulas(L, p.get("trazos", ())):
            regs.append({"tipo": "ecuacion", "x0": min(L[i]["x0"] for i in g), "y0": min(L[i]["y0"] for i in g),
                         "x1": max(L[i]["x1"] for i in g), "y1": max(L[i]["y1"] for i in g), "lin": g,
                         "texto": "\n".join(L[i]["t"] for i in g)})
        regs = unir_formulas(regs)
        regs.sort(key=lambda r: (r["y0"], r["x0"]))
        for k, r in enumerate(regs, 1):
            r.update(id=f"p{p['n']:03d}U{k}", pag=p["n"], col="U")
        if vuelven := devolver_texto(regs, ajustes, L):
            devueltas[p["n"]] = vuelven
        for r in regs:
            aj = ajustes.get(r["id"], {})
            if any(c in aj for c in ("x0", "y0", "x1", "y1")):
                r.update({c: aj[c] for c in ("x0", "y0", "x1", "y1") if c in aj})
                r["lin"] = [i for i, l in enumerate(L) if l["t"] and l["y0"] >= r["y0"] - 1 and l["y1"] <= r["y1"] + 1
                            and l["x0"] >= r["x0"] - 3 and l["x0"] < r["x1"]]
                propio = next((q["texto"] for q in p["regiones"] if q["texto"] and q["texto"] == r["texto"]), "")
                propio = r.pop("propio", propio)
                r["texto"] = "\n".join([propio] * bool(propio) + [L[i]["t"] for i in r["lin"]])
            r["tipo"] = aj.get("tipo", r["tipo"])
            if aj.get("sin_texto"):  # la figura pisa renglones del párrafo de al lado: no se los queda
                r["lin"], r["texto"] = [], ""
            if "orden" in aj:  # altura a la que va en el texto, si no es la de su borde superior
                r["orden"] = aj["orden"]
        for i in range(len(L) - len(vuelven), len(L)):  # renglones devueltos que son de otra región
            x, y = (L[i]["x0"] + L[i]["x1"]) / 2, (L[i]["y0"] + L[i]["y1"]) / 2
            for r in regs:
                if r["x0"] - 2 <= x <= r["x1"] + 2 and r["y0"] - 2 <= y <= r["y1"] + 2 and i not in r["lin"] \
                        and not ajustes.get(r["id"], {}).get("eliminar"):
                    r["lin"].append(i)
                    break
        # regiones que el detector no vio: "p061U51": {"nueva": "tabla", "x0": …}. Numerarlas desde 51
        for rid, aj in ajustes.items():
            if "nueva" in aj and rid.startswith(f"p{p['n']:03d}U"):
                r = {"id": rid, "pag": p["n"], "col": "U", "tipo": aj["nueva"], **{c: aj[c] for c in ("x0", "y0", "x1", "y1")}}
                r["lin"] = [i for i, l in enumerate(L) if l["t"] and l["y0"] >= r["y0"] - 1 and l["y1"] <= r["y1"] + 1
                            and r["x0"] - 3 <= l["x0"] < r["x1"]]
                regs.append({**r, "texto": "\n".join(L[i]["t"] for i in r["lin"])})
        todas += [r for r in regs if not ajustes.get(r["id"], {}).get("eliminar")]
    (N.trabajo / "regiones.json").write_text(json.dumps(todas, ensure_ascii=False, indent=1), encoding="utf-8")
    if N.cfg.get("devolver_texto"):
        (N.trabajo / "devueltas.json").write_text(json.dumps(devueltas, ensure_ascii=False, indent=1), encoding="utf-8")
    print("regiones", dict(Counter(r["tipo"] for r in todas)))
    return todas


# ---------- armado ----------
RE_TITULO = re.compile(r"^(\d+(?:\.\d+)*|\d+\.(?:[IVX]+|[A-Z])(?:\.\d+)*|DF \d+\.[IVX]+)\.-\s*(.+)$")
RE_ITEM = re.compile(r"^(-\s|•|➢|\ufffd\s|[a-zñ]\)\s|\d{1,2}\)\s|[ivx]+\)\s|[IVX]+(?:\.\d+)*\)\s)")
RE_NOTA = re.compile(r"^(?:\^\{?(\d{1,2})\}?|\^?\{?\[\^(\d+)\]\}?)\s+(.+)$")
# comienzo de una cuenta o de una definición: "A_s = …", "k_{a mín} ≥ …"
RE_EJEMPLO = re.compile(r"^Ejemplo \d+\.\S+$")
RE_CUENTA = re.compile(r"^(?:Si\s+|si\s+)?(?:_ℓ|[A-Za-zΑ-ωϕφ∆∝])[^\s=]{0,3}(?:_\{[^}]*\}|_\S+)?\s?[=≥≤<>≈]")
UNID = r"(?:k?Nm|k?N|MN|mm|cm|m|k?Pa|MPa|kg|%)(?:\^\{?-?\d\}?)?"
FIN_VALOR = re.compile(r"\d(?:\^\{?-?\d\}?|\s?" + UNID + r"(?:\s?/\s?" + UNID + r")?)?\)?$")
UNIDAD = re.compile(r"(?:\b(?:k|M|d|c|m)?(?:m|N|Pa|g)|\)|\d|[a-zA-Z]_\S+|\b[a-zA-Z])$")


def notas_al_pie(lineas, avisos, pag, usadas=()):
    """Separa las notas del pie (letra chica, al final de la página) y convierte sus llamadas en [^n]."""
    chica = lambda l: l["f"].startswith("TimesNew") or l["tam"] < 10.5
    k = next((i for i, l in enumerate(lineas) if l["y0"] > 500 and RE_NOTA.match(l["t"]) and chica(l) and i not in usadas
              and all(chica(x) or not x["t"] for x in lineas[i:])), None)
    if k is None:
        return lineas, []
    notas = []
    for l in lineas[k:]:
        m = RE_NOTA.match(l["t"])
        if m:
            notas.append([m.group(1) or m.group(2), m.group(3)])
        elif l["t"]:
            notas[-1][1] += " " + l["t"]
    cuerpo = [dict(l) for l in lineas[:k]]
    for num, _ in notas:
        if any(f"[^{num}]" in l["t"] for l in cuerpo):
            continue
        hallada = False
        for l in cuerpo:
            for m in re.finditer(r"\^\{?" + num + r"\}?(?![\d/,])", l["t"]):
                if not UNIDAD.search(l["t"][:m.start()].rstrip()) or re.search(r"[a-záéíóú]{4,}$|”$", l["t"][:m.start()]):
                    l["t"] = l["t"][:m.start()] + f"[^{num}]" + l["t"][m.end():]
                    hallada = True
                    break
            if hallada:
                break
        if not hallada:
            avisos.append(f"pág. {pag}: no se encontró la llamada a la nota {num}")
    return cuerpo, notas


def renglones(lineas):
    """Agrupa las líneas de un bloque: une las que siguen un párrafo y separa cuentas e ítems."""
    out = []
    for l in lineas:
        t = re.sub(r"^_•", "•", re.sub(r"\s+", " ", l["t"]).strip())
        previo = out[-1] if out else None
        # "el esquema / b) mientras que …" no es un ítem
        item = bool(RE_ITEM.match(t)) and not (previo and re.search(r" (?:el|del|al|un) [a-záéíóú]+$", previo["t"])
                                               and re.match(r"[a-z]\) [a-záéíóú]", t) and previo["lleno"])
        nueva = previo is not None and ((RE_CUENTA.match(t) and (re.search(r"[=≥≤≈]|:$", previo["t"])
                                                             or ":" in previo["t"] and len(previo["t"]) < 45))
                                        or (t.startswith("=") and previo["t"].endswith("="))
                                        or ("=" in previo["t"] and "=" in t and FIN_VALOR.search(previo["t"])
                                            and re.match(r"[A-Za-zΑ-ω]", t) and not re.match(UNID + r"[\s/)]", t))
                                        or re.search(r"\[[^\]=()]*\]$|\(Tabla \d+\)$", previo["t"])  # columna de unidades
                                        or re.fullmatch(r"donde|con|siendo|como", t))
        nueva = nueva and not re.search(r"\b(?:con|de|a|y|para|que|el|la|si)$", previo["t"])
        abierto = previo is not None and previo["t"].count("(") > previo["t"].count(")") and not RE_CUENTA.match(t)
        # rótulo partido en dos: "Sección transversal / del nervio: - …"
        rotulo = previo is not None and len(previo["t"]) < 35 and not re.search(r"[.:;=]", previo["t"]) \
            and re.match(r"[a-záéíóú][^:=]{2,30}:\s*-\s", t)
        # segundo renglón de un subtítulo en negrita, o una cuenta que sigue con "= …"
        seguido = previo is not None and ((previo["neg"] and l["negtodo"] and previo["lleno"]) or (t.startswith("=") and not previo["t"].endswith("=")))
        # palabra que no puede cerrar un renglón, o párrafo que deja de ser angosto al terminar la figura de al lado
        cortado = previo is not None and t[:1].islower() and not re.search("=", t) and not l["neg"] and (
            re.search(r"[a-zñ,] (?:de|la|las|los|el|en|que|una|un|con|por|al|del)$", previo["t"])
            or previo["lleno"] and re.search(r"[a-záéíóúñ]$", previo["t"]))
        sigue = previo is not None and not item and not nueva and (abierto or rotulo or seguido or cortado or
            (previo["lleno"] and (not l["neg"] or t[:1].islower()) and (l["x0"] >= previo["x0"] - 3 or previo["item"]))
            or (previo["item"] and l["x0"] > previo["x0"] + 6 and previo["ancho"] > 0.8 and not re.search(r"=", t)))
        if sigue:
            previo["t"] = (previo["t"][:-1] + t) if re.search(r"[a-z]-$", previo["t"]) and t[:1].islower() else previo["t"] + " " + t
            previo["lleno"], previo["ancho"] = l["lleno"], l["ancho"]
            if cortado and not previo["item"]:
                previo["x0"] = min(previo["x0"], l["x0"])
        else:
            out.append({"t": t, "x0": l["x0"], "item": item, "lleno": l["lleno"], "ancho": l["ancho"],
                        "neg": l["negtodo"], "prefneg": l["prefneg"]})
    return out


def compacto(t):
    """Quita el espacio que deja un subíndice antes de un cierre y protege los asteriscos."""
    t = re.sub(r"([_^](?:\{[^}]*\}|[\w']+)) (?=[)”\],;]|/\S)", r"\1", t)
    return t.replace("*", r"\*")


def renglon_md(r):
    """Markdown de un renglón: rótulos en negrita y datos en lista."""
    from ensamblar import limpiar
    t = compacto(limpiar(r["t"]))
    t = re.sub(r"^(?:•|➢|\ufffd)\s*", "- ", t)  # la viñeta de fuente Wingdings se extrae como \ufffd
    m = re.match(r"^([A-ZÁÉÍÓÚ][^:=]{2,45}:)\s*-\s+(.+)$", t)
    if m:
        return [f"**{m.group(1)}**", f"- {m.group(2)}"]
    m = re.match(r"^(.{4,60}(?:que|:))\s*:?\s*-\s+(.+=.+)$", t)
    if m and not t.startswith("- "):
        return [m.group(1), f"- {m.group(2)}"]
    pref = r["prefneg"].strip()
    if r["neg"]:
        return [f"**{t}**"]
    if t[len(pref):len(pref) + 1] == ":" and re.match(r"[a-z]\) ", pref):  # "**b) Armaduras longitudinales**: …"
        pref += ":"
    if pref.endswith(":") and t.startswith(pref) and len(t) > len(pref):
        return [f"**{pref}**{t[len(pref):]}"]
    return [t]


class Armado:
    def __init__(self, N):
        from ensamblar import Ensamblador, cargar_transcripciones
        self.N = N
        self.paginas = json.loads((N.trabajo / "extraccion.json").read_text(encoding="utf-8"))
        self.regs = {r["id"]: r for r in json.loads((N.trabajo / "regiones.json").read_text(encoding="utf-8"))}
        self.devueltas = json.loads((N.trabajo / "devueltas.json").read_text(encoding="utf-8")) if N.cfg.get("devolver_texto") else {}
        self.trans = cargar_transcripciones(N)
        self.avisos = []
        self.pendientes = []
        self.doc = pymupdf.open(N.pdf)
        self.recorte = Ensamblador.recorte
        self.re_titulo = re.compile(N.cfg["titulo"]) if N.cfg.get("titulo") else RE_TITULO

    def region_md(self, rid):
        r = self.regs[rid]
        tr = self.trans.get(rid)
        if tr is None:
            self.pendientes.append(rid)
            tr = f"[{r['tipo'].upper()} — texto extraído sin revisar, pág. PDF {r['pag']}]\n" + \
                 ("{{IMG}}\n" if r["tipo"] == "figura" else "") + f"```text\n{r['texto']}\n```"
        if tr.strip() in ("(vacía)", "-"):
            return ""
        if "{{IMG}}" in tr:
            nombre = f"fig-p{r['pag'] + self.N.cfg['pagina_impresa']:03d}-{rid.split('U')[1]}.jpg"
            self.recorte(self.doc, r, self.N.salida / "figuras" / nombre)
            tr = tr.replace("{{IMG}}", f"![](figuras/{nombre})")
        return tr

    def pagina_md(self, p):
        """Bloques de la página en orden de lectura: [(texto, abierto)], y sus notas al pie."""
        vuelven = self.devueltas.get(str(p["n"]), [])
        L = [dict(l, i=i) for i, l in enumerate(p["lineas"] + vuelven)]
        if vuelven:
            L.sort(key=lambda l: (round(l["y0"] / 4), l["x0"]))
        regs = [r for r in self.regs.values() if r["pag"] == p["n"]]
        usadas = {i for r in regs for i in r["lin"]}
        cuerpo, notas = notas_al_pie(L, self.avisos, p["n"], usadas)
        # el epígrafe impreso se omite si la transcripción de la página ya lleva ese título
        titulos = " ".join(plano(t) for r in regs for t in re.findall(r"\*\*((?:Figura|Tabla).*?)\*\*", self.trans.get(r["id"], "")))
        for l in cuerpo:
            if re.match(r"^(Figura|Tabla) \S+( +(Figura|Tabla) \S+)*$", l["t"].strip()) and \
                    all(plano(x) in titulos for x in re.findall(r"(?:Figura|Tabla) \S+", l["t"])):
                l["t"] = ""
        for a, l in zip(cuerpo, cuerpo[1:]):  # epígrafe unido al renglón del párrafo de al lado
            m = re.match(r"^((?:Figura|Tabla) \S*\d) +(?=[a-záéíóúñ])", l["t"])
            if m and plano(m.group(1)) in titulos and a["t"] and a["x0"] - l["x0"] > 60:
                l["t"], l["x0"] = l["t"][m.end():], a["x0"]
        con = [l for l in cuerpo if l["t"]]
        derecha = sorted(l["x1"] for l in con)[int(len(con) * 0.9)] if con else 0
        izquierda = min((l["x0"] for l in con), default=0)
        for l in cuerpo:
            l["lleno"] = l["x1"] > derecha - 22
            l["ancho"] = (l["x1"] - l["x0"]) / max(1, derecha - l["x0"])
        grupos, actual, previo, salto = [], [], None, False
        for l in cuerpo:
            if not l["t"] or l["i"] in usadas:
                salto = True
                continue
            # los rótulos de una figura, intercalados en el párrafo de al lado, no lo cortan
            junto = previo and l["y0"] - previo["y1"] < 3 and abs(l["x0"] - previo["x0"]) < 3
            if actual and (l["y0"] - previo["y1"] > 9 or salto and not junto):
                grupos.append(actual)
                actual = []
            salto = False
            if l["t"] and l["i"] not in usadas:
                # un título en negrita siempre va solo
                if actual and (l["negtodo"] != actual[-1]["negtodo"] or RE_EJEMPLO.match(actual[-1]["t"].strip())):
                    grupos.append(actual)
                    actual = []
                actual.append(l)
                previo = l
        if actual:
            grupos.append(actual)
        for g in grupos:  # párrafo angosto, al costado de una figura: el borde derecho es el suyo
            borde = max(l["x1"] for l in g)
            if len(g) >= 3 and sum(l["x1"] > borde - 6 for l in g[:-1]) >= 0.6 * (len(g) - 1):
                for l in g:
                    l["lleno"] = l["x1"] > borde - 22
        partes = [(g[0]["y0"], 1, g) for g in grupos]
        for r in regs:
            y, suelta = r.get("orden", r["y0"]), "orden" not in r and r["tipo"] in ("figura", "tabla")
            for y0, _, g in list(partes):  # una figura al costado de un párrafo o de su rótulo va después
                if isinstance(g, list) and suelta and (y0 < y < g[-1]["y1"] or y < y0 < r["y0"] + 28):
                    y = max(y, g[-1]["y1"])
            partes.append((y, 2 if suelta else 0, r["id"]))
        out = []
        for _, _, g in sorted(partes, key=lambda x: (x[0], x[1])):
            if isinstance(g, str):
                md = self.region_md(g)
                if md:
                    out.append((md, False))
                continue
            out.extend(self.bloque_md(g))
        return out, notas

    def bloque_md(self, g):
        from ensamblar import limpiar
        if g[0]["negtodo"]:
            t = compacto(limpiar(" ".join(l["t"] for l in g)))
            m = self.re_titulo.match(t)
            if plano(t) in (plano(f"{self.num} {self.titulo}"), plano(f"Capítulo {self.num} {self.titulo}")):
                return []
            if m:
                return [(f"{'#' * min(5, 2 + m.group(1).count('.'))} {m.group(1)}. {m.group(2)}", False)]
            if RE_EJEMPLO.match(t):
                return [(f"#### {t}", False)]
            if plano(t) == plano(self.titulo):
                return []
            if g[0]["tam"] >= 13.5 and not t.startswith("NOTA") or t.upper() == t and len(t) > 12 and g[0]["tam"] >= 12.5 \
                    and not re.search(r" [IVX]+\.\d+$", t):
                return [("## " + re.sub(r"\bh(?=[–-]\d)", "H", t.capitalize()), False)]
        m = self.re_titulo.match(limpiar(g[0]["t"]))  # título con un final sin negrita: "2.3.1.1.- Para Vigas “T” (artículo …)"
        if m and len(g) == 1 and g[0]["prefneg"].strip().startswith(m.group(1)):
            return [(f"{'#' * min(5, 2 + m.group(1).count('.'))} {m.group(1)}. {compacto(m.group(2))}", False)]
        rs = renglones(g)
        lineas = [x for r in rs for x in renglon_md(r)]
        texto = ""
        for x in lineas:
            es_item = x.startswith("- ")
            texto += ("" if not texto else "\n" if es_item and texto.split("\n")[-1].startswith("- ") else
                      "\n\n" if es_item or texto.split("\n")[-1].startswith("- ") else "  \n") + x
        ult = rs[-1]
        return [(texto, ult["lleno"] and not ult["neg"] and not re.search(r"[.:;=]$|= [\d.,]+(?: \S{1,8})?$", ult["t"]))]

    def capitulo(self, c, hasta):
        from ensamblar import limpiar
        bloques, notas = [], []
        self.titulo, self.num = c["titulo"], c["num"]
        for p in self.paginas:
            if not c["desde"] <= p["n"] < hasta:
                continue
            bs, ns = self.pagina_md(p)
            notas += ns
            for k, (t, abierto) in enumerate(bs):
                # párrafo que sigue de la página anterior
                if k == 0 and bloques and bloques[-1][1] and re.match(r"[a-záéíóúñ(]", t) \
                        and not RE_CUENTA.match(t):
                    bloques[-1] = (bloques[-1][0] + " " + t, abierto)
                else:
                    bloques.append((t, abierto))
        repetidas = [n for n, v in Counter(n for n, _ in notas).items() if v > 1]
        if repetidas:
            self.avisos.append(f"{c['archivo']}: notas repetidas {repetidas}")
        d = c.get("pagina_impresa", self.N.cfg["pagina_impresa"])
        cab = [f"# {c['num']}. {c['titulo']}" if c.get("numerado", True) else f"# {c['titulo']}", self.N.cfg["aviso"],
               f"*{self.N.cita} ({self.N.edicion}), " + (
                   f"páginas {c['desde'] + d}–{hasta - 1 + d}.*" if hasta - 1 > c["desde"] else f"página {c['desde'] + d}.*")]
        pie = [f"[^{n}]: {compacto(limpiar(t))}" for n, t in notas]
        texto = "\n\n".join(cab + [t for t, _ in bloques] + pie) + "\n"
        for patron, nuevo in self.N.cfg.get("reemplazos", []):  # restos sistemáticos de la extracción
            texto = re.sub(patron, nuevo, texto)
        return texto


def listos(N):
    """Capítulos terminados y página donde empieza el siguiente."""
    return [(c, h) for c, h in rangos(N) if c.get("listo")]


def rangos(N):
    """Capítulos y página siguiente a la última: la de "hasta" o, si no está, donde empieza el próximo."""
    caps = N.cfg["capitulos"]
    fines = [c["desde"] for c in caps[1:]] + [N.cfg["fin"] + 1]
    return [(c, c["hasta"] + 1 if "hasta" in c else h) for c, h in zip(caps, fines)]


def indice(N):
    """INDICE.md: secciones de cada capítulo y enunciado de cada ejemplo."""
    out = [f"# Índice — {N.cita}", N.cfg["aviso"].strip()]
    for c, _ in listos(N):
        texto = (N.salida / c["archivo"]).read_text(encoding="utf-8")
        out.append(f"## [{c['num']}. {c['titulo']}]({c['archivo']})")
        filas = []
        # ábacos: cada uno con sus datos y el enlace directo a la imagen
        for m in re.finditer(r"^## (Parte .+)$|^#### (Diagrama \S+)\n\n(.+)\n\n!\[\]\((\S+)\)", texto, re.M):
            parte, titulo, datos, imagen = m.groups()
            filas.append(f"\n**{parte}**\n" if parte else f"- [{titulo}]({imagen}): {datos.split('. ')[-1].rstrip('.')}")
        for m in re.finditer(r"^(###|####) (.+)$(?:\n\n\*\*Enunciado:\*\* (.+))?", texto, re.M):
            nivel, titulo, enunciado = m.groups()
            if titulo.startswith("Ejemplo"):
                enunciado = re.sub(r"\[\^\d+\]", "", enunciado or "")
                filas.append(f"- **{titulo}:** {enunciado}".rstrip())
            elif nivel == "###":
                filas.append(f"- {titulo}")
        out.append("\n".join(filas))
    faltan = [c for c in N.cfg["capitulos"] if not c.get("listo")]
    if faltan:
        out.append("Sin digitalizar todavía: " + "; ".join(c["titulo"].lower() for c in faltan) + ".")
    (N.salida / "INDICE.md").write_text("\n\n".join(out) + "\n", encoding="utf-8")


def ensamblar(N):
    import shutil
    import huellas
    from ensamblar import aplicar_correcciones
    a = Armado(N)
    avisos = huellas.comparar(N, a.regs, a.trans)
    N.salida.mkdir(parents=True, exist_ok=True)
    if (N.salida / "figuras").exists():
        shutil.rmtree(N.salida / "figuras")
    caps = N.cfg["capitulos"]
    for viejo in N.salida.glob("*.md"):
        viejo.unlink()
    publicados = listos(N)
    for c, hasta in publicados:
        (N.salida / c["archivo"]).write_text(a.capitulo(c, hasta), encoding="utf-8")
    n, errores = aplicar_correcciones(N)
    (N.trabajo / "pendientes.txt").write_text("\n".join(a.pendientes), encoding="utf-8")
    print("capítulos", len(publicados), "de", len(caps), "· correcciones", n, "· regiones sin transcribir", len(a.pendientes))
    for x in errores + a.avisos + avisos:
        print("  ATENCIÓN:", x)
    return len(errores) + len(avisos)
