# Ejemplo 9. Solicitaciones requeridas en columnas de pórtico no arriostrado: análisis de primer orden y longitud efectiva

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 39–52.*

**EJEMPLO N°9**

Cálculo de las solicitaciones requeridas en columnas de pórtico no arriostrado (de nudos desplazables). Aplicación de: (A) Método de Análisis de Primer Orden (MAPO); (B) Método de la Longitud Efectiva (MLE).  
Aplicación de Capítulos B, C, Apéndice 7 y Comentarios Apéndice 7.

**(A) Enunciado MAPO**

Determinar por el MAPO las Resistencias Requeridas en las columnas del pórtico desplazable de la Figura Ej.9-1, sometido a las acciones de peso propio D), sobrecarga de cubierta (L_r) y viento (W) sobre la cubierta y las paredes laterales (Figuras Ej.9-2a, Ej.9-2b, Ej.9- 2c y Ej.9-2d).

![](figuras/fig-p039-1.jpg)

*Descripción de la figura:* pórtico de dos tramos de 900 cm con cubierta inclinada. Columna C1 de 600 cm, empotrada en la base; C2, central, biarticulada; C3 de 800 cm, articulada en la base. Vigas V1 (entre C1 y C2) y V2 (entre C2 y C3), continuas sobre C2.

**Figura Ej. 9-1**

**Figuras Ej. 9-2(a), 9-2(b), 9-2(c) y 9-2(d)**

![](figuras/fig-p039-2.jpg)

*Descripción de la figura:* cargas nominales sobre el pórtico de la Figura Ej. 9-1.

| Figura | Acción | Cubierta | Columna C1 | Columna C3 |
|---|---|---|---|---|
| Ej. 9-2(a) | Carga permanente (D) (peso propio) | 4,2 kN/m | — | — |
| Ej. 9-2(b) | Carga de mantenimiento de cubierta ($L_r$) | 4,8 kN/m | — | — |
| Ej. 9-2(c) | Viento $(W)_{ID}$ (→) | 4,2 kN/m | 4,62 kN/m | 3,36 kN/m |
| Ej. 9-2(d) | Viento $(W)_{DI}$ (←) | 2,94 kN/m | 3,36 kN/m | 4,62 kN/m |

**Figura Ej. 9-2(c) Figura Ej. 9-2(d)**

**Combinación de acciones**

De acuerdo al capítulo B (sección B.2.2), la Resistencia Requerida surge de la combinación crítica de las siguientes combinaciones de las acciones actuante (D, L_r y W):

1,4 D (B.2-1)  
1,2 D + 1,6 L_r (B.2-3)  
1,2 D + 1,5 W + 0,5 L_r (B.2-4)  
0,9 D + 1,5 W (B.2-6)

En la combinación B.2-4 los efectos de W (succión) y L_r (mantenimiento de cubiertas) son de sentido contrario por lo que no serán críticas para las columnas  
Por los valores nominales de D y L_r (de igual sentido) los efectos de la Combinación (B.2-1) serán menores que los de la (B.2-3) por lo que aquella no será crítica.

Por lo anterior se analizan las Combinaciones (B.2-3) y (B.2-6)

- Combinación (B.2-3)

q_{uv} = 1,2x4,2 + 1,6x4,8 = 12,72 kN/m

- Combinación (B.2-6)

Viento izquierda-derecha

q_{uv} = 0,9x4,2 – 1,5x4,2 = - 2,52 kN/m (Succión)  
q_{ui} = 1,5x4,62 = 6,93 kN/m (⇒)  
q_{ud} = 1,5x3,36 = 5,04 kN/m (⇒)

Viento derecha-izquierda

q_{uv} = 0,9x4,2 – 1,5x2,94 = - 0,63 kN/m (Succión)  
q_{ui} = 1,5x3,36 = 5,04 kN/m (⇐)  
q_{ud} = 1,5x4,62 = 6,93 kN/m (⇐)

**Determinación de las Resistencias Requeridas**

Se aplicará la Sección 7.3 del Apéndice 7.

- Se verifican las condiciones para poder utilizar el MAPO. (Apéndice 7, Sección 7.3.1)

