"""Borrador en LaTeX de las ecuaciones de un libro cuyo PDF trae las fórmulas como texto y trazos (norma.yaml:
`formulas_dibujadas`). Usa la posición de cada carácter y las barras y raíces que guardó extraer.py.

Uso: python pipeline/borrador.py <norma> [págs]   → trabajo/borrador.md, solo lo que falta transcribir
Es un punto de partida: cada fórmula se compara con su imagen antes de pasarla a manual/transcripciones/.
"""
import json
import re
import sys

import pymupdf

from comun import norma_de_argumentos, normalizar_caracter

sys.stdout.reconfigure(encoding="utf-8")

LATEX = {"φ": r"\phi ", "ϕ": r"\varphi ", "λ": r"\lambda ", "π": r"\pi ", "Σ": r"\sum ", "∑": r"\sum ", "Δ": r"\Delta ",
         "∆": r"\Delta ", "α": r"\alpha ", "β": r"\beta ", "τ": r"\tau ", "θ": r"\theta ", "ρ": r"\rho ", "μ": r"\mu ",
         "µ": r"\mu ", "δ": r"\delta ", "ε": r"\varepsilon ", "γ": r"\gamma ", "ψ": r"\psi ", "ω": r"\omega ",
         "≤": r" \le ", "≥": r" \ge ", "≅": r" \cong ", "≈": r" \approx ", "≠": r" \ne ", "⋅": r" \cdot ", "·": r" \cdot ",
         "×": r" \times ", "−": " - ", "–": " - ", "±": r" \pm ", "→": r" \to ", "⇒": r" \Rightarrow ", "≡": r" \equiv ",
         "⇐": r" \Leftarrow ", "=": " = ", "<": " < ", ">": " > ", "+": " + ", "%": r"\%", "°": r"^\circ ", "²": "^2", "³": "^3",
         "½": r"\tfrac{1}{2}", "∴": r"\therefore ", "{": r"\{", "}": r"\}", "#": r"\#", "&": r"\&", "_": r"\_"}
# trozos de paréntesis, corchetes y llaves altos de la fuente Symbol
ABRE = {**dict.fromkeys("\uf0e6\uf0e7\uf0e8", "("), **dict.fromkeys("\uf0e9\uf0ea\uf0eb", "["), **dict.fromkeys("\uf0ec\uf0ed\uf0ee", r"\{")}
CIERRA = {**dict.fromkeys("\uf0f6\uf0f7\uf0f8", ")"), **dict.fromkeys("\uf0f9\uf0fa\uf0fb", "]"), **dict.fromkeys("\uf0fc\uf0fd\uf0fe", r"\}")}
PALABRA = re.compile(r"[A-Za-zÁÉÍÓÚÑáéíóúñ]{3,}")
UNIDADES = {"kN", "KN", "kNm", "cm", "mm", "m", "MPa", "Mpa", "kNcm", "kN.m", "de", "el", "Se", "la", "se", "es", "al", "en",
            "Ec", "Ej", "con", "si", "Si", "La", "El", "no", "un", "por", "kg", "kNm/m", "kN/m", "su", "lo"}
FUNCIONES = {"tan", "tg", "sen", "sin", "cos", "log", "ln", "max", "min", "máx", "mín"}


class Car:
    """Un carácter, o una fracción o raíz ya resuelta (tex)."""
    def __init__(self, x0, y0, x1, y1, base, tam, c="", tex=None, fuente=""):
        self.x0, self.y0, self.x1, self.y1, self.base, self.tam, self.c, self.tex, self.fuente = x0, y0, x1, y1, base, tam, c, tex, fuente
        self.xc = (x0 + x1) / 2
        # la caja del carácter es más alta que su dibujo
        self.t, self.b = (y0, y1) if tex is not None else (base - 0.75 * tam, base + 0.22 * tam)


