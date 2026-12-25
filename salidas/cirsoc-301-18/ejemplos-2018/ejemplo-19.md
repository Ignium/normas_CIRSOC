# Ejemplo 19. Solicitaciones requeridas en columna de pórtico de un piso y cuatro tramos a nudos desplazables por el MAD y el MLE

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 141–148.*

**EJEMPLO N°19**

Cálculo de solicitaciones requeridas en columna de pórtico de un piso y cuatro tramos a nudos desplazables por el MAD y el MLE.  
Aplicación de Capítulos B, C, E, F, H, Apéndices 7 y 8, y Comentarios Apéndice 7.

**Enunciado:**

(A) Cálculo de las Resistencias Requeridas en las columnas que aportan rigidez lateral del pórtico a nudos desplazables de la Figura Ej. 19-1, sometido a las acciones de Carga permanente (D) y Sobrecarga (L):  
(A.1) Por el Método de Análisis Directo ( MAD)  
(A.2) Por el Método de la Longitud Efectiva (MLE)

![](figuras/fig-p141-1.jpg)

*Descripción de la figura:* pórtico de un piso de 610 cm de altura y cuatro tramos de 915 cm (3660 cm en total), con $q_D$ = 5,84 kN/m y $q_L$ = 17,51 kN/m en toda la cubierta. Solo el segundo tramo es rígido: columnas C1 y C2 (IW12x65) con la viga V (IW18x40); las demás columnas y vigas son biarticuladas. C1 y C2 están articuladas en la base.

**Figura Ej. 19-1**

- De IRAM-IAS U 500-215-6

Columnas C1 y C2: IW12x65 A_g = 123,2 cm^2 I_x = 22.185 cm^4 Z_x = 1.586 cm^4

**I_y = 7.242 cm^4 J = 90,7 cm^4**

Viga V: IW18x40 A_g = 76,13 cm^2 I_x = 25.473 cm^4 Z_x = 1.285 cm^4

**I_y = 795 cm^4 J = 33,7 cm^4**

- Material: Acero F24 F_y = 235 MPa

**Combinación de acciones**

De acuerdo al capítulo B (sección B.2.2), la Resistencia Requerida surge de la combinación crítica de las siguientes combinaciones de las acciones actuantes (D y L):

1,4 D (B.2-1)  
1,2 D + 1,6 L (B.2-3)

**La Combinación Crítica es la (B.2-3)**

q_u = 1,2x5,84 + 1,6x17,51 = 35,02 kN/m

**(A) DETERMINACIÓN DE LAS RESISTENCIAS REQUERIDAS**

**(A.1).- POR EL MÉTODO DE ANÁLISIS DIRECTO ( MAD)**

Se aplicará la Sección C.2 del Capítulo C.

Según la Sección C.2.1(4) se debe incluir en el Análisis de Segundo Orden el efecto desestabilizante de las columnas que no aportan rigidez lateral. En este caso son las tres columnas diferentes de las C! y C2. Para incluirlas en el Análisis se plantea el modelo indicado en la Figura Ej. 19-2. Se une al pórtico que aporta rigidez lateral una columna biarticulada equivalente cargada con la carga que reciben las tres columnas que no aportan rigidez lateral y unida a aquel con una viga biarticulada con rigidez similar a la viga del pórtico rígido.

![](figuras/fig-p142-1.jpg)

*Descripción de la figura:* modelo de cálculo: pórtico rígido C1-V-C2 de 915 cm de luz y 610 cm de altura con $q_u$ = 35,02 kN/m, 160,2 kN sobre cada columna y una fuerza horizontal de 2,564 kN en el nudo superior de C1; a 300 cm de C2, columna biarticulada equivalente con 640,8 kN, unida por una viga biarticulada (2V).

**Figura Ej. 19-2**

Las cargas trasmitidas a las columnas son:

a C1 35,02 kN/m x (9,15 m /2) = 160,2 kN  
a C2 35,02 kN/m x (9,15 m /2) = 160,2 kN  
a columna equivalente 35,02 kN/mx[9,15 mx0,5 + 9,15 mx1,5] = 640,8 kN

