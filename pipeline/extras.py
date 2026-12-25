"""Paso 5: genera los archivos de apoyo a partir de los capítulos ya ensamblados (notacion.md, definiciones.md
e INDICE.md) y copia los escritos a mano (manual/*.md: SKILL.md, README.md, fuente.md)."""
import json
import re
import shutil
import sys

from comun import norma_de_argumentos

sys.stdout.reconfigure(encoding="utf-8")


def seccion_capitulo(N, c):
    """Texto del capítulo c['capitulo'] entre los encabezados c['desde'] y c['hasta'] (o hasta el final)."""
    # la norma puede tener la simbología o el glosario fuera de los capítulos: entonces indica `archivo`
    archivo = N.salida / "capitulos" / c["archivo"] if "archivo" in c else \
        next((N.salida / "capitulos").glob(f"cap-{c['capitulo']:02d}-*.md"))
    sec = archivo.read_text(encoding="utf-8").split(c["desde"], 1)[1]
    return sec.split(c["hasta"], 1)[0] if c.get("hasta") else sec


def notacion(N):
    """`secciones` en lugar de `capitulo` o `archivo`: la norma define los símbolos al comienzo de cada capítulo."""
    c = N.cfg["notacion"]
    reg, com = [], []
    lineas = [l for s in c["secciones"] for l in [f"### {s['nombre']}", "", *seccion_capitulo(N, s).splitlines(), ""]] \
        if "secciones" in c else seccion_capitulo(N, c).splitlines()
    for linea in lineas:
        es_com = linea.startswith(">")
        l = linea.lstrip("> ").strip()
        pre = c.get("comentario", "") + " "
        if pre != " " and l.startswith(pre):
            com.append(c["comentario"])
            l = l[len(pre):]
        if not l or l.startswith(("**Comentario", "### ")) or re.match(r"\*\*C \d", l):
            if l:
                (com if es_com else reg).append(l)
            continue
        m = re.match(r"((?:[^\s,]+_[^\s,]+, )+[^\s,]+_[^\s,]+|\S+(?: / \S+)?)\s+(.*)", l)  # también «K_1, K_2, K_3 multiplicadores…»
        if m and not l.startswith(("*", "!", "Nota ")):
            item = f"- **{m.group(1)}** — {m.group(2)}"
        else:
            item = l
        (com if es_com else reg).append(item)
    out = [f"# {c['titulo']}", "", c["encabezado"], "", "## Símbolos del Reglamento", "", *reg]
    if com:
        out += ["", "## Símbolos y aclaraciones del Comentario (no vinculante)", "", *com]
    (N.salida / "notacion.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    return sum(1 for x in reg if x.startswith("- **"))


def definiciones(N):
    c = N.cfg["definiciones"]
    out = [f"# {c['titulo']}", "", c["encabezado"], ""]
    n = 0
    texto = seccion_capitulo(N, c)
    if c.get("termino_aparte"):  # «Diafragma:» en un renglón y la definición en el siguiente
        texto = re.sub(r"^([A-ZÁÉÍÓÚÑ][^:\n]{0,110}:)\n\n(?=\S)", r"\1 ", texto, flags=re.M)
    for linea in texto.splitlines():
        l = linea.replace("](../figuras/", "](figuras/")
        if re.fullmatch(r"[A-ZÑ]", l.strip()):
            out.append(f"## {l.strip()}")
            continue
        m = re.match(r"(>?\s*)([A-ZÁÉÍÓÚÑ][^:.*\[!]{0,110}):\s(.*)", l)
        if m:
            l = f"{m.group(1)}**{m.group(2).strip()}:** {m.group(3)}"
            n += 1
        out.append(l)
    (N.salida / "definiciones.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    return n


def indice(N):
    ind = json.loads((N.trabajo / "indice.json").read_text(encoding="utf-8"))
    resumenes = N.cfg.get("resumenes", {})
    out = [f"# Índice — Reglamento {N.cita}", ""]
    for parrafo in N.cfg["indice"]["encabezado"]:
        out += [parrafo, ""]
    out += ["## Capítulos", "", "| Cap. | Título | Archivo | Contenido |", "|---|---|---|---|"]
    for c in ind["capitulos"]:
        out.append(f"| {c['num']} | {c['titulo']} | `capitulos/{c['archivo']}` | {resumenes.get(c['num'], '')} |")
    for a in N.anexos:
        i = a["indice"]
        out.append(f"| {i['nombre']} | {i['titulo']} | `capitulos/{a['archivo']}` | {i['resumen']} |")
    out += ["", "## Secciones por capítulo", ""]
    for c in ind["capitulos"]:
        rotulo = "Capítulo" if not N.es_apendice(c["num"]) else N.nombre_apendice
        out += [f"### {rotulo} {c['num']}. {c['titulo']}".rstrip(". ") + f" — `capitulos/{c['archivo']}`", ""]
        out += [f"- {num}. {tit}" for num, tit in c["secciones"]]
        out.append("")
    for a in N.anexos:
        texto = (N.salida / "capitulos" / a["archivo"]).read_text(encoding="utf-8")
        out += [f"### {a['indice']['nombre']} — `capitulos/{a['archivo']}`", ""]
        out += [f"- {m.group(1)}" for m in re.finditer(r"^## (.+)$", texto, re.M)]
        out.append("")
    (N.salida / "INDICE.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def main(N):
    if N.es_libro:
        import libro
        libro.indice(N)
        for f in N.manual.glob("*.md"):
            shutil.copyfile(f, N.salida / f.name)
        return
    if "notacion" in N.cfg:
        print("símbolos:", notacion(N))
    if "definiciones" in N.cfg:
        print("definiciones:", definiciones(N))
    indice(N)
    escritos = sorted(N.manual.glob("*.md"))
    for f in escritos:
        shutil.copyfile(f, N.salida / f.name)
    print("escritos a mano:", ", ".join(f.name for f in escritos))


if __name__ == "__main__":
    main(norma_de_argumentos())
