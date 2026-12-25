# CIRSOC 201-2025 en Markdown

Versión digital del **Reglamento Argentino de Estructuras de Hormigón CIRSOC 201, edición julio 2025**, con su Comentario. El Reglamento está basado en el ACI 318-19.

## De qué se trata

El Reglamento oficial es un PDF de 656 páginas. En el original, el texto obligatorio y el Comentario van en columnas paralelas. Este repositorio lo transcribe a archivos Markdown de texto plano:

- **Un archivo por capítulo** (capítulos 1 a 27 y Anexo I de soldadura). Cada artículo del Reglamento va seguido de su Comentario.
- **Ecuaciones en LaTeX**, con su número original (`\tag{22.5.5.1.3}`).
- **Tablas en Markdown**, completas y con sus notas.
- **Figuras como imagen** (`figuras/`), cada una con una descripción en texto.
- **Ejemplos de aplicación** oficiales de la edición 2005 (`ejemplos-2005/`), resueltos paso a paso, con 90 diagramas de interacción.
- **Archivos de apoyo**: un índice con el resumen y las secciones de cada capítulo, la notación (art. 2.2) y las definiciones (art. 2.3).

## Para qué sirve

El objetivo es que el Reglamento se pueda **consultar, buscar y citar con rapidez**, tanto por personas como por herramientas de inteligencia artificial:

- **Búsqueda directa** de un artículo, tabla o ecuación por su número (por ejemplo `**22.5.5.1.**` o `Tabla 21.2.1`), sin recorrer el PDF.
- **Consulta con asistentes de IA.** El repositorio está armado como *skill* de Claude (ver `SKILL.md`). El asistente consulta el texto real del Reglamento y cita el artículo exacto en lugar de responder de memoria o mezclarlo con el ACI 318 o con el CIRSOC 201-2005.
- **Base para otras herramientas**: planillas de cálculo, verificadores o material de estudio que necesiten el texto reglamentario en un formato legible por máquina.
- **Seguimiento de cambios**: como es texto plano, las correcciones a la transcripción quedan registradas en el historial de git.

## Estructura

| Archivo | Contenido |
|---|---|
| [`INDICE.md`](INDICE.md) | Tabla de capítulos, resumen y secciones de cada uno. **Empezar por aquí.** |
| [`capitulos/`](capitulos/) | Capítulos 1 a 27 y Anexo I (Reglamento + Comentario) |
| [`notacion.md`](notacion.md) | Símbolos (art. 2.2) |
| [`definiciones.md`](definiciones.md) | Definiciones de términos (art. 2.3) |
| [`fuente.md`](fuente.md) | Datos de la edición, alcance, formato y qué partes no se incluyeron |
| [`figuras/`](figuras/) | Figuras del Reglamento y del Comentario |
| [`ejemplos-2005/`](ejemplos-2005/INDICE.md) | Ejemplos de Aplicación del CIRSOC 201-**2005** (335 páginas). Sus artículos y valores son los de 2005 |
| [`SKILL.md`](SKILL.md) | Instrucciones para usar el repositorio como *skill* de Claude |

## Cómo leerlo

- Los artículos aparecen como `**n.n.n.** texto`. El Comentario va en un bloque citado: `> **Comentario C n.n.n.** …`.
- **El texto del Reglamento es obligatorio; el Comentario no.** El Comentario explica y recomienda.
- En el texto corrido, los subíndices se escriben con `_`: `A_{v,min}`, `f'_c`, `ℓ_d`.
- Las notas «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.
- Unidades SI, como en el original: MPa, mm, N.

## Uso como skill de Claude

Para usarlo con Claude Code, clonar el repositorio en la carpeta de *skills* del usuario:

```bash
git clone https://github.com/Ignium/CIRSOC_201-2025 ~/.claude/skills/cirsoc-201-25
```

Claude lo usará al recibir consultas sobre diseño, cálculo o detallado de estructuras de hormigón según el CIRSOC 201-25.

## Alcance y reglamentos complementarios

- El **proyecto sismorresistente** no está cubierto: se rige por el INPRES-CIRSOC 103 Parte II (2026). Ver Capítulo 18.
- La **tecnología del hormigón** se complementa con el CIRSOC 200-2024.
- Las **cargas** las definen el CIRSOC 101, 102, 104 y otros. El Capítulo 5 da solo las combinaciones y los factores de carga.

## Fuente

Reglamento CIRSOC 201, edición julio 2025. INTI-CIRSOC, Secretaría de Obras Públicas. Documento oficial GDE IF-2025-136960277-APN-DNGPO#MOP. Ver [`fuente.md`](fuente.md).

Ejemplos de Aplicación del Reglamento CIRSOC 201-2005, INTI-CIRSOC, agosto 2005.

## Advertencia

Esta es una transcripción automatizada y revisada, hecha para consulta. **No reemplaza al documento oficial.** Ante cualquier discrepancia, prevalece el Reglamento oficial publicado por INTI-CIRSOC. Si encontrás un error de transcripción, abrí un *issue* indicando el artículo y la página del original.
