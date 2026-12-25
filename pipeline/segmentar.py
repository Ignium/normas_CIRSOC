"""Paso 2: detecta regiones no textuales (tablas, figuras, ecuaciones complejas),
arma los flujos de texto por columna, párrafos y nodos (capítulos/artículos).

Entradas: trabajo/extraccion.json, manual/ajustes.json
Salidas:  trabajo/regiones.json, trabajo/estructura.json
"""
import json
import re
from collections import Counter

from comun import norma_de_argumentos

MARCA_PARTE = "\uE000PARTE"
RE_LISTA = re.compile(r"^(\([a-z]{1,2}\)|\([ivx]+\)|[a-z]\)|•|-\s)")


def margen_columna(lineas):
    xs = Counter(round(l["x0"]) for l in lineas if l["t"])
    if not xs:
        return None
    # margen = el x0 más frecuente entre los más a la izquierda
    cand = sorted(xs.items(), key=lambda kv: (-kv[1], kv[0]))
    m = cand[0][0]
    for x, c in cand:
        if x < m and c >= 3:
            m = x
    return m


def es_prosa(l, M, derecha):
    ancho = derecha - M
    return l["t"] and abs(l["x0"] - M) <= 3.5 and (l["x1"] - l["x0"]) > 0.72 * ancho


def dentro(l, bb, tol=3):
    return (l["x0"] >= bb[0] - tol and l["x1"] <= bb[2] + tol and
            l["y0"] >= bb[1] - tol and l["y1"] <= bb[3] + tol)


def solapa_v(a, b, tol=0.5):
    return a["y0"] < b["y1"] - tol and a["y1"] > b["y0"] + tol


def en_otra_columna(p, col, bb):
    """Con el Comentario en recuadros de fondo gris, ¿la caja está en la otra columna?"""
    if p.get("franjas") is None:
        return False
    y = (bb[1] + bb[3]) / 2
    return (col == "C") != any(a <= y <= b for a, b in p["franjas"])


