=== p047U1
$$ I_e = 0{,}40\, I_g \qquad \text{(secciones «T» o «L»)} $$

=== p047U2
$$ I_{e(ext)} = 0{,}60\, I_g \qquad \text{(columnas exteriores)} $$

=== p047U3
$$ I_{e(int)} = 0{,}80\, I_g \qquad \text{(columnas interiores)} $$

=== p048U1
{{IMG}}

*Descripción de la figura:* secciones «T» y «L» de viga con losa: ancho de colaboración b, ancho del alma b_w, espesor de la losa h_s y distancia l_{ny} a la viga adyacente.

| Sección | Ancho b para la resistencia flexional (el menor) | Ancho b para la rigidez (el menor) |
|---|---|---|
| T | b_w + 16 h_s | b_w + 8 h_s |
| T | b_w + l_{ny} | b_w + l_{ny}/2 |
| T | l_x/4 | l_x/8 |
| L | b_w + 6 h_s | b_w + 3 h_s |
| L | b_w + l_{ny}/2 | b_w + l_{ny}/4 |
| L | b_w + l_x/12 | b_w + l_x/24 |

l_x: luz de la viga (según X). l_{ny}: distancia a la viga adyacente. b: ancho de colaboración. b_w: ancho del alma. h_s: espesor de la losa.

Anchos de colaboración calculados, en m. En negrita, el valor adoptado (el menor de los tres):

| Nivel | b_w [m] | d [m] | Sección | l_{ny} = l_x [m] | Rigidez: b_1 | Rigidez: b_2 | Rigidez: b_3 | Resistencia flexional: b_1 | Resistencia flexional: b_2 | Resistencia flexional: b_3 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1º a 4º | 0,40 | 0,80 | L | 4,50 | 0,85 | 1,53 | **0,59** | 1,30 | 2,65 | **0,78** |
| 1º a 4º | 0,40 | 0,80 | L | 6,50 | 0,85 | 2,03 | **0,67** | 1,30 | 3,65 | **0,94** |
| 1º a 4º | 0,40 | 0,80 | T | 4,50 | 1,60 | 2,25 | **0,56** | 2,80 | 4,90 | **1,13** |
| 1º a 4º | 0,40 | 0,80 | T | 6,50 | 1,60 | 3,65 | **0,81** | 2,80 | 6,90 | **1,63** |
| 5º a 7º | 0,35 | 0,70 | L | 4,50 | 0,80 | 1,48 | **0,54** | 1,25 | 2,60 | **0,73** |
| 5º a 7º | 0,35 | 0,70 | L | 6,50 | 0,80 | 1,98 | **0,62** | 1,25 | 3,60 | **0,89** |
| 5º a 7º | 0,35 | 0,70 | T | 4,50 | 1,55 | 2,25 | **0,56** | 2,75 | 4,85 | **1,13** |
| 5º a 7º | 0,35 | 0,70 | T | 6,50 | 1,55 | 3,60 | **0,81** | 2,75 | 4,85 [sic] | **1,63** |
| 8º a 10º | 0,30 | 0,60 | L | 4,50 | 0,75 | 1,43 | **0,49** | 1,20 | 2,55 | **0,68** |
| 8º a 10º | 0,30 | 0,60 | L | 6,50 | 0,75 | 1,93 | **0,57** | 1,20 | 3,55 | **0,84** |
| 8º a 10º | 0,30 | 0,60 | T | 4,50 | 1,50 | 2,25 | **0,56** | 2,70 | 4,80 | **1,13** |
| 8º a 10º | 0,30 | 0,60 | T | 6,50 | 1,50 | 3,55 | **0,81** | 2,70 | 6,80 | **1,63** |

*Nota de transcripción:* en los niveles 5º a 7º, para la sección T con 6,50 m, b_w + l_{ny} = 0,35 + 6,50 = 6,85 m; el original dice 4,85. No influye en el valor adoptado.

=== p049U1
| Nivel | Vigas | Forma | b_w [m] | h_b [m] | b [m] | b/b_w | h_f/h_b | f | I_g [m^4] | I_e [m^4] |
|---|---|---|---|---|---|---|---|---|---|---|
| 1º a 4º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,40 | 0,80 | 0,59 | 1,47 | 0,19 | 1,16 | 0,0198 | **0,0069** |
| 1º a 4º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,40 | 0,80 | 0,67 | 1,68 | 0,19 | 1,23 | 0,0210 | **0,0073** |
| 1º a 4º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,40 | 0,80 | 0,56 | 1,41 | 0,19 | 1,15 | 0,0196 | **0,0069** |
| 1º a 4º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,40 | 0,80 | 0,81 | 2,03 | 0,19 | 1,33 | 0,0227 | **0,0079** |
| 5º a 7º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,35 | 0,70 | 0,54 | 1,54 | 0,21 | 1,20 | 0,0120 | **0,0042** |
| 5º a 7º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,35 | 0,70 | 0,62 | 1,77 | 0,21 | 1,27 | 0,0127 | **0,0044** |
| 5º a 7º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,35 | 0,70 | 0,56 | 1,61 | 0,21 | 1,22 | 0,0122 | **0,0043** |
| 5º a 7º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,35 | 0,70 | 0,81 | 2,32 | 0,21 | 1,42 | 0,0142 | **0,0050** |
| 8º a 10º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,30 | 0,60 | 0,49 | 1,63 | 0,25 | 1,24 | 0,0067 | **0,0023** |
| 8º a 10º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,30 | 0,60 | 0,57 | 1,90 | 0,25 | 1,32 | 0,0071 | **0,0025** |
| 8º a 10º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,30 | 0,60 | 0,56 | 1,88 | 0,25 | 1,32 | 0,0071 | **0,0025** |
| 8º a 10º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,30 | 0,60 | 0,81 | 2,71 | 0,25 | 1,53 | 0,0083 | **0,0029** |

*Nota de transcripción:* los valores de I_e de la tabla corresponden a 0,35 I_g, no a 0,40 I_g como indica el texto.

=== p050U1
| Nivel | Tipo de columna | b_c = h_c [m] | Ubicación | I_g [m^4] | I_e [m^4] |
|---|---|---|---|---|---|
| 1º a 4º | 1 | 0,75 | Exterior | 0,0264 | **0,0158** |
| 1º a 4º | 2 | 0,85 | Interior | 0,0435 | **0,0348** |
| 1º a 4º | 3 | 0,95 | Interior | 0,0679 | **0,0543** |
| 5º a 7º | 1 | 0,70 | Exterior | 0,0200 | **0,0120** |
| 5º a 7º | 2 | 0,80 | Interior | 0,0341 | **0,0273** |
| 5º a 7º | 3 | 0,85 | Interior | 0,0435 | **0,0348** |
| 8º a 10º | 1 | 0,55 | Exterior | 0,0076 | **0,0046** |
| 8º a 10º | 2 | 0,65 | Interior | 0,0149 | **0,0119** |
| 8º a 10º | 3 | 0,70 | Interior | 0,0200 | **0,0160** |

| Tipo | Columnas |
|---|---|
| 1 | 1-2-3-4-5-10-11-16-17-22-23-28-29-34-35-36-37-38 |
| 2 | 6-7-8-9-12-15-18-21-24-27-30-31-32-33 |
| 3 | 13-14-19-20-25-26 |

