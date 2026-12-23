"""Paso 4: arma el paquete Markdown a partir de la estructura, las regiones y las transcripciones.

Entradas: trabajo/estructura.json, trabajo/regiones.json, manual/transcripciones/*.md, manual/correcciones.json
Salida:   salidas/<norma>/  (capitulos/, figuras/)
"""
import json
import re
import shutil
import sys
import unicodedata
from collections import defaultdict

import pymupdf

import huellas
from comun import norma_de_argumentos

RE_SEP = re.compile(r"^===\s*(p\d{3}[RCU]\d+)\s*$", re.M)


def cargar_transcripciones(N):
    trans = {}
    carpeta = N.manual / "transcripciones"
    if not carpeta.exists():
        return trans
    for f in sorted(carpeta.glob("*.md")):
        txt = f.read_text(encoding="utf-8")
        partes = RE_SEP.split(txt)
        for k in range(1, len(partes), 2):
            trans[partes[k]] = partes[k + 1].strip()
    return trans


def limpiar(t):
    t = t.replace("­", "")
    for _ in range(3):
        t = re.sub(r"([_^])\{([^{}]*)\}\1\{([^{}]*)\}", r"\1{\2\3}", t)
        t = re.sub(r"_([\w,'])_\{([^{}]*)\}", r"_{\1\2}", t)
        t = re.sub(r"_\{([^{}]*)\}_([\w,'])(?![\w{])", r"_{\1\2}", t)
        t = re.sub(r"_([\w'])_([\w,'])(?![\w{])", r"_{\1\2}", t)
    t = re.sub(r"\^\.", "·", t)
    sup = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    t = re.sub(r"\^\{\((\d+)\)\}", lambda m: "⁽" + m.group(1).translate(sup) + "⁾", t)
    t = re.sub(r"\^\{\[(\d+)\]\}", lambda m: "⁽" + m.group(1).translate(sup) + "⁾", t)
    t = re.sub(r"\^\{\((\*+)\)\}", r"(\1)", t)
    t = re.sub(r"_\{(\w)\}", r"_\1", t)
    t = re.sub(r"\s+([,.;:])(?=\s|$)", r"\1", t)
    t = re.sub(r"[ \t]{2,}", " ", t)
    return t.strip()


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:50].rstrip("-")


def num_tupla(s):
    return tuple(int(x) for x in re.findall(r"\d+", s))


def titulo_bonito(t):
    """'LÍMITES DE LA ARMADURA' -> 'Límites de la armadura' (solo si está todo en mayúsculas)."""
    t = t.strip().rstrip(".")
    if t.upper() == t and any(c.isalpha() for c in t):
        t = t.capitalize()
        # siglas y nombres propios frecuentes
        for sig in ("ACI", "IRAM", "CIRSOC", "INPRES", "ASTM", "AWS", "ASCE", "INTI", "IAS", "SEI", "PCI",
                    "EPS", "JPC", "RCP", "ICI", "SMAW", "GMAW", "FCAW"):
            t = re.sub(rf"\b{sig.lower()}\b", sig, t)
        t = re.sub(r"\. ([a-záéíóúñ])", lambda m: ". " + m.group(1).upper(), t)
    # guiones de corte de línea que quedaron dentro del título ("direc- ciones")
    t = re.sub(r"([a-záéíóúñ])- (?!(?:y|o|e|u)\b)([a-záéíóúñ])", r"\1\2", t)
    return t


