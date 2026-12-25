# INPRES-CIRSOC 103 Parte I-2018 en Markdown

Versión digital del **Reglamento Argentino para Construcciones Sismorresistentes INPRES-CIRSOC 103, Parte I: Construcciones en general, edición julio 2018**, con sus Comentarios.

## De qué se trata

El Reglamento y los Comentarios se publican en dos PDF, de 106 y 86 páginas. Este repositorio los reúne en archivos Markdown de texto plano:

- **Un archivo por capítulo** (1 a 11), más los Anexos A y B y el anexo a los Comentarios del Capítulo 9. Cada artículo del Reglamento va seguido de su Comentario.
- **Ecuaciones en LaTeX**, con su número original (`\tag{6.11}`).
- **Tablas en Markdown**, completas y con sus notas.
- **Zonificación sísmica por departamento** (Anexo A) en una tabla donde se puede buscar.
- **Figuras como imagen** (`figuras/`), cada una con una descripción en texto.
- **Archivos de apoyo**: un índice con el resumen y las secciones de cada capítulo, los símbolos y las definiciones.

## Para qué sirve

El objetivo es que el Reglamento se pueda **consultar, buscar y citar con rapidez**, tanto por personas como por herramientas de inteligencia artificial:

- **Búsqueda directa** de un artículo o una tabla por su número (por ejemplo `### 6.2.3.` o `Tabla 5.1`), sin recorrer el PDF.
- **Consulta con asistentes de IA.** El repositorio está armado como *skill* de Claude (ver `SKILL.md`). El asistente consulta el texto real del Reglamento y cita el artículo exacto en lugar de responder de memoria o mezclarlo con la edición 1991 o con normas extranjeras.
- **Base para otras herramientas**: planillas de cálculo, verificadores o material de estudio que necesiten el texto reglamentario en un formato legible por máquina.

## Estructura

| Archivo | Contenido |
|---|---|
| [`INDICE.md`](INDICE.md) | Tabla de capítulos, resumen y secciones de cada uno. **Empezar por aquí.** |
| [`capitulos/`](capitulos/) | Capítulos 1 a 11 y anexos |
| [`notacion.md`](notacion.md) | Símbolos de cada capítulo |
| [`definiciones.md`](definiciones.md) | Glosario (art. 1.5) |
| [`fuente.md`](fuente.md) | Datos de la edición, alcance, formato y qué partes no se incluyeron |
| [`figuras/`](figuras/) | Figuras del Reglamento y de los Comentarios |
| [`SKILL.md`](SKILL.md) | Instrucciones para usar el repositorio como *skill* de Claude |

## Cómo leerlo

- Los artículos aparecen como encabezados con su número. El Comentario va en un bloque citado: `> **Comentario C n.n.n.** …`.
- **El texto del Reglamento es obligatorio; los Comentarios no.** Explican y recomiendan.
- En el texto corrido, los subíndices se escriben con `_`: `C_a`, `d_{ubk}`.
- Las notas «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.

## Uso como skill de Claude

Copiar esta carpeta a la carpeta de *skills* del usuario, como `~/.claude/skills/inpres-cirsoc-103-1-18`. Claude la usará al recibir consultas sobre acción sísmica según el INPRES-CIRSOC 103.

## Fuente

Reglamento INPRES-CIRSOC 103, Parte I, edición julio 2018, y sus Comentarios. INPRES e INTI-CIRSOC. Ver [`fuente.md`](fuente.md).

## Advertencia

Esta es una transcripción automatizada y revisada, hecha para consulta. **No reemplaza al documento oficial.** Ante cualquier discrepancia, prevalece el Reglamento oficial publicado por el INPRES y el INTI-CIRSOC.
