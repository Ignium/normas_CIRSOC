# Ejemplo 19 (nave con entrepiso), parte 4: acciones en el pórtico P2

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 25–33.*

**DETERMINACIÓN DE LAS ACCIONES EN EL PÓRTICO P_2**

**Acciones gravitatorias**

A las acciones provenientes de correas y vigas secundarias de entrepiso se adicionan el peso propio de la viga reticulada de techo (VT3) y la viga principal de entrepiso (VE5).

De acuerdo con el análisis de carga realizado, el pórtico P_2 se encuentra solicitado por las siguientes acciones nominales.  
Peso propio viga principal de entrepiso (VE_5)  
q_{De} = 0,635 kN/m

![](figuras/fig-p204-1.jpg)

*Descripción de la figura:* pórtico P2 con la carga permanente D: $q_{DT}$ uniforme y fuerzas $P_{1D}$ en los nudos de la viga de techo ($P_{1D}/2$ en los extremos); $q_{De}$ uniforme y fuerzas $P_{2D}$ en la viga de entrepiso ($P_{2D}/2$ en los extremos).

Peso propio viga de techo (VT_3)  
q_{DT} = 0,325 kN/m

Peso propio reacción viga secundaria entrepiso (VE_4)  
P_{2D}=(0,22+ 1,4. 0,5).(5/2)= 2,30 kN

Peso propio reacción de correa de techo

P_{1D}= (0,29+0,035). 1,4. 5 = 2,28 kN

**Figura Ej.19-15**

Sobrecarga de techo  
P_{1Lr}= 0,3 kN/m^2.1,4m .5m = 2,10 kN  
P_{2Lr}= P_{1Lr} / 2 = 1,05 kN

![](figuras/fig-p204-2.jpg)

*Descripción de la figura:* pórtico P2 con la sobrecarga de techo $L_r$: fuerzas $P_{1Lr}$ en los nudos de la viga de techo y $P_{2Lr}$ en los extremos.

**Figura Ej.19-16**

Sobrecarga de entrepiso  
P_{1L}= 5 kN/m^2.1,4m .(5m/2)=17,5 kN  
P_{2L}= P_{1L} / 2 = 8,75 kN

![](figuras/fig-p204-3.jpg)

*Descripción de la figura:* pórtico P2 con la sobrecarga de entrepiso L: fuerzas $P_{1L}$ en la viga de entrepiso y $P_{2L}$ en los extremos.

**Figura Ej.19-17**

![](figuras/fig-p205-1.jpg)

*Descripción de la figura:* pórtico P2 con las acciones de viento. $W_{N-S}$: succión $P_{W1}$ en toda la cubierta, succión $q_{W2}$ en las dos columnas y fuerzas $F_1$ hacia afuera en la cabeza de C7 y C9. $W_{E-O}$: succión $P_{W5}$ en el faldón izquierdo, $P_{W6}$ en el derecho y $F_{W2}$ en la cumbrera; presión $q_{W3}$ en C7, succión $q_{W4}$ en C9 y fuerzas $F_2$ y $F_3$ en las cabezas.

**Figura Ej.19-18**

**Viento N-S**

Las acciones nominales de viento (Figura Ej.19-18)

P_{W1}=0,65. 0,65 (kN/m^2). 5 m. 1,40 m (1/cosα) = 2,97 kN

q_{W2}= 0,65 (kN/m^2). 0,75 m. 5 m = 2,44 kN/m^2

F_1= 20,11 kN (proveniente de viga de contraviento CV_2)

**Viento E-O**

q_{W3}= 1,1. 0,65 kN/m^2. 5 m = 3,58 kN/m

q_{W4}= 0,8. 0,65 kN/m^2. 5 m = 2,60 kN/m

P_{W5} = 0,9. 0,65 kN/m^2. 5 m. 1,40 m(1/cosα) = 4,11kN

P_{W6} = 0,60. 0,65 kN/m^2. 5 m. 1,40 m(1/cosα) = 2,74kN

F_2 = 29,49 kN (proveniente de viga de contraviento CV_2)

F_3 = 21,45 kN (proveniente de viga de contraviento CV_2)

De acuerdo a la Sección C.1. se aplica el análisis global elástico y se resuelve el pórtico P_2 para los cinco estados de carga siguientes con las acciones nominales.