=== p051U1
{{IMG}}

*Descripción de la figura:* ábaco del coeficiente f (de 1,00 a 3,40) en función de α_b = b/b_w (de 1 a 21), con una curva para cada β_h = 0,10; 0,15; 0,20; 0,25; 0,30; 0,35 y 0,40. Las curvas representan la expresión de f escrita abajo, que permite calcularlo sin leer el gráfico.

$$ I_g = f \left( \dfrac{b_w h^3}{12} \right) $$

$$ f = 1 + (\alpha_b - 1)\beta_h^3 + \dfrac{3(1-\beta_h)^2 \beta_h (\alpha_b - 1)}{1 + \beta_h (\alpha_b - 1)} $$

con α_b = b/b_w y β_h = h_f/h.

**Ejemplo:** determinar el momento de inercia de la viga «T» de la figura «A», con b = 1,40 m; h_f = 0,12 m; h = 0,75 m y b_w = 0,35 m.

$$ \alpha_b = \dfrac{1{,}4}{0{,}35} = 4{,}00 \qquad \beta_h = \dfrac{0{,}12}{0{,}75} = 0{,}16 $$

Interpolando entre las curvas de 0,15 y 0,20 se obtiene f = 1,70; luego:

$$ I_g = 1{,}70 \left[ \dfrac{0{,}35(0{,}75)^3}{12} \right] = 0{,}0209\ m^2 \text{ [sic: m}^4\text{]} $$

=== p052U1
$$ 1{,}20 D \pm 1{,}00 E + f_1 L + f_2 S $$

=== p052U2
$$ E = E_H \pm E_V $$

=== p052U3
$$ E_V = 0{,}20\, b\, D\, \gamma_d $$

=== p053U1
**ESTADO III: Sismo horizontal** E_H: s/X – X

=== p053U2
**ESTADO IV: Sismo horizontal** E_H: s/Y – Y

=== p053U3
**ESTADO V: Sismo vertical** E_V ↓

=== p053U4
$$ \text{3)}\quad 1{,}20 D + 0{,}50 L + E_V $$

=== p053U5
$$ \text{4)}\quad 0{,}90 D - E_V $$

=== p053U6
$$ \text{5)}\quad 1{,}20 D + 0{,}50 L + E_V + \overrightarrow{E}_H $$

=== p053U7
$$ \text{6)}\quad 1{,}20 D + 0{,}50 L - E_V + \overrightarrow{E}_H $$

=== p053U8
$$ \text{7)}\quad 0{,}90 D + E_V + \overrightarrow{E}_H $$

=== p053U9
$$ \text{8)}\quad 0{,}90 D - E_V + \overrightarrow{E}_H $$

=== p053U10
$$ \text{9)}\quad 1{,}20 D + 0{,}50 L + E_V - \overrightarrow{E}_H $$

=== p053U11
$$ \text{10)}\quad 1{,}20 D + 0{,}50 L - E_V - \overrightarrow{E}_H $$

=== p053U12
$$ \text{11)}\quad 0{,}90 D + E_V - \overrightarrow{E}_H $$

=== p053U13
$$ \text{12)}\quad 0{,}90 D - E_V - \overrightarrow{E}_H $$

=== p054U1
$$ \text{(1)}\quad 1{,}20 D + 0{,}50 L + E_V + \overrightarrow{E}_H $$

=== p054U2
$$ \text{(2)}\quad 0{,}90 D - E_V + \overrightarrow{E}_H $$

=== p054U3
$$ \text{(3)}\quad 1{,}20 D + 0{,}50 L + E_V - \overrightarrow{E}_H $$

=== p054U4
$$ \text{(4)}\quad 0{,}90 D - E_V - \overrightarrow{E}_H $$

=== p055U1
{{IMG}}

*Descripción de la figura:* planta del edificio con los dos pórticos analizados marcados: el X1 (vigas V1 a V3, según X) y el Y4 (según Y). Al lado, «Detalle 1»: perspectiva del encuentro de ambos pórticos con los elementos a diseñar: vigas V101 a V103 y V148 a V153 del nivel 1, V501 y V548 del nivel 5, V1001 y V1048 del nivel 10, y columnas C3, C403 y C903.

=== p056U1
{{IMG}}

*Descripción de la figura:* denominación de los elementos. Pórtico Y4: columnas C3, C8, C14, C20, C26, C32 y C37 en el piso 1, con 100 más por cada piso; vigas V48 a V53 en la base, V148 a V153 en el nivel 1 y así hasta V1048 a V1053 en el nivel 10. Pórtico X1: columnas C1 a C4 en el piso 1, con 100 más por cada piso; vigas V1 a V3 en la base, V101 a V103 en el nivel 1 y así hasta V1001 a V1003 en el nivel 10. Los elementos a diseñar están resaltados.

=== p057U1
{{IMG}}

*Descripción de la figura:* diagrama de momentos y cortes de las vigas de medio pórtico Y4 (es simétrico respecto de la columna 20), con el sismo desde la izquierda. Los momentos del extremo izquierdo de cada viga son positivos (tracción abajo) y los del derecho, negativos. En la tabla, los valores absolutos: M en kNm y V en kN.

| Nivel | Viga 3–8: M izq. | Viga 3–8: M der. | Viga 3–8: V | Viga 8–14: M izq. | Viga 8–14: M der. | Viga 8–14: V | Viga 14–20: M izq. | Viga 14–20: M der. | Viga 14–20: V |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 29,4 | 29,3 | 13,0 | 44,1 | 44,1 | 19,6 | 44,5 | 44,1 | 13,6 |
| 9 | 67,6 | 68,5 | 30,2 | 85,4 | 86,7 | 38,2 | 75,3 | 75,5 | 23,2 |
| 8 | 107,4 | 109,5 | 48,2 | 128,9 | 131,4 | 57,8 | 107,1 | 107,6 | 33,0 |
| 7 | 212,0 | 214,0 | 94,7 | 244,6 | 248,8 | 109,6 | 199,2 | 200,1 | 61,4 |
| 6 | 249,2 | 250,1 | 111,0 | 277,8 | 281,0 | 124,2 | 219,5 | 220,2 | 67,6 |
| 5 | 273,0 | 274,4 | 121,6 | 301,5 | 304,9 | 134,8 | 234,6 | 235,5 | 72,3 |
| 4 | 401,7 | 403,4 | 178,9 | 446,8 | 456,1 | 200,6 | 352,6 | 354,3 | 108,8 |
| 3 | 423,2 | 424,5 | 188,4 | 463,8 | 474,4 | 208,5 | 361,2 | 362,6 | 111,4 |
| 2 | 448,9 | 450,6 | 199,9 | 485,0 | 496,4 | 218,1 | 371,7 | 373,4 | 114,6 |
| 1 | 467,8 | 470,5 | 208,5 | 498,8 | 510,7 | 224,3 | 375,2 | 376,9 | 115,7 |
| 0 | 535,6 | 539,2 | 238,8 | 617,2 | 701,4 | 293,0 | 571,0 | 583,8 | 177,7 |

=== p057U2
$$ \text{(Sismo izquierda: }\overrightarrow{E}_H\text{)} $$

=== p058U2
$$ \text{(Sismo izquierda: }\overrightarrow{E}_H\text{)} $$