def detectar_regiones(p, N):
    """Devuelve lista de regiones {col, y0, y1, x0, x1, tipo, lineas(idx)}."""
    RE_CAPTION, RE_ART_R, RE_ART_C = N.re_titulo_figura, N.re_art_r, N.re_art_c
    lamina = N.lamina(p["n"])
    if lamina:  # la página entera es una sola región
        lin = [i for i, l in enumerate(p["lineas"]) if l["t"]]
        cajas = [p["lineas"][i] for i in lin] + [dict(zip(("x0", "y0", "x1", "y1"), b)) for b in p["imagenes"] + p["tablas"]]
        columna = N.seccion_de(p["n"]).get("columna", "R" if p["limite"] else "U")
        return [{"col": lamina.get("columna", columna), "tipo": lamina.get("tipo", "figura"),
                 "x0": min(c["x0"] for c in cajas), "y0": min(c["y0"] for c in cajas),
                 "x1": max(c["x1"] for c in cajas), "y1": max(c["y1"] for c in cajas), "lin": lin, "lamina": True}]
    L = p["lineas"]
    regiones = []
    # opcional: separación entre los rótulos de una misma figura; con ella, la figura llega hasta el renglón anterior
    salto = N.maqueta.get("salto_figura")
    for col in sorted({l["col"] for l in L}):
        idx = [i for i, l in enumerate(L) if l["col"] == col]
        lin = [L[i] for i in idx]
        txt = [l for l in lin if l["t"]]
        if not txt:
            continue
        ancho_texto = [l for l in L if l["t"]] if salto else txt  # Reglamento y Comentario comparten los márgenes
        M = margen_columna(L if salto else lin)
        derecha = sorted(l["x1"] for l in ancho_texto)[int(len(ancho_texto) * 0.9)]
        cuerpo = Counter(l["tam"] for l in ancho_texto if es_prosa(l, M, derecha)).most_common(1) if salto else []
        izquierda_col = min(l["x0"] for l in lin) - 4
        marca = {}  # i -> tipo

        def sospechosa(l):
            if not l["t"]:
                return False
            if es_prosa(l, M, derecha) and not N.numero_ecuacion(l["t"]):
                return False
            if abs(l["x0"] - M) <= 3.5 and len(l["t"]) >= 25 and not N.numero_ecuacion(l["t"]) \
                    and re.search(r"[a-záéíóúñ][a-záéíóúñ]+", l["t"]):
                return False
            if l["x0"] > M + 24:
                return True
            if cuerpo and l["tam"] < cuerpo[0][0] - 0.4:
                return True  # los rótulos de las figuras son más chicos que el texto
            if "Cambria" in l["f"]:
                return True
            if any(solapa_v(l, o) for o in txt if o is not l):
                return True
            return len(l["t"]) < 25 and not RE_LISTA.match(l["t"]) and not l["neg"]

        # anclas: imágenes
        for bb in p.get("imagenes", []):
            if bb[3] - bb[1] < 30 or bb[2] - bb[0] < 8:
                continue  # imágenes mínimas (símbolos incrustados en el texto)
            if en_otra_columna(p, col, bb):
                continue
            cx = (bb[0] + bb[2]) / 2
            if p["limite"]:
                col_img = "R" if cx < p["limite"] else "C"
                if bb[0] < p["limite"] - 20 < p["limite"] + 20 < bb[2]:
                    # imagen que cruza ambas columnas: va con la columna de su título
                    for l in p["lineas"]:
                        if l["t"].startswith("Figura") and l["neg"] and bb[1] < l["y0"] < bb[3] + 60:
                            col_img = l["col"]
                            break
                if col_img != col:
                    continue
            regiones.append({"col": col, "x0": bb[0], "x1": bb[2], "y0": bb[1], "y1": bb[3],
                             "tipo": "figura", "lin": []})
            for i in idx:
                if dentro(L[i], bb, 6):
                    marca[i] = "figura"
        # anclas: títulos de tabla/figura y ecuaciones
        orden = sorted(idx, key=lambda i: (L[i]["y0"], L[i]["x0"]))
        pos = {i: k for k, i in enumerate(orden)}
        for i in orden:
            l = L[i]
            if not l["t"]:
                continue
            m = RE_CAPTION.match(l["t"])
            if m and l["neg"] and pos[i] > 0:
                ant = L[orden[pos[i] - 1]]
                if ant["t"] and l["y0"] - ant["y1"] < 4 and es_prosa(ant, M, derecha) \
                        and not re.search(r"[.:]\s*$", ant["t"]):
                    m = None  # referencia dentro de un párrafo, no es un título
            if m and l["neg"]:
                tipo = m.group(1).lower()
                marca[i] = tipo + "-titulo"
                # continuación del título (líneas siguientes en negrita sin blanco)
                k = pos[i] + 1
                while k < len(orden) and L[orden[k]]["t"] and (L[orden[k]]["neg"] or "Italic" in L[orden[k]]["f"]) \
                        and L[orden[k]]["y0"] - L[orden[k - 1]]["y1"] < 4 \
                        and not RE_ART_R.match(L[orden[k]]["t"]) and not RE_ART_C.match(L[orden[k]]["t"]):
                    marca[orden[k]] = tipo + "-titulo"
                    k += 1
                continue
            if N.numero_ecuacion(l["t"]) and (l["x1"] - l["x0"] > 40 or salto and l["x0"] > M + 200):
                pre = N.numero_ecuacion(l["t"])[1]
                if N.re_cita_ecuacion.search(pre):
                    continue
                vecinos = [o for o in txt if o is not l and
                           (solapa_v(o, l, -3) or abs(o["y0"] - l["y1"]) < 3 or abs(l["y0"] - o["y1"]) < 3)
                           and sospechosa(o)]
                compleja = bool(vecinos) or "^" in l["t"] or "√" in l["t"] or "Cambria" in l["f"]
                marca[i] = "ecuacion" if compleja else "ecuacion-simple"
        # anclas: tablas detectadas, solo si hay un título "Tabla ..." cerca
        titulos_tabla = [L[i] for i in idx if marca.get(i) == "tabla-titulo"]
        for bb in p.get("tablas", []):
            cx = (bb[0] + bb[2]) / 2
            if en_otra_columna(p, col, bb):
                continue
            if p["limite"] and ((col == "R") != (cx < p["limite"])) and not (bb[0] < p["limite"] < bb[2]):
                continue
            cerca = any(bb[1] - 70 <= t["y0"] <= bb[3] + 10 for t in titulos_tabla)
            continua = any("(continuaci" in l["t"].lower() for l in txt) or (bb[1] < 80 and not titulos_tabla)
            if not (cerca or (continua and p["n"] >= N.maqueta["tablas_sin_titulo_desde"])):
                continue
            prosa_dentro = [l for l in txt if dentro(l, bb) and es_prosa(l, M, derecha)]
            todas_dentro = [l for l in txt if dentro(l, bb)]
            if len(prosa_dentro) >= 4 and len(prosa_dentro) > 0.4 * len(todas_dentro):
                continue
            for i in idx:
                if dentro(L[i], bb):
                    marca[i] = "tabla"
        # expansión de anclas sobre líneas sospechosas contiguas
        cambio = True
        while cambio:
            cambio = False
            for k, i in enumerate(orden):
                if i in marca and marca[i] not in ("ecuacion-simple",):
                    t0 = marca[i]
                    base = t0.replace("-titulo", "")
                    for dk in (-1, 1):
                        if (t0 == "tabla-titulo" and dk < 0) or (t0 == "figura-titulo" and dk > 0):
                            continue
                        kk = k + dk
                        while 0 <= kk < len(orden) and not L[orden[kk]]["t"]:
                            kk += dk
                        if not (0 <= kk < len(orden)):
                            continue
                        j = orden[kk]
                        if j in marca:
                            continue
                        lj = L[j]
                        gap = (L[i]["y0"] - lj["y1"]) if dk < 0 else (lj["y0"] - L[i]["y1"])
                        limite_gap = salto if salto and base == "figura" else 40 if base in ("figura", "tabla") else 6
                        if gap < limite_gap and sospechosa(lj):
                            marca[j] = base
                            cambio = True
        # figuras sin texto: el título de figura con espacio vacío arriba
        for i in orden:
            if marca.get(i) == "figura-titulo":
                k = pos[i] - 1
                while k >= 0 and (not L[orden[k]]["t"] or (marca[orden[k]] == "figura" if salto and orden[k] in marca
                                                           else orden[k] in marca)):
                    k -= 1
                techo = L[orden[k]]["y1"] if k >= 0 else 50
                if p.get("franjas") is not None:  # la figura no pasa del borde del recuadro gris
                    y = L[i]["y0"]
                    techo = max([techo] + ([a for a, b in p["franjas"] if a <= y <= b] if col == "C" else
                                           [b for a, b in p["franjas"] if b <= y]))
                if L[i]["y0"] - techo > 25:
                    regiones.append({"col": col, "x0": izquierda_col, "x1": derecha + 4,
                                     "y0": techo + 1, "y1": L[i]["y0"] - 1, "tipo": "figura", "lin": []})
        # agrupar líneas marcadas consecutivas en regiones
        grupo = []

        def cerrar():
            if not grupo:
                return
            tipos = Counter(marca[g] for g in grupo)
            tipo = "tabla" if any(t.startswith("tabla") for t in tipos) else \
                   "figura" if any(t.startswith("figura") for t in tipos) else \
                   "ecuacion-simple" if set(tipos) == {"ecuacion-simple"} else "ecuacion"
            ls = [L[g] for g in grupo]
            regiones.append({"col": col, "x0": min(izquierda_col, min(l["x0"] for l in ls)),
                             "x1": max(derecha + 4, max(l["x1"] for l in ls)),
                             "y0": min(l["y0"] for l in ls), "y1": max(l["y1"] for l in ls),
                             "tipo": tipo, "lin": list(grupo)})
            grupo.clear()

        for k, i in enumerate(orden):
            if not L[i]["t"]:
                continue
            if i in marca:
                if grupo and (marca[grupo[-1]] == "ecuacion-simple" or marca[i] == "ecuacion-simple"):
                    cerrar()
                if grupo and salto and (marca[grupo[-1]] == "figura-titulo" and marca[i] != "figura-titulo"
                                        or (marca[grupo[-1]] == "ecuacion") != (marca[i] == "ecuacion")):
                    cerrar()
                if grupo:
                    previo = L[grupo[-1]]
                    gap = L[i]["y0"] - previo["y1"]
                    if gap > (salto if salto and marca[i].startswith("figura") else 45):
                        cerrar()
                grupo.append(i)
            else:
                cerrar()
        cerrar()
    # fusionar regiones superpuestas de la misma columna
    regiones.sort(key=lambda r: (r["col"], r["y0"]))
    fus = []
    for r in regiones:
        if salto and fus and ("figura" == r["tipo"]) != ("figura" == fus[-1]["tipo"]):
            fus.append(r)
        elif fus and fus[-1]["col"] == r["col"] and r["y0"] <= fus[-1]["y1"] + 14 \
                and "ecuacion-simple" not in (r["tipo"], fus[-1]["tipo"]):
            f = fus[-1]
            f["y1"] = max(f["y1"], r["y1"]); f["y0"] = min(f["y0"], r["y0"])
            f["x0"] = min(f["x0"], r["x0"]); f["x1"] = max(f["x1"], r["x1"])
            f["lin"] += r["lin"]
            if "tabla" in (f["tipo"], r["tipo"]):
                f["tipo"] = "tabla"
            elif "figura" in (f["tipo"], r["tipo"]):
                f["tipo"] = "figura"
        else:
            fus.append(r)
    # tablas de ancho completo (cruzan ambas columnas): absorben lo de la otra columna
    if p.get("limite"):
        for r in fus:
            if r["tipo"] == "tabla" and r["col"] == "R" and r["x1"] > p["limite"] + 30:
                for o in fus:
                    if o is not r and o["col"] == "C" and o["y0"] >= r["y0"] - 2 and o["y1"] <= r["y1"] + 2:
                        r["lin"] += o["lin"]
                        o["_borrar"] = True
                r["ancho"] = True
                r["x1"] = max(r["x1"], max((l["x1"] for l in L if l["t"]), default=r["x1"]))
                for i, l in enumerate(L):
                    if l["t"] and l["col"] == "C" and l["y0"] >= r["y0"] - 1 and l["y1"] <= r["y1"] + 1 \
                            and i not in r["lin"]:
                        r["lin"].append(i)
        fus = [r for r in fus if not r.get("_borrar")]
    # cortar regiones que se tragaron el inicio de un artículo siguiente
    for r in fus:
        if r["tipo"] not in ("tabla", "figura") or len(r["lin"]) < 3:
            continue
        orden_r = sorted(r["lin"], key=lambda i: (L[i]["y0"], L[i]["x0"]))
        for k in range(2, len(orden_r)):
            l = L[orden_r[k]]
            previo = L[orden_r[k - 1]]
            if l["col"] == r["col"] and l["neg"] and "Italic" not in l["f"] and \
                    (RE_ART_R.match(l["t"]) or RE_ART_C.match(l["t"])) and \
                    re.match(r"^(C\s?)?" + (r"[A-Z\d]" if N.capitulos_con_letra else r"\d+") + r"(\.\d+)+\.\s+\S", l["t"]) and l["y0"] - previo["y1"] > 6:
                r["lin"] = orden_r[:k]
                r["y1"] = previo["y1"] + 2
                r["_cortada"] = True
                break
    # absorber líneas que caen dentro de regiones figura/tabla
    for r in fus:
        if r["tipo"] in ("figura", "tabla"):
            for i, l in enumerate(L):
                if (l["col"] == r["col"] or (r.get("ancho") and l["x0"] < r["x1"])) and l["t"] and i not in r["lin"] and \
                        l["y0"] >= r["y0"] - 1 and l["y1"] <= r["y1"] + 1:
                    r["lin"].append(i)
    return fus


