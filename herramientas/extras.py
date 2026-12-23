"""Genera los archivos de apoyo de la skill a partir de los capítulos ya ensamblados:
notacion.md, definiciones.md, INDICE.md y fuente.md (en cirsoc-201-25/)."""
import json
import re
import sys

from comun import SALIDA, TRABAJO

sys.stdout.reconfigure(encoding="utf-8")
CAP = SALIDA / "capitulos"

RESUMENES = {
    1: "Alcance, interpretación, responsabilidades (Proyectista, Director de Obra, etc.), documentación técnica, ensayos, unidades.",
    2: "Simbología general (lista de símbolos con unidades) y definiciones de términos. Ver también notacion.md y definiciones.md.",
    3: "Normas IRAM, IRAM-IAS, ASTM, AWS y otras citadas en el Reglamento.",
    4: "Requisitos generales de sistemas estructurales: materiales, cargas, camino de cargas, resistencia, servicio, durabilidad, sustentabilidad, integridad, resistencia al fuego.",
    5: "Cargas y combinaciones de carga para el estado límite último (U = 1,4D; 1,2D + 1,6L…), factores de carga, efectos del pretensado.",
    6: "Análisis estructural: métodos permitidos, modelado, análisis elástico de primer y segundo orden, magnificación de momentos, redistribución, análisis inelástico y por elementos finitos.",
    7: "Losas en una dirección: límites de diseño (espesor mínimo), resistencia requerida y de diseño, armadura mínima, detallado.",
    8: "Losas en dos direcciones: espesor mínimo, método directo y del pórtico equivalente, punzonado, transferencia de momento a columnas, losas pretensadas, detallado.",
    9: "Vigas: dimensiones mínimas, flexión, corte, torsión, armadura mínima (A_s,min, A_v,min), vigas de gran altura, detallado de armaduras.",
    10: "Columnas: límites de diseño, resistencia (P_n,max), cuantías de armadura longitudinal (1 %–8 %), armadura transversal (estribos y zunchos), detallado.",
    11: "Tabiques (muros): espesor mínimo, método simplificado, método alternativo para tabiques esbeltos fuera del plano, armadura mínima, corte en el plano.",
    12: "Diafragmas: fuerzas en el plano, colectores, cordones, transferencia de corte, armadura mínima.",
    13: "Fundaciones: zapatas, cabezales, pilotes y fundaciones profundas, resistencia y detallado.",
    14: "Hormigón simple: alcance, límites, resistencia a flexión, axial, corte y aplastamiento.",
    15: "Nudos viga-columna y losa-columna: transferencia de fuerzas, armadura transversal en el nudo, resistencia a corte del nudo.",
    16: "Conexiones entre elementos: prefabricados, conexiones a fundaciones, corte horizontal en elementos compuestos, ménsulas cortas.",
    17: "Anclaje al hormigón: anclajes preinstalados y post-instalados; resistencia a tracción y corte (acero, arrancamiento, extracción, desprendimiento lateral, adherencia), interacción, distancias a borde, llaves de corte.",
    18: "Proyecto sismorresistente: NO cubierto; remite al INPRES-CIRSOC 103 Parte II (2026).",
    19: "Hormigón: propiedades de diseño (f'c, E_c, f_r, λ), requisitos de durabilidad, clases de exposición y requisitos de las mezclas, morteros de inyección.",
    20: "Armaduras de acero: propiedades (barras, alambres, mallas, cordones de pretensado), valores de diseño f_y, f_ps, durabilidad y recubrimientos mínimos, elementos embebidos.",
    21: "Factores de reducción de resistencia φ (Tabla 21.2.1), φ para momento y axial según ε_t (Tabla 21.2.2), extremos de elementos pretesados.",
    22: "Resistencia de secciones: hipótesis de flexión y axial (bloque rectangular, β1), resistencia axial, corte en una y dos direcciones (V_c, v_c, punzonado), torsión, aplastamiento, corte por fricción.",
    23: "Método puntal-tensor: regiones-D, puntales, tensores y zonas nodales, β_s, β_c, β_n, armadura distribuida mínima, detallado de tensores y nodos de barra curva.",
    24: "Comportamiento en servicio: flechas admisibles y su cálculo (I_e, flechas diferidas), control de fisuración (separación de armaduras), armadura de contracción y temperatura, tensiones admisibles en pretensado (clases U, T, C).",
    25: "Detalles de armado: separaciones mínimas, ganchos y doblados, longitudes de anclaje (ℓ_d, ℓ_dh, ℓ_dt), empalmes, paquetes de barras, armadura transversal, zonas de anclaje de postesado.",
    26: "Documentos de construcción e inspección: información de proyecto y requisitos de cumplimiento, materiales, ejecución, tolerancias, inspección.",
    27: "Evaluación de la resistencia de estructuras existentes: evaluación analítica y por ensayo de carga, criterios de aceptación.",
}