- Consideración de las imperfecciones iniciales

Se considerarán con el uso de cargas ficticias aplicando la Sección C.2.2(b)  
Las fuerzas horizontales adicionales se determinan por:

**N_i = 0,002 Y_i**

Las fuerzas adicionales se deben aplicar: para Combinaciones de acciones solo con cargas gravitatorias: en ambos sentidos. En este caso siendo el pórtico rígido simétrico en dimensiones, rigideces y cargas pueden aplicarse en un solo sentido..

La carga gravitatoria total aplicada en el piso Y_1 es:

Y_1 = 160,2 + 160,2 + 640,8 + 35,02x9,15 = 1281,6 kN

La fuerza horizontal adicional N_1 = 0,002x1281,6 = 2,564 kN

- Ajuste en la rigidez. (Seccción C.2.3)

Se plantea en el Modelo una rigidez reducida EI\* = (0,8E). I y EA\* = (0,8E). A

Se verifica si (P_u/P_y) < 0,5 para todas las columnas que aportan rigidez lateral

P_y = A_g.F_y.(10)^{-1} = 123,2 cm^2x235 MPax0,1 = 2825 kN  
P_u = 160,2 +35,02x9,15x0,5 = 320,4 kN  
P_u/ P_y = 320,4/2825 = 0,12 < 0,5 ⇒ τ_b = 1

- Modelado de la estructura

A fin de garantizar la captación de los efectos P- δ globales se dividen las columnas que aportan rigidez lateral en 4 elementos de igual longitud. (Comentarios Capítulo C, Sección C- C.2.1) (Figura Ej. 19-3)

![](figuras/fig-p143-1.jpg)

*Descripción de la figura:* el mismo modelo con las columnas C1 y C2 divididas en cuatro elementos iguales por tres nudos intermedios.

**Figura Ej. 19-3**

Utilizando un programa que determina los efectos de Segundo Orden P-Δ, se obtienen los diagramas de Momento flector (M), Corte(V), Normal (N)y deformaciones (Figura Ej. 19-4).

![](figuras/fig-p143-2.jpg)

*Descripción de la figura:* diagramas de segundo orden del pórtico rígido.

| Elemento | M (kNm) | V (kN) | N (kN) | Δ (cm) |
|---|---|---|---|---|
| Columna C1 | 147,6 arriba; 0 en la base | 24,2 | −318 | 0,758 arriba |
| Columna C2 | 172,7 arriba; 0 en la base | 28,3 | −322,4 | 0,74 arriba |
| Viga V | 147,6; tramo 206,2; 172,7 | 157,4; 163 | −27,1 | — |

**Figura Ej. 19-4**

- Resistencias Requeridas de Columnas C1 y C2 determinadas por el MAD

**M_u = 172,7 kNm N_u = 322,4 kN V_u = 28,3 kN**

**(A.2).- POR EL MÉTODO DE LA LONGITUD EFECTIVA ( MLE)**

Se aplicará la Sección 7.2 del Apéndice 7

- Se verifican las condiciones para poder utilizar el MLE. (Apéndice 7, Sección 7.2.1)

(1) La estructura soporta las cargas gravitatorias (D y L) con columnas verticales. VERIFICA

(2) Se supone que se cumple la relación Δ_{2do}/Δ_{1ro} ≤ 1,5 bajo cargas mayoradas. Se verificará su cumplimiento con el cálculo del Factor B_2.

- Se realizará un Análisis Elástico de Primer Orden utilizando la rigidez nominal de los elementos estructurales (EI y EA). (Sección 7.2.2)
- Se utilizará el Método Aproximado de Amplificación de Momentos de Primer Orden para determinar los efectos de Segundo Orden (Apéndice 8)
- Determinación de las fuerzas horizontales adicionales. (Sección 7.2.2(a)(5) y Sección C.2.2(b)))