def agregar_nuevas(p, regs, ajustes):
    """Regiones creadas a mano: "p046C9": {"nueva": true, "tipo": …, "x0": …, "y0": …, "x1": …, "y1": …}.
    La columna sale del identificador. Reemplazan a las detectadas cuyo centro cae dentro."""
    for rid, aj in ajustes.items():
        if not aj.get("nueva") or int(rid[1:4]) != p["n"]:
            continue
        r = {k: aj[k] for k in ("x0", "y0", "x1", "y1", "tipo")} | {"id": rid, "pag": p["n"], "col": rid[4]}
        regs = [o for o in regs if not (r["x0"] <= (o["x0"] + o["x1"]) / 2 <= r["x1"]
                                        and r["y0"] <= (o["y0"] + o["y1"]) / 2 <= r["y1"])]
        L = p["lineas"]
        r["lin"] = [i for i, l in enumerate(L) if l["t"] and dentro(l, (r["x0"], r["y0"], r["x1"], r["y1"]))]
        r["texto"] = "\n".join(L[i]["t"] for i in sorted(r["lin"], key=lambda i: (L[i]["y0"], L[i]["x0"])))
        regs.append(r)
    return regs


def sangria(p, l, ancho):
    """Posición del renglón en su columna justificada: sangría y si termina antes del margen derecho."""
    if not p["limite"]:
        izq, der = min(x["x0"] for x in p["lineas"] if x["t"]), max(x["x1"] for x in p["lineas"] if x["t"])
    else:
        izq = p["limite"] + 7 if l["col"] == "C" else p["limite"] - 7 - ancho
        der = izq + ancho if l["col"] == "R" and l["x1"] <= p["limite"] else p["limite"] + 7 + ancho
    return {"sang": l["x0"] - izq, "corto": l["x1"] < der - 7}


