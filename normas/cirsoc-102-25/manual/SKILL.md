---
name: cirsoc-102-25
description: Reglamento Argentino de Acción del Viento sobre las Construcciones CIRSOC 102, edición julio 2025 (basado en ASCE 7), con su Comentario. Usar para calcular o verificar cargas de viento en Argentina sobre edificios, galpones, cubiertas, cerramientos, carteles, tanques, silos, chimeneas, torres reticuladas o paneles solares. Por ejemplo, velocidad básica del viento por ciudad y categoría de riesgo, exposición, factor topográfico, factor de ráfaga, presión dinámica, presión interna, coeficientes de presión C_p y (GC_p), sistema principal (SPRFV), componentes y revestimientos (C&R), combinaciones de carga con viento o túnel de viento. También para citar artículos, tablas, figuras o expresiones del CIRSOC 102-25 y para ubicar en él las prescripciones del CIRSOC 102-2005. Incluye la guía de uso oficial con diez ejemplos resueltos (edición 2005).
---

# CIRSOC 102-25 — Reglamento Argentino de Acción del Viento sobre las Construcciones

Esta carpeta contiene el texto del Reglamento CIRSOC 102, edición julio 2025, en Markdown. Hay un archivo por capítulo, con las tablas en Markdown, las ecuaciones en LaTeX y las figuras como imagen con su descripción.

## Cómo consultar

1. **Primero abrir `INDICE.md`.** Tiene la tabla de capítulos, el archivo de cada uno, un resumen y la lista de secciones. No leer capítulos enteros a ciegas: los capítulos 1 y 5 superan los 170 kB.
2. Abrir solo el capítulo necesario en `capitulos/`. Para ir directo a un artículo, tabla o figura, buscar su número, por ejemplo `### 1.7.3.`, `Tabla 1.13-1` o `Figura 5.3-2A`.
3. Las figuras grandes de los capítulos 2, 4 y 5 y del Apéndice C están **al final de su archivo**, bajo «Figuras y tablas del final del capítulo».
4. Para símbolos usar `notacion.md` (art. 1.3); para términos, `definiciones.md` (art. 1.2).
5. Si la consulta parte de un artículo de la edición 2005, `capitulos/referencia-cruzada-2005-2025.md` indica su equivalente en 2025.
6. Para ver cómo se resuelve un caso, abrir `guia-de-uso-2005/INDICE.md`. **Es de la edición 2005**: ver «Guía de uso» más abajo.

## Qué capítulo usar

| Qué se calcula | Dónde |
|---|---|
| V, K_d, exposición, K_zt, G, cerramiento, (GC_pi), K_e, K_z, q_z, categoría de riesgo | Capítulo 1. Hace falta siempre |
| Sistema principal (SPRFV) de un edificio | Capítulo 2 |
| SPRFV de un edificio de baja altura, por el procedimiento envolvente | Apéndice C |
| Carteles, tanques, silos, chimeneas, torres, paneles solares, equipos sobre techos | Capítulo 4 |
| Componentes y revestimientos (correas, paneles, vidrios, fijaciones) | Capítulo 5 |
| Perfiles, prismas, cables y tubos sueltos | Anexo I |
| Combinaciones de carga con viento | Apéndice B |

Los capítulos 2, 4 y 5 y el Apéndice C empiezan cada procedimiento con una tabla de pasos. Conviene seguirla.

## Reglas para responder