=== p059U2
$$ \text{(Sismo izquierda: }\overrightarrow{E}_H\text{)} $$

=== p058U1
{{IMG}}

*Descripción de la figura:* diagrama de momentos y cortes de las columnas de medio pórtico Y4 (es simétrico respecto de la columna 20), con el sismo desde la izquierda. En la tabla, los valores absolutos de cada piso: momentos en el extremo superior y en el inferior, en kNm, y corte V, en kN.

| Piso | Columna 3: M sup. | Columna 3: V | Columna 3: M inf. | Columna 8: M sup. | Columna 8: V | Columna 8: M inf. | Columna 14: M sup. | Columna 14: V | Columna 14: M inf. | Columna 20: M sup. | Columna 20: V | Columna 20: M inf. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 54,3 | 24,8 | 20,2 | 153,3 | 64,4 | 40,0 | 169,6 | 66,5 | 29,8 | 177,7 | 69,2 | 29,9 |
| 9 | 104,1 | 57,7 | 69,0 | 242,1 | 128,2 | 142,5 | 279,1 | 137,2 | 132,5 | 273,1 | 132,0 | 123,0 |
| 8 | 128,2 | 80,6 | 113,7 | 293,1 | 185,2 | 262,4 | 321,8 | 201,2 | 281,8 | 308,2 | 191,6 | 266,6 |
| 7 | 201,0 | 113,9 | 152,1 | 416,1 | 235,8 | 314,9 | 401,8 | 221,3 | 284,2 | 367,7 | 200,2 | 252,9 |
| 6 | 217,6 | 131,7 | 190,7 | 466,2 | 279,4 | 399,8 | 479,2 | 281,0 | 391,8 | 445,2 | 258,1 | 354,9 |
| 5 | 214,2 | 150,0 | 250,7 | 452,0 | 319,3 | 537,7 | 430,8 | 304,0 | 511,7 | 391,4 | 277,8 | 469,9 |
| 4 | 271,9 | 165,7 | 258,2 | 565,8 | 345,2 | 538,9 | 562,5 | 334,4 | 507,6 | 497,5 | 295,4 | 447,8 |
| 3 | 292,1 | 178,0 | 277,6 | 613,8 | 372,9 | 579,4 | 602,2 | 356,7 | 539,2 | 542,1 | 317,7 | 474,4 |
| 2 | 306,2 | 190,4 | 303,0 | 634,1 | 391,8 | 619,5 | 613,4 | 374,2 | 584,1 | 544,5 | 331,0 | 514,6 |
| 1 | 304,5 | 186,8 | 536,3 | 637,2 | 398,4 | 1155,5 | 591,7 | 415,8 | 1279,6 | 513,4 | 375,0 | 1173,9 |

=== p059U1
{{IMG}}

*Descripción de la figura:* diagramas de momentos y cortes de las vigas (izquierda) y las columnas (derecha) de medio pórtico X1, que es simétrico, con el sismo desde la izquierda. En las tablas, los valores absolutos: M en kNm y V en kN.

**Vigas**

| Nivel | Viga 1–2: M izq. | Viga 1–2: M der. | Viga 1–2: V | Viga central: M | Viga central: V |
|---|---|---|---|---|---|
| 10 | 32,1 | 24,3 | 12,5 | 46,8 | 14,4 |
| 9 | 75,8 | 70,1 | 32,4 | 80,0 | 24,6 |
| 8 | 123,7 | 114,2 | 52,9 | 107,5 | 33,1 |
| 7 | 245,6 | 230,0 | 105,7 | 210,6 | 64,8 |
| 6 | 290,6 | 279,2 | 126,6 | 245,3 | 75,5 |
| 5 | 320,6 | 307,8 | 139,6 | 260,3 | 80,1 |
| 4 | 469,9 | 444,8 | 203,3 | 373,5 | 114,9 |
| 3 | 498,3 | 476,7 | 216,7 | 386,1 | 118,8 |
| 2 | 530,2 | 508,1 | 230,7 | 391,7 | 120,5 |
| 1 | 557,5 | 531,9 | 242,1 | 385,5 | 118,6 |
| 0 | 611,9 | 516,4 | 250,7 | 310,7 | 95,6 |

**Columnas**

| Piso | Columna 1: M sup. | Columna 1: V | Columna 1: M inf. | Columna 2: M sup. | Columna 2: V | Columna 2: M inf. |
|---|---|---|---|---|---|---|
| 10 | 45,9 | 16,8 | 4,6 | 109,2 | 56,8 | 61,3 |
| 9 | 101,1 | 50,2 | 49,6 | 163,3 | 95,6 | 123,5 |
| 8 | 122,3 | 78,6 | 113,4 | 205,4 | 133,0 | 193,6 |
| 7 | 186,3 | 103,0 | 133,1 | 362,3 | 210,9 | 291,5 |
| 6 | 220,7 | 130,0 | 182,4 | 369,1 | 227,7 | 336,7 |
| 5 | 207,7 | 150,7 | 259,6 | 377,9 | 263,0 | 440,0 |
| 4 | 274,9 | 167,3 | 260,4 | 505,6 | 307,9 | 479,8 |
| 3 | 305,8 | 185,3 | 287,2 | 516,9 | 317,8 | 500,0 |
| 2 | 314,9 | 192,9 | 302,3 | 538,3 | 336,1 | 537,2 |
| 1 | 330,5 | 210,0 | 614,6 | 519,9 | 296,9 | 816,2 |

=== p060U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(1): Nivel 1 – Pórtico X1**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V101 | −22,6 | 9,8 | −15,5 |
| D (cargas permanentes) | V102 | −41,1 | 23,2 | −41,1 |
| D (cargas permanentes) | V103 | −15,5 | 9,8 | −31,6 [sic] |
| L (sobrecargas) | V101 | −6,7 | 3,4 | −5,4 |
| L (sobrecargas) | V102 | −15,4 | 9,6 | −15,4 |
| L (sobrecargas) | V103 | −5,4 | 3,4 | −6,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V101 | 557,5 | – | −531,9 |
| E⃗_H (sismo horizontal desde la izquierda) | V102 | −385,5 [sic] | – | −385,5 |
| E⃗_H (sismo horizontal desde la izquierda) | V103 | −531,9 [sic] | – | −557,5 |
| E_V ↓ (sismo vertical) | V101 | −4,8 | 2,1 | −3,3 |
| E_V ↓ (sismo vertical) | V102 | −8,6 | 4,9 | −8,6 |
| E_V ↓ (sismo vertical) | V103 | −3,3 | 2,1 | −4,8 |

*Nota de transcripción:* en la viga V103, el momento de D en el extremo derecho debería ser −22,6, por simetría con la V101: −31,6 es el valor de 1,4 D. Los momentos de E⃗_H en el extremo izquierdo de V102 y V103 están dibujados como positivos, pero escritos con signo menos.

