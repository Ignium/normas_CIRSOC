---
name: cirsoc-201-25
description: Reglamento Argentino de Estructuras de Hormigón CIRSOC 201, edición julio 2025 (basado en ACI 318-19), con su Comentario. Usar para consultas sobre diseño, cálculo, detallado, durabilidad, construcción o verificación de estructuras de hormigón armado, pretensado o simple en Argentina. Por ejemplo, factores φ, combinaciones de carga, corte, punzonado, torsión, flexión, columnas, losas, anclajes al hormigón, longitudes de anclaje y empalme, recubrimientos, flechas, fisuración, puntal-tensor o soldadura de barras (Anexo I). También para citar artículos, tablas o ecuaciones del CIRSOC 201-25. Incluye los ejemplos de aplicación oficiales resueltos (edición 2005) y sus 90 diagramas de interacción de columnas.
---

# CIRSOC 201-25 — Reglamento Argentino de Estructuras de Hormigón

Esta carpeta contiene el texto completo del Reglamento CIRSOC 201, edición julio 2025, en Markdown. Hay un archivo por capítulo, con las tablas en Markdown, las ecuaciones en LaTeX y las figuras como imagen con su descripción.

## Cómo consultar

1. **Primero abrir `INDICE.md`.** Tiene la tabla de capítulos, el archivo de cada uno, un resumen y la lista de secciones. No leer capítulos enteros a ciegas: algunos capítulos superan los 100 kB.
2. Abrir solo el capítulo necesario en `capitulos/`. Para ir directo al artículo, buscar su número, por ejemplo `**22.5.5.1.**`, `### 25.4.2.` o `Tabla 21.2.1`.
3. Para símbolos usar `notacion.md` (art. 2.2); para términos, `definiciones.md` (art. 2.3).
4. Para ver cómo se resuelve un caso, abrir `ejemplos-2005/INDICE.md`. **Son de la edición 2005**: ver «Ejemplos de aplicación» más abajo.
5. Los requisitos suelen remitir a otros capítulos, por ejemplo el Cap. 9 (vigas) al 22 (resistencia) y al 25 (detalles). Seguir esas referencias antes de responder.

## Reglas para responder

- **Citar siempre la fuente exacta**: artículo (p. ej. «art. 9.6.3.1»), tabla («Tabla 22.5.5.1») o ecuación («ec. 22.5.5.1.3»).
- **Distinguir lo obligatorio de lo orientativo.** El texto del Reglamento es vinculante. Los bloques citados `> **Comentario C x.y.z.** …` son el Comentario: explican y recomiendan, pero no son obligatorios. Decirlo explícitamente cuando se use el Comentario.
- **No inventar valores.** Usar solo los valores, coeficientes y límites que figuran en el texto. Si algo no está en el Reglamento, decirlo. No completar con valores del ACI 318 u otras normas sin aclarar que no provienen del CIRSOC 201-25.
- **Edición:** se trata de la edición **2025**, que reemplaza al CIRSOC 201-2005. Numeración, coeficientes y unidades difieren de la versión 2005: no mezclarlas.
- **Unidades SI** como en el original: MPa, mm, N, N·mm. $f'_c$ y $f_y$ en MPa; $\sqrt{f'_c}$ en MPa.
- **Fuera de alcance:**
  - El **proyecto sismorresistente** se rige por el INPRES-CIRSOC 103 Parte II (2026); ver Cap. 18 y art. 21.2.4.
  - La **tecnología del hormigón** (materiales, dosificación, ejecución) se complementa con el CIRSOC 200-2024.
  - Las **cargas** las definen el CIRSOC 101, 102, 104 y otros (ver art. 1.6.1). El Cap. 5 da solo las combinaciones y los factores.
- Si un cálculo depende de varios requisitos (p. ej. $V_c$, $A_{v,min}$ y la separación máxima), enumerarlos todos con su artículo.

## Ejemplos de aplicación

`ejemplos-2005/` contiene los *Ejemplos de Aplicación del CIRSOC 201-2005*, la única colección oficial. Todavía no hay una para la edición 2025. Sirven como guía del procedimiento, no como fuente de requisitos:

- **No citar sus artículos, fórmulas ni coeficientes como si fueran del CIRSOC 201-25.** La numeración es otra y pueden haber cambiado los valores.
- Al resolver un caso siguiendo un ejemplo, buscar cada requisito en `capitulos/` y usar el de 2025. Decir qué se tomó del ejemplo y qué del Reglamento vigente.
- Los diagramas de interacción se calcularon con los factores φ y los límites de 2005. Aclararlo si se usan, y verificar el resultado con el Capítulo 22 y la Tabla 21.2.2. Los valores leídos de una curva son aproximados.

## Convenciones del texto

- Los artículos aparecen como `**n.n.n.** texto` y los títulos como encabezados `##`/`###` con su número.
- En el texto corrido, los subíndices se escriben con `_`: `A_{v,min}`, `f'_c`, `ℓ_d`, `φV_n`. Las ecuaciones numeradas están en LaTeX con `\tag{número}`.
- Las tablas se transcribieron completas. Sus notas aparecen debajo como ⁽¹⁾, ⁽²⁾…
- Las figuras están en `figuras/` y cada una lleva una descripción textual (*Descripción de la figura*).
- «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.

## Archivos

| Archivo | Contenido |
|---|---|
| `INDICE.md` | Capítulos, archivos, resúmenes y secciones |
| `capitulos/cap-NN-*.md` | Capítulos 1 a 27 (Reglamento + Comentario) |
| `capitulos/anexo-I-soldadura.md` | Anexo I: soldadura de barras de acero para armaduras |
| `notacion.md` | Símbolos (art. 2.2) |
| `definiciones.md` | Definiciones (art. 2.3) |
| `fuente.md` | Datos de la edición, alcance y advertencias |
| `figuras/` | Figuras del Reglamento y del Comentario |
| `ejemplos-2005/INDICE.md` | Ejemplos resueltos de la edición 2005: enunciados y enlace a cada diagrama de interacción |
| `ejemplos-2005/*.md` | Los 13 capítulos de ejemplos, los diagramas de interacción y la bibliografía |
