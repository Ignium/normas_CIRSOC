# CIRSOC 101-2025 en Markdown

Versión digital del **Reglamento Argentino de Cargas Permanentes y Sobrecargas Mínimas de Diseño para Edificios y otras Estructuras CIRSOC 101, edición julio 2025**, con su Comentario. El Reglamento está basado en ASCE 7-10.

## De qué se trata

El Reglamento oficial es un PDF de 122 páginas. En el original, el texto obligatorio y el Comentario van en columnas paralelas. Este repositorio lo transcribe a archivos Markdown de texto plano:

- **Un archivo por capítulo** (capítulos 1 a 5). Cada artículo del Reglamento va seguido de su Comentario.
- **Tablas en Markdown**, completas y con sus notas: sobrecargas por destino (Tabla 4.1) y unos 300 pesos unitarios de materiales (Tablas 3.1 y 3.2).
- **Ecuaciones en LaTeX**, con su número original (`\tag{4.1}`).
- **Figuras como imagen** (`figuras/`), cada una con una descripción en texto.
- **Archivos de apoyo**: un índice con el resumen y las secciones de cada capítulo, la notación (art. 2.2) y las definiciones (art. 1.2.1).

## Para qué sirve

El objetivo es que el Reglamento se pueda **consultar, buscar y citar con rapidez**, tanto por personas como por herramientas de inteligencia artificial:

- **Búsqueda directa** de un material, un destino, un artículo o una tabla, sin recorrer el PDF.
- **Consulta con asistentes de IA.** El repositorio está armado como *skill* de Claude (ver `SKILL.md`). El asistente consulta el texto real del Reglamento y cita el artículo exacto en lugar de responder de memoria o mezclarlo con ASCE 7 o con el CIRSOC 101-2005.
- **Base para otras herramientas**: planillas de análisis de cargas, verificadores o material de estudio que necesiten el texto reglamentario en un formato legible por máquina.

## Estructura

| Archivo | Contenido |
|---|---|
| [`INDICE.md`](INDICE.md) | Tabla de capítulos, resumen y secciones de cada uno. **Empezar por aquí.** |
| [`capitulos/`](capitulos/) | Capítulos 1 a 5 |
| [`notacion.md`](notacion.md) | Símbolos de las cargas (art. 2.2) |
| [`definiciones.md`](definiciones.md) | Definiciones de términos (art. 1.2.1) |
| [`fuente.md`](fuente.md) | Datos de la edición, alcance, formato y qué partes no se incluyeron |
| [`figuras/`](figuras/) | Figuras del Comentario |
| [`SKILL.md`](SKILL.md) | Instrucciones para usar el repositorio como *skill* de Claude |

## Cómo leerlo

- Los artículos aparecen como encabezados con su número. El Comentario va en un bloque citado: `> **Comentario C n.n.n.** …`.
- **El texto del Reglamento es obligatorio; el Comentario no.** El Comentario explica y recomienda.
- En el texto corrido, los subíndices se escriben con `_`: `L_r`, `K_{LL}`, `A_t`.
- Las notas «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.
- Unidades como en el original: kN, kN/m², kN/m³, m, mm.

## Uso como skill de Claude

Copiar esta carpeta a la carpeta de *skills* del usuario, como `~/.claude/skills/cirsoc-101-25`. Claude la usará al recibir consultas sobre cargas permanentes, sobrecargas y combinaciones según el CIRSOC 101-25.

## Fuente

Reglamento CIRSOC 101, edición julio 2025. INTI-CIRSOC, Secretaría de Obras Públicas. Ver [`fuente.md`](fuente.md).

## Advertencia

Esta es una transcripción automatizada y revisada, hecha para consulta. **No reemplaza al documento oficial.** Ante cualquier discrepancia, prevalece el Reglamento oficial publicado por INTI-CIRSOC.