=== p061U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(2): Nivel 1 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V101 | −31,6 | 13,8 | −21,7 |
| 1,4 D | V102 | −57,5 | 32,6 | −57,5 |
| 1,4 D | V103 | −21,7 | 13,8 | −31,6 |
| 1,2 D + 1,6 L | V101 | −37,8 | 17,3 | −27,3 |
| 1,2 D + 1,6 L | V102 | −73,9 | 43,3 | −73,9 |
| 1,2 D + 1,6 L | V103 | −27,3 | 17,3 | −37,8 |
| 1,2 D + 0,5 L + E_V | V101 | −35,2 | 15,6 | −24,5 |
| 1,2 D + 0,5 L + E_V | V102 | −65,6 | 37,6 | −65,6 |
| 1,2 D + 0,5 L + E_V | V103 | −24,5 | 15,6 | −35,2 |
| 0,9 D − E_V | V101 | −15,6 | 6,8 | −10,7 |
| 0,9 D − E_V | V102 | −28,3 | 16,1 | −28,3 |
| 0,9 D − E_V | V103 | −10,7 | 6,8 | −15,6 |

=== p062U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(3): Nivel 1 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V101 | 522,3 | −556,4 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V102 | 319,9 | −451,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V103 | 507,3 | −597,7 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V101 | 531,8 | −549,9 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V102 | 337,2 | −433,9 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V103 | 513,8 | −583,3 |
| 0,9 D + E⃗_H + E_V | V101 | 532,5 | −549,0 |
| 0,9 D + E⃗_H + E_V | V102 | 339,9 | −431,1 |
| 0,9 D + E⃗_H + E_V | V103 | 514,7 | −582,6 |
| 0,9 D + E⃗_H − E_V | V101 | 541,9 | −542,5 |
| 0,9 D + E⃗_H − E_V | V102 | 357,2 | −413,9 |
| 0,9 D + E⃗_H − E_V | V103 | 521,2 | −573,1 |

*Nota de transcripción:* en el extremo derecho de V103, para 1,2 D + 0,5 L + E⃗_H + E_V, el original dice −597,7; con los estados puros resulta −592,8.

=== p063U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(1): Nivel 5 – Pórtico X1**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V501 | −27,9 | 8,2 | −3,6 |
| D (cargas permanentes) | V502 | −34,6 | 19,6 | −34,6 |
| D (cargas permanentes) | V503 | −3,6 | 8,2 | −27,9 |
| L (sobrecargas) | V501 | −9,4 | 3,5 | −2,6 |
| L (sobrecargas) | V502 | −15,5 | 9,5 | −15,5 |
| L (sobrecargas) | V503 | −2,6 | 3,5 | −9,4 |
| E⃗_H (sismo horizontal desde la izquierda) | V501 | 320,6 | – | −307,8 |
| E⃗_H (sismo horizontal desde la izquierda) | V502 | −260,3 [sic] | – | −260,3 |
| E⃗_H (sismo horizontal desde la izquierda) | V503 | −307,8 [sic] | – | −320,6 |
| E_V ↓ (sismo vertical) | V501 | −5,9 | 1,7 | −0,7 |
| E_V ↓ (sismo vertical) | V502 | −7,3 | 4,1 | −7,3 |
| E_V ↓ (sismo vertical) | V503 | −0,7 | 1,7 | −5,9 |

*Nota de transcripción:* los momentos de E⃗_H en el extremo izquierdo de V502 y V503 están dibujados como positivos, pero escritos con signo menos.

=== p064U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(2): Nivel 5 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V501 | −39,1 | 11,5 | −5,0 |
| 1,4 D | V502 | −48,5 | 27,4 | −48,5 |
| 1,4 D | V503 | −5,0 | 11,5 | −39,1 |
| 1,2 D + 1,6 L | V501 | −48,6 | 15,5 | −8,5 |
| 1,2 D + 1,6 L | V502 | −66,3 | 38,6 | −66,3 |
| 1,2 D + 1,6 L | V503 | −8,5 | 15,5 | −48,6 |
| 1,2 D + 0,5 L + E_V | V501 | −44,1 | 13,4 | −6,3 |
| 1,2 D + 0,5 L + E_V | V502 | −56,6 | 32,3 | −56,6 |
| 1,2 D + 0,5 L + E_V | V503 | −6,3 | 13,4 | −44,1 |
| 0,9 D − E_V | V501 | −19,2 | 5,7 | −2,5 |
| 0,9 D − E_V | V502 | −23,9 | 13,5 | −23,9 |
| 0,9 D − E_V | V503 | −2,5 | 5,7 | −19,2 |

=== p065U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(3): Nivel 5 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V501 | 276,5 | −314,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V502 | 203,7 | −316,9 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V503 | 301,43 | −364,7 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V501 | 288,3 | −312,6 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V502 | 218,3 | −302,3 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V503 | 302,9 | −352,9 |
| 0,9 D + E⃗_H + E_V | V501 | 289,6 | −311,8 |
| 0,9 D + E⃗_H + E_V | V502 | 221,9 | −298,7 |
| 0,9 D + E⃗_H + E_V | V503 | 303,8 | −351,6 |
| 0,9 D + E⃗_H − E_V | V501 | 301,3 | −310,2 |
| 0,9 D + E⃗_H − E_V | V502 | 236,4 | −284,2 |
| 0,9 D + E⃗_H − E_V | V503 | 305,3 | −339,9 |

=== p066U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(1): Nivel 10 – Pórtico X1**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V1001 | −17,5 | 7,1 | −9,0 |
| D (cargas permanentes) | V1002 | −28,5 | 18,1 | −28,5 |
| D (cargas permanentes) | V1003 | −9,0 | 7,1 | −17,5 |
| L (sobrecargas) | V1001 | −6,6 | 3,4 | −5,6 |
| L (sobrecargas) | V1002 | −15,0 | 10,0 | −15,0 |
| L (sobrecargas) | V1003 | −5,6 | 3,4 | −6,6 |
| E⃗_H (sismo horizontal desde la izquierda) | V1001 | 32,1 | – | −24,3 |
| E⃗_H (sismo horizontal desde la izquierda) | V1002 | −46,8 [sic] | – | −46,8 |
| E⃗_H (sismo horizontal desde la izquierda) | V1003 | −24,3 [sic] | – | −32,1 |
| E_V ↓ (sismo vertical) | V1001 | −3,7 | 1,5 | −1,9 |
| E_V ↓ (sismo vertical) | V1002 | −6,0 | 3,8 | −6,0 |
| E_V ↓ (sismo vertical) | V1003 | −1,9 | 1,5 | −3,7 |

*Nota de transcripción:* los momentos de E⃗_H en el extremo izquierdo de V1002 y V1003 están dibujados como positivos, pero escritos con signo menos.

=== p067U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(2): Nivel 10 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V1001 | −24,5 | 9,9 | −12,7 |
| 1,4 D | V1002 | −39,9 | 25,3 | −39,9 |
| 1,4 D | V1003 | −12,7 | 9,9 | −24,5 |
| 1,2 D + 1,6 L | V1001 | −31,6 | 13,9 | −19,8 |
| 1,2 D + 1,6 L | V1002 | −58,2 | 37,7 | −58,2 |
| 1,2 D + 1,6 L | V1003 | −19,8 | 13,9 | −31,6 |
| 1,2 D + 0,5 L + E_V | V1001 | −28,0 | 11,7 | −15,6 |
| 1,2 D + 0,5 L + E_V | V1002 | −47,7 | 30,5 | −47,7 |
| 1,2 D + 0,5 L + E_V | V1003 | −15,6 | 11,7 | −28,0 |
| 0,9 D − E_V | V1001 | −12,1 | 4,9 | −6,2 |
| 0,9 D − E_V | V1002 | −19,7 | 12,5 | −19,7 |
| 0,9 D − E_V | V1003 | −6,2 | 4,9 | −12,1 |