(1) La estructura soporta las cargas gravitatorias (D y L_r) con columnas verticales. VERIFICA

(2) La relación Δ_{2do}/Δ_{1ro} ≤ 1,5 (Factor B_2) se cumple si se aplican las fuerzas horizontales adicionales dadas por la Expresión (A-7-2)  
(3) Se deberá verificar el cumplimiento de la expresión (A-7-1) (P_u ≤ 0,5 P_y) con las dimensiones finales de las columnas, aunque dada la baja carga gravitatoria y la importante flexión de las columnas resultante en la Combinación (B.2-6) se puede suponer que la dimensión de las mismas quedará determinada por la flexión.

- Se realizará un Análisis Elástico de Primer Orden utilizando la rigidez nominal de los elementos estructurales (EI y EA). (Sección 7.3.2)

- Determinación de las fuerzas horizontales adicionales. (Sección 7.3.2)

Las fuerzas horizontales adicionales se determinan por:

N_i = 2,1(Δ/L).Y_i ≥ 0,0042 Y_i Ec. (A-7-2)

Se plantea como condición de Proyecto que la relación (Δ/L) = 1/200  
Las fuerzas adicionales se deben aplicar:  
(a) para Combinaciones de acciones solo con cargas gravitatorias: en ambos sentidos  
(b) para Combinaciones con fuerzas horizontales: en el mismo sentido de la resultante de ellas

Resultan 4 Combinaciones de Carga

**- Combinación 1-1**

Cargas de Combinación (B.2-3)  
Suma de cargas gravitatorias del nivel Y_i = 12,72 kN/mx18 m/cos 6,34º) = 230,4 kN

N_i = 2,1x(1/200)x230,4 = 2,5 kN < 0,0042 Y_i = 0,97 kN

*Nota de transcripción:* 2,5 kN es mayor que 0,97 kN; el original escribe «<».


Se reparte entre las columnas que aportan rigidez lateral (C1 y C3) de acuerdo a su rigidez

a C1 = 2,1 kN a C3 = 0,4 kN Se aplican en dirección izquierda-derecha (⇒)

**- Combinación 1-2**

Cargas de Combinación (B.2-3)

Igual que en Combinación 1-1 N_i = 2,5 kN a C1 = 2,1 kN a C3 = 0,4 kN

Se aplican en dirección derecha-izquierda (⇐)

**- Combinación 2-1**

Cargas de Combinación (B.2-6)  
Suma de cargas gravitatorias del nivel Y_i = (0,9x4,2) kN/mx18 m/cos 6,34º = 68,46 kN

N_i = 2,1x(1/200)x68,46 = 0,72 kN

Se reparte entre las columnas que aportan rigidez lateral (C1 y C3) de acuerdo a su rigidez

a C1 = 0,60 kN a C3 = 0,12 kN

Se aplican en dirección izquierda-derecha (⇒)

**- Combinación 2-2**

Cargas de Combinación (B.2-6)

Igual que en Combinación 2-1 N_i = 0,72 kN a C1 = 0,60 kN a C3 = 0,12 kN Se aplican en dirección derecha-izquierda (⇐)

Los momentos de inercia de las columnas C1 y C3, y las vigas V1 y V2 se plantean de forma relativa para la resolución del pórtico desplazable: (ver Figura Ej.9-3)  
I_{c1} = 1,5, I_{c3} = I, I_{v1} = I_{v2} = I

![](figuras/fig-p042-1.jpg)

*Descripción de la figura:* momentos de inercia relativos del pórtico: $I_{C1}$ = 1,5; $I_{C3}$ = 1,0; $I_{V1}$ = 1,0; $I_{V2}$ = 1,0.

**Figura Ej. 9-3**  
**Relación de I**