- **Citar siempre la fuente exacta**: artículo (p. ej. «art. 1.7.3»), tabla («Tabla 1.13-1»), figura («Figura 2.4-1») o expresión («expresión (1.13-1)»).
- **Distinguir lo obligatorio de lo orientativo.** El texto del Reglamento es vinculante. Los bloques citados `> **Comentario C x.y.z.** …` son el Comentario: explican y recomiendan, pero no son obligatorios. Decirlo explícitamente cuando se use el Comentario.
- **No inventar valores.** Usar solo los que figuran en el texto. Si algo no está en el Reglamento, decirlo. No completar con valores de ASCE 7 u otras normas sin aclarar que no provienen del CIRSOC 102-25.
- **Edición:** se trata de la edición **2025**, que reemplaza al CIRSOC 102-2005. No mezclarlas: la velocidad básica se toma ahora de un mapa distinto para cada categoría de riesgo (Figuras 1.5-1 A-D) y no es comparable con la de 2005.
- **Combinaciones:** las velocidades de esos mapas son de nivel de resistencia y van con el factor 1,0W del Apéndice B. No combinarlas con los factores de viento de reglamentos de materiales anteriores a 2020 (ver C B.3).
- **Valores leídos de gráficos.** Los que están marcados como aproximados (curvas, mapas) se leyeron de la imagen. Para un proyecto, verificarlos en la figura. Si la localidad está en la tabla de ciudades del art. 1.5, usar esa tabla y no la lectura del mapa.
- **Unidades SI** como en el original: m, m², m/s, N, N/m².
- **Signos:** presión positiva hacia la superficie y negativa (succión) alejándose de ella (art. 1.4.1).
- Si el resultado depende de varios requisitos (p. ej. presión interna de ambos signos, casos de carga y carga mínima), enumerarlos todos con su artículo.

## Guía de uso

`guia-de-uso-2005/` contiene la *Guía para el uso del CIRSOC 102-2005*, con diez ejemplos resueltos. Sirve para ver el procedimiento, no como fuente de requisitos:

- **No citar sus artículos, tablas, fórmulas ni coeficientes como si fueran del CIRSOC 102-25.** La numeración es otra y pueden haber cambiado los valores.
- **No usar sus velocidades básicas ni su factor de importancia I.** En 2025 la velocidad sale de un mapa para cada categoría de riesgo, y las presiones resultantes no son comparables.
- Al resolver un caso siguiendo un ejemplo, buscar cada requisito en `capitulos/` y usar el de 2025. `capitulos/referencia-cruzada-2005-2025.md` ayuda a encontrarlo. Decir qué se tomó del ejemplo y qué del Reglamento vigente.

## Convenciones del texto

- Los títulos aparecen como encabezados `##`/`###` con su número; los artículos sin título, como `**n.n.n.** texto`.
- En el texto corrido, los subíndices se escriben con `_`: `K_{zt}`, `(GC_{pi})`, `q_h`. Las ecuaciones numeradas están en LaTeX con `\tag{número}`.
- Las tablas se transcribieron completas, repitiendo el valor de las celdas combinadas.
- Las figuras están en `figuras/` y cada una lleva una descripción textual (*Descripción de la figura*). Los coeficientes que en el original están en un gráfico se dan además como tabla.
- «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.

## Archivos

| Archivo | Contenido |
|---|---|
| `INDICE.md` | Capítulos, archivos, resúmenes y secciones |
| `capitulos/cap-NN-*.md` | Capítulos 1 a 6 (Reglamento + Comentario) |
| `capitulos/apendice-*.md` | Apéndices A (en blanco), B (combinaciones de cargas) y C (procedimiento envolvente) |
| `capitulos/anexo-I-coeficientes-de-fuerza.md` | Anexo I: coeficientes de fuerza para secciones uniformes |
| `capitulos/referencia-cruzada-2005-2025.md` | Equivalencia entre los artículos de 2005 y los de 2025 |
| `notacion.md` | Símbolos (art. 1.3) |
| `definiciones.md` | Definiciones (art. 1.2) |
| `fuente.md` | Datos de la edición, alcance y advertencias |
| `figuras/` | Figuras del Reglamento y del Comentario |
| `guia-de-uso-2005/INDICE.md` | Guía de uso de la edición 2005: capítulos, secciones y título de cada ejemplo |
| `guia-de-uso-2005/*.md` | Disposiciones, expresiones de los gráficos, diez ejemplos resueltos y preguntas frecuentes |