=== p068U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(3): Nivel 10 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V1001 | 4,2 | −39,9 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1002 | −0,9 | −94,4 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1003 | 8,8 | −60,1 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1001 | 11,5 | −36,1 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1002 | 11,0 | −82,5 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1003 | 12,6 | −52,8 |
| 0,9 D + E⃗_H + E_V | V1001 | 12,7 | −34,4 |
| 0,9 D + E⃗_H + E_V | V1002 | 15,1 | −78,4 |
| 0,9 D + E⃗_H + E_V | V1003 | 14,3 | −51,6 |
| 0,9 D + E⃗_H − E_V | V1001 | 20,1 | −30,6 |
| 0,9 D + E⃗_H − E_V | V1002 | 27,1 | −66,4 |
| 0,9 D + E⃗_H − E_V | V1003 | 18,1 | −44,2 |

=== p069U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(1): Nivel 1 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V148 | −25,1 | 13,3 | −19,9 |
| D (cargas permanentes) | V149 | −22,2 | 12,3 | −24,9 |
| D (cargas permanentes) | V150 | −56,6 | 30,4 | −54,5 |
| D (cargas permanentes) | V151 | −54,5 | 30,4 | −56,6 |
| D (cargas permanentes) | V152 | −24,9 | 12,3 | −22,2 |
| D (cargas permanentes) | V153 | −19,9 | 13,3 | −25,1 |
| L (sobrecargas) | V148 | −12,2 | 7,4 | −10,6 |
| L (sobrecargas) | V149 | −11,6 | 7,0 | −12,6 |
| L (sobrecargas) | V150 | −33,7 | 19,9 | −33,5 |
| L (sobrecargas) | V151 | −33,5 | 19,9 | −33,7 |
| L (sobrecargas) | V152 | −12,6 | 7,0 | −11,6 |
| L (sobrecargas) | V153 | −10,6 | 7,4 | −12,2 |
| E⃗_H (sismo horizontal desde la izquierda) | V148 | 467,8 | – | −470,5 |
| E⃗_H (sismo horizontal desde la izquierda) | V149 | 498,8 | – | −510,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V150 | 375,1 | – | −376,9 |
| E⃗_H (sismo horizontal desde la izquierda) | V151 | 376,8 | – | −375,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V152 | 510,6 | – | −498,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V153 | 470,4 | – | −467,7 |
| E_V ↓ (sismo vertical) | V148 | −5,3 | 2,8 | −4,2 |
| E_V ↓ (sismo vertical) | V149 | −4,7 | 2,6 | −5,2 |
| E_V ↓ (sismo vertical) | V150 | −11,9 | 6,4 | −11,5 |
| E_V ↓ (sismo vertical) | V151 | −11,5 | 6,4 | −11,9 |
| E_V ↓ (sismo vertical) | V152 | −5,2 | 2,6 | −4,7 |
| E_V ↓ (sismo vertical) | V153 | −4,2 | 2,8 | −5,3 |

=== p070U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(2): Nivel 1 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V148 | −35,1 | 18,7 | −27,9 |
| 1,4 D | V149 | −31,0 | 17,2 | −34,9 |
| 1,4 D | V150 | −79,2 | 42,6 | −76,3 |
| 1,4 D | V151 | −76,3 | 42,6 | −79,2 |
| 1,4 D | V152 | −34,9 | 17,2 | −31,0 |
| 1,4 D | V153 | −27,9 | 18,7 | −35,1 |
| 1,2 D + 1,6 L | V148 | −49,7 | 28,1 | −40,8 |
| 1,2 D + 1,6 L | V149 | −45,1 | 25,8 | −50,1 |
| 1,2 D + 1,6 L | V150 | −121,8 | 68,4 | −119,1 |
| 1,2 D + 1,6 L | V151 | −119,1 | 68,4 | −121,8 |
| 1,2 D + 1,6 L | V152 | −50,1 | 25,8 | −45,1 |
| 1,2 D + 1,6 L | V153 | −40,8 | 28,1 | −49,7 |
| 1,2 D + 0,5 L + E_V | V148 | −41,5 | 22,6 | −33,4 |
| 1,2 D + 0,5 L + E_V | V149 | −37,0 | 20,8 | −41,5 |
| 1,2 D + 0,5 L + E_V | V150 | −96,6 | 52,8 | −93,6 |
| 1,2 D + 0,5 L + E_V | V151 | −93,6 | 52,8 | −96,6 |
| 1,2 D + 0,5 L + E_V | V152 | −41,5 | 20,8 | −37,0 |
| 1,2 D + 0,5 L + E_V | V153 | −33,4 | 22,6 | −41,5 |
| 0,9 D − E_V | V148 | −17,3 | 9,2 | −13,7 |
| 0,9 D − E_V | V149 | −15,3 | 8,5 | −17,2 |
| 0,9 D − E_V | V150 | −39,0 | 21,0 | −37,6 |
| 0,9 D − E_V | V151 | −37,6 | 21,0 | −39,0 |
| 0,9 D − E_V | V152 | −17,2 | 8,5 | −15,3 |
| 0,9 D − E_V | V153 | −13,7 | 9,2 | −17,3 |

=== p071U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(3): Nivel 1 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V148 | 426,3 | −503,9 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V149 | 461,7 | −552,2 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V150 | 278,5 | −470,5 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V151 | 283,2 | −471,7 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V152 | 469,2 | −535,7 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V153 | 437,1 | −509,2 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V148 | 436,8 | −495,5 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V149 | 471,0 | −541,7 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V150 | 302,3 | −447,6 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V151 | 306,1 | −448,0 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V152 | 479,7 | −526,4 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V153 | 445,4 | −498,7 |
| 0,9 D + E⃗_H + E_V | V148 | 439,9 | −492,6 |
| 0,9 D + E⃗_H + E_V | V149 | 474,2 | −538,4 |
| 0,9 D + E⃗_H + E_V | V150 | 312,3 | −437,4 |
| 0,9 D + E⃗_H + E_V | V151 | 316,3 | −437,9 |
| 0,9 D + E⃗_H + E_V | V152 | 483,0 | −523,3 |
| 0,9 D + E⃗_H + E_V | V153 | 448,3 | −495,6 |
| 0,9 D + E⃗_H − E_V | V148 | 450,4 | −484,2 |
| 0,9 D + E⃗_H − E_V | V149 | 483,5 | −527,9 |
| 0,9 D + E⃗_H − E_V | V150 | 336,1 | −414,5 |
| 0,9 D + E⃗_H − E_V | V151 | 339,2 | −414,1 |
| 0,9 D + E⃗_H − E_V | V152 | 493,4 | −514,0 |
| 0,9 D + E⃗_H − E_V | V153 | 456,7 | −485,0 |

