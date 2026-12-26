---
name: inpres-cirsoc-103-2-21
description: Reglamento Argentino para Construcciones Sismorresistentes INPRES-CIRSOC 103 Parte II, Construcciones de hormigón armado, edición abril 2021, con sus Comentarios. Usar para diseñar, detallar o verificar estructuras sismorresistentes de hormigón armado en Argentina. Por ejemplo, diseño por capacidad, ductilidad completa o limitada, rótulas plásticas y zonas críticas, vigas, columnas y nudos de pórticos, tabiques en voladizo o acoplados, vigas de acoplamiento, sistemas pórtico-tabique, factores de sobrerresistencia φ_o y amplificación dinámica ω, confinamiento, estribos, corte, empalmes y anclajes en zona sísmica, tabiques poco esbeltos, diafragmas, fundaciones y pilotes. También para citar artículos, tablas o expresiones de la Parte II del INPRES-CIRSOC 103-2021. No incluye la determinación de la acción sísmica (Parte I) ni el diseño general del hormigón (CIRSOC 201). Incluye los ejemplos oficiales de 2005 de dos edificios de 10 pisos, uno con pórticos y otro con tabiques en voladizo.
---

# INPRES-CIRSOC 103 Parte II-2021 — Reglamento Argentino para Construcciones Sismorresistentes. Construcciones de hormigón armado

Esta carpeta contiene el texto de la Parte II del Reglamento INPRES-CIRSOC 103, edición abril 2021, con sus Comentarios, en Markdown. Hay un archivo por capítulo, con las tablas en Markdown, las ecuaciones en LaTeX y las figuras como imagen con su descripción.

## Cómo consultar

1. **Primero abrir `INDICE.md`.** Tiene la tabla de capítulos, el archivo de cada uno, un resumen y la lista de secciones.
2. Abrir solo el capítulo necesario en `capitulos/`. Para ir directo a un artículo, tabla o expresión, buscar su número, por ejemplo `### 2.3.7.`, `Tabla 2.3` o `\tag{2.3-18}`.
3. Para símbolos usar `notacion.md`, que los agrupa por capítulo: el mismo símbolo puede cambiar de significado de un capítulo a otro. Para términos, `definiciones.md`.
4. Para ver el procedimiento completo de un edificio, `ejemplo-porticos-2005/INDICE.md` o `ejemplo-tabiques-2005/INDICE.md`. Son de la edición anterior: ver «Ejemplos de aplicación» más abajo.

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
- **Edición:** es la edición **2021**. No mezclarla con la de 2005, que es la de los ejemplos.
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

## Ejemplos de aplicación (edición 2005)

Son los dos ejemplos oficiales, de edificios de 10 pisos. Empezar por el `INDICE.md` de cada uno.

- `ejemplo-porticos-2005/`: pórticos espaciales. Análisis de cargas, fuerzas sísmicas, rigidez, redistribución de momentos, vigas (flexión, sobrerresistencia, anclajes, confinamiento y corte), columnas (ω, R_m, R_v, armadura longitudinal, confinamiento, corte y empalmes) y nudos. No incluye las planillas del anexo para las demás vigas (páginas A 12 a A 142): están en el PDF oficial.
- `ejemplo-tabiques-2005/`: tabiques en voladizo. Análisis de cargas, fuerzas sísmicas, diseño por capacidad, armadura longitudinal en altura, confinamiento, corte y empalmes.

Sirven para seguir el procedimiento; **sus fórmulas son las de la Parte II-2005 y la acción sísmica, la de la Parte I-1991**. No citar sus artículos, coeficientes ni resultados como si fueran de 2021.

### Diferencias del ejemplo de pórticos con el Reglamento vigente

