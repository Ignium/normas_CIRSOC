# Ejemplo 18. Solicitaciones requeridas en columnas de pórtico no arriostrado por el Método de Análisis Directo (MAD)

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 133–140.*

**EJEMPLO N°18**

Cálculo de las solicitaciones requeridas en columnas de pórtico no arriostrado (de nudos desplazables) por el Método de Análisis Directo (MAD).  
Aplicación de Capítulos B, C y Comentarios Capítulo C.

**Enunciado**

Determinar por el MAD las Resistencias Requeridas en las columnas del pórtico desplazable de la Figura Ej.18-1, sometido a las acciones de peso propio (D), sobrecarga de cubierta (L_r) y viento (W) sobre la cubierta y las paredes laterales (Figuras Ej.18-2a, Ej.18- 2b, Ej.18-2c y Ej. 18-2d). El pórtico tiene la misma geometría e iguales diagramas de carga que el del Ejemplo Nº 9.

**Figura Ej. 18-1**

![](figuras/fig-p133-1.jpg)

*Descripción de la figura:* el mismo pórtico de la Figura Ej. 9-1: dos tramos de 900 cm, columna C1 de 600 cm empotrada en la base, C2 central biarticulada, C3 de 800 cm articulada en la base y vigas V1 y V2.

**Figura Ej. 9-1**

**Figuras Ej. 18-2(a), 18-2(b), 18-2(c) y 18-2(d)**

![](figuras/fig-p133-2.jpg)

*Descripción de la figura:* cargas nominales sobre el pórtico, iguales a las del Ejemplo 9.

| Figura | Acción | Cubierta | Columna C1 | Columna C3 |
|---|---|---|---|---|
| Ej. 18-2(a) | Carga permanente (D) (peso propio) | 4,2 kN/m | — | — |
| Ej. 18-2(b) | Carga de mantenimiento de cubierta ($L_r$) | 4,8 kN/m | — | — |
| Ej. 18-2(c) | Viento $(W)_{ID}$ (→) | 4,2 kN/m | 4,62 kN/m | 3,36 kN/m |
| Ej. 18-2(d) | Viento $(W)_{DI}$ (←) | 2,94 kN/m | 3,36 kN/m | 4,62 kN/m |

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

Se aplicará la Sección C.2 del Capítulo C.

- Consideración de las imperfecciones iniciales

Se considerarán con el uso de cargas ficticias aplicando la Sección C.2.2(b)  
Las fuerzas horizontales adicionales se determinan por:

N_i = 0,002 Y_i Ec. (A-7-2)

Las fuerzas adicionales se deben aplicar:

(a) para Combinaciones de acciones solo con cargas gravitatorias: en ambos sentidos  
(b) para Combinaciones con fuerzas horizontales: en igual sentido que la resultante de ellas

Aunque se permite en este caso (Sección C.2.2(b)(4)) no aplicar la N_i en las combinaciones que tengan cargas horizontales se aplicarán en este caso como ejemplo.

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

Igual que en Combinación 2-1 N_i = 0,137 kN a C1 = 0,114 kN a C3 = 0,023 kN

Se aplican en dirección derecha-izquierda (⇐)

Se predimensiona la columna C_1 con un Momento de Inercia I_{C1} = 21.500 cm^4 ( en función de la deformación aceptable en servicio)  
Los momentos de inercia de las columnas C1 y C3, y las vigas V1 y V2 se plantean de forma relativa para la resolución del pórtico desplazable: (ver Figura Ej.18-3)  
I_{c1} = 1,5I, I_{c3} = I, I_{v1} = I_{v2} = I

![](figuras/fig-p136-1.jpg)

*Descripción de la figura:* momentos de inercia relativos del pórtico: $I_{C1}$ = 1,5; $I_{C3}$ = 1,0; $I_{V1}$ = 1,0; $I_{V2}$ = 1,0.

**Figura Ej. 18-3. Relación de I**

- Ajuste en la rigidez. (Seccción C.2.3)

Se plantea en el Modelo una rigidez reducida EI\* = (0,8E). I  
Se supone τ_b = 1 lo que deberá verificarse si (P_u/P_y) < 0,5 para todas las columnas

- Modelado de la estructura

A fin de garantizar la captación de los efectos P- δ se dividen las columnas que aportan rigidez lateral en 4 elementos de igual longitud. (Comentarios Capítulo C, Sección C-C.2.1) (Figura Ej. 18-4)

![](figuras/fig-p136-2.jpg)

*Descripción de la figura:* modelo del pórtico con las columnas C1 y C3 divididas en cuatro elementos iguales por medio de nudos intermedios; $I_{C1}$ = 1,5; $I_{C3}$ = 1,0; $I_{V1}$ = 1,0; $I_{V2}$ = 1,0.