Según la Sección 7.2.2 (a)(4) se debe incluir en el Análisis el efecto desestabilizante de las columnas que no aportan rigidez lateral. En este caso son las tres columnas diferentes de las C! y C2. Para incluirlas en el Análisis se plantea el mismo modelo utilizado para el MAD indicado en la Figura Ej. 19-5. Se une al pórtico que aporta rigidez lateral una columna biarticulada equivalente cargada con la carga que reciben las tres columnas que no aportan rigidez lateral y unida a aquel con una viga biarticulada con rigidez similar a la viga del pórtico rígido.

![](figuras/fig-p144-1.jpg)

*Descripción de la figura:* el mismo modelo de la Figura Ej. 19-2: pórtico rígido C1-V-C2 de 915 cm × 610 cm con $q_u$ = 35,02 kN/m, 160,2 kN sobre cada columna y 2,564 kN horizontal; columna biarticulada equivalente a 300 cm con 640,8 kN.

**Figura Ej. 19-5**

- Consideración de las imperfecciones iniciales

Las fuerzas horizontales adicionales se determinan por:

**N_i = 0,002 Y_i**

Las fuerzas adicionales se deben aplicar: para Combinaciones de acciones solo con cargas gravitatorias: en ambos sentidos. En este caso siendo el pórtico rígido simétrico en dimensiones, rigideces y cargas pueden aplicarse en un solo sentido..

Resulta la misma fuerza horizontal adicional del MAD

La fuerza horizontal adicional N_1 = 0,002x1281,6 = 2,564 kN

- Análisis de Primer Orden

Con el Modelo indicado y las rigideces nominales sin reducir se obtienen los diagramas de Momento flector (M), Corte(V), Normal (N) y deformaciones (Figura Ej. 19-6)

![](figuras/fig-p145-1.jpg)

*Descripción de la figura:* diagramas de primer orden del pórtico rígido.

| Elemento | M (kNm) | V (kN) | N (kN) | Δ (cm) |
|---|---|---|---|---|
| Columna C1 | 152,9 arriba; 0 en la base | 25,1 | −318,6 | 0,376 arriba |
| Columna C2 | 168,5 arriba; 0 en la base | 27,7 | −322,2 | 0,36 arriba |
| Viga V | 152,9; tramo 205,4; 168,5 | 158,5; 161,9 | −27,62 | — |

**Figura Ej. 19-6**

- Momentos de Segundo Orden determinados por el Método Aproximado de Amplificación de Momentos de Primer Orden (Apéndice 8)

- Cálculo de B_2 (Sección 8.2.2) (Todas las columnas tienen igual altura)

$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{P_{eT}}} \ge 1 \qquad \text{Ec. (A-8-6)} $$

$$ P_{eT} = R_{M}\dfrac{L\sum H}{\Delta_{oH}} \qquad \text{Ec. (A-8-7)} $$

$$ R_{M} = 1 - 0{,}15(\sum P_{mf}/\sum P_{u}) \qquad \text{Ec. (A-8-8)} $$

Σ P_{mf} = 160,2x2 + 35,02x9,15 = 640,8 kN  
Σ P_u = 160,2x2 + 35,02x9,15 + 640,8 = 1281,6 kN  
R_M = 1-0,15x(640,8/1281,6) = 0,925  
P_{eT} = 0,925x [(610x2,564)/(0,36)]= 4.019 kN

$$ B_{2} = \dfrac{1}{1 - \dfrac{1.281{,}6}{4.019}} = 1{,}468 \ge 1 \qquad \text{Resulta } B_{2} = 1{,}468 < 1{,}5 \;\Rightarrow\; \text{es aplicable el MLE} $$

- Cálculo de B_1 (Sección 8.2.1)

$$ B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \qquad \text{Ec. (A-8-3)} $$

C_m = 0,6 – 0,4 (M_1/ M_2) = 0,6- 0,4x(+0/168,5) = 0,6 Ec. (A-8-4)