=== p072U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(1): Nivel 5 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V548 | −25,1 | 13,3 | −19,9 |
| D (cargas permanentes) | V549 | −22,2 | 12,3 | −24,9 |
| D (cargas permanentes) | V550 | −56,6 | 30,4 | −54,5 |
| D (cargas permanentes) | V551 | −54,5 | 30,4 | −56,6 |
| D (cargas permanentes) | V552 | −24,9 | 12,3 | −22,2 |
| D (cargas permanentes) | V553 | −19,9 | 13,3 | −25,1 |
| L (sobrecargas) | V548 | −12,2 | 7,4 | −10,6 |
| L (sobrecargas) | V549 | −11,6 | 7,0 | −12,6 |
| L (sobrecargas) | V550 | −33,7 | 19,9 | −33,5 |
| L (sobrecargas) | V551 | −33,5 | 19,9 | −33,7 |
| L (sobrecargas) | V552 | −12,6 | 7,0 | −11,6 |
| L (sobrecargas) | V553 | −10,6 | 7,4 | −12,2 |
| E⃗_H (sismo horizontal desde la izquierda) | V548 | 467,8 | – | −470,5 |
| E⃗_H (sismo horizontal desde la izquierda) | V549 | 498,8 | – | −510,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V550 | 375,1 | – | −376,9 |
| E⃗_H (sismo horizontal desde la izquierda) | V551 | 376,8 | – | −375,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V552 | 510,6 | – | −498,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V553 | 470,4 | – | −467,7 |
| E_V ↓ (sismo vertical) | V548 | −5,3 | 2,8 | −4,2 |
| E_V ↓ (sismo vertical) | V549 | −4,7 | 2,6 | −5,2 |
| E_V ↓ (sismo vertical) | V550 | −11,9 | 6,4 | −11,5 |
| E_V ↓ (sismo vertical) | V551 | −11,5 | 6,4 | −11,9 |
| E_V ↓ (sismo vertical) | V552 | −5,2 | 2,6 | −4,7 |
| E_V ↓ (sismo vertical) | V553 | −4,2 | 2,8 | −5,3 |

*Nota de transcripción:* los cuatro diagramas repiten los valores del nivel 1. No son los que se usaron en las combinaciones con sismo del nivel 5; para E⃗_H, los valores del nivel 5 están en la Fig. 10.

=== p073U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(2): Nivel 5 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V548 | −35,1 | 18,7 | −27,9 |
| 1,4 D | V549 | −31,0 | 17,2 | −34,9 |
| 1,4 D | V550 | −79,2 | 42,6 | −76,3 |
| 1,4 D | V551 | −76,3 | 42,6 | −79,2 |
| 1,4 D | V552 | −34,9 | 17,2 | 31,0 [sic] |
| 1,4 D | V553 | −27,9 | 18,7 | −35,1 |
| 1,2 D + 1,6 L | V548 | −49,7 | 28,1 | −40,8 |
| 1,2 D + 1,6 L | V549 | −45,1 | 25,8 | −50,1 |
| 1,2 D + 1,6 L | V550 | −121,8 | 68,4 | −119,1 |
| 1,2 D + 1,6 L | V551 | −119,1 | 68,4 | −121,8 |
| 1,2 D + 1,6 L | V552 | −50,1 | 25,8 | −45,1 |
| 1,2 D + 1,6 L | V553 | −40,8 | 28,1 | −49,7 |
| 1,2 D + 0,5 L + E_V | V548 | −41,5 | 22,6 | −33,4 |
| 1,2 D + 0,5 L + E_V | V549 | −37,0 | 20,8 | −41,5 |
| 1,2 D + 0,5 L + E_V | V550 | −96,6 | 52,8 | −93,6 |
| 1,2 D + 0,5 L + E_V | V551 | −93,6 | 52,8 | −96,6 |
| 1,2 D + 0,5 L + E_V | V552 | −41,5 | 20,8 | −37,0 |
| 1,2 D + 0,5 L + E_V | V553 | −33,4 | 22,6 | −41,5 |
| 0,9 D − E_V | V548 | −19,8 | 8,2 | −8,3 |
| 0,9 D − E_V | V549 | −14,2 | 7,7 | −14,8 |
| 0,9 D − E_V | V550 | −36,8 | 19,2 | −32,9 |
| 0,9 D − E_V | V551 | −32,9 | 19,2 | −36,8 |
| 0,9 D − E_V | V552 | −14,8 | 7,7 | −14,2 |
| 0,9 D − E_V | V553 | −8,3 | 8,2 | −19,8 |

*Nota de transcripción:* los estados 1,4 D; 1,2 D + 1,6 L y 1,2 D + 0,5 L + E_V repiten los valores del nivel 1; el estado 0,9 D − E_V tiene valores propios. En el extremo derecho de V552, para 1,4 D, falta el signo menos.

=== p074U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(3): Nivel 5 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V548 | 225,1 | −295,4 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V549 | 266,5 | −341,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V550 | 142,0 | −319,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V551 | 151,9 | −327,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V552 | 268,7 | −336,5 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V553 | 253,3 | −320,8 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V548 | 237,1 | −290,4 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V549 | 275,0 | −332,0 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V550 | 164,4 | −299,1 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V551 | 171,9 | −304,7 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V552 | 277,7 | −327,8 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V553 | 258,4 | −308,8 |
| 0,9 D + E⃗_H + E_V | V548 | 241,2 | −287,7 |
| 0,9 D + E⃗_H + E_V | V549 | 278,7 | −328,7 |
| 0,9 D + E⃗_H + E_V | V550 | 175,3 | −288,4 |
| 0,9 D + E⃗_H + E_V | V551 | 182,6 | −293,8 |
| 0,9 D + E⃗_H + E_V | V552 | 281,0 | −324,2 |
| 0,9 D + E⃗_H + E_V | V553 | 261,0 | −304,8 |
| 0,9 D + E⃗_H − E_V | V548 | 253,2 | −282,7 |
| 0,9 D + E⃗_H − E_V | V549 | 287,3 | −319,7 |
| 0,9 D + E⃗_H − E_V | V550 | 197,8 | −268,4 |
| 0,9 D + E⃗_H − E_V | V551 | 202,6 | −271,4 |
| 0,9 D + E⃗_H − E_V | V552 | 290,0 | −315,6 |
| 0,9 D + E⃗_H − E_V | V553 | 266,1 | −292,7 |

=== p075U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(1): Nivel 10 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V1048 | −19,9 | 11,5 | −14,2 |
| D (cargas permanentes) | V1049 | −17,5 | 9,7 | −20,2 |
| D (cargas permanentes) | V1050 | −46,6 | 25,6 | −43,7 |
| D (cargas permanentes) | V1051 | −43,7 | 25,6 | −46,6 |
| D (cargas permanentes) | V1052 | −20,2 | 9,7 | −17,5 |
| D (cargas permanentes) | V1053 | −14,2 | 11,5 | −19,9 |
| L (sobrecargas) | V1048 | −11,8 | 7,9 | −10,4 |
| L (sobrecargas) | V1049 | −11,6 | 6,7 | −13,0 |
| L (sobrecargas) | V1050 | −33,5 | 20,1 | −33,4 |
| L (sobrecargas) | V1051 | −33,4 | 20,1 | −33,5 |
| L (sobrecargas) | V1052 | −13,0 | 6,7 | −11,6 |
| L (sobrecargas) | V1053 | −10,4 | 7,9 | −11,8 |
| E⃗_H (sismo horizontal desde la izquierda) | V1048 | 29,4 | – | −29,3 |
| E⃗_H (sismo horizontal desde la izquierda) | V1049 | 44,1 | – | −44,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V1050 | 44,5 | – | −44,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V1051 | 44,1 | – | −44,5 |
| E⃗_H (sismo horizontal desde la izquierda) | V1052 | 44,1 | – | −44,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V1053 | 29,3 | – | −29,4 |
| E_V ↓ (sismo vertical) | V1048 | −4,2 | 2,4 | −3,0 |
| E_V ↓ (sismo vertical) | V1049 | −3,7 | 2,0 | −4,2 |
| E_V ↓ (sismo vertical) | V1050 | −9,8 | 5,4 | −9,2 |
| E_V ↓ (sismo vertical) | V1051 | −9,2 | 5,4 | −9,8 |
| E_V ↓ (sismo vertical) | V1052 | −4,2 | 2,0 | −3,7 |
| E_V ↓ (sismo vertical) | V1053 | −3,0 | 2,4 | −4,2 |