| Tema | Ejemplo (2005) | Reglamento 2021 |
|---|---|---|
| Combinaciones con sismo | 1,2 D + 0,5 L + E_V ± E_H; 0,9 D − E_V ± E_H | 1,0 D ± E + f_1 L + f_2 S, con E = E_H ± E_V, expresiones [1-3] y [1-4] |
| Inercia efectiva de vigas T y L | 0,40 I_g | 0,35 I_g, con el 50 % del ancho de cada ala, art. 2.2.2 |
| Inercia efectiva de columnas | 0,60 I_g las exteriores y 0,80 I_g las interiores | según el esfuerzo axial, de 0,40 a 0,80 I_g, Tabla 2.2 |
| Cuantía mínima de vigas | √f'_c/(4 f_y) | el mayor entre 0,25 √f'_c/f_y y 1,4/f_y; con el ala traccionada, entre 0,40 √f'_c/f_y y 2,2/f_y, expresiones [2.2-14] y [2.2-15.a] |
| v_c en vigas, zona normal | v_b | k_a v_b, donde k_a depende del tamaño del agregado, expresión [2.2-22.b] |
| α_1 en la carga axial máxima de columnas | 0,85 − 0,004 (f'_c − 55), sin tope: da 0,97 con f'_c = 25 MPa | 0,85 si f'_c ≤ 55 MPa, expresión [2.3-17a] |
| v_c en columnas, zona crítica | 4 v_b √(P_u/(A_g f'_c) − 0,10) | 3 k_a v_b (P_u/(f'_c A_g) − 0,10), expresión [2.3-31.a] |
| v_c en columnas, zona normal | (1 + 3 P_u/(A_g f'_c)) v_b | la misma, multiplicada por k_a y con P_u/(f'_c A_g) ≤ 0,30, expresión [2.3-31.b] |
| Corte mínimo en columnas | φ_o V_E | 1,70 V_E, art. 2.3.8.1.3 |
| Separación de estribos por confinamiento, zona crítica | 6 d_b; 1/4 del lado menor | 6 d_b; el mayor entre 1/4 del lado menor y 100 mm, art. 2.3.7.1.1(a) |
| Separación de estribos por confinamiento, zona normal | 10 d_b; 1/3 del lado menor | 10 d_b; el mayor entre 1/3 del lado menor y 150 mm, art. 2.3.7.1 |
| Corte de la columna que se descuenta en el nudo | V_u | V_{col}, expresión [2.4-12] |
| Tope del corte en el nudo | 0,16 f'_c | 0,25 f'_c en pórticos planos y 0,20 f'_c en espaciales, art. 2.4.3 |

En lo que el ejemplo aplica coinciden las dos ediciones: la redistribución de hasta el 30 %, la cuantía máxima de vigas, el momento de columnas M_u = φ_o ω M_E − 0,30 h_b V_u, el factor ω, el corte 1,6 φ_o V_E, A_{te}, A_{sh}, los límites de armadura longitudinal de columnas (0,008 A_g, 18 A_g/f_y y 24 A_g/f_y) y la armadura vertical del nudo (40 %). Verificar el artículo vigente antes de citarlas.

### Diferencias del ejemplo de tabiques con el Reglamento vigente

Donde el ejemplo usa la ductilidad global μ, la edición 2021 usa R o un valor fijo:

| Tema | Ejemplo (2005) | Reglamento 2021 |
|---|---|---|
| Combinaciones con sismo | 1,2 D ± E + f_1 L + f_2 S; 0,9 D ± E | 1,0 D ± E + f_1 L + f_2 S, expresión [1-3] |
| Cuantía vertical mínima | 0,70/f_y | √f'_c/(2,6 f_y) en los extremos y √f'_c/(5,2 f_y) en el resto, art. 3.5.4 |
| Espesor crítico b_{cr} | (μ + 2) k_{cr} (A_r + 2) L_w / (1700 √ξ) | 7 en lugar de (μ + 2), expresión [3-2] |
| Eje neutro que obliga a confinar | 0,30 φ_o^w L_w / μ | 0,05 φ_o^w L_w, expresión [3-13] |
| Longitud a confinar | c − 0,70 c_c ≥ 0,50 c | c, art. 3.5.6.3 |
| Armadura de confinamiento | coeficiente (μ/40 + 0,10) | coeficiente 0,25, expresión [3-15] |
| Corte de diseño | ω_v φ_o^w V_E ≤ μ V_E / φ | suma V_G y el tope es (R/1,5) V_E + V_G, expresión [3-17] |
| v_c en la rótula plástica | 0,60 √(P_u/A_g) | 0,067 √f'_c + P_u/(4 A_g), expresión [3-26] |
| Tope del corte fuera de la rótula | el mayor de tres valores | el menor de los tres, art. 3.6.2(b) |
| Distancia entre empalmes | 2 veces la longitud de empalme | 0,5 l_d entre ejes, art. 3.7.2 |

Los originales tienen errores de cuenta, señalados con «Nota de transcripción». Revisarlas antes de usar un valor.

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
| `ejemplo-porticos-2005/INDICE.md` | Ejemplo resuelto de un edificio con pórticos, edición 2005 |
| `ejemplo-tabiques-2005/INDICE.md` | Ejemplo resuelto de un edificio con tabiques, edición 2005 |
