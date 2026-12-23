"""Controles de calidad de una norma ya ensamblada. No modifica la norma: escribe trabajo/verificacion.md.

Uso: python pipeline/verificar.py <norma> [--detalle]

Controles:
  transcripcion  regiones sin transcribir o transcripciones que ya no corresponden a su región
  numeracion     saltos, repeticiones o desorden en los artículos
  referencia     artículos, capítulos, tablas, figuras y ecuaciones citados que no existen en la norma; si el PDF
                 dice lo mismo es un error del original y solo se informa
  figura         imágenes enlazadas que faltan, imágenes sin usar o figuras sin descripción
  formato        fórmulas sin cerrar, tablas desparejas y restos de la extracción
  texto          líneas del PDF que no aparecen en la salida
  numeros        números de una tabla o ecuación del PDF que no están en su transcripción

Un hallazgo ya revisado se acepta en manual/excepciones.yaml:
  - {control: numeracion, clave: "9.7.6.2", motivo: "el original salta de 9.7.6.1 a 9.7.6.3"}
La norma está lista para publicar cuando no quedan hallazgos sin aceptar.
"""
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import yaml

import huellas
from comun import norma_de_argumentos
from ensamblar import cargar_transcripciones, limpiar

sys.stdout.reconfigure(encoding="utf-8")
CONTROLES = ("transcripcion", "numeracion", "referencia", "figura", "formato", "texto", "numeros")
NUM = r"\d+(?:\.\d+)+"


def plano(t):
    """Solo letras y números, sin acentos ni mayúsculas, para comparar textos con distinto formato."""
    t = unicodedata.normalize("NFKD", t).lower()
    return "".join(c for c in t if c.isalnum())