Se obtienen los siguientes diagramas de Carga (C), Momento flector (M), Corte(V) y Normal (N) para las Combinaciones 1-1, 1-2, 2-1 y 2-2 ( Figuras Ej. 9-4(a), Ej. 9-4(b), Ej. 9-4(c) y Ej.9-4 (d) respectivamente.

![](figuras/fig-p042-3.jpg)

*Descripción de la figura:* diagramas de la Combinación 1-1. Cargas: $q_{uv}$ = 12,72 kN/m, $N_{i1}$ = 2,1 kN y $N_{i2}$ = 0,4 kN, hacia la derecha.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 | 38,09 arriba; 18,17 en la base | 3,32 | −50,38 |
| Columna C2 | — | — | −129,87 |
| Columna C3 | 43,57 arriba; 0 en la base | 5,82 | −50,12 |
| Viga V1 | 38,09; tramo 58,69; 108,42 sobre C2 | 49,47; 65,01 | −10,95; +1,77 |
| Viga V2 | 108,42 sobre C2; tramo 53,89; 43,57 | 64,07; 50,41 | −12,57; +0,147 |

**Figura Ej. 9-4(a)- Comb. C.1-1**

![](figuras/fig-p042-7.jpg)

*Descripción de la figura:* diagramas de cargas y de momentos de la Combinación 1-2. Cargas: $q_{uv}$ = 12,72 kN/m, $N_{i1}$ = 2,1 kN y $N_{i2}$ = 0,4 kN, hacia la izquierda. Los de corte y normal están en la continuación de la figura.

| Elemento | Momentos (kNm) |
|---|---|
| Columna C1 | 46,46 arriba; 1,69 en la base |
| Columna C3 | 44,21 arriba; 0 en la base |
| Viga V1 | 46,46; tramo 54,62; 106,92 sobre C2 |
| Viga V2 | 106,92 sobre C2; tramo 55,86; 44,21 |

**Figura Ej. 9-4(b)- Comb. C.1-2**

![](figuras/fig-p043-2.jpg)

*Descripción de la figura:* diagramas de corte y de esfuerzo normal de la Combinación 1-2.

| Elemento | Corte (kN) | Normal (kN) |
|---|---|---|
| Columna C1 | 8,03 | −51,53 |
| Columna C2 | — | −128,87 |
| Columna C3 | 5,53 | −49,97 |
| Viga V1 | 50,56; 63,92 | −11,58; +1,14 |
| Viga V2 | 64,17; 50,31 | −13,09; −0,372 |

**Figura Ej. 9-4(b)(Continuación)- Comb. C.1-2**

![](figuras/fig-p043-4.jpg)

*Descripción de la figura:* diagramas de la Combinación 2-1. Cargas: 6,93 kN/m sobre C1 y 5,04 kN/m sobre C3, hacia la derecha; 2,52 kN/m hacia arriba (succión) en la cubierta; fuerzas adicionales de 0,60 kN en C1 y 0,12 kN en C3, hacia la derecha.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 | 63,1 arriba; 166,14 en la base | 17,42 arriba; 59 en la base | +19,59 |
| Columna C2 | — | — | +16,08 |
| Columna C3 | 12,61 arriba; 34,24 en el tramo; 0 en la base | 21,74 arriba; 18,58 en la base | +9,69 |
| Viga V1 | 63,1; 6,9 sobre C2 | 17,42; 5,2 | +18,88 |
| Viga V2 | 6,9 sobre C2; tramo 16,15; 12,61 | 10,78; 12,04 | +20,65 |

*Nota de transcripción:* en el extremo de C3 los valores de corte 12,04 y 21,74 están superpuestos al dibujo; la asignación a la viga y a la columna es una interpretación.

**Figura Ej. 9-4(c)- Comb. C.2-1**

![](figuras/fig-p043-6.jpg)

*Descripción de la figura:* diagramas de la Combinación 2-2. Cargas: 5,04 kN/m sobre C1 y 6,93 kN/m sobre C3, hacia la izquierda; 0,63 kN/m hacia arriba (succión) en la cubierta; fuerzas adicionales de 0,60 kN en C1 y 0,12 kN en C3, hacia la izquierda.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 | 71,64 arriba; 200,54 en la base | 30,2 arriba; 60,48 en la base | −11,21 |
| Columna C2 | — | — | +19,84 |
| Columna C3 | 4,35 arriba; 53,27 en el tramo; 0 en la base | «26…» arriba (cortado en el original); 27,18 en la base | +2,71 |
| Viga V1 | 71,64; 25,46 sobre C2 | 7,87; 13,57 | −30,70 |
| Viga V2 | 25,46 sobre C2; 4,35 | 6,14; 0,439 | −28,51 |

**Figura Ej. 9-4(d)- Comb. C.2-2**

- Para completar el Análisis faltaría:

(a) Determinar el coeficiente B_2 según lo especificado en el Apendice 8, a fin de verificar la aplicabilidad del MAPO.  
Al tener las columnas distinta altura se debe aplicar la Ecuación (A-8-9). Para determinar P_{e2} es necesario determinar el k de las columnas C1 y C3 y hacer un predimensionado aproximado de la columna mas solicitada para determinar su momento de Inercia. Los restantes I se determinarán en función de la relación supuesta.

(b) Calcular el B_1 para las columnas C1 y C3 para determinar si existe algún efecto P-δ para las combinaciones C2-1 y C.2-2. Si B_1 = 1,0 se dimensionarán las columnas y vigas con las solicitaciones resultantes del Análisis de Primer Orden realizado. La Resistencia de  
Diseño a compresión de los elementos comprimidos se determinará con k = 1,0.

(c) Con las áreas (A) y Momentos de Inercia (I) de los elementos dimensionados se determinará el Δ máximo último y de servicio (Con la combinación C.2-1 o C.2-2) para verificar lo adoptado para determinar las fuerzas horizontales adicionales y verificar las deformaciones admisibles respectivamente. Se deberá verificar también en las columnas C! y C3 si P_u ≤ 0,5  
P_y con la mayor carga normal de compresión Requerida.

- Las verificaciones indicadas y el dimensionado de las columnas se harán en el Ejemplo Nº 17

**(B) Enunciado MLE**

Determinar por el MLE (Método de la Longitud Efectiva) las Resistencias Requeridas en las columnas del pórtico desplazable de la Figura Ej.9-1, sometido a las acciones de peso propio (D), sobrecarga de cubierta (L_r) y viento (W) sobre la cubierta y las paredes laterales (Figuras Ej.9-2a, Ej.9-2b, Ej.9-2c y Ej.9-2d).

Se utilizan las mismas Combinaciones de Acciones que para el MAPO por lo que resultan las mismas cargas últimas.

**Determinación de las Resistencias Requeridas**

Se aplicará la Sección 7.2 del Apéndice 7

- Se verifican las condiciones para poder utilizar el MLE. (Apéndice 7, Sección 7.2.1)

(1) La estructura soporta las cargas gravitatorias (D y L_r) con columnas verticales. VERIFICA

(2) Se supone que se cumple la relación Δ_{2do}/Δ_{1ro} ≤ 1,5 bajo cargas mayoradas. Se verificará su cumplimiento con el cálculo del Factor B_2.

- Se realizará un Análisis Elástico de Primer Orden utilizando la rigidez nominal de los elementos estructurales (EI y EA). (Sección 7.2.2)
- Se utilizará el Método Aproximado de Amplificación de Momentos de Primer Orden para determinar los efectos de Segundo Orden (Apéndice 8)

- Determinación de las fuerzas horizontales adicionales. (Sección 7.2.2(a)(5) y Sección C.2.2(b)))