class Ensamblador:
    def __init__(self, N):
        self.N = N
        self.est = json.loads((N.trabajo / "estructura.json").read_text(encoding="utf-8"))
        self.regs = {r["id"]: r for r in json.loads((N.trabajo / "regiones.json").read_text(encoding="utf-8"))}
        self.trans = cargar_transcripciones(N)
        self.pendientes = []
        self.doc = pymupdf.open(N.pdf)
        self.figuras_guardadas = set()

    # ---------- regiones ----------
    def guardar_figura(self, r):
        dest = self.N.salida / "figuras"
        dest.mkdir(parents=True, exist_ok=True)
        clave, pref = ("Figura", "fig-") if r["tipo"] == "figura" else ("Tabla", "tab-")
        m = re.search(clave + r"\s+(" + self.N.nombre_figura + ")", r["texto"])
        nombre = (pref + m.group(1).replace(" ", "").replace("(", "").replace(")", "")) if m else f"fig-{r['id']}"
        nombre = nombre.rstrip(".")
        if nombre in self.figuras_guardadas:
            nombre += "-" + r["id"]
        self.figuras_guardadas.add(nombre)
        self.recorte(self.doc, r, dest / f"{nombre}.jpg")
        return f"{nombre}.jpg"

    @staticmethod
    def recorte(doc, r, archivo):
        archivo.parent.mkdir(parents=True, exist_ok=True)
        page = doc[r["pag"] - 1]
        rect = pymupdf.Rect(r["x0"] - 4, r["y0"] - 4, r["x1"] + 4, r["y1"] + 4) & page.rect
        page.get_pixmap(dpi=130, clip=rect).save(archivo, jpg_quality=82)

    def region_md(self, rid, prefijo=""):
        r = self.regs[rid]
        tr = self.trans.get(rid)
        if r["tipo"] == "ecuacion-simple" and tr is None:
            return prefijo + self.ecuacion_simple(r["texto"])
        if tr is not None:
            if tr.strip() in ("(vacía)", "(vacio)", "(vacío)", "-"):
                return ""
            out = tr
            if "{{IMG}}" in out:
                out = out.replace("{{IMG}}", f"![](../figuras/{self.guardar_figura(r)})")
            return "\n".join((prefijo + x) if x.strip() else prefijo.rstrip() for x in out.splitlines())
        self.pendientes.append(rid)
        img = ""
        if r["tipo"] == "figura":
            img = f"![](../figuras/{self.guardar_figura(r)})\n"
        cuerpo = "\n".join(limpiar(x) for x in r["texto"].splitlines() if x.strip())
        bloque = (f"[{r['tipo'].upper()} — texto extraído sin revisar, pág. PDF {r['pag']}]\n{img}"
                  f"```text\n{cuerpo}\n```")
        return "\n".join((prefijo + x) if x.strip() else prefijo.rstrip() for x in bloque.splitlines())

    def ecuacion_simple(self, texto):
        t = limpiar(" ".join(texto.splitlines()))
        m = self.N.re_ecuacion.search(t)
        if not m:
            return f"$$ {t} $$"
        eq = t[: m.start()].strip()
        etiqueta = ""
        ml = re.match(r"^(\([a-z]{1,2}\)|[a-z]\))\s*(.*)$", eq)
        if ml:
            etiqueta, eq = ml.group(1) + " ", ml.group(2)
        return f"{etiqueta}$$ {eq} \\tag{{{m.group(1)}}} $$"

    # ---------- bloques ----------
    def bloques_md(self, bloques, prefijo=""):
        out = []
        for b in bloques:
            if "reg" in b:
                md = self.region_md(b["reg"], prefijo)
                if md:
                    out.append(md)
            else:
                t = limpiar(b["t"])
                if t:
                    out.append(prefijo + t)
        return out

    # ---------- capítulos ----------
    def capitulos(self):
        R = self.est["R"]
        C = self.est["C"]
        caps = []  # [{num, titulo, nodos_R:[...]}]
        actual = None
        for n in R:
            if n["tipo"] == "capitulo":
                actual = {"num": int(n["num"][3:]), "titulo": n["titulo"], "nodos": [], "intro": n["bloques"],
                          "pag": n["pag"]}
                caps.append(actual)
            elif n["tipo"] == "intro":
                continue
            elif actual is not None:
                actual["nodos"].append(n)
        # comentarios por capítulo y número
        com = defaultdict(list)
        ultimo = None
        for n in C:
            if n["num"] is None:
                if ultimo:
                    ultimo["bloques"].extend(n["bloques"])
                continue
            com[n["num"]].append(n)
            ultimo = n
        for cap in caps:
            nums_r = [n["num"] for n in cap["nodos"]]
            asignados = defaultdict(list)
            propios = [k for k in com if num_tupla(k)[:1] == (cap["num"],)]
            for k in sorted(propios, key=num_tupla):
                if k in nums_r:
                    asignados[k].extend(com[k])
                else:
                    previos = [x for x in nums_r if num_tupla(x) <= num_tupla(k)]
                    destino = max(previos, key=num_tupla) if previos else (nums_r[0] if nums_r else None)
                    if destino:
                        asignados[destino].extend(com[k])
            cap["comentarios"] = asignados
        return caps

    def nodo_md(self, n, comentarios):
        num = n["num"]
        prof = num.count(".") + 1
        out = []
        if n["tipo"] == "titulo":
            nivel = min(6, prof)
            out.append(f"{'#' * nivel} {num}. {titulo_bonito(n['titulo'])}")
            cuerpo = self.bloques_md(n["bloques"])
            out.extend(cuerpo)
        else:
            cuerpo = self.bloques_md(n["bloques"])
            if cuerpo and not cuerpo[0].startswith(("$$", "[", "|", "!", "```")):
                cuerpo[0] = f"**{num}.** {cuerpo[0]}"
            else:
                cuerpo.insert(0, f"**{num}.**")
            out.extend(cuerpo)
        for c in comentarios:
            cab = f"> **Comentario C {c['num']}.**"
            if c["tipo"] == "titulo":
                cab += f" {titulo_bonito(c['titulo'])}."
            cuerpo = self.bloques_md(c["bloques"], prefijo="> ")
            if not cuerpo and c["tipo"] == "titulo":
                continue
            if cuerpo and not cuerpo[0].startswith(("> $$", "> [", "> |", "> !", "> ```")):
                cuerpo[0] = cab + " " + cuerpo[0][2:]
            else:
                cuerpo.insert(0, cab)
            out.append("\n>\n".join(cuerpo))
        return "\n\n".join(out)

    def escribir_capitulos(self):
        caps = self.capitulos()
        SALIDA = self.N.salida
        (SALIDA / "capitulos").mkdir(parents=True, exist_ok=True)
        indice = []
        for cap in caps:
            nombre = f"cap-{cap['num']:02d}-{slug(titulo_bonito(cap['titulo']))}.md"
            pags = [n["pag"] for n in cap["nodos"] if n.get("pag")]
            partes = [f"# Capítulo {cap['num']}. {titulo_bonito(cap['titulo'])}",
                      f"*Reglamento {self.N.cita} ({self.N.edicion}). Texto del Reglamento (vinculante) seguido, "
                      f"en bloques citados, del Comentario (no vinculante). Páginas del PDF original: "
                      f"{cap['pag']}–{max(pags) if pags else cap['pag']}.*"]
            partes.extend(self.bloques_md(cap["intro"]))
            for n in cap["nodos"]:
                partes.append(self.nodo_md(n, cap["comentarios"].get(n["num"], [])))
            (SALIDA / "capitulos" / nombre).write_text("\n\n".join(p for p in partes if p) + "\n", encoding="utf-8")
            indice.append({"num": cap["num"], "titulo": titulo_bonito(cap["titulo"]), "archivo": nombre,
                           "secciones": [(n["num"], titulo_bonito(n["titulo"])) for n in cap["nodos"]
                                         if n["tipo"] == "titulo" and n["num"].count(".") <= 1]})
        return indice

    def escribir_anexo(self, a):
        nodos = self.est[a["nombre"]]
        pre = a["prefijo_capitulo"]
        partes = [f"# {a['titulo']}", a["encabezado"]]
        secciones = []
        for n in nodos:
            if n["tipo"] == "capitulo":
                partes.append(f"## Capítulo {pre}{n['num'][3:]}. {titulo_bonito(n['titulo'])}")
                secciones.append((f"{pre}{n['num'][3:]}", titulo_bonito(n["titulo"])))
                partes.extend(self.bloques_md(n["bloques"]))
            elif n["tipo"] == "intro":
                partes.extend(self.bloques_md(n["bloques"]))
            else:
                prof = n["num"].count(".")
                if n["tipo"] == "titulo":
                    partes.append(f"{'#' * min(6, prof + 1)} {n['num']}. {titulo_bonito(n['titulo'])}")
                    partes.extend(self.bloques_md(n["bloques"]))
                else:
                    partes.append(self.nodo_md(n, []))
        (self.N.salida / "capitulos" / a["archivo"]).write_text("\n\n".join(p for p in partes if p) + "\n",
                                                                encoding="utf-8")
        return secciones