def notacion():
    txt = (CAP / "cap-02-simbologia-general-y-definiciones.md").read_text(encoding="utf-8")
    sec = txt.split("## 2.2. Simbología general", 1)[1].split("## 2.3. Definiciones", 1)[0]
    reg, com = [], []
    for linea in sec.splitlines():
        es_com = linea.startswith(">")
        l = linea.lstrip("> ").strip()
        pre = "**Comentario C 2.2.** Simbología general. "
        if l.startswith(pre):
            com.append("**Comentario C 2.2.** Simbología general.")
            l = l[len(pre):]
        if not l or l.startswith("**Comentario") or l.startswith("**C 2"):
            if l.startswith("**Comentario") or l.startswith("**C 2"):
                (com if es_com else reg).append(l)
            continue
        m = re.match(r"(\S+(?: / \S+)?)\s+(.*)", l)
        if m and not l.startswith("*") and not l.startswith("!"):
            item = f"- **{m.group(1)}** — {m.group(2)}"
        else:
            item = l
        (com if es_com else reg).append(item)
    out = [
        "# Notación — CIRSOC 201-25 (artículo 2.2)",
        "",
        "*Símbolos tal como los define el artículo 2.2 del Reglamento. Los subíndices se escriben con `_` (p. ej. `A_{s,min}`, `f'_c`). "
        "Unidades SI (mm, MPa, N, N·mm). Fuente: capitulos/cap-02-simbologia-general-y-definiciones.md.*",
        "",
        "## Símbolos del Reglamento",
        "",
        *reg,
    ]
    if com:
        out += ["", "## Símbolos y aclaraciones del Comentario (no vinculante)", "", *com]
    (SALIDA / "notacion.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    return sum(1 for x in reg if x.startswith("- **"))


def definiciones():
    txt = (CAP / "cap-02-simbologia-general-y-definiciones.md").read_text(encoding="utf-8")
    sec = txt.split("## 2.3. Definiciones", 1)[1]
    out = [
        "# Definiciones — CIRSOC 201-25 (artículo 2.3)",
        "",
        "*Términos definidos en el artículo 2.3, con su equivalente en inglés (ACI 318). Fuente: "
        "capitulos/cap-02-simbologia-general-y-definiciones.md. Los bloques citados son Comentario (no vinculante).*",
        "",
    ]
    n = 0
    for linea in sec.splitlines():
        l = linea.replace("](../figuras/", "](figuras/")
        if re.fullmatch(r"[A-ZÑ]", l.strip()):
            out.append(f"## {l.strip()}")
            continue
        m = re.match(r"(>?\s*)([A-ZÁÉÍÓÚÑ][^:.*\[!]{0,110}):\s(.*)", l)
        if m:
            l = f"{m.group(1)}**{m.group(2).strip()}:** {m.group(3)}"
            n += 1
        out.append(l)
    (SALIDA / "definiciones.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    return n


def indice():
    ind = json.loads((TRABAJO / "indice.json").read_text(encoding="utf-8"))
    out = [
        "# Índice — Reglamento CIRSOC 201-25",
        "",
        "Reglamento Argentino de Estructuras de Hormigón, edición julio 2025. Cada capítulo está en `capitulos/`. "
        "Buscar primero aquí el capítulo y el artículo; luego abrir solo el archivo necesario.",
        "",
        "Archivos de apoyo: `notacion.md` (símbolos, art. 2.2), `definiciones.md` (términos, art. 2.3), `fuente.md` (datos de la edición).",
        "",
        "## Capítulos",
        "",
        "| Cap. | Título | Archivo | Contenido |",
        "|---|---|---|---|",
    ]
    for c in ind["capitulos"]:
        out.append(f"| {c['num']} | {c['titulo']} | `capitulos/{c['archivo']}` | {RESUMENES.get(c['num'], '')} |")
    out.append("| Anexo I | Anexo Local Argentino sobre Soldadura de Barras de Acero para Armaduras | "
               "`capitulos/anexo-I-soldadura.md` | Metal de aporte, diseño de uniones soldadas, EPS, calificación de procedimientos y soldadores, inspección. |")
    out += ["", "## Secciones por capítulo", ""]
    for c in ind["capitulos"]:
        out.append(f"### Capítulo {c['num']}. {c['titulo']} — `capitulos/{c['archivo']}`")
        out.append("")
        for num, tit in c["secciones"]:
            out.append(f"- {num}. {tit}")
        out.append("")
    anexo = (CAP / "anexo-I-soldadura.md").read_text(encoding="utf-8")
    out.append("### Anexo I — `capitulos/anexo-I-soldadura.md`")
    out.append("")
    for m in re.finditer(r"^## (.+)$", anexo, re.M):
        out.append(f"- {m.group(1)}")
    (SALIDA / "INDICE.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def fuente():
    txt = """# Fuente y alcance

- **Documento:** Reglamento Argentino de Estructuras de Hormigón — **CIRSOC 201**, **edición julio 2025** (citado como CIRSOC 201-25 o CIRSOC 201-2025).
- **Organismo:** INTI-CIRSOC (Centro de Investigación de los Reglamentos Nacionales de Seguridad para las Obras Civiles), Ministerio de Economía — Secretaría de Obras Públicas.
- **Base técnica:** ACI 318-19 *Building Code Requirements for Structural Concrete and Commentary*, con actualizaciones parciales tomadas de ACI 318-25.
- **Documento oficial:** GDE IF-2025-136960277-APN-DNGPO#MOP (656 páginas).
- **Reglamentos complementarios:** CIRSOC 200-2024 (Tecnología del Hormigón), que se aplica en todo lo que no contradiga a este Reglamento; INPRES-CIRSOC 103 Parte II (2026) para el proyecto sismorresistente, que este Reglamento **no** cubre (ver Capítulo 18).

## Alcance (según la Introducción)

Requisitos mínimos para los materiales, el diseño y el detallado de edificaciones de hormigón estructural: hormigón in situ, prefabricado, simple, pretensado y no pretensado. Trata diseño por resistencia, servicio y durabilidad, combinaciones y factores de carga, factores de reducción de resistencia, análisis estructural, flechas, anclajes al hormigón, anclaje y empalme de armaduras, documentos de construcción, inspección, ensayo de materiales y evaluación de estructuras existentes.

## Formato del original y de esta versión

- En el original, el texto reglamentario (obligatorio) y el **Comentario** (no obligatorio) van en columnas paralelas. Aquí cada artículo del Reglamento aparece como `**n.n.n.** texto`, seguido de su Comentario en un bloque citado (`> **Comentario C n.n.n.** …`).
- Las ecuaciones se transcribieron a LaTeX con su número original (`\\tag{22.5.5.1.3}`); las tablas, a Markdown; las figuras se reproducen como imagen (`figuras/`) con una descripción textual.
- En el texto corrido, los subíndices se escriben con `_` (`A_{v,min}`, `f'_c`, `ℓ_d`).
- Las notas «[sic]» o «Nota de transcripción» señalan inconsistencias del documento original; no son parte del Reglamento.

## No incluido en esta versión

Portada, créditos y agradecimientos (págs. 1–14), índice general del PDF (reemplazado por INDICE.md), bibliografía, glosario inglés–español y tablas de conversión de unidades (págs. 607–654).

## Advertencia

Esta es una transcripción automatizada y revisada para consulta. Ante una discrepancia, prevalece el documento oficial publicado.
"""
    (SALIDA / "fuente.md").write_text(txt, encoding="utf-8")


if __name__ == "__main__":
    print("símbolos:", notacion())
    print("definiciones:", definiciones())
    indice()
    fuente()
    print("ok")