Las fuerzas horizontales adicionales se determinan por:

N_i = 0,002 Y_i Ec. (A-7-2)  
Las fuerzas adicionales se deben aplicar:

(a) para Combinaciones de acciones solo con cargas gravitatorias: en ambos sentidos  
(b) para Combinaciones con fuerzas horizontales: en el mismo sentido de la resultante de ellas

Aunque se permite (Sección 7.2.2(a)(5)) no aplicar la N_i en las combinaciones que tengan cargas horizontales se aplicarán en este caso como ejemplo.  
Resultan 4 Combinaciones de Carga

**- Combinación 1-1**

Cargas de Combinación (B.2-3)  
Suma de cargas gravitatorias del nivel Y_i = 12,72 kN/mx18 m/cos 6,34º = 230,4 kN

N_i = 0,002x230,4 = 0,47 kN

Se reparte entre las columnas que aportan rigidez lateral (C1 y C3) de acuerdo a su rigidez

a C1 = 0,4 kN a C3 = 0,07 kN Se aplican en dirección izquierda-derecha (⇒)

**- Combinación 1-2**

Cargas de Combinación (B.2-3)

Igual que en Combinación 1-1 N_i = 0,47 kN a C1 = 0,40 kN a C3 = 0,07 kN

Se aplican en dirección derecha-izquierda (⇐)

