---
name: cirsoc-101-25
description: Reglamento Argentino de Cargas Permanentes y Sobrecargas Mínimas de Diseño para Edificios y otras Estructuras CIRSOC 101, edición julio 2025 (basado en ASCE 7-10), con su Comentario. Usar para hacer el análisis de cargas de una estructura en Argentina. Por ejemplo, pesos unitarios de materiales y elementos constructivos, sobrecarga de uso por destino (viviendas, oficinas, escuelas, hospitales, garajes, balcones, azoteas, depósitos), reducción de sobrecarga por área tributaria, sobrecarga de mantenimiento de cubiertas livianas y pesadas, barandas, escaleras, puentes grúa, autoelevadores, carga de lluvia, combinaciones de carga, integridad estructural, categorías de riesgo y factores de importancia. También para citar artículos, tablas o expresiones del CIRSOC 101-25.
---

# CIRSOC 101-25 — Cargas Permanentes y Sobrecargas Mínimas de Diseño

Esta carpeta contiene el texto del Reglamento CIRSOC 101, edición julio 2025, en Markdown. Hay un archivo por capítulo, con las tablas en Markdown, las ecuaciones en LaTeX y las figuras como imagen con su descripción.

## Cómo consultar

1. **Primero abrir `INDICE.md`.** Tiene la tabla de capítulos, el archivo de cada uno, un resumen y la lista de secciones.
2. Abrir solo el capítulo necesario en `capitulos/`. Para ir directo a un artículo o tabla, buscar su número, por ejemplo `### 4.7.2.` o `Tabla 4.1`. El capítulo 4 es largo.
3. Para un peso o una sobrecarga puntual, buscar el material o el destino en el capítulo 3 o en la Tabla 4.1. Cada fila repite su grupo, así que alcanza con leer la fila y las notas que llama.
4. Para los símbolos de las cargas usar `notacion.md` (art. 2.2); para términos, `definiciones.md` (art. 1.2.1).

## Dónde está cada cosa

| Qué se busca | Dónde |
|---|---|
| Categoría de riesgo I a IV; factores de importancia de nieve, hielo, viento y sismo | Tablas 1.5.1 y 1.5.2 |
| Carga mínima lateral por integridad estructural | Art. 1.4 |
| Combinaciones de carga | Art. 2.3.2; con hielo, 2.3.3; eventos extraordinarios, 2.4 |
| Peso de cielorrasos, cubiertas, hormigones, mampostería, pisos, tabiques y vidrios | Tabla 3.1, al final del capítulo 3 |
| Peso de líquidos, suelos, metales, productos agrícolas, rocas y materiales almacenados | Tabla 3.2, al final del capítulo 3 |
| Sobrecarga de uso por destino | Tabla 4.1 (art. 4.3.1), con sus notas a) a r) |
| Carga de elementos divisorios | Arts. 3.1.4 y 4.3.2 |
| Barandas, barras de agarre, barreras para vehículos y escaleras fijas | Art. 4.5 |
| Impacto | Art. 4.6 |
| Reducción por área tributaria | Art. 4.7, expresión (4.1) y Tabla 4.2 |
| Cubiertas inaccesibles | Art. 4.8.1.(a) pesadas (> 0,5 kN/m²) y 4.8.1.(b) livianas (≤ 0,5 kN/m²) |
| Puentes grúa, cocheras, balcones, fábricas y depósitos, autoelevadores | Arts. 4.9 a 4.13 |
| Lluvia y acumulación de agua | Capítulo 5; ejemplos en C 5.5 |

## Reglas para responder

- **Citar siempre la fuente exacta**: artículo (p. ej. «art. 4.7.2»), tabla («Tabla 4.1») o expresión («expresión (4.1)»).
- **Distinguir lo obligatorio de lo orientativo.** El texto del Reglamento es vinculante. Los bloques citados `> **Comentario C x.y.z.** …` son el Comentario: explican y recomiendan, pero no son obligatorios. Las tablas cuyo número empieza con C, como la Tabla C 4.1 de sobrecargas para otros destinos, son del Comentario. Decirlo cuando se usen.
- **No inventar valores.** Usar solo los que figuran en el texto. Si un destino o un material no está, decirlo e indicar el art. 4.2 o el 3.1.2. No completar con ASCE 7 ni con el CIRSOC 101-2005 sin aclararlo.
- **Edición:** se trata de la edición **2025**, que reemplaza al CIRSOC 101-2005. No mezclar valores: cambió, entre otros, la sobrecarga de cubiertas inaccesibles.
- **Leer las notas de la Tabla 4.1.** La nota a) prohíbe reducir la sobrecarga de ese destino; otras cambian el valor o agregan una carga concentrada. Verificar siempre la carga uniforme y la concentrada (art. 4.4).
- **Combinaciones:** las del reglamento de cada material tienen prelación sobre las del art. 2.3 (art. 2.1). Si se conoce el material, consultar también ese reglamento.
- **Viento, nieve y sismo no están aquí**: corresponden al CIRSOC 102, al CIRSOC 104 y al INPRES-CIRSOC 103.
- **R tiene dos usos:** R es la carga de lluvia; R_1 y R_2 son los factores de reducción de la sobrecarga de cubierta.
- **Unidades** como en el original: kN, kN/m², kN/m³, m, mm.
- Si una fila tiene «[sic]», avisar de la duda antes de usar el valor.

## Convenciones del texto

- Los títulos aparecen como encabezados `##`/`###` con su número; los artículos sin título, como `**n.n.n.** texto`.
- En el texto corrido, los subíndices se escriben con `_`: `L_r`, `K_{LL}`, `A_t`. Las ecuaciones numeradas están en LaTeX con `\tag{número}`.
- Las tablas se transcribieron completas, repitiendo el valor de las celdas combinadas. «–» indica una celda vacía en el original.
- Las figuras están en `figuras/` y cada una lleva una descripción textual (*Descripción de la figura*).
- «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.

## Archivos

| Archivo | Contenido |
|---|---|
| `INDICE.md` | Capítulos, archivos, resúmenes y secciones |
| `capitulos/cap-NN-*.md` | Capítulos 1 a 5 (Reglamento + Comentario) |
| `notacion.md` | Símbolos de las cargas (art. 2.2) |
| `definiciones.md` | Definiciones (art. 1.2.1) |
| `fuente.md` | Datos de la edición, alcance y advertencias |
| `figuras/` | Figuras del Comentario |