def item_nuevo(actual, it):
    """Con sangría francesa y texto justificado, ¿el renglón empieza otro ítem aunque no haya renglón en blanco?"""
    if RE_LISTA.match(it["t"]) and it["t"][0] == "•" or it["sang"] < actual["sang"] - 8:
        return True
    if actual["negtodo"] and it["negtodo"] or abs(it["sang"] - actual["sang"]) > 2:
        return False
    return actual["colgante"] or actual["corto"]


def sigue_de_pagina(actual, it):
    """¿El primer renglón de una página continúa el párrafo que quedó cortado en la anterior?"""
    if it["pag"] == actual["pag_ult"] or actual["corto"] or re.search(r"[.:;]\s*$", actual["t"]):
        return False
    if not it["t"][:1].islower() and not re.match(r"\(?\d|\([^)]{2,}", it["t"]) or re.match(r"\d+[.)]\s", it["t"]):
        return False
    dif = it["sang"] - actual["sang"]
    return dif > 8 or abs(dif) <= 2 and not actual["colgante"]


def flujo(paginas, cols, ancho=None):
    """Ítems en orden de lectura para las columnas dadas: líneas, regiones y saltos de página."""
    items = []
    for p in paginas:
        for col in cols:
            regs = [r for r in p["_regiones"] if r["col"] == col and not (r.get("lamina") and col != "U")]
            usadas = {i for r in p["_regiones"] for i in r["lin"]}
            ent = []
            for i, l in enumerate(p["lineas"]):
                if l["col"] != col or i in usadas:
                    continue
                ent.append((l["y0"], 0, {"k": "lin", "pag": p["n"], **l,
                                          **(sangria(p, l, ancho) if ancho and l["t"] else {})}))
            for r in regs:
                ent.append((r["y0"], 1, {"k": "reg", "pag": p["n"], "id": r["id"], "tipo": r["tipo"]}))
            ent.sort(key=lambda e: (e[0], e[1]))
            items.append({"k": "pag", "pag": p["n"], "col": col})
            items.extend(e[2] for e in ent)
    return items


