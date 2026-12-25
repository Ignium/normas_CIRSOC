---
name: inpres-cirsoc-103-2-21
description: Reglamento Argentino para Construcciones Sismorresistentes INPRES-CIRSOC 103 Parte II, Construcciones de hormigón armado, edición abril 2021, con sus Comentarios. Usar para diseñar, detallar o verificar estructuras sismorresistentes de hormigón armado en Argentina. Por ejemplo, diseño por capacidad, ductilidad completa o limitada, rótulas plásticas y zonas críticas, vigas, columnas y nudos de pórticos, tabiques en voladizo o acoplados, vigas de acoplamiento, sistemas pórtico-tabique, factores de sobrerresistencia φ_o y amplificación dinámica ω, confinamiento, estribos, corte, empalmes y anclajes en zona sísmica, tabiques poco esbeltos, diafragmas, fundaciones y pilotes. También para citar artículos, tablas o expresiones de la Parte II del INPRES-CIRSOC 103-2021. No incluye la determinación de la acción sísmica (Parte I) ni el diseño general del hormigón (CIRSOC 201).
---

# INPRES-CIRSOC 103 Parte II-2021 — Reglamento Argentino para Construcciones Sismorresistentes. Construcciones de hormigón armado

Esta carpeta contiene el texto de la Parte II del Reglamento INPRES-CIRSOC 103, edición abril 2021, con sus Comentarios, en Markdown. Hay un archivo por capítulo, con las tablas en Markdown, las ecuaciones en LaTeX y las figuras como imagen con su descripción.

## Cómo consultar

1. **Primero abrir `INDICE.md`.** Tiene la tabla de capítulos, el archivo de cada uno, un resumen y la lista de secciones.
2. Abrir solo el capítulo necesario en `capitulos/`. Para ir directo a un artículo, tabla o expresión, buscar su número, por ejemplo `### 2.3.7.`, `Tabla 2.3` o `\tag{2.3-18}`.
3. Para símbolos usar `notacion.md`, que los agrupa por capítulo: el mismo símbolo puede cambiar de significado de un capítulo a otro. Para términos, `definiciones.md`.

## Dónde está cada tema

| Tema | Dónde |
|---|---|
| Ductilidad completa, limitada o respuesta elástica | Art. 1.1 |
| Límites de f'_c, f_y y f_{yt}; tipo de acero admitido por zona sísmica | Art. 1.2, Tabla 1.1 |
| Combinaciones con sismo | Art. 1.3 |
| Factores φ y diseño por capacidad | Art. 1.5, Tabla 1.2 |
| Vigas de pórticos | Art. 2.2 |
| Columnas de pórticos | Art. 2.3, Tablas 2.2 a 2.4 |
| Nudos viga-columna | Art. 2.4 |
| Tabiques en voladizo | Arts. 3.1 a 3.7 |
| Tabiques acoplados y vigas de acoplamiento | Art. 3.8 |
| Tabiques poco esbeltos o con aberturas irregulares | Art. 3.9 |
| Pórticos y tabiques trabajando juntos | Capítulo 4 |
| Diafragmas | Capítulo 5 |
| Fundaciones y pilotes | Capítulo 6 |
| Ductilidad limitada (R ≤ 3,5) | Capítulo 7, que modifica a los Capítulos 1 a 6 |

## Orden habitual en un pórtico con ductilidad completa

| Paso | Dónde |
|---|---|
| Dimensiones mínimas y rigidez efectiva para el análisis | Arts. 2.2.1, 2.2.2, 2.3.1 y 2.3.2 |
| Flexión de vigas, con redistribución de momentos | Arts. 2.2.3 a 2.2.5 |
| Estribos y corte de vigas, por capacidad | Arts. 2.2.6 a 2.2.8 |
| Factor de sobrerresistencia flexional φ_o^b | Art. 2.3.3 |
| Momento, axial y corte requeridos en columnas (ω, R_m, R_v) | Arts. 2.3.4 y 2.3.8 |
| Zonas críticas, armadura longitudinal y confinamiento | Arts. 2.3.5 a 2.3.7 |
| Nudos | Art. 2.4 |
| Anclajes y empalmes | Arts. 2.2.9, 2.2.10, 2.3.10 y 2.3.11 |