$$ P_{e1} = \dfrac{\pi^{2}EI^{*}}{(k_{1}L)^{2}}(10)^{-1} = \dfrac{\pi^{2} \times 200.000 \times 22.185}{(1 \times 610)^{2}}(10)^{-1} = 11.769\text{ kN} \qquad \text{Ec. (A-8-5)} $$

$$ B_{1} = \dfrac{0{,}6}{\left[1 - \dfrac{322{,}2}{11.769}\right]} = 0{,}62 < 1{,}0 \qquad \text{Luego } B_{1} = 1{,}00 $$

**- Amplificación de Momentos flectores**

Se determinan los Momentos flectores M_{nt} y M_{lt} con un Análisis de Primer Orden sobre los siguientes Modelos (Figura Ej. 19-7):

![](figuras/fig-p146-4.jpg)

*Descripción de la figura:* modelos de primer orden. Para $M_{nt}$: el modelo de la Figura Ej. 19-5 con todas las cargas y un tope que impide el desplazamiento lateral en el extremo de la viga 2V. Para $M_{lt}$: el mismo pórtico sin cargas gravitatorias, con la reacción del tope cambiada de signo ($-R_{tope}$).

Para M_{nt}

Para M_{lt}

**Figura Ej. 19-7**

Resultan las siguientes solicitaciones (Figura Ej. 19-8)

![](figuras/fig-p146-5.jpg)

*Descripción de la figura:* diagramas de $M_{nt}$ y de $M_{lt}$ en el pórtico rígido, con $-R_{tope}$ = 2,50 kN. Reacciones en C2: $P_{nt}$ = 320,3 kN y $P_{lt}$ = 1,67 kN.

| Elemento | $M_{nt}$ (kNm) | $M_{lt}$ |
|---|---|---|
| Columna C1, extremo superior | 160,5 | 7,62 |
| Viga V, tramo | 205,4 | — |
| Columna C2, extremo superior | 160,9 | 7,62 |

*Nota de transcripción:* el original rotula el diagrama de $M_{lt}$ con «(kN)»; son momentos, en kNm.

**P_{nt} = 320,3 kN P_{lt} = 1,67 kN**  
**Figura Ej. 19-8**

Las solicitaciones de Segundo Orden en la Columna C2 analizada son:

Momento Flector M_u = B_1.M_{nt} + B_2.M_{lt} Ec. (A-8-1)

M_u = 1x160,9 + 1,468x7,62 = 172,1 kNm

El efecto de Segundo Orden incrementa el Momento en (172,1/168,5)-1 = 2,2%

Esfuerzo Normal P_u = P_{nt} + B_2.P_{lt} Ec. (A-8-2)

P_u = 320,3+1,468x1,67 = 322,8 kN

- Resistencias Requeridas de Columnas C1 y C2 determinadas por el MEL

**M_u = 172,1 kNm N_u = 322,8 kN V_u = 28,2 kN**

- Determinación del Factor de Longitud efectiva k de las columnas C1 y C2

De acuerdo a la Sección 7.2.3(2) del Apéndice 7 se utilizarán los métodos del Comentario del Apéndice 7. Se determinará la longitud efectiva de las columnas C1 y C2 mediante el Método de la Rigidez de Piso dado que las columnas tienen la misma altura.

$$ k_{2} = \sqrt{\dfrac{\sum P_{u}}{(0{,}85 + 0{,}15R_{L})P_{u}}\left(\dfrac{\pi^{2}EI}{10L^{2}}\right)\left(\dfrac{\Delta_{oH}}{L \cdot \sum H}\right)} \ge \sqrt{\dfrac{\pi^{2}EI}{10L^{2}}\left(\dfrac{\Delta_{oH}}{1{,}7HL}\right)} \qquad \text{Ec. (C-A-7-5)} $$

R_L = (ΣP_{u sin rig.lateral} / Σ P_u) = (640,8/1281,6) = 0,50

$$ k_{2} = \sqrt{\dfrac{1261{,}8 \text{ [sic]}}{(0{,}85 + 0{,}15 \times 0{,}5) \times 322{,}8}\left(\dfrac{\pi^{2} \times 200000 \times 22185}{10 \times 610^{2}}\right)\left(\dfrac{0{,}36}{610 \times 2{,}564}\right)} = 3{,}38 > 0{,}38 $$