(1) Peso propio D  
(2) Sobrecarga de cubierta L_r  
(3) Sobrecarga de entrepiso L  
(4) Viento W en dirección N-S (frontal)  
(5) Viento W en dirección E-O (lateral)

Los momentos de inercia de la columnas y vigas de los pórticos se plantean en forma relativa para la resolución del pórtico. (ver Figura Ej.19-19).

![](figuras/fig-p206-1.jpg)

*Descripción de la figura:* momentos de inercia relativos del pórtico P2: columnas C7 y C9, I; columna C8, 0,1 I; viga VE5, 5 I en cada tramo.

Pórtico P2

**Figura Ej.19-19**

Se obtienen los siguientes diagramas de momento (M), corte (V) y normal (N) para los estados de carga nominales.

**Diagramas**

![](figuras/fig-p206-2.jpg)

*Descripción de la figura:* diagramas del pórtico P2 para la carga permanente D (kN y kN.m):

| Elemento | N | V | M |
|---|---|---|---|
| C7 y C9, tramo superior | -16,41 | -1,36 | 4,75 (en el entrepiso) |
| C7 y C9, tramo inferior | -25,1 | -0,94 | -2,83 (en el entrepiso); 1,42 (en la base) |
| C8 | -20,89 | – | – |
| VE5, en C7 y C9 | -20,89 | 7,54 en C7; -7,54 en C9 | 7,58 |
| VE5, en C8 | -20,89 | -9,30 a la izquierda; 9,30 a la derecha | 14,98 |
| VE5, en los tramos | -20,89 | – | 8,81 |

*Nota de transcripción:* el esfuerzo normal de VE5 figura como -20,89 [sic], el mismo valor que en C8; en las combinaciones de la viga se usa 0,41.

![](figuras/fig-p207-1.jpg)

*Descripción de la figura:* diagramas del pórtico P2 para las sobrecargas de techo $L_r$ y de entrepiso L (kN y kN.m).

**$L_r$**

| Elemento | N | V | M |
|---|---|---|---|
| C7 y C9, tramo superior | -12,60 | 0,34 | 1,2 (en el entrepiso) |
| C7 y C9, tramo inferior | -12,72 | 0,13 | 0,40 (en el entrepiso); -0,19 (en la base) |
| C8 | +0,24 | – | – |
| VE5, en C7 y C9 | +0,47 | 0,12 | -0,8 |
| VE5, en C8 | +0,47 | 0,12 (cambia de lado) | 0,23 |

**L**

| Elemento | N | V | M |
|---|---|---|---|
| C7 y C9, tramo superior | – | -4,97 | 17,40 (en el entrepiso) |
| C7 y C9, tramo inferior | -46,85 | -6,09 | 18,27 (en el entrepiso); 9,11 (en la base) |
| C8 | -116,29 | – | – |
| VE5, en C7 y C9 | -1,11 | 38,10 | 35,68 |
| VE5, en C8 | -1,11 | 49,40 a cada lado | 83,10 |
| VE5, en los tramos | -1,11 | – | 50,80 |

![](figuras/fig-p208-1.jpg)

*Descripción de la figura:* diagramas del pórtico P2 para el viento (kN y kN.m).

**$W_{N-S}$**

| Elemento | N | V | M |
|---|---|---|---|
| C7 y C9, tramo superior | +17,74 | 3,71 (arriba); 4,83 (en el entrepiso) | 1,95 (en el entrepiso) |
| C7 y C9, tramo inferior | +17,91 | 5,09 (en el entrepiso); 5,89 (en la base) | 3,06 (en el entrepiso); 2,21 (en el tramo); 4,87 (en la base) |
| C8 | -0,34 | – | – |
| VE5, en C7 y C9 | +9,92 | 9,92 | 1,11 |
| VE5, en C8 | +9,92 | 9,92 | 0,32 |

**$W_{E-O}$**