## Reglas para responder

- **Citar siempre la fuente exacta**: artículo («art. 2.3.7.1»), tabla («Tabla 2.3») o expresión («expresión [2.3-18]»). El original numera las expresiones entre corchetes.
- **Distinguir lo obligatorio de lo orientativo.** El texto del Reglamento es vinculante. Los bloques citados `> **Comentario C x.y.z.** …` son Comentarios: explican y recomiendan, pero no son obligatorios. Decirlo explícitamente cuando se usen.
- **No inventar valores.** Usar solo los que figuran en el texto. Si algo no está, decirlo. No completar con ACI 318, NZS 3101 u otras normas sin aclarar que no provienen del INPRES-CIRSOC 103.
- **Edición:** es la edición **2021**. No mezclarla con la de 2005.
- **Factor φ.** Con solicitaciones por capacidad (sobrerresistencia de las rótulas) es 1,00; con las combinaciones de carga se usa el valor de la Tabla 1.2, según la solicitación. Aclarar cuál se aplica.
- **Límites superiores.** Muchas solicitaciones por capacidad tienen un tope igual a la respuesta esencialmente elástica (R = 1,5). Si el resultado depende de varios requisitos, enumerarlos todos e indicar cuál gobierna.
- **Acción sísmica.** El valor de R, los espectros y las combinaciones se definen en la Parte I (skill `inpres-cirsoc-103-1-18`, si está disponible).

## Puntos a tener en cuenta

- **Remisiones al CIRSOC 201.** Esta Parte II se escribió para el **CIRSOC 201-2005** (art. 1.1). Los artículos que cita de ese reglamento (10.2, 11.7.4.3, 12.2.5, 14.3, 7.12) llevan la numeración de 2005 y no se pueden buscar con el mismo número en el CIRSOC 201-25. Advertirlo cuando la consulta combine los dos.
- **Remisiones a la Parte I.** Algunos pasajes citan la edición 2013 de la Parte I; el artículo 1.1 remite a la 2018.
- **Tipos de rótulas.** Los requisitos de estribos cambian según la zona sea crítica o no, y según la columna sea plástica o elástica. Identificar el caso antes de dar una separación o un área.
- **Artículo 3.9.1** (deslizamiento en tabiques poco esbeltos). En el original, los dibujos (a) y (b) de la Figura 3.11 no corresponden a las letras que usa el texto, y varias remisiones a expresiones están corridas. Las notas de transcripción lo indican en cada lugar.
- **Mínimo del corte en vigas.** En el Comentario C 2.2.7.1, el original repite la expresión del apoyo A donde anuncia la del apoyo B. No usarla para el apoyo B.
- **Numeración.** No existen las expresiones [7-7] y [7-8] ni la Figura C2.2.

## Convenciones del texto

- Los títulos aparecen como encabezados `##`/`###` con su número.
- En el texto corrido, los subíndices se escriben con `_` y los superíndices con `^`. Los superíndices b, c, w y j indican viga, columna, tabique y nudo: `φ_o^b`, `M_E^c`, `V_u^w`. Las expresiones numeradas están en LaTeX con `\tag{número}`.
- Las tablas se transcribieron completas, repitiendo el valor de las celdas combinadas.
- Las figuras están en `figuras/` y cada una lleva una descripción textual (*Descripción de la figura*).
- «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.

## Archivos

| Archivo | Contenido |
|---|---|
| `INDICE.md` | Capítulos, archivos, resúmenes y secciones |
| `capitulos/cap-NN-*.md` | Capítulos 1 a 7 (Reglamento + Comentarios) |
| `notacion.md` | Símbolos de cada capítulo |
| `definiciones.md` | Glosario (art. 1.7) |
| `fuente.md` | Datos de la edición, alcance y advertencias |
| `figuras/` | Figuras del Reglamento y de los Comentarios |