def cabeceras_de_parte(p, N):
    """La cabecera «PARTE n: …» ocupa las dos columnas. La deja entera en la columna R y pone una marca en la
    columna C, para que el Comentario que sigue quede en la parte y no en el artículo anterior."""
    for k, l in enumerate(p["lineas"]):
        if l["col"] != "R" or not l["neg"] or not N.re_parte.match(l["t"]):
            continue
        ult = l["y0"]
        for r in p["lineas"][k:]:
            if r["col"] != "R" or r["y0"] - ult > 20 or not r["negtodo"] or not r["t"]:
                break
            ult = r["y0"]
            for c in p["lineas"]:
                if c["col"] == "C" and c["neg"] and c["t"] and abs(c["y0"] - r["y0"]) < 3:
                    r["t"] += " " + c["t"]
                    c["t"] = ""
        p["lineas"].append({**l, "col": "C", "t": MARCA_PARTE})
        return


def unir(a, b, numeros=False):
    if not a:
        return b
    if numeros and re.search(r"\d-$", a) and b[:1].isdigit():  # «103-» + «2018»
        return a + b
    if a.endswith("-") and b[:1].islower() and len(a) > 1 and a[-2].isalpha():
        return a[:-1] + b
    return a + " " + b


# renglón que define un símbolo: "A_g el área bruta…", "I_{yc}, I_{yt} los momentos…", "= 0,75 para…"
SIMBOLO = r"(?:[^\W\d_yoeuYOEU]['*]?|[^\s,_]{1,3}_(?:\{[^}]*\}|\w+)['*]?)"
RE_DEFINICION = re.compile(rf"^(?:= ?\d|(?!A l[ao]s?\b){SIMBOLO}(?:\s*[,;y]\s*{SIMBOLO})*\s+(?:el|la|los|las|=|1,0|menor|mayor|valor)(?=\s))")