$$ \sqrt{\dfrac{\pi^{2}EI}{10L^{2}}\left(\dfrac{\Delta_{oH}}{1{,}7HL}\right)} = \sqrt{\dfrac{\pi^{2} \times 200000 \times 22185}{10 \times 610^{2}}\left(\dfrac{0{,}36}{1{,}7 \times 28{,}2 \times 610}\right)} = 0{,}38 $$

*Nota de transcripción:* $\sum P_u$ es 1281,6 kN en el resto del ejemplo; con ese valor $k_2$ da 3,41.

**Factor de Longitud efectiva para C1 y C2 k_2 = 3,38**

- OBSERVACIÓN

Si se utiliza el nomograma para determinar el k_{n2} y se hace la corrección por las columnas que no aportan rigidez lateral por el Método del Pandeo de Piso se debe hacer la siguiente observación:  
Para usar el nomograma se recomienda en los Comentarios (Figura C-A.7.2-2) considerar para columna articulada en la base G_A = 10 en lugar del teórico, pues las bases de las columnas reales suelen siempre presentar una restricción al giro, por mas que se proyecten como articulaciones.

Sin embargo en el modelo utilizado para determinar las solicitaciones requeridas y para determinar los desplazamientos (Figura Ej. 19-5) se han supuesto las columnas perfectamente articuladas en su base. Por ello van a existir diferencias en los valores de k_2 determinados de una u otra forma. Ello también ocurrirá con el valor de B_2 si este se determina con la Ecuación (A-8-9) de la Sección 8.2.2 del Apéndice 8, que utiliza el k_2 para calcular los P_{e2}.  
Se muestran las diferencias en el pórtico y la columna analizada.

Para C1 G_B = (22185/ 610)/(25473/915) = 1,31 Se supone G_A = 10  
Del nomograma para desplazamiento lateral permitido k_{n2} = 2,0

Resulta por el Método de Pandeo de Piso

$$ k_{2} = \sqrt{\dfrac{\dfrac{\pi^{2}EI}{10L^{2}}}{P_{u}}\left(\dfrac{\sum P_{u}}{\sum \dfrac{\pi^{2}EI}{10(k_{n2}L)^{2}}}\right)} = \sqrt{\dfrac{\dfrac{\pi^{2} \times 200000 \times 22185}{10 \times 610^{2}}}{322{,}8}\left(\dfrac{1281{,}6}{2 \times \dfrac{\pi^{2} \times 200000 \times 22185}{10 \times (2 \times 610)^{2}}}\right)} = 2{,}82 $$

y el B_2 y el P_{e2} por las Ecuaciones (A-8-9) y (A-8-10) respectivamente

$$ P_{e2} = \dfrac{\pi^{2} \times 200000 \times 22185}{(2 \times 610)^{2}}(10)^{-1} = 2943\text{ kN} $$

$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{e2}}} = \dfrac{1}{1 - \dfrac{1281{,}6}{2 \times 2943}} = 1{,}28 $$

El Momento de Segundo Orden amplificado resulta M_u =1x160,9 + 1,28x7,62 = 170,7 kNm

**Como se observa las diferencias en este caso no son apreciables porque los efectos de Segundo Orden son pequeños pero se debe considerar lo observado para casos con mayores efectos de Segundo Orden**

Para obtener el k_2 = 3,38 es necesario un k_{n2} = 2,397  
Este valor se obtiene del nomograma con G_B= 1,31 y G_A = 55 lo que implica una restricción menor en la base real.  
Con este valor resulta P_{e2} = 2048,8 kN  
y B_2 = 1,46 valor similar al obtenido por el otro método.

Para considerar el efecto de restricción al giro en la base en el Modelo de Análisis se debe colocar un resorte con cierta rigidez al giro en el extremo inferior de la columna. Con ello las solicitaciones en la columna resultarán menores.