**- Combinación 2-1**

Cargas de Combinación (B.2-6)  
Suma de cargas gravitatorias del nivel Y_i = (0,9x4,2) kN/mx18 m/cos 6,34º = 68,46 kN

N_i = 0,002x68,46 = 0,137 kN

Se reparte entre las columnas que aportan rigidez lateral (C1 y C3) de acuerdo a su rigidez

a C1 = 0,114 kN a C3 = 0,023 kN

Se aplican en dirección izquierda-derecha (⇒)

**- Combinación 2-2**

Cargas de Combinación (B.2-6)

Igual que en Combinación 2-1 N_i = 0,137 kN a C1 = 0,114 kN a C3 = 0,023 kN Se aplican en dirección derecha-izquierda (⇐)

Los momentos de inercia de las columnas C1 y C3, y las vigas V1 y V2 se plantean de forma relativa para la resolución del pórtico desplazable: (ver Figura Ej.9-5)  
I_{c1} = 1,5 I, I_{c3} = I, I_{v1} = I_{v2} = I

![](figuras/fig-p046-1.jpg)

*Descripción de la figura:* momentos de inercia relativos del pórtico: $I_{C1}$ = 1,5; $I_{C3}$ = 1,0; $I_{V1}$ = 1,0; $I_{V2}$ = 1,0.

**Figura Ej. 9-5**  
**Relación de I**