# palabra que no puede cerrar una oración: el renglón siguiente la continúa
RE_ORACION_ABIERTA = re.compile(r"\b(?:secci[oó]n(?:es)?|cap[ií]tulos?|expresi[oó]n(?:es)?|tablas?|figuras?|y|o|e|a|de|del|en|con|"
                                r"por|para|que|el|la|los|las|un|una|si|sin|se|al|según)$|,$", re.I)


def parrafos(items, patron_art, con_titulo=False, patron_cap=None, salto=6):
    """Agrupa líneas en párrafos. Devuelve lista de dicts. con_titulo: ver Norma.articulos_con_titulo.
    patron_cap: el encabezado de un capítulo siempre abre párrafo, aunque la página anterior termine sin punto.
    salto: espacio entre renglones que separa párrafos."""
    out = []
    actual = None
    cerrado = True
    previo_blanco = True
    ult = None  # (página, y1) de la última línea con texto
    pagina_nueva = False
    for it in items:
        if it["k"] == "pag":
            if actual and re.search(r"[.:;]\s*$", actual["t"]):
                cerrado = True
            previo_blanco = cerrado
            pagina_nueva = True
            continue
        if it["k"] == "reg":
            out.append({"reg": it["id"], "tipo": it["tipo"], "pag": it["pag"]})
            actual = None
            cerrado = True
            previo_blanco = True
            continue
        t = it["t"]
        # "21.2...TÍTULO" / "C.21.2...TÍTULO": números con puntos de relleno
        t = re.sub(r"^(C)?\.?(\d+(?:\.\d+)+)\.{2,}\s*",
                   lambda m: ("C " if m.group(1) else "") + m.group(2) + ". ", t)
        if not t:
            cerrado = True
            previo_blanco = True
            ult = None
            continue
        # páginas sin líneas en blanco entre párrafos: un salto vertical claro equivale a una línea en blanco
        if ult and ult[0] == it["pag"] and it["y0"] - ult[1] > salto:
            cerrado = True
            previo_blanco = True
        ult = (it["pag"], it["y1"])
        # oración cortada por el cambio de página, aunque haya renglones en blanco al pie o al comienzo
        if con_titulo and pagina_nueva and actual and not actual["negtodo"] and not actual["t"].startswith("- ") \
                and not re.search(r"[.:;]\s*$", actual["t"]) and not RE_LISTA.match(t) and not RE_DEFINICION.match(t) \
                and not re.match(r"(?:siendo|con|donde)\s*:", t) and (t[0].islower() or RE_ORACION_ABIERTA.search(actual["t"])):
            cerrado = previo_blanco = False
        # un título en negrita al pie de la página o al comienzo de la siguiente no se une al párrafo de la otra
        if con_titulo and pagina_nueva and actual and actual["negtodo"] != it["negtodo"] \
                and patron_art.match(actual["t"] if actual["negtodo"] else t):
            cerrado = previo_blanco = True
        pagina_nueva = False
        tras_titulo = bool(actual) and actual["negtodo"] and not cerrado
        nuevo_art = bool(patron_art.match(t)) and it["neg"] and "Italic" not in it["f"] and (previo_blanco or tras_titulo)
        de_indice = con_titulo and it["neg"] and bool(patron_art.match(t)) \
            and not patron_art.sub("", it["prefneg"], count=1).strip(" .") \
            and not (actual and not cerrado and not actual["t"].startswith("- ") and RE_ORACION_ABIERTA.search(actual["t"]))
        if de_indice:
            nuevo_art, cerrado, t = False, True, "- " + t
        if patron_cap and it["neg"] and patron_cap.match(t) or con_titulo and t.startswith("•"):
            cerrado = True
        nueva_lista = bool(RE_LISTA.match(t)) and (previo_blanco or (actual and re.search(r"[.:;]\s*$", actual["t"])))
        if con_titulo and actual and re.search(r"[.:;]\s*$", actual["t"]) and RE_DEFINICION.match(t):
            cerrado = True
        if cerrado and "sang" in it and actual is not None and "sang" in actual and sigue_de_pagina(actual, it):
            cerrado = False
        otro_item = "sang" in it and actual is not None and "sang" in actual and item_nuevo(actual, it)
        if cerrado or actual is None or nuevo_art or nueva_lista or otro_item or MARCA_PARTE in (t, actual["t"]):
            actual = {"t": t, "pag": it["pag"], "neg": it["neg"], "negtodo": it["negtodo"],
                      "prefneg": it["prefneg"], "f": it["f"], "inicio_art": nuevo_art,
                      "x0": it["x0"]}
            if "sang" in it:
                actual |= {"sang": it["sang"], "corto": it["corto"], "colgante": False, "pag_ult": it["pag"]}
            out.append(actual)
            cerrado = False
        else:
            actual["t"] = unir(actual["t"], t, "sang" in it)
            if "sang" in it:
                actual["corto"], actual["pag_ult"] = it["corto"], it["pag"]
                actual["colgante"] |= it["sang"] > actual["sang"] + 8
            # títulos que ocupan dos líneas
            if actual["negtodo"] and it["negtodo"]:
                actual["prefneg"] = unir(actual["prefneg"], it["prefneg"])
            else:
                actual["negtodo"] = False
        previo_blanco = False
    return out