| Elemento | N | V | M |
|---|---|---|---|
| C7, tramo superior | +27,36 | 29,62 (arriba); 42,15 (en el entrepiso) | 125,6 (en el entrepiso) |
| C7, tramo inferior | +51,28 | 39,25 (en el entrepiso); 55,36 (en la base) | 74,96 (en el entrepiso); 137,92 (en la base) |
| C9, tramo superior | +13,49 | – | 120,24 (en el entrepiso) |
| C9, tramo inferior | -10,3 | 39,25 (en el entrepiso); 55,36 (en la base) | 77,74 (en el entrepiso); 136,90 (en la base) |
| C8 | -0,40 | – | – |
| VE5, en C7 | +2,90 | 23,92 | 200,56 |
| VE5, en C8 | +2,90 | – | 0,30 |
| VE5, en C9 | +2,90 | – | 197,98 |

*Nota de transcripción:* el corte de VE5 con $W_{N-S}$ figura como 9,92 [sic], igual que el esfuerzo normal; en las combinaciones se usa 0,17. Para C9 con $W_{E-O}$ las combinaciones usan N = -10,03 y V = 53,50.

**Combinaciones de acciones**

De acuerdo al Capítulo A, Sección A.4.2., la resistencia requerida surge de la combinación crítica de los siguientes combinaciones de acciones.

(1) 1,4 D (A.4-1)  
(2) 1,2 D + 1,6 L + 0,5 L_r (A.4-2)  
(3) 1,2 D + 1,6 L [sic: L_r] + L (A.4-3)  
(4) 1,2 D + 1,3 W + L + 0,5 L_r (A.4-4)  
(5) 0,9 D ± 1,3 W (A.4-6)

La combinación A.4-5 no se aplica porque no actúa E.

Con las combinaciones de acciones se obtienen las distintas resistencias requeridas para cada elemento. Siendo el análisis de primer orden existe proporcionalidad entre cargas y resistencias requeridas por lo que estas se obtienen aplicando los respectivos factores de carga sobre las solicitaciones obtenidas con las acciones nominales.

**Columna C_7 (C_9)**

N_1= 1,4. (-25,10) = -35,14 kN  
M_1= 1,4. (-2,83) = -39,62 kN.m [sic: -3,962] Ap. Superior  
V_1= 1,4. (-0,94) = -1,32 kN Ap. Superior

N_2 = 1,2. (-25,10) + 1,6. (-46,85) + 0,5. (-12,72) =-111,44 kN  
M_2 = 1,2. (-2,83) + 1,6. (-18,27) + 0,5. (0,40) = -32,43 kN.m Ap. Superior  
V_2 = 1,2. (-0,94) + 1,6. (-6,09) + 0,5. (0,13) = -10,81 kN Ap. Superior

N_3 = 1,2. (-25,10) + 1,6. (-12,72) + (-46,85) = -97,322 kN  
M_3 = 1,2. (-2,83) + 1,6. (0,40) + (-18,27) = -21,03 kN.m Ap. Superior  
V_3 = 1,2. (-0,94) + 1,6. (0,13) + (-6,09) = -7,01 kN Ap. Superior

**Viento S-N**

N_4 = 1,2. (-25,10) + 1,3. (17,91) + (-46,85) + 0,5. (-12,72) = -60,05 kN Ap. Inferior  
M_4 = 1,2. (1,42) + 1,3. (4,87) + (9,11) + 0,5. (-0,19) = 17,05 kN.m Ap. Inferior  
V_4 = 1,2. (-0,94) + 1,3. (-5,89) + (-6,09) + 0,5. (0,13) = -14,81 kN Ap. Inferior

**Viento O-E**

N_4 = 1,2. (-25,10) + 1,3. (51,28) + (-46,85) + 0,5. (-12,72) = -16,67 kN  
M_4 = 1,2. (1,42) + 1,3. (137,92) + (9,11) + 0,5. (-0,19) = -190,02 kN.m [sic: la suma escrita da +190,02]  
V_4 = 1,2. (-0,94) + 1,3. (55,36) + (-6,09) + 0,5. (0,13) = 64,82 kN

**Viento S-N**

N_5 = 0,9. (-25,10) + 1,3. (17,91) = 0,693 kN  
M_5 = 0,9. (1,42) + 1,3. (4,87) = 7,61 kN.m  
V_5 = 0,9. (-0,94) + 1,3. (-5,89) = -8,50 kN

**Viento O-E**