=== p076U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(2): Nivel 10 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V1048 | −27,9 | 16,1 | −19,9 |
| 1,4 D | V1049 | −24,5 | 13,6 | −28,3 |
| 1,4 D | V1050 | −65,2 | 35,8 | −61,2 |
| 1,4 D | V1051 | −61,2 | 35,8 | −65,2 |
| 1,4 D | V1052 | −28,3 | 13,6 | −24,5 |
| 1,4 D | V1053 | −19,9 | 16,1 | −27,9 |
| 1,2 D + 1,6 L | V1048 | −42,7 | 26,5 | −33,6 |
| 1,2 D + 1,6 L | V1049 | −39,5 | 22,4 | −45,1 |
| 1,2 D + 1,6 L | V1050 | −109,6 | 62,9 | −105,9 |
| 1,2 D + 1,6 L | V1051 | −105,9 | 62,9 | −109,6 |
| 1,2 D + 1,6 L | V1052 | −45,1 | 22,4 | −39,5 |
| 1,2 D + 1,6 L | V1053 | −33,6 | 26,5 | −42,7 |
| 1,2 D + 0,5 L + E_V | V1048 | −34,0 | 20,2 | −25,2 |
| 1,2 D + 0,5 L + E_V | V1049 | −30,5 | 17,0 | −35,0 |
| 1,2 D + 0,5 L + E_V | V1050 | −82,5 | 46,1 | −78,3 |
| 1,2 D + 0,5 L + E_V | V1051 | −78,3 | 46,1 | −82,5 |
| 1,2 D + 0,5 L + E_V | V1052 | −35,0 | 17,0 | −30,5 |
| 1,2 D + 0,5 L + E_V | V1053 | −25,2 | 20,2 | −34,0 |
| 0,9 D − E_V | V1048 | −13,7 | 7,9 | −9,8 |
| 0,9 D − E_V | V1049 | −12,1 | 6,7 | −13,9 |
| 0,9 D − E_V | V1050 | −32,1 | 17,7 | −30,2 |
| 0,9 D − E_V | V1051 | −30,2 | 17,7 | −32,1 |
| 0,9 D − E_V | V1052 | −3,9 [sic] | 6,7 | −12,1 |
| 0,9 D − E_V | V1053 | −9,8 | 7,9 | −13,7 |

*Nota de transcripción:* en el extremo izquierdo de V1052, para 0,9 D − E_V, el original dice −3,9; por simetría con V1049 debería ser −13,9.

=== p077U1
{{IMG}}

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(3): Nivel 10 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V1048 | −4,6 | −54,6 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1049 | 13,0 | −79,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1050 | −38,0 | −122,4 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1051 | −34,3 | −126,9 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1052 | 9,1 | −74,6 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1053 | 4,1 | −63,4 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1048 | 3,8 | −48,6 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1049 | 21,0 | −70,6 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1050 | −18,4 | −104,1 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1051 | −15,9 | −107,4 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1052 | 17,6 | −67,2 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1053 | 10,1 | −55,0 |
| 0,9 D + E⃗_H + E_V | V1048 | 7,3 | −45,1 |
| 0,9 D + E⃗_H + E_V | V1049 | 24,7 | −66,5 |
| 0,9 D + E⃗_H + E_V | V1050 | −7,2 | −92,6 |
| 0,9 D + E⃗_H + E_V | V1051 | 4,5 [sic] | −96,2 |
| 0,9 D + E⃗_H + E_V | V1052 | 21,7 | −63,5 |
| 0,9 D + E⃗_H + E_V | V1053 | 13,6 | −51,5 |
| 0,9 D + E⃗_H − E_V | V1048 | 15,7 | −39,1 |
| 0,9 D + E⃗_H − E_V | V1049 | 32,0 | −58,0 |
| 0,9 D + E⃗_H − E_V | V1050 | 336,1 [sic] | −74,2 |
| 0,9 D + E⃗_H − E_V | V1051 | 13,9 | −76,6 |
| 0,9 D + E⃗_H − E_V | V1052 | 30,2 | −56,2 |
| 0,9 D + E⃗_H − E_V | V1053 | 19,5 | −43,2 |

*Nota de transcripción:* en el extremo izquierdo de V1049, para 1,2 D + 0,5 L + E⃗_H + E_V, el original dice 13,0; con los estados puros resulta 13,6. En el estado 0,9 D + E⃗_H + E_V, al valor 4,5 del extremo izquierdo de V1051 le falta el signo menos (está dibujado como negativo). En el estado 0,9 D + E⃗_H − E_V, el valor 336,1 del extremo izquierdo de V1050 es el del nivel 1; con los estados puros resulta 0,9 × (−46,6) + 44,5 + 9,8 = 12,4.

=== p080U1
{{IMG}}

*Descripción de la figura:* seis elevaciones de pórticos con los desplazamientos Δ_u y las rótulas plásticas (puntos negros).

- (a) Deseable: rótulas en los extremos de todas las vigas y en la base de las columnas.
- (b) Aceptable: rótulas en los extremos de las vigas, en la base y en algunos extremos de columnas de distintos pisos.
- (c) Debe evitarse: rótulas en los dos extremos de todas las columnas de un mismo piso («piso blando»).
- (d) Aceptable: rótulas en los extremos de las vigas junto a las columnas exteriores, en la columna interior en todos los pisos y en la base.
- (e) Aceptable: pórtico de pocos pisos con rótulas en los dos extremos de las columnas del piso inferior.
- (f) Aceptable con limitaciones: pórtico de vigas de grandes luces, con rótulas en los extremos de las columnas interiores (corte V_p en cada una) y, en las exteriores, en la base y en las vigas (corte V_e). Lleva escrita la condición:

$$ \mu \leq 12 \, \dfrac{\sum V_e}{\sum V_e + \sum V_p} \leq 6 $$

=== p081U1
{{IMG}}

*Descripción de la figura:* «Esquema mecanismo de pórticos dirección Y – Y» (siete columnas) y «Esquema mecanismo de pórticos dirección X – X» (cuatro columnas): en los diez niveles hay rótulas plásticas en los dos extremos de cada viga; en las columnas, solo en la base.

**Nota:** El mecanismo adoptado está basado en la flexión como fuente de disipación de energía.

=== p082U1
$$ b_w = 400\ mm $$