def aplicar_correcciones(N):
    """Correcciones manuales (manual/correcciones.json) sobre fórmulas que quedaron en el texto corrido.
    Cada entrada ubica una única línea por 'contiene' y: reemplaza 'buscar' por 'reemplazar' dentro de ella,
    o reemplaza la línea entera por 'linea' (null = borrarla)."""
    f = N.manual / "correcciones.json"
    if not f.exists():
        return 0, []
    errores = []
    n = 0
    for c in json.loads(f.read_text(encoding="utf-8")):
        archivos = sorted((N.salida if N.es_libro else N.salida / "capitulos").glob(c["archivo"] + "*.md"))
        hits = []
        for a in archivos:
            lineas = a.read_text(encoding="utf-8").split("\n")
            hits += [(a, lineas, i) for i, l in enumerate(lineas)
                     if (l.strip() == c["contiene"] if c.get("exacta") else c["contiene"] in l)]
        if len(hits) != 1:
            errores.append(f"{c['contiene'][:50]!r}: {len(hits)} coincidencias")
            continue
        a, lineas, i = hits[0]
        if "linea" in c:
            if c["linea"] is None:
                del lineas[i]
                if i < len(lineas) and lineas[i].strip() in ("", ">") and i > 0 and lineas[i - 1].strip() in ("", ">"):
                    del lineas[i]
            else:
                lineas[i] = c["linea"]
        else:
            lineas[i] = lineas[i].replace(c["buscar"], c["reemplazar"])
        a.write_text("\n".join(lineas), encoding="utf-8")
        n += 1
    return n, errores


