# CIRSOC 301-2018 en Markdown

Versión digital del **Reglamento Argentino de Estructuras de Acero para Edificios CIRSOC 301, edición julio 2018**, con sus Comentarios. El Reglamento está basado en ANSI/AISC 360-10.

## De qué se trata

El Reglamento oficial y sus Comentarios son dos PDF de 340 y 336 páginas. Esta versión los reúne en archivos Markdown de texto plano:

- **Un archivo por capítulo** (capítulos A a N, apéndices 1 a 8 y Anexo 1). Cada sección del Reglamento va seguida de su Comentario.
- **Expresiones en LaTeX**, con su número original (`\tag{E.3.2}`).
- **Tablas en Markdown**, completas y con sus notas.
- **Figuras como imagen** (`figuras/`), cada una con una descripción en texto.
- **Ejemplos de aplicación** oficiales: los 19 de la edición 2018 y una selección de los de 2005.
- **Archivos de apoyo**: un índice con el resumen y las secciones de cada capítulo, la notación y las definiciones.

## Para qué sirve

El objetivo es que el Reglamento se pueda **consultar, buscar y citar con rapidez**, tanto por personas como por herramientas de inteligencia artificial. Está armado como *skill* de Claude (ver `SKILL.md`): el asistente consulta el texto real y cita la sección exacta, en lugar de responder de memoria o mezclarlo con AISC 360 o con el CIRSOC 301-2005.

## Estructura

| Archivo | Contenido |
|---|---|
| [`INDICE.md`](INDICE.md) | Tabla de capítulos, resumen y secciones de cada uno. **Empezar por aquí.** |
| [`capitulos/`](capitulos/) | Capítulos A a N, apéndices 1 a 8, Anexo 1, simbología y glosario |
| [`notacion.md`](notacion.md) | Símbolos |
| [`definiciones.md`](definiciones.md) | Definiciones de términos |
| [`fuente.md`](fuente.md) | Datos de la edición, alcance, formato y qué partes no se incluyeron |
| [`figuras/`](figuras/) | Figuras del Reglamento y de los Comentarios |
| [`ejemplos-2018/`](ejemplos-2018/INDICE.md) | Ejemplos de Aplicación de la edición 2018 |
| [`ejemplos-2005/`](ejemplos-2005/INDICE.md) | Viga carril, nave con entrepiso y tablas auxiliares de la edición **2005**. Sus artículos y valores son los de 2005 |
| [`SKILL.md`](SKILL.md) | Instrucciones para usar la carpeta como *skill* de Claude |

## Cómo leerlo

- **El texto del Reglamento es obligatorio; los Comentarios no.** Van en un bloque citado: `> **Comentario C x.y.z.** …`.
- **Unidades:** MPa, cm, kN y kNm, como en el original. Las expresiones llevan factores de conversión como (10)⁻¹ o (10)⁻³, que no se deben quitar.
- En el texto corrido, los subíndices se escriben con `_`: `F_{cr}`, `L_b`.
- Las notas «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.

## Alcance y reglamentos complementarios

- El **proyecto sismorresistente** requiere además el INPRES-CIRSOC 103, Partes I y IV.
- Las **cargas** las definen el CIRSOC 101, 102, 104 y otros. El Capítulo B da las combinaciones y los factores.
- Los **tubos con costura o rectangulares**, los **conformados en frío** y las **estructuras livianas** tienen sus propios reglamentos: CIRSOC 302, 303 y 308.

## Fuente

Reglamento CIRSOC 301 y sus Comentarios, edición julio 2018, INTI-CIRSOC. Ver [`fuente.md`](fuente.md).

## Advertencia

Esta es una transcripción automatizada y revisada, hecha para consulta. **No reemplaza al documento oficial.** Ante cualquier discrepancia, prevalece el Reglamento oficial publicado por INTI-CIRSOC.