def num_tupla(s):
    s = s.replace("I.", "")
    return tuple(int(x) for x in s.split(".") if x.isdigit())


def nodos(pars, patron, N, prefijo_c=False):
    """Convierte párrafos en nodos numerados. prefijo_c: True si es columna Comentario."""
    res = []
    actual = {"num": None, "titulo": None, "tipo": "intro", "bloques": [], "pag": None}
    res.append(actual)
    for p in pars:
        if "reg" in p:
            actual["bloques"].append(p)
            continue
        if p["t"] == MARCA_PARTE:
            actual = {"num": None, "titulo": None, "tipo": "parte", "bloques": [], "pag": p["pag"]}
            res.append(actual)
            continue
        t = p["t"]
        re_cap = N.re_capitulo_c if prefijo_c else N.re_capitulo
        mcap = re_cap.match(t) if re_cap else None
        if mcap and p["neg"]:
            actual = {"num": "cap" + mcap.group(1), "titulo": mcap.group(2).strip(), "tipo": "capitulo",
                      "bloques": [], "pag": p["pag"]}
            res.append(actual)
            continue
        mparte = N.re_parte.match(t) if N.re_parte and not prefijo_c and p["neg"] else None
        if mparte:
            actual = {"num": None, "parte": mparte.group(1), "titulo": mparte.group(2).strip(), "tipo": "parte",
                      "bloques": [], "pag": p["pag"]}
            res.append(actual)
            continue
        if prefijo_c and actual["tipo"] == "capitulo" and not actual["titulo"] and not actual["bloques"] \
                and p["negtodo"] and t == t.upper():  # «COMENTARIOS AL CAPÍTULO B.» y el título en otro renglón
            actual["titulo"] = t
            continue
        m = patron.match(t) if p.get("inicio_art") else None
        if m:
            num = re.sub(r"[\s.]*\(", "(", m.group(1))  # «B.3.4.(a)» y «J.2.2(a)» se numeran igual
            resto = t[m.end():].strip()
            es_titulo = p["negtodo"] and len(t) < 160 and not re.search(r"[.:]\s*$", resto or ".")
            if N.articulos_con_titulo:  # aunque tenga símbolos sin negrita: «8.2.1. Factor amplificador B_1 …»
                es_titulo = len(t) < 250
            if not resto:
                es_titulo = False
            if es_titulo:
                actual = {"num": num, "titulo": resto, "tipo": "titulo", "bloques": [], "pag": p["pag"]}
            else:
                actual = {"num": num, "titulo": None, "tipo": "articulo", "bloques": [], "pag": p["pag"]}
                if resto:
                    actual["bloques"].append({"t": resto, "pag": p["pag"]})
            res.append(actual)
            continue
        actual["bloques"].append({"t": t, "pag": p["pag"], "negtodo": p["negtodo"]})
    return res


