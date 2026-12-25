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
from comun import clave_numero, norma_de_argumentos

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
    t = re.sub(r"_(\w)_([\u0300-\u036f])", r"_\1\2", t)      # V̅_z_̅ -> V̅_z̅
    t = re.sub(r"\^\(\^(\w)\^\)", r"^{(\1)}", t)          # K_{10}^(^1^) -> K_{10}^{(1)}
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


SIGLAS_NORMA = []  # numeracion.siglas de la norma en curso


def titulo_bonito(t):
    """'LÍMITES DE LA ARMADURA' -> 'Límites de la armadura' (solo si está todo en mayúsculas)."""
    t = t.strip().rstrip(".")
    # «ALTURA MENOR QUE 10 m»: las unidades y los símbolos junto a un signo no cuentan como minúsculas
    simbolo = r"\b[A-Za-z]\b(?=\s*[≤<>=/])|(?<=\d )(?:m|mm)\b" if SIGLAS_NORMA else r"(?!)"
    sin = re.sub(simbolo, "", t)
    if sin.upper() == sin and any(c.isalpha() for c in sin):
        guardados = re.findall(simbolo, t)
        t = re.sub(simbolo, "\0", t).capitalize()
        for s in guardados:
            t = t.replace("\0", s, 1)
        for sig in SIGLAS_NORMA:
            t = re.sub(rf"\b{re.escape(sig.lower())}\b", sig, t)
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
        SIGLAS_NORMA[:] = N.cfg["numeracion"].get("siglas", [])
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
        hallado = self.N.numero_ecuacion(t)
        if not hallado:
            return f"$$ {t} $$"
        numero, eq = hallado[0], hallado[1].strip()
        etiqueta = ""
        ml = re.match(r"^(\([a-z]{1,2}\)|[a-z]\))\s*(.*)$", eq)
        if ml:
            etiqueta, eq = ml.group(1) + " ", ml.group(2)
        return f"{etiqueta}$$ {eq} \\tag{{{numero}}} $$"

    # ---------- bloques ----------
    def bloques_md(self, bloques, prefijo=""):
        """Una transcripción que empieza con «<<» sigue el párrafo anterior, y una que termina con «>>» se une al siguiente:
        son renglones con fórmulas de altura doble en medio de un párrafo."""
        out, unir = [], False

        def agregar(md):
            nonlocal unir
            cuerpo = md[len(prefijo):]
            antes, unir = unir or cuerpo.startswith("<<"), cuerpo.endswith(">>")
            cuerpo = re.sub(r"^<<\s*|\s*>>$", "", cuerpo)
            if antes and out:
                out[-1] += " " + cuerpo
            else:
                out.append(prefijo + cuerpo)

        for b in bloques:
            if "reg" in b:
                md = self.region_md(b["reg"], prefijo)
                if md:
                    agregar(md)
            else:
                t = limpiar(b["t"])
                for patron, nuevo in self.N.cfg.get("reemplazos", []):
                    t = re.sub(patron, nuevo, t)
                if t:
                    agregar(prefijo + t)
        return out

    # ---------- capítulos ----------
    def capitulos(self):
        R = self.est["R"]
        C = self.est["C"]
        for n in R + C:
            for patron, nuevo in self.N.cfg.get("reemplazos", []) if n["titulo"] else []:
                n["titulo"] = re.sub(patron, nuevo, n["titulo"]).strip()
        caps = []  # [{num, titulo, nodos_R:[...]}]
        actual = None
        for n in R:
            if n["tipo"] == "capitulo":
                num = n["num"][3:]
                actual = {"num": int(num) if num.isdigit() else num, "titulo": n["titulo"], "nodos": [],
                          "intro": n["bloques"], "pag": n["pag"], "laminas": n.get("laminas", [])}
                caps.append(actual)
            elif n["tipo"] == "intro":
                continue
            elif actual is not None:
                actual["nodos"].append(n)
        # comentarios por capítulo y número
        com = defaultdict(list)
        ultimo = None
        for n in C:
            if n["tipo"] == "parte":
                n["num"] = f"parte@{n['pag']}"
            if n["tipo"] == "capitulo":
                n["titulo"] = None
            if n["num"] is None:
                if ultimo:
                    ultimo["bloques"].extend(n["bloques"])
                continue
            com[n["num"]].append(n)
            ultimo = n
        for cap in caps:
            nums_r = [n["num"] for n in cap["nodos"] if n["num"]]
            asignados = defaultdict(list)
            for n in cap["nodos"]:
                if n["tipo"] == "parte" and com.get(f"parte@{n['pag']}"):
                    asignados[f"parte@{n['pag']}"] = com[f"parte@{n['pag']}"]
            asignados["cap"] = com.get(f"cap{cap['num']}", [])
            propios = [k for k in com if not k.startswith(("parte@", "cap")) and clave_numero(k)[:1] == clave_numero(str(cap["num"]))]
            for k in sorted(propios, key=clave_numero):
                if k in nums_r:
                    asignados[k].extend(com[k])
                else:
                    previos = [x for x in nums_r if clave_numero(x) <= clave_numero(k)]
                    destino = max(previos, key=clave_numero) if previos else (nums_r[0] if nums_r else None)
                    if destino:
                        asignados[destino].extend(com[k])
            cap["comentarios"] = asignados
        return caps

    def nodo_md(self, n, comentarios):
        num = n["num"]
        if n["tipo"] == "parte":
            out = [f"## Parte {n['parte']}. {titulo_bonito(n['titulo'])}"] + self.bloques_md(n["bloques"])
            cuerpo = [b for c in comentarios for b in self.bloques_md(c["bloques"], prefijo="> ")]
            if cuerpo:
                out.append("\n>\n".join([f"> **Comentario (Parte {n['parte']}).**"] + cuerpo))
            return "\n\n".join(out)
        prof = num.count(".") + num.count("(") + 1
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

    def paginas_comentario(self, cap):
        """Páginas del Comentario en su propio PDF, si está separado del Reglamento (`comentario_desde`)."""
        antes = self.N.cfg.get("comentario_desde")
        pags = [c["pag"] - antes + 1 for cs in cap["comentarios"].values() for c in cs] if antes else []
        return f"; del PDF de Comentarios: {min(pags)}–{max(pags)}" if pags else ""

    def escribir_capitulos(self):
        caps = self.capitulos()
        SALIDA = self.N.salida
        (SALIDA / "capitulos").mkdir(parents=True, exist_ok=True)
        indice = []
        for cap in caps:
            es_cap = not self.N.es_apendice(cap["num"])
            num = f"{cap['num']:02d}" if es_cap and isinstance(cap["num"], int) else cap["num"]
            nombre = f"cap-{num}" if es_cap else f"{slug(self.N.nombre_apendice)}-{num}"
            nombre = f"{nombre}-{slug(titulo_bonito(cap['titulo']))}".rstrip("-") + ".md"
            rotulo = f"{'Capítulo' if es_cap else self.N.nombre_apendice} {cap['num']}. {titulo_bonito(cap['titulo'])}".strip()
            pags = [n["pag"] for n in cap["nodos"] if n.get("pag")] + [self.regs[r]["pag"] for r in cap["laminas"]]
            partes = [f"# {rotulo}",
                      f"*Reglamento {self.N.cita} ({self.N.edicion}). Texto del Reglamento (vinculante) seguido, "
                      f"en bloques citados, del Comentario (no vinculante). Páginas del PDF original: "
                      f"{cap['pag']}–{max(pags) if pags else cap['pag']}{self.paginas_comentario(cap)}.*"]
            partes.extend(self.bloques_md(cap["intro"]))
            general = [b for c in cap["comentarios"]["cap"] for b in self.bloques_md(c["bloques"], prefijo="> ")]
            if general:
                partes.append("\n>\n".join([f"> **Comentario general del {'Capítulo' if es_cap else self.N.nombre_apendice} "
                                            f"{cap['num']}.**"] + general))
            for n in cap["nodos"]:
                partes.append(self.nodo_md(n, cap["comentarios"].get(n["num"] or f"parte@{n['pag']}", [])))
            if cap["laminas"]:
                partes.append(f"## Figuras y tablas del final del {'capítulo' if es_cap else self.N.nombre_apendice.lower()}")
                partes += [self.region_md(r, "> " if self.regs[r]["col"] == "C" else "") for r in cap["laminas"]]
            (SALIDA / "capitulos" / nombre).write_text("\n\n".join(p for p in partes if p) + "\n", encoding="utf-8")
            indice.append({"num": cap["num"], "titulo": titulo_bonito(cap["titulo"]), "archivo": nombre,
                           "secciones": [(n["num"] or f"Parte {n['parte']}", titulo_bonito(n["titulo"]))
                                         for n in cap["nodos"] if n["tipo"] == "parte"
                                         or n["tipo"] == "titulo" and n["num"].count(".") <= 1]})
        return indice

    def escribir_anexo(self, a):
        nodos = self.est[a["nombre"]]
        pre = a["prefijo_capitulo"]
        partes = [f"# {a['titulo']}", a["encabezado"]]
        secciones = []
        for n in nodos:
            if n["tipo"] == "capitulo":
                rotulo = "Apéndice" if self.N.capitulos_con_letra and self.N.es_apendice(n["num"][3:]) else "Capítulo"
                partes.append(f"## {rotulo} {pre}{n['num'][3:]}. {titulo_bonito(n['titulo'])}".rstrip(". "))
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
    o reemplaza la línea entera por 'linea' (null = borrarla), o con 'unir' le agrega el párrafo siguiente."""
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
        if c.get("unir"):
            j = next(k for k in range(i + 1, len(lineas)) if lineas[k].strip(" >"))
            lineas[i:j + 1] = [lineas[i] + " " + lineas[j].lstrip("> ")]
        elif "linea" in c:
            if c["linea"] is None:
                del lineas[i]
                if i < len(lineas) and lineas[i].strip() in ("", ">") and i > 0 and lineas[i - 1].strip() in ("", ">"):
                    del lineas[i]
            else:
                lineas[i] = c["linea"]
        else:
            if c["buscar"] not in lineas[i]:
                errores.append(f"{c['contiene'][:50]!r}: el renglón no contiene {c['buscar'][:50]!r}")
                continue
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