N_5 = 0,9. (-25,10) + 1,3. (51,28) = 44,074 kN  
M_5 = 0,9. (1,42) + 1,3. (-137,92) = -178,02 kN.m  
V_5 = 0,9. (-0,94) + 1,3. (55,36) = 71,12 kN

**Columna C_9 (C_7)**

N_1= 1,4. (-25,10) = -35,14 kN  
M_1= 1,4. (-2,83) = -3,962 kN.m Ap. Superior  
V_1= 1,4. (-0,94) = -1,32 kN Ap. Superior

N_2 = 1,2. (-25,10) + 1,6. (-46,85) + 0,5. (-12,72) =-111,44 kN  
M_2 = 1,2. (-2,83) + 1,6. (-18,27) + 0,5. (0,40) = -32,43 kN.m Ap. Superior  
V_2 = 1,2. (-0,94) + 1,6. (-6,09) + 0,5. (0,13) = -10,81 kN Ap. Superior

N_3 = 1,2. (-25,10) + 1,6. (-12,72) + (-46,85) = -97,322 kN  
M_3 = 1,2. (-2,83) + 1,6. (0,40) + (-18,27) = -21,03 kN.m Ap. Superior  
V_3 = 1,2. (-0,94) + 1,6. (0,13) + (-6,09) = -7,01 kN Ap. Superior

N_4 = 1,2. (-25,10) + 1,3. (17,91) + (-46,85) + 0,5. (-12,72) = -60,05 kN Ap. Inferior  
M_4 = 1,2. (-1,42) + 1,3. (-4,87) + (-9,11) + 0,5. (0,19) = -17,05 kN.m Ap. Inferior  
V_4 = 1,2. (0,94) + 1,3. (5,89) + (6,09) + 0,5. (-0,13) = +14,81 kN Ap. Inferior

N_4 = 1,2. (-25,10) + 1,3. (-10,03) + (-46,85) + 0,5. (-12,72) = -96,37 kN  
M_4 = 1,2. (-1,42) + 1,3. (-136,9) + (-9,11) + 0,5. (0,19) = -188,69 kN.m  
V_4 = 1,2. (0,94) + 1,3. (53,50) + (6,09) + 0,5. (-0,13) = 76,703 kN

N_5 = 0,9. (-25,10) + 1,3. (17,91) = 0,693 kN  
M_5 = 0,9. (-1,42) + 1,3. (-4,87) = -7,61 kN.m  
V_5 = 0,9. (0,94) + 1,3. (5,89) = 8,50 kN

N_5 = 0,9. (-25,10) + 1,3. (-10,03) = -35,63 kN  
M_5 = 0,9. (-1,42) + 1,3. (-136,9) = -179,25 kN.m  
V_5 = 0,9. (0,94) + 1,3. (53,50) = 70,40 kN

**Columna C_8**

N_1 = 1,4. (-20,89) = -29,25 kN  
N_2 = 1,2. (-20,89) + 1,6. (-1116,29) [sic: -116,29] = -211,13 kN  
N_3 = 1,2. (-20,89) + 1,6. (0,24) + (-116,29) = -140,98 kN  
N_4 = 1,2. (-20,89) + 1,3. (-0,40) + (-116,29) + 0,5. (0,24) = -141,76 kN  
N_5 = 0,9. (-20,89) + 1,3. (-0,40) = -19,32 kN

**Viga V_{E5}**

N_1= 1,4. (0,41) = 0,574 kN  
M_1= 1,4. (-14,98) = -20,97 kN.m  
V_1= 1,4. (9,30) = 13,02 kN

N_2 = 1,2. (0,41) + 1,6. (-1,11) + 0,5. (0,47) = -1,05 kN  
M_2 = 1,2. (-14,98) + 1,6. (-83,10) + 0,5. (0,23) = -150,82 kN.m Sección Central  
V_2 = 1,2. (9,30) + 1,6. (49,40) + 0,5. (0,12) = 90,26 kN

N_3 = 1,2. (0,41) + 1,6. (0,47) + (-1,11) = 0,134 kN  
M_3 = 1,2. (-14,98) + 1,6. (0,23) + (-83,10) = -100,71 kN.m  
V_3 = 1,2. (9,30) + 1,6. (0,12) + (49,40) = 60,75 kN