def main(N):
    """Devuelve la cantidad de errores (0 = todo bien)."""
    if N.es_libro:
        import libro
        return libro.ensamblar(N)
    e = Ensamblador(N)
    # antes de borrar la salida anterior: ¿cada transcripción sigue correspondiendo a su región?
    avisos = huellas.comparar(N, e.regs, e.trans)
    for carpeta in ("capitulos", "figuras"):
        if (N.salida / carpeta).exists():
            shutil.rmtree(N.salida / carpeta)
    indice = e.escribir_capitulos()
    anexos = {a["nombre"]: e.escribir_anexo(a) for a in N.anexos}
    (N.trabajo / "indice.json").write_text(json.dumps({"capitulos": indice, "anexos": anexos}, ensure_ascii=False,
                                                      indent=1), encoding="utf-8")
    (N.trabajo / "pendientes.txt").write_text("\n".join(e.pendientes), encoding="utf-8")
    n, errores = aplicar_correcciones(N)
    print("correcciones aplicadas", n, *(["· ERRORES:"] + errores if errores else []))
    print("capítulos", len(indice), "· regiones sin transcribir", len(e.pendientes),
          "· transcripciones cargadas", len(e.trans))
    if avisos:
        print(f"ATENCIÓN: {len(avisos)} transcripciones no corresponden a su región:")
        print("\n".join("  " + a for a in avisos))
    return len(errores) + len(avisos)


if __name__ == "__main__":
    sys.exit(1 if main(norma_de_argumentos()) else 0)