def main(N):
    if N.es_libro:
        import libro
        return libro.segmentar(N)
    paginas = json.loads((N.trabajo / "extraccion.json").read_text(encoding="utf-8"))
    ajustes_f = N.manual / "ajustes.json"
    ajustes = json.loads(ajustes_f.read_text(encoding="utf-8")) if ajustes_f.exists() else {}
    todas = []
    for p in paginas:
        if N.con_contenido(p["n"]):
            regs = detectar_regiones(p, N)
            for k, r in enumerate(regs):
                r["id"] = f"p{p['n']:03d}{r['col']}{k + 1}"
                r["pag"] = p["n"]
                aj = ajustes.get(r["id"])
                if aj:
                    for k in ("x0", "y0", "x1", "y1", "tipo", "col"):
                        if k in aj:
                            r[k] = aj[k]
                    if any(k in aj for k in ("x0", "y0", "x1", "y1")):
                        r["lin"] = [i for i, l in enumerate(p["lineas"])
                                    if l["t"] and l["y0"] >= r["y0"] - 1 and l["y1"] <= r["y1"] + 1
                                    and l["x0"] >= r["x0"] - 3 and l["x0"] < r["x1"]]
                r["texto"] = "\n".join(p["lineas"][i]["t"] for i in sorted(r["lin"], key=lambda i: (p["lineas"][i]["y0"], p["lineas"][i]["x0"])))
            regs = [r for r in regs if not ajustes.get(r["id"], {}).get("eliminar")]
            regs = agregar_nuevas(p, regs, ajustes)
            p["_regiones"] = regs
            todas.extend(regs)
        else:
            p["_regiones"] = []
    (N.trabajo / "regiones.json").write_text(json.dumps(todas, ensure_ascii=False, indent=1), encoding="utf-8")
    print("regiones", Counter(r["tipo"] for r in todas))

    cuerpo = [p for p in paginas if N.con_contenido(p["n"]) and N.seccion_de(p["n"])["tipo"] == "cuerpo"]
    if N.re_parte:
        for p in cuerpo:
            cabeceras_de_parte(p, N)
    ancho = N.maqueta.get("ancho_columna")  # solo si las columnas son justificadas y con sangría francesa
    estructura = {
        "R": nodos(parrafos(flujo(cuerpo, ["R"], ancho), N.re_art_r, N.articulos_con_titulo, N.re_capitulo, N.maqueta.get("salto_parrafo", 6)), N.re_art_r, N),
        "C": nodos(parrafos(flujo(cuerpo, ["C"], ancho), N.re_art_c, N.articulos_con_titulo, N.re_capitulo_c, N.maqueta.get("salto_parrafo", 6)), N.re_art_c, N, True),
    }
    # láminas (Reglamento y Comentario, en el orden del PDF): van al final de su capítulo
    capitulos = [n for n in estructura["R"] if n["tipo"] == "capitulo"]
    for r in todas:
        if r.get("lamina") and r["col"] != "U":
            [n for n in capitulos if n["pag"] <= r["pag"]][-1].setdefault("laminas", []).append(r["id"])
    for a in N.anexos:
        pags = [p for p in paginas if N.con_contenido(p["n"]) is a]
        # los párrafos se cortan con la numeración del anexo; los nodos, con la general
        estructura[a["nombre"]] = nodos(parrafos(flujo(pags, ["U"], ancho), re.compile(a["articulo"]), N.articulos_con_titulo),
                                       N.re_art_r, N)
    for k, v in estructura.items():
        print(k, "nodos", len(v), Counter(n["tipo"] for n in v))
    (N.trabajo / "estructura.json").write_text(json.dumps(estructura, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(norma_de_argumentos())
