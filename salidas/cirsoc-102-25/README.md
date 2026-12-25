# CIRSOC 102-2025 en Markdown

Versión digital del **Reglamento Argentino de Acción del Viento sobre las Construcciones CIRSOC 102, edición julio 2025**, con su Comentario. El Reglamento está basado en ASCE 7-10, con cambios tomados de ASCE 7-16 y ASCE 7-22.

## De qué se trata

El Reglamento oficial es un PDF de 292 páginas. En el original, el texto obligatorio y el Comentario van en columnas paralelas. Este repositorio lo transcribe a archivos Markdown de texto plano:

- **Un archivo por capítulo** (capítulos 1 a 6, Apéndices A a C y Anexo I). Cada artículo del Reglamento va seguido de su Comentario.
- **Ecuaciones en LaTeX**, con su número original (`\tag{1.13-1}`).
- **Tablas en Markdown**, completas y con sus notas.
- **Figuras como imagen** (`figuras/`), cada una con una descripción en texto. Los coeficientes de presión que en el original están en gráficos se dan además como tabla.
- **Archivos de apoyo**: un índice con el resumen y las secciones de cada capítulo, la notación (art. 1.3), las definiciones (art. 1.2) y la referencia cruzada con la edición 2005.
- **Guía de uso** oficial de la edición 2005 (`guia-de-uso-2005/`), con diez ejemplos resueltos paso a paso.

## Para qué sirve

El objetivo es que el Reglamento se pueda **consultar, buscar y citar con rapidez**, tanto por personas como por herramientas de inteligencia artificial:

- **Búsqueda directa** de un artículo, tabla o figura por su número (por ejemplo `### 1.7.3.` o `Tabla 1.13-1`), sin recorrer el PDF.
- **Consulta con asistentes de IA.** El repositorio está armado como *skill* de Claude (ver `SKILL.md`). El asistente consulta el texto real del Reglamento y cita el artículo exacto en lugar de responder de memoria o mezclarlo con ASCE 7 o con el CIRSOC 102-2005.
- **Base para otras herramientas**: planillas de cálculo, verificadores o material de estudio que necesiten el texto reglamentario en un formato legible por máquina.

## Estructura

| Archivo | Contenido |
|---|---|
| [`INDICE.md`](INDICE.md) | Tabla de capítulos, resumen y secciones de cada uno. **Empezar por aquí.** |
| [`capitulos/`](capitulos/) | Capítulos 1 a 6, Apéndices A a C, Anexo I y referencia cruzada 2005–2025 |
| [`notacion.md`](notacion.md) | Símbolos (art. 1.3) |
| [`definiciones.md`](definiciones.md) | Definiciones de términos (art. 1.2) |
| [`fuente.md`](fuente.md) | Datos de la edición, alcance, formato y qué partes no se incluyeron |
| [`figuras/`](figuras/) | Figuras del Reglamento y del Comentario |
| [`guia-de-uso-2005/`](guia-de-uso-2005/INDICE.md) | Guía para el uso del CIRSOC 102-**2005**. Sus artículos y valores son los de 2005 |
| [`SKILL.md`](SKILL.md) | Instrucciones para usar el repositorio como *skill* de Claude |

## Cómo leerlo

- Los artículos aparecen como encabezados con su número. El Comentario va en un bloque citado: `> **Comentario C n.n.n.** …`.
- **El texto del Reglamento es obligatorio; el Comentario no.** El Comentario explica y recomienda.
- En el texto corrido, los subíndices se escriben con `_`: `K_{zt}`, `(GC_{pi})`, `q_h`.
- Los valores leídos de un gráfico o de un mapa están marcados como aproximados.
- Las notas «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.
- Unidades SI, como en el original: m, m/s, N, N/m².

## Uso como skill de Claude

Copiar esta carpeta a la carpeta de *skills* del usuario, como `~/.claude/skills/cirsoc-102-25`. Claude la usará al recibir consultas sobre cargas de viento según el CIRSOC 102-25.

## Fuente

Reglamento CIRSOC 102, edición julio 2025. INTI-CIRSOC, Secretaría de Obras Públicas. Guía para el uso del CIRSOC 102-2005, INTI-CIRSOC, julio 2005. Ver [`fuente.md`](fuente.md).

## Advertencia

Esta es una transcripción automatizada y revisada, hecha para consulta. **No reemplaza al documento oficial.** Ante cualquier discrepancia, prevalece el Reglamento oficial publicado por INTI-CIRSOC.