class Verificador:
    def __init__(self, N):
        self.N = N
        leer = lambda f: json.loads((N.trabajo / f).read_text(encoding="utf-8"))
        self.paginas = {p["n"]: p for p in leer("extraccion.json")}
        self.regiones = {r["id"]: r for r in leer("regiones.json")}
        self.estructura = leer("estructura.json")
        self.trans = cargar_transcripciones(N)
        self.md = {f.name: f.read_text(encoding="utf-8") for f in sorted((N.salida / "capitulos").glob("*.md"))}
        self.hallazgos = []     # (control, clave, detalle)
        self.del_original = []  # inconsistencias que ya están en el PDF

    def anotar(self, control, clave, detalle):
        self.hallazgos.append((control, str(clave), detalle))

    def informar(self, control, clave, detalle):
        self.del_original.append((control, str(clave), detalle))

    def transcripcion(self):
        for rid, r in self.regiones.items():
            if rid not in self.trans and r["tipo"] != "ecuacion-simple":
                self.anotar("transcripcion", rid, f"{r['tipo']} sin transcribir, pág. {r['pag']}")
        for aviso in huellas.comparar(self.N, self.regiones, self.trans):
            rid, detalle = aviso.split(": ", 1)
            self.anotar("transcripcion", rid, detalle)

    def numeracion(self):
        flujos = [("", self.estructura["R"])] + [(a["prefijo_capitulo"], self.estructura[a["nombre"]])
                                                for a in self.N.anexos]
        for prefijo, nodos in flujos:
            capitulo, ultimo = None, None
            vistos, hijos = set(), defaultdict(list)
            for n in nodos:
                if n["tipo"] == "capitulo":
                    capitulo, ultimo = prefijo + n["num"][3:], None
                    continue
                num = n["num"]
                if not num:
                    continue
                if num in vistos:
                    self.anotar("numeracion", num, f"artículo repetido, pág. {n['pag']}")
                    continue
                vistos.add(num)
                if capitulo and not (num + ".").startswith(capitulo + "."):
                    self.anotar("numeracion", num, f"artículo de otro capítulo dentro del {capitulo}, pág. {n['pag']}")
                clave = tuple(int(x) for x in re.findall(r"\d+", num))
                if ultimo and clave < ultimo[0]:
                    self.anotar("numeracion", num, f"fuera de orden: viene después de {ultimo[1]}, pág. {n['pag']}")
                ultimo = (clave, num)
                padre, _, hijo = num.rpartition(".")
                hijos[padre].append(int(hijo))
            for padre, hs in hijos.items():
                for falta in sorted(set(range(1, max(hs))) - set(hs)):
                    num = f"{padre}.{falta}"
                    if not any(v.startswith(num + ".") for v in vistos):
                        self.anotar("numeracion", num, "falta en la secuencia")

    def referencia(self):
        todo = "\n".join(self.md.values())
        articulos = {n["num"] for k, ns in self.estructura.items() for n in ns if n["num"]}
        articulos |= {a.rsplit(".", k)[0] for a in list(articulos) for k in range(1, a.count(".") + 1)}
        capitulos = {n["num"][3:] for n in self.estructura["R"] if n["tipo"] == "capitulo"}
        sin = lambda s: re.sub(r"\s+", "", s).rstrip(".")
        numero = self.N.cfg["numeracion"]["titulo_figura"]
        titulos = defaultdict(set)
        for m in re.finditer(r"\*\*(Tabla|Figura)s?\s+(" + numero + r")", todo):
            titulos[m.group(1)].add(sin(m.group(2)))
        ecuaciones = {sin(t) for t in re.findall(r"\\tag\{([^}]*)\}", todo)}
        # ecuaciones numeradas dentro de una tabla
        ecuaciones |= {sin(e) for l in todo.splitlines() if l.lstrip("> ").startswith("|")
                       for e in re.findall(r"\(((?:C\s?)?" + self.N.cfg["numeracion"]["ecuacion"] + r")\)", l)}
        ecuaciones |= {re.sub(r"[a-z]$", "", e) for e in ecuaciones}
        ajena = re.compile(r"^[\s,)a-z()]{0,25}(?:del?|de la|en el|en la)\s+(?:\w+\s+){0,3}?"
                           r"\*?(ACI|CIRSOC|INPRES|ASCE|AISC|IRAM|ASTM|AWS|PCI|Reglamento|Norma|Código|edición|IBC|fib)")
        previa = re.compile(r"(?:ACI|CIRSOC|ASCE|AISC|AWS|LRFD)[^.;]{0,45}$")
        original = re.sub(r"\s+", "", "|".join(l["t"] for p in self.paginas.values() for l in p["lineas"])).lower()
        buscar = [("artículo", re.compile(r"(?:art[ií]culos?|arts?\.)\s+((?:I\.)?" + NUM + ")", re.I), articulos),
                  ("capítulo", re.compile(r"cap[ií]tulos?\s+(\d+)\b(?!\.\d)", re.I), capitulos),
                  ("tabla", re.compile(r"(?<!\*)Tablas?\s+((?:C\s?)?(?:I\.)?" + NUM + ")"), titulos["Tabla"]),
                  ("figura", re.compile(r"(?<!\*)Figuras?\s+((?:C\s?)?(?:I\.)?" + NUM + ")"), titulos["Figura"]),
                  ("ecuación", re.compile(r"(?:ecuaci[oó]n|expresi[oó]n|ec\.)\s+\(?((?:C\s?)?(?:I\.)?" + NUM + r"[a-z]?)\)?", re.I), ecuaciones)]
        faltan = defaultdict(list)
        for nombre, texto in self.md.items():
            for k, linea in enumerate(texto.splitlines(), 1):
                for clase, patron, validos in buscar:
                    for m in patron.finditer(linea):
                        num = sin(m.group(1))
                        if num in validos or ajena.match(linea[m.end():]) or previa.search(linea[:m.start()]):
                            continue
                        # "ecuación (22.5.6.2(a))": fila (a) de una tabla o inciso de un artículo
                        if clase == "ecuación" and re.match(r"\([a-z]\)", linea[m.end():].lstrip(")")) \
                                and (num in titulos["Tabla"] or num in articulos):
                            continue
                        faltan[f"{clase} {num}"].append(f"{nombre}:{k}")
        for clave, donde in faltan.items():
            clase, num = clave.split(" ")
            raiz = {"artículo": r"art(?:[ií]culo)?s?\.?", "capítulo": r"cap[ií]tulos?", "tabla": "tablas?", "figura": "figuras?",
                    "ecuación": r"(?:ecuaci[oó]n|expresi[oó]n|ec\.)"}[clase]
            igual = re.search(raiz + r"\|?\(?" + re.escape(num.lower()) + r"(?!\.?\d)", original)
            (self.anotar if not igual else self.informar)("referencia", clave, "no existe; citado en " + ", ".join(donde[:4]) + (" …" if len(donde) > 4 else ""))

    def figura(self):
        usadas = set()
        for nombre, texto in self.md.items():
            bloques = re.split(r"\n(?:>\s*)?\n", texto)
            for k, b in enumerate(bloques):
                for img in re.findall(r"!\[[^\]]*\]\(\.\./figuras/([^)]+)\)", b):
                    usadas.add(img)
                    if not (self.N.salida / "figuras" / img).exists():
                        self.anotar("figura", img, f"enlazada en {nombre}, pero falta el archivo")
                    if not re.search(r"descripci[oó]n", " ".join(bloques[max(0, k - 2):k + 5]), re.I):
                        self.anotar("figura", img, f"sin descripción en {nombre}")
        for f in sorted((self.N.salida / "figuras").glob("*")):
            if f.name not in usadas:
                self.anotar("figura", f.name, "imagen que no se usa")

    def formato(self):
        for nombre, texto in self.md.items():
            lineas = [re.sub(r"^(?:>\s?)+", "", l) for l in texto.splitlines()]
            for k, l in enumerate(lineas, 1):
                donde = f"{nombre[:6]}:{plano(l)[:40]}"
                if "texto extraído sin revisar" in l or l.startswith("```"):
                    self.anotar("formato", donde, f"{nombre}:{k} bloque sin transcribir")
                if re.search(r"[\ue000-\uf8ff\ufffd]", l):
                    self.anotar("formato", donde, f"{nombre}:{k} carácter ilegible")
                fuera = re.sub(r"\$\$.*?\$\$|\$[^$]*\$|`[^`]*`|!\[.*?\]\(.*?\)", "", l)
                if "$$" not in (l.strip(), l.strip()[:2]) and l.replace(r"\$", "").count("$") % 2:
                    self.anotar("formato", donde, f"{nombre}:{k} fórmula sin cerrar")
                if re.search(r"\^[^\s{]?(?:\^|_)|\^\{[^}]*\}\^|_\{[^}]*\}_|\^[a-zA-Z](?:\s|$|\^)", fuera):
                    self.anotar("formato", donde, f"{nombre}:{k} fórmula dañada: {fuera.strip()[:90]}")
            for formula in re.findall(r"\$\$(.*?)\$\$", "\n".join(lineas), re.S):
                limpia = re.sub(r"\\[{}]", "", formula)
                if limpia.count("{") != limpia.count("}") or \
                        len(re.findall(r"\\left\b", formula)) != len(re.findall(r"\\right\b", formula)):
                    self.anotar("formato", f"{nombre[:6]}:{plano(formula)[:40]}", f"{nombre}: llaves o \\left sin cerrar")
            tabla = []
            for k, l in enumerate(lineas + [""], 1):
                if l.startswith("|"):
                    celdas = re.sub(r"\\\|", "", re.sub(r"\$[^$]*\$", "", l)).strip().strip("|").count("|") + 1
                    tabla.append((k, celdas))
                elif tabla:
                    if len({c for _, c in tabla}) > 1:
                        self.anotar("formato", f"{nombre[:6]}:tabla:{plano(lineas[tabla[0][0] - 1])[:30]}",
                                    f"{nombre}:{tabla[0][0]} filas con distinta cantidad de columnas")
                    tabla = []

    def texto(self):
        """Ninguna línea del PDF fuera de tablas, figuras y ecuaciones se pierde: primero se la busca en la
        estructura y después cada párrafo de la estructura en la salida. No cuentan los títulos de Comentario sin
        contenido (se omiten a propósito) ni los párrafos con una corrección manual."""
        nodos = [(k, n) for k, ns in self.estructura.items() for n in ns]
        partes = []
        for k, n in nodos:
            num = (n["num"] or "").replace("cap", "CAPÍTULO ")
            partes.append(("C " if k == "C" else "") + num + " " + (n["titulo"] or "") + " "
                          + " ".join(b.get("t", "\n") for b in n["bloques"]))
        armado = plano(" ".join(partes))
        en_region = defaultdict(set)
        for r in self.regiones.values():
            en_region[r["pag"]].update(r["lin"])
        for n, p in self.paginas.items():
            if not self.N.con_contenido(n):
                continue
            for i, l in enumerate(p["lineas"]):
                t = plano(l["t"])
                if i not in en_region[n] and len(t) >= 4 and t not in armado:
                    self.anotar("texto", f"p{n}:{t[:40]}", f"pág. {n} {l['col']}, se perdió: {l['t'][:110]}")
        salida = plano("\n".join(self.md.values()))
        f = self.N.manual / "correcciones.json"
        corregidos = [re.sub(r"^(> )?\*\*[^*]*\*\*\s*", "", c["contiene"]) for c in json.loads(f.read_text(encoding="utf-8"))] if f.exists() else []
        for k, n in nodos:
            textos = [b["t"] for b in n["bloques"] if "t" in b] + ([n["titulo"]] if n["titulo"] and k != "C" else [])
            for x in textos:
                limpio = limpiar(x)
                if plano(limpio) in salida or any(c and (c in limpio or limpio in c) for c in corregidos):
                    continue
                self.anotar("texto", f"{k}{n['num']}:{plano(limpio)[:40]}",
                            f"pág. {n['pag']}, no está en la salida: {limpio[:110]}")

    def numeros(self):
        """Cada número del texto original de una tabla o ecuación tiene que estar en su transcripción, al menos
        tantas veces como en el original."""
        super_ = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁽⁾₀₁₂₃₄₅₆₇₈₉", "0123456789()0123456789")

        def cifras(t):
            t = re.sub(r"[⁰¹²³⁴-⁹]+|[₀-₉]+", lambda m: f" {m.group(0)} ", t)  # SO₄²⁻: 4 y 2, no 42
            t = re.sub(r"\{,\}", ",", t.translate(super_))
            t = re.sub(r"\\[,;: ]|\\text\s*|[{}]", " ", t)
            return Counter(x.replace(".", ",") for x in re.findall(r"\d+(?:[.,]\d+)*", t))
        for rid, r in self.regiones.items():
            if r["tipo"] in ("figura", "ecuacion-simple") or rid not in self.trans:
                continue
            falta = cifras(r["texto"]) - cifras(self.trans[rid])
            if falta:
                self.anotar("numeros", rid, f"{r['tipo']}, pág. {r['pag']}: " +
                            ", ".join(x + (f" (×{c})" if c > 1 else "") for x, c in list(falta.items())[:12]))

    def ejecutar(self):
        for c in CONTROLES:
            getattr(self, c)()
        f = self.N.manual / "excepciones.yaml"
        excepciones = (yaml.safe_load(f.read_text(encoding="utf-8")) or []) if f.exists() else []
        motivos = {(e["control"], str(e["clave"])): e["motivo"] for e in excepciones}
        hallados = {h[:2] for h in self.hallazgos}
        self.aceptados = [(*h, motivos[h[:2]]) for h in self.hallazgos if h[:2] in motivos]
        self.abiertos = [h for h in self.hallazgos if h[:2] not in motivos]
        self.sobrantes = [k for k in motivos if k not in hallados]
        return self