N_4 = 1,2. (0,41) + 1,3. (9,92) + (-1,11) + 0,5. (0,47) = 12,51 kN  
M_4 = 1,2. (-7,58) + 1,3. (1,11) + (-35,68) + 0,5. (-0,79) = -43,73 kN.m  
V_4 = 1,2. (-7,54) + 1,3. (0,17) + (-38,10) + 0,5. (-0,12) = -46,99 kN.m Apoyo izquierdo  
N_4 = 1,2. (0,41) + 1,3. (-2,9) + (-1,11) + 0,5 .(0,47) = -4,153 kN  
M_4 = 1,2. (-7,58) + 1,3. (-197,98)+ (-35,68) + 0,5 .(-0,79) = -302,55 kN.m  
V_4 = 1,2. (-7,54) + 1,3. (-23,52) + (-38,10) + 0,5 .(0,12) = -77,784 kN.m

N_5 = 0,9. (0,41) + 1,3. (9,92) = 13,265 kN  
M_5 = 0,9. (-7,58) + 1,3. (1,11) = -5,379 kN.m  
V_5 = 0,9. (-7,54) + 1,3. (0,17) = -6,565 kN

Apoyo  
N_5 = 0,9. (0,41) + 1,3. (-2,90) = -3,40 kN  
M_5 = 0,9. (-7,58) + 1,3. (-197,98) = -264,2 kN.m  
V_5 = 0,9. (-7,54) + 1,3. (-23,52) = -37,362 kN

**Viga V_{T3}**

- Cordón Inferior

N_1= 1,4. (42,90) = 60,06 kN  
N_2 = 1,2. (42,90) + 1,6. (-7,22) + 0,5. (33,96) = 56,91 kN  
N_3 = 1,2. (42,90) + 1,6. (33,96) = 105,82 kN  
N_4 = 1,2. (42,90) + 1,3. (-30,36) + (-7,22) + 0,5. (33,96) = 21,77 kN  
N_4 = 1,2. (42,90) + 1,3. (-61,08) + (-7,22) + 0,5. (33,96) = -18,17 kN  
N_5 = 0,9. (42,90) + 1,3. (-30,36) = -0,86 kN  
N_5 = 0,9. (42,90) + 1,3. (-61,08) = -40,794 kN

- Cordón Superior

N_1= 1,4. (-45,43) = -63,60 kN  
N_2 = 1,2. (-45,43) + 1,6. (2,66) + 0,5. (-35,26) = -67,89 kN  
N_3 = 1,2. (-45,43) + 1,6. (-35,26) = -110,93 kN  
N_4 = 1,2. (-45,43) + 1,3. (58,31) + (2,66) + 0,5. (-35,26) = 6,32 kN  
N_4 = 1,2. (-45,43) + 1,3. (56,88) + (2,66) + 0,5. (-35,26) = 4,46 kN  
N_5 = 0,9. (-45,43) + 1,3. (58,31) = 34,92 kN  
N_5 = 0,9. (-45,43) + 1,3. (56,88) = 33,06 kN

- Diagonal

N_1= 1,4. (-19,45) [sic: 19,45] = 27,23 kN  
N_2 = 1,2. (19,45) + 1,6. (-0,62) + 0,5. (15,02) = 29,86 kN  
N_3 = 1,2. (19,45) + 1,6. (15,02) = 47,37 kN  
N_4 = 1,2. (19,45) + 1,3. (-17,78) + (-0,62) + 0,5. (15,02) = 7,116 kN  
N_4 = 1,2. (19,45) + 1,3. (-33,65) + (-0,62) + 0,5. (15,02) = -13,52 kN  
N_5 = 0,9. (19,45) + 1,3. (-17,78) = -5,61 kN  
N_5 = 0,9. (19,45) + 1,3. (-33,65) = -26,24 kN

- Montante

N_1= 1,4. (-14,91) = -20,874 kN

N_2 = 1,2. (-14,91) + 1,6. (0,47) + 0,5. (-11,52) = -22,90 kN  
N_3 = 1,2. (-14,91) + 1,6. (-11,52) = -36,324 kN  
N_4 = más favorable  
N_5 = 0,9. (-14,91) + 1,3. (13,63) = 4,3 kN  
N_5 = 0,9. (-14,91) + 1,3. (25,80) = 20,12 kN