Se obtienen los siguientes diagramas de Carga (C), Momento flector (M), Corte(V) y Normal (N) para las Combinaciones 1-1, 1-2, 2-1 y 2-2 ( Figuras Ej. 9-6(a), Ej. 9-6(b), Ej. 9-6(c) y Ej.9-6 (d) respectivamente.

![](figuras/fig-p046-2.jpg)

*Descripción de la figura:* diagramas de la Combinación 1-1. Cargas: $q_{uv}$ = 12,72 kN/m, $N_{i1}$ = 0,4 kN y $N_{i2}$ = 0,07 kN, hacia la derecha.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 | 41,48 arriba; 10,13 en la base | 5,23 | −50,85 |
| Columna C2 | — | — | −129,47 |
| Columna C3 | 45,61 arriba; 0 en la base | 5,7 | −50,06 |
| Viga V1 | 41,48; tramo 57,0; 107,81 sobre C2 | 49,92; 64,56 | −11,21; +1,14 |
| Viga V2 | 107,81 sobre C2; tramo 54,69; 45,61 | 64,11; 50,37 | −12,78; −0,063 |

**Figura Ej. 9-6(a)- Comb. C.1-1**

![](figuras/fig-p046-6.jpg)

*Descripción de la figura:* diagramas de cargas y de momentos de la Combinación 1-2. Cargas: $q_{uv}$ = 12,72 kN/m, $N_{i1}$ = 0,4 kN y $N_{i2}$ = 0,07 kN, hacia la izquierda. Los de corte y normal están en la continuación de la figura.

| Elemento | Momentos (kNm) |
|---|---|
| Columna C1 | 43,07 arriba; 6,35 en la base |
| Columna C3 | 45,16 arriba; 0 en la base |
| Viga V1 | 43,07; tramo 56,2; 107,52 sobre C2 |
| Viga V2 | 107,52 sobre C2; tramo 55,06; 45,16 |

**Figura Ej. 9-6(b)- Comb. C.1-2**

![](figuras/fig-p047-2.jpg)

*Descripción de la figura:* diagramas de corte y de esfuerzo normal de la Combinación 1-2.

| Elemento | Corte (kN) | Normal (kN) |
|---|---|---|
| Columna C1 | 6,12 | −51,07 |
| Columna C2 | — | −129,27 |
| Columna C3 | 5,65 | −50,03 |
| Viga V1 | 50,12; 64,36 | −11,33; +1,39 |
| Viga V2 | 64,13; 50,37 | −12,88; −0,162 |

**Figura Ej. 9-6(b) (Continuación)- Comb. C.1-2**

![](figuras/fig-p047-3.jpg)

*Descripción de la figura:* diagramas de la Combinación 2-1. Cargas: 6,93 kN/m sobre C1 y 5,04 kN/m sobre C3, hacia la derecha; 2,52 kN/m hacia arriba (succión) en la cubierta; fuerzas adicionales de 0,114 kN en C1 y 0,023 kN en C3, hacia la derecha.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 | 62,12 arriba; 163,82 en la base | 17,42 arriba; 59 en la base | +19,46 |
| Columna C2 | — | — | +16,2 |
| Columna C3 | 12,88 arriba; 34,12 en el tramo; 0 en la base | 21,74 arriba; 18,58 en la base | +9,70 |
| Viga V1 | 62,12; 7,08 sobre C2 | 17,42; 5,2 | +18,8 |
| Viga V2 | 7,08 sobre C2; tramo 15,93; 12,88 | 10,78; 12,04 | +20,59 |

*Nota de transcripción:* en el extremo de C3 los valores de corte 12,04 y 21,74 están superpuestos al dibujo; la asignación a la viga y a la columna es una interpretación. El diagrama de corte repite los valores de la Figura Ej. 9-4(c).

**Figura Ej. 9-6(c)- Comb. C.2-1**

![](figuras/fig-p047-7.jpg)

*Descripción de la figura:* diagramas de la Combinación 2-2. Cargas: 5,04 kN/m sobre C1 y 6,93 kN/m sobre C3, hacia la izquierda; 0,63 kN/m hacia arriba (succión) en la cubierta; fuerzas adicionales de 0,114 kN en C1 y 0,023 kN en C3, hacia la izquierda.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 | 70,67 arriba; 198,23 en la base | 29,7 arriba; 59,94 en la base | −11,08 |
| Columna C2 | — | — | +19,72 |
| Columna C3 | 4,62 arriba; 53,13 en el tramo; 0 en la base | 28,3 arriba; 27,14 en la base | +2,69 |
| Viga V1 | 70,67; 25,28 sobre C2 | 7,74; 13,45 | −30,62 |
| Viga V2 | 25,28 sobre C2; 4,62 | 6,15; 0,45 | −28,45 |

**Figura Ej. 9-6(d)- Comb. C.2-2**

- Determinación del Factor de Longitud efectiva k de las columnas C1 y C3

Se determinarán para las combinaciones más desfavorables.

De acuerdo a la Sección 7.2.3(2) del Apéndice 7 se utilizarán los métodos del Comentario del Apéndice 7. Se determinará la longitud efectiva de las columnas C1 y C3 mediante el uso del nomograma de la figura C-A-7.2-2 para la determinación de k.  
Se realizarán las correcciones necesarias de acuerdo a las diferencias que tenga la columna con las condiciones ideales de aplicación del nomograma.

Estando las columnas sujetas a momentos flectores importantes su dimensión estará en general muy influenciada por ellos por lo que la tensión media debida a la fuerza normal de compresión (P_u/A_g) será baja. Por ello no se analiza la corrección por inelasticidad pues seguramente resultará τ_b =1 en todos los casos.  
Siendo no significativas las cargas axiles en vigas no se realiza la corrección correspondiente

COMBINACION 1: 1,2 D+1,6L_r (Combinación (B.2-3))

Se considera la Combinación C.1-2 por tener mayor momento flector y carga normal

- Columna C1

N_1 = 51,07 kN (compresión)

- Corrección por giros extremos de la viga.

Se utiliza la metodología de la Sección C.-7.2 de los Comentarios.

Si se aplica una carga unitaria horizontal al pórtico desplazable se obtienen los momentos en los nudos superiores (ver Figura Ej.9-7).

![](figuras/fig-p048-1.jpg)

*Descripción de la figura:* pórtico con una carga horizontal unitaria de 10 kN en el nudo superior de C1 y su diagrama de momentos: 16,70 en el nudo de C1 con V1, 2,95 en el apoyo central y 4,75 en el nudo de V2 con C3.

**Figura Ej.9-7. Carga unitaria**

Se corrige el corrimiento de los nudos a través de una longitud ficticia de la viga:

L’_g = L_g .[ 2 – M_F / M_N]

Siendo: L’_g = longitud ficticia de la viga  
L_g = longitud real de la viga = 9,055 m  
M_N = Momento extremo más cercano a la columna  
M_F = Momento extremo más alejado de la columna

$$ M_{N} = 16{,}7 \text{ kNm} \qquad M_{F} = 2{,}95 \text{ kNm} \qquad \dfrac{M_{F}}{M_{N}} = 0{,}177 $$

L’_g = 9,055 x (2 – 0,177) = 16,51 m = 1651 cm

- Cálculo de k con nomograma C-C.2-2

Como el apoyo inferior está empotrado G_A = 1

El nudo superior tiene un coeficiente G_B que depende de las rigideces relativas de la viga V1 y la columna C1.  
Los momentos de inercia son: I_{c1} = 1,5xI (columna C1) y I_{v1} = 1,0xI (viga V1)  
y las longitudes L_{c1} = 6 m y L_{v1} = L’_g = 16,51 m.

$$ G_{B} = \dfrac{\sum (EI/L)_{c}}{\sum (EI/L)_{v}} = \dfrac{(1{,}5/6)}{(1/16{,}51)} = \dfrac{I_{c1} \cdot L_{v1}}{I_{v1} \cdot L_{c1}} = \dfrac{1{,}5 \times I \times 16{,}51}{1 \times I \times 6{,}0} = 4{,}13 $$

Del nomograma (b) (para desplazamiento lateral permitido) se obtiene para G_A=1 y G_B=4,13 resulta:

**k_{C1} =1,64**

- Columna C3

N_3 = 50,3 kN (compresión)

- Corrección por giros extremos de la viga.

Se corrige el corrimiento de los nudos a través de una longitud ficticia de la viga:

Siendo el M_F del mismo signo que el M_N no hay punto de inflexión en la deformada de la viga. Puede tomarse prácticamente L'_g = 2 L_g

- Cálculo de k con ábaco C-C.2-2

Como el apoyo inferior está articulado G_A = 10  
El nudo superior tiene un coeficiente G_B que depende de las rigideces relativas de la viga V2 y la columna C3.  
Los momento de inercia son: I_{c3} = 1 I (columna C3) y I_{v2} = I (viga V2) y las longitudes L_{c1} = 8 m y L_{v1} = L’_g = 2x9 = 18 m

$$ G_{B} = \dfrac{\sum (EI/L)_{c}}{\sum (EI/L)_{v}} = \dfrac{(1{,}0/8)}{(1/18)} = \dfrac{I_{c1} \cdot L_{v1}}{I_{v1} \cdot L_{c1}} = \dfrac{1{,}0 \times I \times 18}{1 \times I \times 8{,}0} = 2{,}25 $$

Del nomograma (b) (para desplazamiento lateral permitido) se obtiene para G_A=10 y G_B=2,25 resulta:

**k_{C3} = 2,18**

- Columnas C1 y C3

- Corrección por pandeo no simultáneo de las columnas e influencia de columnas sin rigidez lateral.

Se determina el Factor de Longitud efectiva corregido por estabilidad k’_i para las columnas C_1 y C_3, utilizando el método del pandeo de piso:

$$ k_{2} = \sqrt{\dfrac{\dfrac{\pi^{2}EI}{10L^{2}}}{P_{u}}\left(\dfrac{\sum P_{u}}{\sum \dfrac{\pi^{2}EI}{10(k_{n2}L)^{2}}}\right)} \ge \sqrt{\dfrac{5}{8}}\,k_{n2} \qquad \text{Ec. (C-A-7-8)} $$

Simplificando la Ec. (C-A-7-8) resulta para la columna C$_i$:

$$ k'_{i} = \sqrt{\dfrac{(I_{i}/L_{i}^{2})}{P_{ui}} \cdot \dfrac{\sum P_{u}}{\sum [I_{i}/(k_{i}L_{i})^{2}]}} $$

- Para la C1 los valores son: I_1 = 1,5xI L_1 = 6 m P_{u1} =51,07 kN k_{C1} = 1,64 k_{C2} = 2,18

Σ P_u= 51,07+129,27+50,03 = 230,37 kN  
Σ[I_i / (k_i/L_i)^2] = [1,5xI / (1,64x6)^2] + [1x I /(2,18x8)^2] = (0,0188xI) cm^4/m^2

$$ \text{el factor corregido resulta:} \quad k'_{C1} = \sqrt{\dfrac{1{,}5 \times I}{6^{2} \times 51{,}07} \times \dfrac{230{,}37}{0{,}0188 \times I}} = 3{,}16 > \sqrt{\dfrac{5}{8}} \times 1{,}64 = 1{,}3 $$

- Para la C3, los valores son: I_2 = 1,0xI L_1 = 8 m P_{u1} =50,3 kN

$$ \text{el factor corregido resulta:} \quad k'_{C3} = \sqrt{\dfrac{1{,}0 \times I}{8^{2} \times 50{,}3} \times \dfrac{230{,}37}{0{,}0188 \times I}} = 1{,}95 > \sqrt{\dfrac{5}{8}} \times 2{,}18 = 1{,}73 $$

Luego k_{C1} = 3,16 k_{C3} = 1,95

COMBINACION 2: 0,9 D -1,5 W (Combinación (B.2-6))

Se considera la Combinación C.2-2 por tener mayor momento flector y la carga normal de compresión

- Columna C1

N_1 = 11,08 kN (compresión)

- Corrección por giros extremos de la viga.

Se utiliza la metodología de la Sección C.-7.2 de los Comentarios.

Se corrige el corrimiento de los nudos a través de una longitud ficticia de la viga:

L’_g = L_g .[ 2 – M_F / M_N] Siendo: L’_g = longitud ficticia de la viga

L_g = longitud real de la viga = 9,055 m

$$ M_{N} = 70{,}67 \text{ kNm} \qquad M_{F} = 25{,}28 \text{ kNm} \qquad \dfrac{M_{F}}{M_{N}} = 0{,}358 $$

L’_g = 9,055 x (2 – 0,358) = 14,87 m = 1487 cm

- Cálculo de k con nomograma C-C.2-2

Como el apoyo inferior está empotrado G_A = 1

El nudo superior tiene un coeficiente G_B que depende de las rigideces relativas de la viga V1 y la columna C1.  
Los momentos de inercia son: I_{c1} = 1,5xI (columna C1) y I_{v1} = 1,0xI (viga V1)  
y las longitudes L_{c1} = 6 m y L_{v1} = L’_g = 14,87 m.

$$ G_{B} = \dfrac{\sum (EI/L)_{c}}{\sum (EI/L)_{v}} = \dfrac{(1{,}5/6)}{(1/14{,}87)} = \dfrac{I_{c1} \cdot L_{v1}}{I_{v1} \cdot L_{c1}} = \dfrac{1{,}5 \times I \times 14{,}87}{1 \times I \times 6{,}0} = 3{,}72 $$

Del nomograma (b) (para desplazamiento lateral permitido) se obtiene para G_A=1 y G_B=3,72 resulta:

**k_{C1} =1,60**

Como C1 es la única columna comprimida en la Combinación C.2-2 no hay corrección por pandeo no simultáneo e influencia de la columna sin rigidez lateral

- Para completar el Análisis faltaría:

(a) Calculor los Momentos de Segundo Orden aplicando el Método de Amplificación de los Momentos de Primer Orden para lo cual, al tener las columnas distinta altura, se debe aplicar la Ecuación (A-8-9). Para determinar B_1 y B_2 es necesario hacer un predimensionado aproximado de la columna mas solicitada para determinar su momento de Inercia. Los restantes I se determinarán en función de la relación supuesta. Además determinar para la Combinación crítica para cada columna determinar los momentos M_{nt} y M_{lt}.

(b) Con el coeficiente B_2 se verificará la aplicabilidad del MLE.

(c) Con las áreas (A) y Momentos de Inercia (I) de los elementos dimensionados se determinará el Δ máximo de servicio (Con la combinación C.2-1 o C.2-2) para verificar las deformaciones admisibles.

- Las verificaciones indicadas y el dimensionado de las columnas se harán en el Ejemplo Nº 17