def caracteres(page, caja):
    out, altos = [], []
    for b in page.get_text("rawdict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                for ch in s["chars"]:
                    x0, y0, x1, y1 = ch["bbox"]
                    c, base = ch["c"], ch["origin"][1]
                    if not (caja.x0 - 4 <= (x0 + x1) / 2 <= caja.x1 + 4 and caja.y0 - 3 <= base - 0.3 * s["size"] <= caja.y1 + 3):
                        continue
                    simbolo = "Symbol" in s["font"]
                    if simbolo and (c in ABRE or c in CIERRA):
                        altos.append((c in ABRE, round(x0), base, x0, x1, ABRE.get(c) or CIERRA[c]))
                        continue
                    u = normalizar_caracter(c, s["font"])
                    if u.strip() or c == " ":
                        out.append(Car(x0, y0, x1, y1, base, s["size"], u if u.strip() else " ", fuente=s["font"]))
    grupos = []  # los trozos de un mismo signo están en columna, a no más de 22 puntos
    for q in sorted(set(altos)):
        g = next((g for g in grupos if g[-1][0] == q[0] and abs(g[-1][3] - q[3]) < 1.5 and 0 <= q[2] - g[-1][2] < 22), None)
        g.append(q) if g else grupos.append([q])
    for g in grupos:
        arriba, abajo = g[0][2], g[-1][2]
        out.append(Car(g[0][3], arriba - 8, g[0][4], abajo + 3, (arriba + abajo) / 2, 11,
                       tex=(r"\left" if g[0][0] else r"\right") + g[0][5]))
    return out


def resolver(cars, trazos, ref=11):
    """LaTeX de un conjunto de caracteres y trazos, de afuera hacia adentro."""
    trazos = sorted(trazos, key=lambda t: t[1] - t[3])
    while trazos:
        tipo, x0, y0, x1, y1 = trazos.pop(0)
        if tipo == "raiz":
            dentro = [c for c in cars if x0 + 1 < c.xc < x1 + 2 and y0 - 2 < (c.t + c.b) / 2 < y1 + 4]
            sub = [t for t in trazos if x0 - 2 < (t[1] + t[3]) / 2 < x1 + 2 and y0 - 1 <= t[2] <= y1 + 4]
            tex = r"\sqrt{" + resolver(dentro, sub, ref).strip() + "}"
            alto = (y0, y1)
        else:
            partes, sub = [], []
            cand = [c for c in cars if x0 - 2.5 < c.xc < x1 + 2.5]
            ct = [t for t in trazos if x0 - 3 < (t[1] + t[3]) / 2 < x1 + 3]
            for signo in (-1, 1):
                borde, lado, tl = y0, [], []
                cosas = sorted([(c.t, c.b, c) for c in cand if ((c.t + c.b) / 2 - y0) * signo > 0 and c.c != " "] +
                               [(t[2] - 1, t[4] + 1, t) for t in ct if ((t[2] + t[4]) / 2 - y0) * signo > 0],
                               key=lambda q: -q[1] if signo < 0 else q[0])
                for t, b, q in cosas:
                    if (borde - b if signo < 0 else t - borde) > 5:
                        break
                    borde = min(borde, t) if signo < 0 else max(borde, b)
                    (tl if isinstance(q, list) else lado).append(q)
                lado += [c for c in cand if c.c == " " and min(borde, y0) < c.base - 2 < max(borde, y0)]
                partes.append(resolver(lado, tl, ref).strip())
                sub += tl
                cand = [c for c in cand if c not in lado]
                if signo < 0:
                    dentro, tope = lado, borde
                else:
                    dentro, piso = dentro + lado, borde
            if not partes[0] or not partes[1]:
                continue
            tex = rf"\dfrac{{{partes[0]}}}{{{partes[1]}}}"
            alto = (tope, piso)
        trazos = [t for t in trazos if t not in sub]
        cars = [c for c in cars if c not in dentro]
        cars.append(Car(x0, alto[0], x1, alto[1], (y0 + 3.5) if tipo == "barra" else (alto[0] + alto[1]) / 2 + 3, 11, tex=tex))
    return renglon(cars, ref)


def renglon(cars, ref=11):
    if not cars:
        return ""
    letras = [c for c in cars if c.tex is None and c.c != " "]
    tam = ref if any(c.tex is not None for c in cars) else max((c.tam for c in letras), default=ref)
    grandes = [c for c in letras if c.tam > 0.85 * tam]
    # renglones apilados sin barra (p. ej. dos cuentas seguidas)
    bases = []
    for c in sorted(grandes, key=lambda c: c.base):
        if not bases or c.base - bases[-1][-1] > 8:
            bases.append([])
        bases[-1].append(c.base)
    if len(bases) > 1:
        centros = [sum(b) / len(b) for b in bases]
        filas = [[] for _ in bases]
        for c in cars:
            filas[min(range(len(bases)), key=lambda k: abs(centros[k] - c.base))].append(c)
        return " \\\\\n".join(renglon(f, ref).strip() for f in filas)
    fichas = grandes or [c for c in cars if c.tex is not None]
    base = sorted(c.base for c in fichas)[len(fichas) // 2] if fichas else None
    out, sub, sup, previo = [], [], [], None

    def cerrar():
        nonlocal sub, sup
        for signo, g in (("_", sub), ("^", sup)):
            t = re.sub(r"^- ", "-", renglon(g, max((c.tam for c in g), default=ref)).strip()) if g else ""
            if t:
                out.append(signo + "{" + t + "}")
        sub, sup = [], []

    for c in sorted(cars, key=lambda c: c.x0):
        if c.tex is None and base is not None and c.c != " " and c.tam <= 0.85 * tam and abs(c.base - base) > 0.9:
            (sub if c.base > base else sup).append(c)
            previo = c
            continue
        if c.c == " " and (sub or sup):
            continue
        cerrar()
        hueco = c.x0 - previo.x1 if previo else 0
        if hueco > 22:
            out.append("\u2003")
        elif hueco > 2.2 and c.tex is None and previo.tex is None:
            out.append(" ")
        out.append(c.tex if c.tex is not None else c.c)
        if c.c != " ":
            previo = c
    cerrar()
    return traducir(out)


def traducir(partes):
    """Une los caracteres en palabras (\\text{…}), números y símbolos."""
    s = "".join("\x00" + p + "\x01" if len(p) > 1 else p for p in partes)
    trozos = re.split(r"(\x00.*?\x01)", s, flags=re.S)
    out = []
    for t in trozos:
        if t.startswith("\x00"):
            out.append(t[1:-1])
            continue
        t = re.sub(r" +", " ", t)
        t = re.sub(r"(?<=\d) ?, ?(?=\d)", "{,}", t)
        # tramos de texto: palabras seguidas, con su puntuación y sus números de sección
        def texto(m):
            antes, despues = t[:m.start()].rstrip(" "), t[m.end():].lstrip(" ")
            esp = " " if antes and antes[-1] not in "([" or not antes and out else ""
            return "\x02" + esp + m[0].strip() + (" " if despues and despues[0] not in ").,;:]" or not despues and t is not trozos[-1] else "") + "\x03"
        palabra = r"(?:" + "|".join(sorted(map(re.escape, UNIDADES), key=len, reverse=True)) + r"|[A-Za-zÁÉÍÓÚÑáéíóúñ]{3,})(?![A-Za-zÁÉÍÓÚÑáéíóúñ])"
        t = re.sub(rf"(?<![A-Za-zÁÉÍÓÚÑáéíóúñ])(?!(?:{'|'.join(FUNCIONES)})\b){palabra}(?:[ .,:;]+(?:{palabra}|[a-z](?= [a-z]{{2}})|[A-N]\.\d[\d.]*|\d+(?= [a-z]{{3}}|$)))*[.:]?", texto, t)
        piezas = re.split(r"(\x02[^\x03]*\x03)", t)
        for k, p in enumerate(piezas):
            if p.startswith("\x02"):
                piezas[k] = r"\text{" + p[1:-1] + "}"
                continue
            p = re.sub(r"(?<=[\d)}\]]) ?[xX] ?(?=[\d(\[]|$)|^ ?[xX] ?(?=[\d(\[]|$)" if out or k else r"(?<=[\d)}\]]) ?[xX] ?(?=[\d(\[]|$)", "×", p)
            p = re.sub(r"(?<!\d) ?\. ?|(?<=\d) ?\. ?(?!\d)", "⋅", p) if p.strip() != "." else p
            p = re.sub(rf"\b({'|'.join(FUNCIONES)})\b", r"\\operatorname{\1}", p)
            piezas[k] = "".join(c if c in "{}_" else LATEX.get(c, c) for c in p)
        out.append("".join(piezas))
    r = "".join(out).replace("\u2003", r" \qquad ")
    return re.sub(r"(?:\\qquad\s*)+", r"\\qquad ", re.sub(r" {2,}", " ", r))


def terminar(t):
    """Número de la ecuación al final → \\tag; cita de expresión → texto."""
    t = re.sub(r"(?:\\qquad )?\( ?\\text\{ ?Ej\.? ?\} ?(?:\\cdot )?(\d+) ?- ?(\w+) ?\)", r"\\tag{Ej. \1-\2}", t)
    t = re.sub(r"\\text\{ ?((?:de )?Ec)\.? ?\} ?(?:\\cdot )?\( ?([A-Z\d]) ?(?:\\cdot |[.,] ?|\{,\})?([\d.]+) ?- ?(\d+\w?) ?\)( ?\*)?", r"\\text{\1. (\2.\3-\4)\5}", t)
    t = re.sub(r"(?:\\qquad *)+$", "", t.strip())
    # en subíndices no hay texto ni operadores: r_{mín}, P_{c.m}
    def indice(m):
        x = re.sub(r"\\(?:text|operatorname)\{ ?([^{}]*?) ?\}", r"\1", m[2])
        return m[1] + "{" + re.sub(r" ?\\cdot ?", ".", x) + "}"
    t = re.sub(r"(_)\{((?:[^{}]|\{[^{}]*\})*)\}", indice, t)
    t = re.sub(r"(\\[a-zA-Z]+) ([_^)}])", r"\1\2", t)          # \phi _{t} → \phi_{t}
    t = re.sub(r" (?=[_)])|(?<=\() ", "", t)
    t = re.sub(r"(\\text\{[^{}]*?) \}(?=\s*(?:[\^)}$=,;.]|\\qquad|\\tag|$))", r"\1}", t)
    t = re.sub(r"(\\qquad |^)\\text\{ ", r"\1\\text{", t)
    t = re.sub(r"(?<=\d)\\text\{(?=\S)", r"\\text{ ", t)
    return re.sub(r"\s+\n", "\n", re.sub(r" {2,}", " ", t)).strip()


def main(N, paginas=None):
    P = {p["n"]: p for p in json.loads((N.trabajo / "extraccion.json").read_text(encoding="utf-8"))}
    from ensamblar import cargar_transcripciones
    hechas = cargar_transcripciones(N)
    out = []
    with pymupdf.open(N.pdf) as doc:
        for r in json.loads((N.trabajo / "regiones.json").read_text(encoding="utf-8")):
            if r["tipo"] != "ecuacion" or r["id"] in hechas or paginas and r["pag"] not in paginas:
                continue
            caja = pymupdf.Rect(r["x0"], r["y0"], r["x1"], r["y1"])
            trazos = [t for t in P[r["pag"]].get("trazos", []) if caja.y0 - 4 <= t[2] <= caja.y1 + 4 and caja.x0 - 6 <= t[1] <= caja.x1 + 4]
            out.append(f"=== {r['id']}\n$$ {terminar(resolver(caracteres(doc[r['pag'] - 1], caja), trazos))} $$\n")
    (N.trabajo / "borrador.md").write_text("\n".join(out), encoding="utf-8")
    print("borradores", len(out))


if __name__ == "__main__":
    norma = norma_de_argumentos()
    pags = {int(x) for a in sys.argv[1:] for x in range(int(a.split("-")[0]), int(a.split("-")[-1]) + 1)}
    main(norma, pags)