**Figura Ej. 18-4**

Utilizando un programa que determina los efectos de Segundo Orden se obtienen los siguientes diagramas de Carga (C), Corte(V), Momento flector (M) y Normal (N) para las Combinaciones 1-1, 1-2, 2-1 y 2-2 ( Figuras Ej. 18-5(a), Ej. 18-5(b), Ej. 18-5(c) y Ej.18-5 (d) respectivamente.

![](figuras/fig-p137-2.jpg)

*Descripción de la figura:* diagramas de la Combinación 1-1 con efectos de segundo orden. Cargas: $q_{uv}$ = 12,72 kN/m, $N_{i1}$ = 0,4 kN y $N_{i2}$ = 0,07 kN, hacia la derecha.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 (de arriba abajo) | 40,74; 33,61; 26,37; 19,04; 11,65 | 4,94 | −50,71 |
| Columna C2 | — | — | −129,62 |
| Columna C3 (de arriba abajo) | 45,60; 34,56; 23,21; 11,66; 0 | 5,63 | −50,04 |
| Viga V1 | 40,74; tramo 57,34; 108,02 sobre C2 | 49,81; 64,67 | −10,91; +1,81 |
| Viga V2 | 108,02 sobre C2; tramo 54,6; 45,60 | 64,13; 50,35 | −12,71; 0,007 |

**Figura Ej. 18-5(a). Com. C.1-1**

![](figuras/fig-p137-3.jpg)

*Descripción de la figura:* diagramas de la Combinación 1-2 con efectos de segundo orden. Cargas: $q_{uv}$ = 12,72 kN/m, $N_{i1}$ = 0,4 kN y $N_{i2}$ = 0,07 kN, hacia la izquierda.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 (de arriba abajo) | 42,39; 33,87; 25,23; 16,51; 7,73 | 5,87 | −50,94 |
| Columna C2 | — | — | −129,42 |
| Columna C3 (de arriba abajo) | 45,14; 34,2; 22,97; 11,54; 0 | 5,58 | −50,01 |
| Viga V1 | 42,39; tramo 56,51; 107,72 sobre C2 | 50,03; 64,45 | −11,06; +1,66 |
| Viga V2 | 107,72 sobre C2; tramo «5499» [sic]; 45,14 | 64,15; 50,33 | −12,82; 0,097 |

*Nota de transcripción:* el momento de tramo de V2 figura como «5499», sin coma decimal (por los otros diagramas sería 54,99).

**Figura Ej. 18-5(b). Com. C.1-2**

![](figuras/fig-p138-1.jpg)

*Descripción de la figura:* diagramas de la Combinación 2-1 con efectos de segundo orden. Cargas: 6,93 kN/m sobre C1 y 5,04 kN/m sobre C3, hacia la derecha; 2,52 kN/m hacia arriba (succión) en la cubierta; fuerzas adicionales de 0,114 kN en C1 y 0,023 kN en C3, hacia la derecha.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 (de arriba abajo) | 62,12; 29,01; 19,28; 83,19; 162,8 | 16,75 arriba; 58,33 en la base | +19,39 |
| Columna C2 | — | — | +16,27 |
| Columna C3 (de arriba abajo) | 12,94; 20,47; 34,02; 26,94; 0 | 21,73 arriba; 18,59 en la base | +9,70 |
| Viga V1 | 61,74; 7,19 sobre C2 | 17,43; 5,39 | +18,67 |
| Viga V2 | 7,19 sobre C2; tramo 15,85; 12,94 | 10,78; 12,04 | +20,55 |

*Nota de transcripción:* en el nudo de C1 con V1 figuran dos momentos, 61,74 y 62,12. En C1 el original escribe «29.01» y «19,,28». En el extremo de C3 los valores de corte 12,04 y 21,73 están superpuestos al dibujo; la asignación a la viga y a la columna es una interpretación.

**Figura Ej. 18-5(c). Com. C.2-1**

![](figuras/fig-p138-3.jpg)

*Descripción de la figura:* diagramas de la Combinación 2-2 con efectos de segundo orden. Cargas: 5,04 kN/m sobre C1 y 6,93 kN/m sobre C3, hacia la izquierda; 0,63 kN/m hacia arriba (succión) en la cubierta; fuerzas adicionales de 0,114 kN en C1 y 0,023 kN en C3, hacia la izquierda.

| Elemento | Momentos (kNm) | Corte (kN) | Normal (kN) |
|---|---|---|---|
| Columna C1 (de arriba abajo) | 70,67; 20,27; 41,23; 114,03; 198,23 | 29,54 arriba; 59,78 en la base | −11,04 |
| Columna C2 | — | — | +19,7 |
| Columna C3 (de arriba abajo) | 4,64; 38,07; 53,08; 40,39; 0 | 28,28 arriba; 27,16 en la base | +2,68 |
| Viga V1 | 70,42; 25,34 sobre C2 | 7,72; 13,43 | −30,47 |
| Viga V2 | 25,34 sobre C2; 4,64 | 6,16; 0,46 | −28,43 |

*Nota de transcripción:* en el nudo de C1 con V1 figuran dos momentos, 70,42 y 70,67. El texto que sigue toma $M_u$ = 198,1 kNm para la base de C1; el diagrama indica 198,23, el mismo valor de la Figura Ej. 9-6(d).

**Figura Ej. 18-5(d). Com. C.2-2**

Dimensionado de la Columna C_1 (Sección C.3, Capítulo C)

Con las solicitaciones obtenidas del Análisis Estructural se dimensiona la Columna. Para obtener la Resistencia de Diseño a Compresión se toma k = 1,0

La Combinación crítica resulta la C.2-2 (Figura Ej. 18-5(d))

Las solicitaciones son M_u = 198,1 kNm N_u = - 11,04 kN (compresión)

Si se compara con las solicitaciones obtenidas por los otros métodos utilizados resulta para la misma Combinación crítica:

MAPO M_u = 200,54 kNm N_u = - 11,21 kN (EJEMPLO Nº 17, Pág. 4)

MLE M_u = 198,23 kNm N_u = - 11,21 kN (EJEMPLO Nº 17, Pág. 7)

**Las solicitaciones obtenidas por los tres métodos de Análisis son prácticamente las mismas.**

**La columna de sección cajón soldada indicada en la Figura Ej. 17-1 verificada a flexocompresión para el MAPO y el MLE puede ser mantenida.**

Verificación de condiciones de servicio ( Capítulo L, Sección L.4)

Se verifica el desplazamiento lateral máximo.Para la Combinación C.2-2 en servicio (en C_1). Se debe considerar para obtener las deformaciones la rifidez EI real o sea NO la EI\* reducida. Resulta: Δ_s = 2,63 cm

la relación (Δ_s/L_c) = 2,64 / 600 = (1/227) < (1/160) (Tabla L.3-1) VERIFICA

*Nota de transcripción:* el renglón anterior indica 2,63 cm.


**Observaciones sobre los resultados**

- Para la Combinación crítica la fuerza de compresión es muy pequeña por lo que no hay efectos de Segundo Orden, lo que se refleja en los resultados obtenidos. La pequeña diferencia entre el MAPO y los otros métodos se explica por lo siguiente: la fuerza adicional se determinó con una hipótesis de mayor deformación y reemplaza el efecto de Segundo Orden que ella produciría, lo que no se da para la columna dimensionada.

- Para visualizar mejor las diferencias en las solicitaciones que presentan los métodos se pueden analizar las solicitaciones de la columna C_1 para la Combinación C.1-1

MAPO (EJEMPLO Nº 9, Pág. 4) (Figura Ej. 9-4(a))

**M_{usup} = 38,09 kNm M_{uinf} = 18,17 kNm N_u = - 50,38 kN**

MLE (EJEMPLO Nº 9, Pág. 8) (Figura Ej. 9-6(a))

**M_{usup} = 41,48 kNm M_{uinf} = 10,13 kNm N_u = - 50,85 kN**

Con la Amplificación de Momentos de Primer Orden (B_2 = 1,045 B_1 =1) resultan:

**M_{usup} = 40,76 kNm M_{uinf} = 11,88 kNm**

MAD (EJEMPLO Nº 18, Pág. 5) (Figura Ej. 18-5(a))

**M_{usup} = 40,74 kNm M_{uinf} = 11,65 kNm N_u = - 50,71 kN**

Se observa:

Para el momento en el extremo superior el efecto de Segundo Orden disminuye el Momento flector. La disminución es mayor en el MAPO (efectos supuestos mayores a los reales). Los Valores del MLE y el MAD son similares, siendo el MAD mas preciso.

Para el momento en el extremo inferior el efecto de Segundo Orden aumenta el Momento Flector. El aumento es mayor en el MAPO (efectos supuestos mayores a los reales). Los Valores del MLE y el MAD son similares, siendo el MAD mas preciso.

La carga normal prácticamente no tiene variaciones por efecto de Segundo Orden.

- Se debe prestar atención al hecho de que en algunos casos (por ejemplo extremo superior de la columna C_1) los efectos de Segundo Orden disminuyen el momento flector para ambas direcciones de las fuerzas horizontales adicionales (ver Combinaciones C1-1 y C.1-2). Como estos efectos pueden no producirse, ello puede resultar inseguro si esta situación ocurre para la Combinación crítica. Por ello resulta conveniente chequear siempre los resultados del Análisi de Primer Orden.