def main(N, detalle=False):
    """Devuelve la cantidad de hallazgos sin aceptar."""
    v = Verificador(N).ejecutar()
    out = [f"# Verificación de {N.cita}", "", "| Control | Sin revisar | Aceptados |", "|---|---|---|"]
    for c in CONTROLES:
        out.append(f"| {c} | {sum(h[0] == c for h in v.abiertos)} | {sum(h[0] == c for h in v.aceptados)} |")
    for c in CONTROLES:
        hs = [h for h in v.abiertos if h[0] == c]
        if hs:
            out += ["", f"## {c}", ""] + [f"- `{clave}` — {d}" for _, clave, d in hs]
    if v.del_original:
        out += ["", "## Inconsistencias del original (solo informativo)", ""]
        out += [f"- {c}: `{k}` — {d}" for c, k, d in v.del_original]
    if v.sobrantes:
        out += ["", "## Excepciones que ya no hacen falta", ""] + [f"- {c}: `{k}`" for c, k in v.sobrantes]
    (N.trabajo / "verificacion.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out if detalle else out[2:4 + len(CONTROLES)]))
    print(f"{N.id}: {len(v.abiertos)} hallazgos sin revisar, {len(v.aceptados)} aceptados, "
          f"{len(v.del_original)} inconsistencias del original"
          + (f", {len(v.sobrantes)} excepciones de más" if v.sobrantes else ""))
    return len(v.abiertos)


if __name__ == "__main__":
    norma = norma_de_argumentos()
    sys.exit(1 if main(norma, "--detalle" in sys.argv[1:]) else 0)