=== p082U2
$$ h_b = 800\ mm $$

=== p082U3
$$ L_n = (6500 - 850) mm = 5650\ mm\ \text{ (long. más desfavorable)} $$

=== p082U4
$$ \dfrac{L_n}{b_w} = \dfrac{5650\ mm}{400\ mm} = 14{,}1 < 25\quad \text{verifica} $$

=== p082U5
$$ \dfrac{L_n h_b}{b_w^2} = \dfrac{(5650 \times 800) mm^2}{400^2\ mm^2} = 28{,}3 < 100\quad \text{verifica} $$

=== p082U6
$$ b_w = 350\ mm $$

=== p082U7
$$ h_b = 700\ mm $$

=== p082U8
$$ L_n = (6500 - 800) mm = 5700\ mm\ \text{ (long. más desfavorable)} $$

=== p082U9
$$ \dfrac{L_n}{b_w} = \dfrac{5700\ mm}{350\ mm} = 16{,}3 < 25\quad \text{verifica} $$

=== p082U10
$$ \dfrac{L_n h_b}{b_w^2} = \dfrac{(5700 \times 700) mm^2}{350^2\ mm^2} = 32{,}6 < 100\quad \text{verifica} $$

=== p083U1
$$ b_w = 300\ mm $$

=== p083U2
$$ h_b = 600\ mm $$

=== p083U3
$$ L_n = (6500 - 650) mm = 5850\ mm\ \text{ (long. más desfavorable)} $$

=== p083U4
$$ \dfrac{L_n}{b_w} = \dfrac{5850\ mm}{300\ mm} = 19{,}5 < 25\quad \text{verifica} $$

=== p083U5
$$ \dfrac{L_n h_b}{b_w^2} = \dfrac{(5850 \times 600) mm^2}{300^2\ mm^2} = 39{,}0 < 100\quad \text{verifica} $$

=== p083U6
$$ b_c = 750\ mm $$

=== p083U7
$$ h_c = 750\ mm $$

=== p083U8
$$ L_n = (4500 - 800) mm = 3700\ mm $$

=== p083U9
$$ \dfrac{L_n}{b_c} = \dfrac{3700\ mm}{750\ mm} = 4{,}9 < 25\quad \text{verifica} $$

=== p083U10
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(3700 \times 750) mm^2}{750^2\ mm^2} = 4{,}9 < 100\quad \text{verifica} $$

=== p083U11
$$ b_c = 850\ mm $$

=== p083U12
$$ h_c = 850\ mm $$

=== p084U1
$$ L_n = (4500 - 800) mm = 3700\ mm $$

=== p084U2
$$ \dfrac{L_n}{b_c} = \dfrac{3700\ mm}{850\ mm} = 4{,}4 < 25\quad \text{verifica} $$

=== p084U3
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(3700 \times 850) mm^2}{850^2\ mm^2} = 4{,}4 < 100\quad \text{verifica} $$

=== p084U4
$$ b_c = 950\ mm $$

=== p084U5
$$ h_c = 950\ mm $$

=== p084U6
$$ L_n = (4500 - 800) mm = 3700\ mm $$

=== p084U7
$$ \dfrac{L_n}{b_c} = \dfrac{3700\ mm}{950\ mm} = 3{,}9 < 25\quad \text{verifica} $$

=== p084U8
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(3700 \times 950) mm^2}{950^2\ mm^2} = 3{,}9 < 100\quad \text{verifica} $$

=== p084U9
$$ b_c = 750\ mm $$

=== p084U10
$$ h_c = 750\ mm $$

=== p084U11
$$ L_n = (3200 - 800) mm = 2400\ mm $$

=== p084U12
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{750\ mm} = 3{,}2 < 25\quad \text{verifica} $$

=== p084U13
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 750) mm^2}{750^2\ mm^2} = 3{,}2 < 100\quad \text{verifica} $$

=== p084U14
$$ b_c = 850\ mm $$

=== p084U15
$$ h_c = 850\ mm $$

=== p084U16
$$ L_n = (3200 - 800) mm = 2400\ mm $$

=== p085U1
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{850\ mm} = 2{,}8 < 25\quad \text{verifica} $$

=== p085U2
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 850) mm^2}{850^2\ mm^2} = 2{,}8 < 100\quad \text{verifica} $$

=== p085U3
$$ b_c = 950\ mm $$

=== p085U4
$$ h_c = 950\ mm $$

=== p085U5
$$ L_n = (3200 - 800) mm = 2400\ mm $$

=== p085U6
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{950\ mm} = 2{,}5 < 25\quad \text{verifica} $$

=== p085U7
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 950) mm^2}{950^2\ mm^2} = 2{,}5 < 100\quad \text{verifica} $$

=== p085U8
$$ b_c = 700\ mm $$

=== p085U9
$$ h_c = 700\ mm $$

=== p085U10
$$ L_n = (3100 - 700) mm = 2400\ mm $$

=== p085U11
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{700\ mm} = 3{,}4 < 25\quad \text{verifica} $$

=== p085U12
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 700) mm^2}{700^2\ mm^2} = 3{,}4 < 100\quad \text{verifica} $$

=== p085U13
$$ b_c = 800\ mm $$

=== p085U14
$$ h_c = 800\ mm $$

=== p085U15
$$ L_n = (3100 - 700) mm = 2400\ mm $$

=== p086U1
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{800\ mm} = 3{,}0 < 25\quad \text{verifica} $$

=== p086U2
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 800) mm^2}{800^2\ mm^2} = 3{,}0 < 100\quad \text{verifica} $$

=== p086U3
$$ b_c = 850\ mm $$

=== p086U4
$$ h_c = 850\ mm $$

=== p086U5
$$ L_n = (3100 - 700) mm = 2400\ mm $$

=== p086U6
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{850\ mm} = 2{,}8 < 25\quad \text{verifica} $$

=== p086U7
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 850) mm^2}{850^2\ mm^2} = 2{,}8 < 100\quad \text{verifica} $$

=== p086U8
$$ b_c = 550\ mm $$

=== p086U9
$$ h_c = 550\ mm $$

=== p086U10
$$ L_n = (3000 - 600) mm = 2400\ mm $$

=== p086U11
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{550\ mm} = 4{,}4 < 25\quad \text{verifica} $$

=== p086U12
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 550) mm^2}{550^2\ mm^2} = 4{,}4 < 100\quad \text{verifica} $$

=== p086U13
$$ b_c = 650\ mm $$

=== p086U14
$$ h_c = 650\ mm $$

=== p086U15
$$ L_n = (3000 - 600) mm = 2400\ mm $$

=== p087U1
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{650\ mm} = 3{,}7 < 25\quad \text{verifica} $$

=== p087U2
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 650) mm^2}{650^2\ mm^2} = 3{,}7 < 100\quad \text{verifica} $$

=== p087U3
$$ b_c = 700\ mm $$

=== p087U4
$$ h_c = 700\ mm $$

=== p087U5
$$ L_n = (3000 - 600) mm = 2400\ mm $$

=== p087U6
$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{700\ mm} = 3{,}4 < 25\quad \text{verifica} $$

=== p087U7
$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 700) mm^2}{700^2\ mm^2} = 3{,}4 < 100\quad \text{verifica} $$
