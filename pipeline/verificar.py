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
from comun import Norma, norma_de_argumentos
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
                hijos[padre].append(int(re.match(r"\d+", hijo).group()))  # J.2.2(a) cuenta como J.2.2
            for padre, hs in hijos.items():
                for falta in sorted(set(range(1, max(hs))) - set(hs)):
                    num = f"{padre}.{falta}"
                    if not any(v.startswith((num + ".", num + "(")) for v in vistos):
                        self.anotar("numeracion", num, "falta en la secuencia")

    def referencia(self):
        todo = "\n".join(self.md.values())
        articulos = {n["num"] for k, ns in self.estructura.items() for n in ns if n["num"]}
        articulos |= {a.rsplit(".", k)[0] for a in list(articulos) for k in range(1, a.count(".") + 1)}
        articulos |= {"C" + a for a in articulos}  # «artículo C 1.9» es su Comentario
        capitulos = {n["num"][3:] for n in self.estructura["R"] if n["tipo"] == "capitulo"}
        # cómo se escribe cada número al citarlo; la norma puede cambiarlo en numeracion.citas
        cita = {"articulo": r"(?:I\.)?" + NUM, "figura": r"(?:C\s?)?(?:I\.)?" + NUM,
                "ecuacion": r"(?:C\s?)?(?:I\.)?" + NUM + r"[a-z]?", "capitulo": r"\d+",
                **self.N.cfg["numeracion"].get("citas", {})}
        sin = lambda s: re.sub(r"\s+", "", s).rstrip(".")
        numero = self.N.cfg["numeracion"]["titulo_figura"]
        titulos = defaultdict(set)
        for m in re.finditer(r"\*\*(Tabla|Figura)s?\s+(" + numero + r")", todo):
            titulos[m.group(1)].add(sin(m.group(2)))
            titulos[m.group(1)].add(re.sub(r"(?<=\d)[A-Z]$", "", sin(m.group(2))))  # «Figuras 1.5-1 A-D»
        ecuaciones = {sin(t) for t in re.findall(r"\\tag\{([^}]*)\}", todo)}
        # ecuaciones numeradas dentro de una tabla
        ecuaciones |= {sin(e) for l in todo.splitlines() if l.lstrip("> ").startswith("|")
                       for e in re.findall(r"\(((?:C\s?)?" + self.N.cfg["numeracion"]["ecuacion"] + r")\)", l)}
        ecuaciones |= {re.sub(r"[a-z]$", "", e) for e in ecuaciones}
        ajena = re.compile(r"^[\s,)a-z()]{0,25}(?:del?|de la|en el|en la)\s+(?:\w+\s+){0,3}?"
                           r"\*?(ACI|CIRSOC|INPRES|ASCE|AISC|IRAM|ASTM|AWS|PCI|Reglamento|Norma|Código|edición|IBC|fib)")
        previa = re.compile(r"(?:ACI|CIRSOC|ASCE|AISC|AWS|LRFD)[^.;]{0,45}$")
        original = re.sub(r"\s+", "", "|".join(l["t"] for p in self.paginas.values() for l in p["lineas"])).lower()
        palabra = self.N.cfg["numeracion"].get("palabra_articulo", r"art[ií]culos?|arts?\.")  # o «Sección»
        buscar = [("artículo", re.compile(r"(?:" + palabra + r")\s+(" + cita["articulo"] + ")", re.I), articulos),
                  ("capítulo", re.compile(r"(?:cap[ií]tulos?|ap[eé]ndices?)\s+(" + cita["capitulo"] + r")\b(?!\.\d)", re.I), capitulos),
                  ("tabla", re.compile(r"(?<!\*)Tablas?\s+(" + cita["figura"] + ")"), titulos["Tabla"]),
                  ("figura", re.compile(r"(?<!\*)Figuras?\s+(" + cita["figura"] + ")"), titulos["Figura"]),
                  ("ecuación", re.compile(r"(?:ecuaci[oó]n|expresi[oó]n|ec\.)\s+[(\[]?(" + cita["ecuacion"] + r")[)\]]?", re.I), ecuaciones)]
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
            raiz = {"artículo": rf"(?:{palabra}|art(?:[ií]culo)?s?\.?)", "capítulo": r"cap[ií]tulos?", "tabla": "tablas?", "figura": "figuras?",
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
        letras = self.N.cfg.get("numeracion", {}).get("superindices", "")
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
                if letras:  # superíndices de una letra que son notación de la norma: φ_o^b, M_n^c, V^o
                    fuera = re.sub(r"(_\w|_\{[^}]*\}|(?<![\w^])[A-Zφ])\^[" + letras + r"](?![\w^{])", r"\1", fuera)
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
            num = re.sub("^cap", self.N.nombre_apendice.upper() + " " if self.N.es_apendice((n["num"] or "")[3:]) else "CAPÍTULO ", n["num"] or "")
            if k == "C" and n["tipo"] == "capitulo":
                partes.append("COMENTARIOS AL")
            if n["tipo"] == "parte" and "parte" in n:
                num = f"PARTE {n['parte']}"
            partes.append(("C " if k == "C" and n["tipo"] != "capitulo" else "") + num + " " + (n["titulo"] or "") + " "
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
                limpio = corregido = limpiar(x)
                for patron, nuevo in self.N.cfg.get("reemplazos", []):
                    corregido = re.sub(patron, nuevo, corregido)
                if plano(limpio) in salida or plano(corregido) in salida or any(c and (c in limpio or limpio in c) for c in corregidos):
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
            hay = cifras(re.sub(r"(?<=\d)\\,(?=\d{3}(?!\d))", "", self.trans[rid]))
            # en las fórmulas la coma decimal suele extraerse con espacios, "0 , 658", o detrás, "0 658,"; y los miles,
            # con punto o espacio
            texto = re.sub(r"(\d+)[ ^{}]*,[ ^{}]*(\d+)", lambda m: f"{m[1]},{m[2]}" if f"{m[1]},{m[2]}" in hay else m[0], r["texto"])
            texto = re.sub(r"(\d+) (\d+),(?!\d)", lambda m: f"{m[1]},{m[2]}" if f"{m[1]},{m[2]}" in hay else m[0], texto)
            texto = re.sub(r"\d{1,3}(?:[ ^{}]*[. ][ ^{}]*\d{3})+(?!\d)",
                           lambda m: re.sub(r"\D", "", m[0]) if re.sub(r"\D", "", m[0]) in hay else m[0], texto)
            falta = cifras(texto) - hay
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


class VerificadorLibro(Verificador):
    """Ejemplos y manuales: sin artículos propios. Solo mira los capítulos marcados `listo`."""

    def __init__(self, N):
        import libro
        self.N = N
        rangos = [range(c["desde"], h) for c, h in libro.listos(N)]
        leer = lambda f: json.loads((N.trabajo / f).read_text(encoding="utf-8"))
        self.paginas = {p["n"]: p for p in leer("extraccion.json") if any(p["n"] in r for r in rangos)}
        self.regiones = {r["id"]: r for r in leer("regiones.json") if r["pag"] in self.paginas}
        self.trans = cargar_transcripciones(N)
        self.md = {c["archivo"]: (N.salida / c["archivo"]).read_text(encoding="utf-8") for c, _ in libro.listos(N)}
        self.hallazgos, self.del_original = [], []

    def numeracion(self):
        """Ejemplos correlativos y notas al pie con su llamada."""
        for nombre, texto in self.md.items():
            grupos = defaultdict(list)
            romano = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10}
            for num in re.findall(r"^#+ Ejemplo (\S+)$", texto, re.M):
                padre, _, hijo = num.rpartition(".")
                grupos[padre].append(romano.get(hijo) or int(re.sub(r"\D", "", hijo) or 0))
            for padre, hs in grupos.items():
                if hs != list(range(1, len(hs) + 1)):
                    self.anotar("numeracion", f"Ejemplo {padre}", f"{nombre}: ejemplos {hs}")
            notas = Counter(re.findall(r"^\[\^(\d+)\]:", texto, re.M))
            llamadas = Counter(re.findall(r"(?m)(?<!^)\[\^(\d+)\]", texto))
            for n in notas.keys() | llamadas.keys():
                if notas[n] != 1 or not llamadas[n]:
                    self.anotar("numeracion", f"{nombre[:6]}:nota {n}", f"{notas[n]} notas y {llamadas[n]} llamadas")

    def referencia(self):
        """Figuras y ejemplos del propio libro. Los artículos citados son de otra edición: no se controlan."""
        todo = "\n".join(self.md.values())
        ejemplos = set(re.findall(r"^#+ Ejemplo (\S+)$", todo, re.M))
        titulos = {x.rstrip(".") for t in re.findall(r"\*\*(Figuras? .*?)\*\*", todo) for x in re.findall(r"\d+(?:\.\w+)+", t)}
        prefijos = {c.split("-")[1].lstrip("0") for c in self.md if c.startswith("cap-")}
        for clase, validos in (("Figura", titulos), ("Ejemplo", ejemplos)):
            for num in sorted(set(re.findall(clase + r"s? (\d+(?:\.\w+)+)", todo))):
                if num.split(".")[0] in prefijos and num not in validos and num.rpartition(".")[0] not in validos:
                    self.anotar("referencia", f"{clase} {num}", "citada, pero no existe")

    def figura(self):
        # mismas reglas; las imágenes están en figuras/ junto a los capítulos
        md, self.md = self.md, {k: t.replace("](figuras/", "](../figuras/") for k, t in self.md.items()}
        super().figura()
        self.md = md

    def numeros(self):
        """En las fórmulas dibujadas la coma decimal se extrae fuera de lugar (",0 33" por 0,33): si los números no
        coinciden, alcanza con que estén todas sus cifras."""
        previos = len(self.hallazgos)
        super().numeros()
        cifras = lambda t: Counter(re.findall(r"\d", t))
        self.hallazgos[previos:] = [h for h in self.hallazgos[previos:] if self.regiones[h[1]]["tipo"] != "ecuacion"
                                    or cifras(self.regiones[h[1]]["texto"]) - cifras(self.trans[h[1]])]

    def texto(self):
        salida = plano("\n".join(self.md.values()))
        en_region, en_figura = defaultdict(set), defaultdict(set)
        for r in self.regiones.values():
            en_region[r["pag"]].update(r["lin"])
            if r["tipo"] == "figura":
                en_figura[r["pag"]].update(r["lin"])
        for n, p in self.paginas.items():
            for i, l in enumerate(p["lineas"]):
                t = limpiar(l["t"])
                for patron, nuevo in self.N.cfg.get("reemplazos", []):
                    t = re.sub(patron, nuevo, t)
                t = plano(t)
                # dos epígrafes en un renglón pueden quedar en títulos separados
                epigrafes = [plano(x) for x in re.findall(r"(?:Figura|Tabla) \S+", l["t"])]
                if epigrafes and all(x in salida for x in epigrafes) and t.startswith(epigrafes[0]) \
                        and ("".join(epigrafes) == t or t[len(epigrafes[0]):] in salida):  # o unido al párrafo de al lado
                    continue
                # un renglón de prosa dentro de una figura es del párrafo de al lado
                prosa = i in en_figura[n] and len(re.findall(r"\b[a-záéíóúñ]{3,}\b", l["t"])) >= 4
                if (prosa or i not in en_region[n]) and len(t) >= 2 and t not in salida:
                    self.anotar("texto", f"p{n}:{t[:40]}", f"pág. {n}, se perdió: {l['t'][:110]}")


def main(N, detalle=False):
    """Devuelve la cantidad de hallazgos sin aceptar."""
    v = (VerificadorLibro if N.es_libro else Verificador)(N).ejecutar()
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
    detalle = "--detalle" in sys.argv[1:]
    sys.exit(1 if sum([main(norma, detalle)] + [main(Norma(c), detalle) for c in norma.complementos()]) else 0)
