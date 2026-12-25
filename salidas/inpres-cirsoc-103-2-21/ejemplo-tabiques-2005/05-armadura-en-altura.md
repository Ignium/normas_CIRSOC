# 1.4. Diseño en altura de la armadura en los tabiques (T1X–T5Y)

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «P.I.» es la Parte I-1991 y «R.P.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Tabiques en Voladizo de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (mayo 2008), páginas 80–93.*

Con los parámetros reglamentarios establecidos, se continúa con el diseño de la disposición de armadura longitudinal en altura.

#### 1.4.1. Tabique (T1X)

##### 1.4.1. a. Factor de sobrerresistencia flexional

**[3.5.6.3., R.P.II.]**

La armadura dispuesta en la base del tabique T1X es:

A_{Total}: 102 φ25 = 50080mm^2  
Con esta armadura, se determinó que el momento nominal real de la sección (M_n^{w}), resulta:

M_n^{w} = 60120,0 KNm  
El factor de sobrerresistencia flexional se define:

$$ \phi_w^o = \dfrac{M_w^o}{M_E^w} = \dfrac{\lambda_o M_n^{w}}{M_E^w} $$

Los valores del momento en el tabique (T1X) generado por las fuerzas horizontales solamente, se presentan en la tabla siguiente:

| Nivel | Tabique | Estado de Carga | Corte V_x [KN] | Momento M_x [KNm] |
|---|---|---|---|---|
| 10 | TX1 | FX2 | 556,06 | -189,523 |
| 10 | TX1 | FX2 | 556,06 | 1478,664 |
| 9 | TX1 | FX2 | 1084,4 | 943,91 |
| 9 | TX1 | FX2 | 1084,4 | 4197,111 |
| 8 | TX1 | FX2 | 1553,35 | 3325,667 |
| 8 | TX1 | FX2 | 1553,35 | 8141,064 |
| 7 | TX1 | FX2 | 1985,88 | 5973,431 |
| 7 | TX1 | FX2 | 1985,88 | 12129,646 |
| 6 | TX1 | FX2 | 2397,41 | 10136,074 |
| 6 | TX1 | FX2 | 2397,41 | 17568,04 |
| 5 | TX1 | FX2 | 2747,77 | 15235,831 |
| 5 | TX1 | FX2 | 2747,77 | 23753,927 |
| 4 | TX1 | FX2 | 3030,03 | 21085,851 |
| 4 | TX1 | FX2 | 3030,03 | 30781,956 |
| 3 | TX1 | FX2 | 3249,78 | 24894,461 |
| 3 | TX1 | FX2 | 3249,78 | 35293,748 |
| 2 | TX1 | FX2 | 3442,34 | 31502,412 |
| 2 | TX1 | FX2 | 3442,34 | 42517,895 |
| 1 | TX1 | FX2 | 3575,7 | 37613,929 |
| 1 | TX1 | FX2 | 3575,7 | 53704,598 |

En cada nivel, el primer valor es el del capitel y el segundo el de la base (compárese con las solicitaciones máximas del punto 1.3.1).

**Momento en el TABIQUE (T1X)**  
**generado por las fuerzas horizontales solamente (KNm)**

$$ \phi_w^o = \dfrac{1{,}40 \times 62583{,}4\ KNm}{53704{,}6\ KNm} = 1{,}63 $$

*Nota de transcripción:* el original usa tres valores distintos para el momento nominal en la base del tabique T1X: 62192 KNm en el punto 1.3.3, 60120,0 KNm al comienzo de este punto y 62583,4 KNm en esta fórmula.

La zona de potencial formación de rotulas plásticas (Z. P. R. P) está definida como la mayor longitud que surge entre los siguientes parámetros:

L_w = 7,0 m (Abarca todo el primer nivel y gran parte del segundo)

h_w / 6 = 5,42 m.

Fuera de la zona de formación potencial de rótulas plásticas, el momento resistente de la sección debe ser mayor que: el momento último resultante de la combinación crítica de estados de cargas, afectado por el factor de sobrerresistencia flexional, anteriormente determinado.

| Nivel | Tabique | Estado de Cargas | Carga axial P [KN] | Corte V_x [KN] | Momento M_x [KNm] |
|---|---|---|---|---|---|
| 10 | T1X | COMB10 | -134,68 | 555,66 | 1482,3 |
| 9 | T1X | COMB10 | -266,62 | 1082,42 | 4199,4 |
| 8 | T1X | COMB10 | -401,49 | 1552,35 | 8144,4 |
| 7 | T1X | COMB10 | -562,54 | 1984,22 | 12131,5 |
| 6 | T1X | COMB10 | -737,99 | 2396,02 | 17569,8 |
| 5 | T1X | COMB10 | -913,44 | 2746,6 | 23756,0 |
| 4 | T1X | COMB10 | -1093,24 | 3029 | 30784,5 |
| 3 | T1X | COMB10 | -1274,16 | 3248,57 | 35295,8 |
| 2 | T1X | COMB10 | -1494,91 | 3441,5 | 42520,8 |
| 1 | T1X | COMB4 | -2509,76 | 3574,23 | 53712,0 |

**Solicitaciones últimas (máximas)**  
**resultantes de la combinación de estados de cargas**

Con un criterio compatible con el utilizado para determinar la armadura a disponer en la sección de base del tabique, se define la armadura en los niveles superiores del elemento (3º a 10º Nivel, fuera de la Z. P. R. P.), siguiendo el diagrama de demanda flexional y aplicando el correspondiente factor de sobrerresistencia flexional, para cumplir los objetivos de diseño sismorresistente.

| Carga axial P_u [KN] | Momento M_u [KNm] | Tracción T [KN] | Factor de Sobrerres. φ_w^{o} | A_s req (tot) [cm^2] | A_s req [cm^2/m] |
|---|---|---|---|---|---|
| -134,68 | 1482,32 | 258,38 | 1,63 | 20,06 | 1,43 |
| -266,62 | 4199,41 | 820,40 | 1,63 | 63,68 | 4,55 |
| -401,49 | 8144,39 | 1680,02 | 1,63 | 130,40 | 9,31 |
| -562,54 | 12131,46 | 2529,78 | 1,63 | 196,36 | 14,03 |
| -737,99 | 17569,76 | 3722,85 | 1,63 | 288,96 | 20,64 |
| -913,44 | 23756,02 | 5098,58 | 1,63 | 395,75 | 28,27 |
| -1093,24 | 30784,55 | 6676,64 | 1,63 | 518,23 | 37,02 |
| -1274,16 | 35295,79 | 7639,12 | 1,63 | 592,94 | 42,35 |
| -1494,91 | 42520,80 | 9233,66 | 1,63 | 439,70 | 31,41 |
| -1790,60 | 53709,00 | 11185,90 | 1,63 | 558,97 | 39,93 |

Las filas van del nivel 10 (primera) al nivel 1 (última); el original no las numera.

*Nota de transcripción:* en la última fila (nivel 1) la tracción T = 11185,90 KN corresponde a la combinación 4 (P_u = 2509,8 KN). Con la carga axial de la fila resulta T = 11738,4 KN, que es el valor con el que se obtiene la armadura de 558,97 cm^2 (véase el punto 1.3.2. c). Las dos últimas filas no están multiplicadas por φ_w^{o}.

**Armadura requerida en los distintos niveles del tabique**  
**aplicando el método aproximado**

Como antes se especificó, la armadura mínima a proveer en el nivel superior estará regida por la cuantía mínima establecida para dicho nivel, es decir:

La cuantía mínima total de armadura longitudinal a proveer en el último nivel:

ρ_l ≥ 0,0017 b_i L_w; 0,0017 × (20 × 700) cm^2 = 23,8 cm^2

En este caso, en que se está trabajando con tabiques sin cabezales, antiguamente se consideraban dos formas posibles de distribuir la armadura total requerida en el tabique:

a) Armadura uniformemente distribuida en dos capas a lo largo del tabique.

b) Parte de la armadura con mayor concentración en los bordes comprimidos del tabique, y el resto de la armadura necesaria, distribuida en forma uniforme en la zona central del mismo.

En este caso, al igual que en todos los casos en que se trabaje con tabiques sin cabezales, lo recomendable es aplicar el criterio (a).

El tipo de comportamiento de ambos diseños presenta ciertas diferencias, que hacen que el primero sea más eficiente; y es por ello que a continuación se detallan las mismas:

En el caso (a): A medida que la solicitación de flexión en el tabique va aumentando, el eje neutro del mismo se va desplazando hasta llegar prácticamente al borde del mismo, haciendo que toda la longitud del tabique quede sometida a tracción y por lo tanto, que toda la armadura dispuesta esté efectivamente trabajando, cuando se llega al estado último.

En el caso (b): Al concentrar armadura en los extremos del tabique, la resistencia se concentra también en dichos extremos, y por lo tanto el comportamiento que se había supuesto (distribución uniforme en toda la longitud), ya no se mantiene el criterio de que la totalidad de la armadura dispuesta esté trabajando en forma simultánea, cuando el elemento alcanza el estado último.

Además, otra consideración a tener en cuenta en este caso, es el mayor confinamiento que se debe brindar a la armadura longitudinal dispuesta en los extremos del tabique.

Para este ejemplo se dispuso la armadura según lo establecido en el caso (a)

Por medio del método empleado para verificar la armadura dispuesta en la base del tabique, se verifica la armadura en algunos niveles característicos del edificio, considerando el factor de sobrerresistencia flexional antes definido.

**Nivel 3**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{35295{,}8\ KNm \times 1{,}63}{0{,}9} = 63924{,}6\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 3 | 1459,7 | 63714,0 |

El momento nominal de la armadura provista es: M_n^{w} = 63714,0 KNm

La armadura a disponer será: (106 φ25 = 52046 mm^2)

Se precisa mayor armadura que la prevista en la base del tabique, por lo tanto dicha armadura se deberá prolongar hasta este sector

**Nivel 4**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{30784{,}5\ KNm \times 1{,}63}{0{,}9} = 55754{,}2\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 4 | 1604,7 | 56067,6 |

El momento nominal de la armadura provista es: M_n^{w} = 56067,6 KNm  
Se reducirá la armadura provista en la base del tabique a (32 φ20 + 74 φ25 = 46380 mm^2)

**Nivel 5**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{23756\ KNm \times 1{,}63}{0{,}9} = 43024{,}8\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 5 | 1391,2 | 47446,2 |

El momento nominal de la armadura provista es: M_n^{w} = 47446,2 KNm  
Se reducirá la armadura a (84 φ20 + 22 φ25 = 37180 mm^2)

**Nivel 7**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{12131{,}5\ KNm \times 1{,}63}{0{,}9} = 21971{,}5\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 7 | 851,6 | 24192,6 |

El momento nominal de la armadura provista es: M_n^{w} = 24192,6 KNm  
Se reducirá la armadura a (54 φ20 = 16956 mm^2)

**Nivel 8**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{8144{,}4\ KNm \times 1{,}63}{0{,}9} = 14750{,}4\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 8 | 742,1 | 20584,5 |

El momento nominal de la armadura provista es: M_n^{w} = 20584,5 KNm

Se reducirá la armadura a (26 φ16 + 28 φ20 = 13992 mm^2)

**Nivel 9**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{4199{,}4\ KNm \times 1{,}63}{0{,}9} = 7605{,}6\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 9 | 519,6 | 13182,7 |

El momento nominal de la armadura provista es: M_n^{w} = 13182,7 KNm

Se reducirá la armadura a (26 φ16 + 28 φ12 = 8364 mm^2)

**NOTA IMPORTANTE:**

De la comparación entre los valores de sección de armadura longitudinal total requerida para cada nivel del tabique obtenidos aplicando el método aproximado descripto en el punto 1.3.2.c, página 55, cuyos resultados se resumen en la planilla (página 82), con los que resultan de la aplicación del “Método del Bloque Equivalente de Tensiones” (1.3.3.1. - página 60), se observa que del primer método (aproximado) surgen valores un diez por ciento (10 %) mayores que los obtenidos con el segundo.

Es importante destacar que la precisión antes mencionada se obtiene sólo en los casos en que existe regularidad de masas y rigideces tanto en planta como en elevación.

##### 1.4.1. b. Interrupción en altura de la armadura longitudinal

**[3.5.5., R.P.II.]**

La reducción en altura de la armadura longitudinal, se realiza en una forma racional, cumpliendo con la demanda de momento en cada sección del tabique y con la longitud de anclaje (según lo establece el Reglamento CIRSOC 201), correspondiente de las barras dispuestas.

Desde la base hasta el Nivel 4 = + 12,60 m.

- Longitud de anclaje en la base (l_e = 0,94 m)

- Longitud de empalme (l_e = 1,70 m).

Armadura total = 106 φ25 (separación = 135 mm.) (A_{s total} = 52046 mm^2)

Desde el Nivel 4 (+12,60 m) hasta el Nivel 5 = + 15,80 m.

- Longitud de empalme (l_e = 1,70 m).

Armadura total = 32 φ20 + 74 φ25 (separación = 135 mm) (A_{s total} = 46380 mm^2)

Desde el Nivel 5 (+15,80 m) hasta el Nivel 8 = + 25,10 m.

- Longitud de empalme (l_e = 1,70 m).

Armadura por cara = 84 φ20 + 22 φ25 (separación = 135 mm) (A_{s total} = 37180 mm^2)

Desde el Nivel 8 (+25,10 m) hasta el Nivel 9 = + 29,5 m.

- Longitud de empalme (l_e = 1,35 m).

Armadura por cara = 54 φ20 (separación = 270 mm) (A_{s total} = 16956 mm^2)

Desde el Nivel 9 (+ 29,5 m) hasta el Nivel Superior = + 32,5 m.

- Longitud de empalme (l_e = 1,10 m).

Armadura por cara = 26 φ16 + 28 φ12 (separación = 270 mm) (A_{s total} = 8364 mm^2)

En la siguiente figura se presentan los diagramas correspondientes a “Demanda flexional” y “Capacidad flexional” de la armadura realmente provista en el tabique, corregida por decalaje.

![](figuras/fig-p086-1.jpg)

*Descripción de la figura:* demanda y capacidad a flexión en la altura del tabique T1X. Se dibujan el diagrama de momento, la variación sugerida, la resistencia nominal mínima a flexión (constante en una altura L_w desde la base) y, por fuera, la línea escalonada de la «resistencia real de la armadura dispuesta», que en todos los niveles supera a la anterior.

| Altura de la sección | Momento de demanda [KNm] |
|---|---|
| Base | 53712 |
| Nivel 1 | 42521 |
| Nivel 2 | 35296 |
| Nivel 3 | 30785 |
| Nivel 4 | 23756 |
| Nivel 5 | 17570 |
| Nivel 6 | 12132 |
| Nivel 7 | 8144 |
| Nivel 8 | 4199 |
| Nivel 9 | 1482 |

| Tramo | Armadura A_{sl} |
|---|---|
| Desde la base hasta 12,6 m | 106 φ25 |
| De 12,6 m a 15,8 m | 32 φ20 + 74 φ25 |
| De 15,8 m a 25,1 m | 84 φ20 + 22 φ25 |
| De 25,1 m a 29,5 m | 54 φ20 |
| De 29,5 m al extremo superior | 26 φ16 + 28 φ12 |

**Fig. 26.a: ESQUEMA DE DEMANDA FLEXIONAL vs. CAPACIDAD (T1X)**

![](figuras/fig-p087-1.jpg)

*Descripción de la figura:* cortes verticales de un tabique exterior y de uno interior, con las barras de cada cara y sus empalmes por yuxtaposición. Cuando el espesor se reduce, las barras se desvían con pendiente 6:1 (detalle). La longitud de anclaje en la base es L_a = 0,94 m, y los empalmes de la zona inferior están separados 6,1 m. Los tramos de armadura son los de la figura 26.a, a 12,6 m, 15,8 m, 25,1 m y 29,5 m de la base: 106 φ25; 32 φ20 + 74 φ25; 84 φ20 + 22 φ25; 54 φ20 y 26 φ16 + 28 φ12.

**Fig. 26.b: ARMADURA PROVISTA E INTERRUPCIÓN EN ALTURA (T1X)**

#### 1.4.2. Tabique (T5Y)

##### 1.4.2. a. Factor de sobre resistencia flexional

**[3.5.6.3., R.P.II.]**

La armadura dispuesta en la base del tabique T5Y es:

A_{Total}: 80 φ20 [sic: 86 φ20] = 27004mm^2  
Con esta armadura, se determinó que el momento nominal real de la sección (M_n^{w}) resulta:

M_n^{w} = 43813,4 KNm

El factor de sobrerresistencia flexional se define:

$$ \phi_w^o = \dfrac{M_w^o}{M_E^w} = \dfrac{\lambda_o M_n^{w}}{M_E^w} $$

Los valores del momento en el tabique T1X [sic: T5Y] generado por las fuerzas horizontales solamente, se presentan en la tabla siguiente:

| Nivel | Tabique | Estado de Cargas | Corte V_y [KN] | Momento M_y [KNm] |
|---|---|---|---|---|
| 10 | TY5 | FY | 431,6 | -363,8 |
| 10 | TY5 | FY | 431,6 | 930,8 |
| 9 | TY5 | FY | 781,7 | 583,9 |
| 9 | TY5 | FY | 781,7 | 2928,9 |
| 8 | TY5 | FY | 1104,6 | 2367,1 |
| 8 | TY5 | FY | 1104,6 | 5791,3 |
| 7 | TY5 | FY | 1416,0 | 4392,4 |
| 7 | TY5 | FY | 1416,0 | 8782,1 |
| 6 | TY5 | FY | 1704,3 | 7494,1 |
| 6 | TY5 | FY | 1704,3 | 12777,4 |
| 5 | TY5 | FY | 1949,3 | 11275,4 |
| 5 | TY5 | FY | 1949,3 | 17318,4 |
| 4 | TY5 | FY | 2147,8 | 15603,0 |
| 4 | TY5 | FY | 2147,8 | 22475,9 |
| 3 | TY5 | FY | 2312,7 | 18600,9 |
| 3 | TY5 | FY | 2312,7 | 26001,7 |
| 2 | TY5 | FY | 2439,4 | 23538,8 |
| 2 | TY5 | FY | 2439,4 | 31345,0 |
| 1 | TY5 | FY | 2512,7 | 28190,3 |
| 1 | TY5 | FY | 2512,7 | 39497,4 |

En cada nivel, el primer valor es el del capitel y el segundo el de la base (compárese con las solicitaciones máximas del punto 1.3.1).

**Momento en el TABIQUE (T5Y)**  
**generado por las fuerzas horizontales solamente (KNm)**

$$ \phi_w^o = \dfrac{1{,}40 \times 43813{,}4\ KNm}{39497{,}4\ KNm} = 1{,}55 $$

La zona de potencial formación de rotulas plásticas (Z. P. R. P) está definida como la mayor longitud que surge entre los siguientes parámetros:  
L_w = 8,0 m (Abarca todo el primer y segundo nivel)

h_w / 6 = 5,42 m

Fuera de la zona de formación potencial de rótulas plásticas, el momento resistente de la sección debe ser mayor que: el momento último resultante de la combinación crítica de estados de cargas, afectado por el factor de sobrerresistencia flexional, anteriormente determinado.

| Nivel | Tabique | Estado de Cargas | Carga axial P [KN] | Corte V_y [KN] | Momento M_y [KNm] |
|---|---|---|---|---|---|
| 10 | T5Y | COMB5 | -547,58 | 651,33 | 1086,8 |
| 9 | T5Y | COMB5 | -1004,85 | 934,33 | 3090,9 |
| 8 | T5Y | COMB5 | -1466,57 | 1235,12 | 5925,0 |
| 7 | T5Y | COMB5 | -1933,28 | 1575,19 | 8979,9 |
| 6 | T5Y | COMB5 | -2450,01 | 1848,65 | 12980,7 |
| 5 | T5Y | COMB5 | -2966,74 | 2084,25 | 17508,3 |
| 4 | T5Y | COMB5 | -3490,12 | 2268,98 | 22630,0 |
| 3 | T5Y | COMB5 | -3952,66 | 2450,92 | 26175,2 |
| 2 | T5Y | COMB5 | -4532,27 | 2552,74 | 31459,7 |
| 1 | T5Y | COMB5 | -5226,45 | 2562,44 | 39450,0 |

**Solicitaciones últimas (máximas)**  
**resultantes de la combinación de estados de cargas**

Con un criterio compatible con el utilizado para determinar la armadura a disponer en la sección de base del tabique, se define la armadura en los niveles superiores del elemento (3º a 10º Nivel, fuera de la Z. P. R. P.), siguiendo el diagrama de demanda flexional y aplicando el correspondiente factor de sobrerresistencia flexional, para cumplir los objetivos de diseño sismorresistente.

Debe notarse en este caso, la influencia de la carga axial actuante en los tabiques.

En la planilla se observa que a niveles muy similares de momento flector, el incremento en los valores de carga axial de compresión actuante en los tabiques, conduce a una importante reducción de la armadura requerida.

Es por ello, que se ha tenido especial cuidado en la selección de las combinaciones de cargas críticas de diseño.

| Nivel | Carga axial P_u [KN] | Momento M_u [KNm] | T [KN] | Factor de Sobrerres. φ_w^{o} | A_s req (tot) [cm^2] | A_s req [cm^2/m] |
|---|---|---|---|---|---|---|
| 10 | -547,58 | 1086,8 | -189,0 | 1,55 | A_s mínima | A_s mínima |
| 9 | -1004,85 | 3090,9 | -112,5 | 1,55 | A_s mínima | A_s mínima |
| 8 | -1466,57 | 5925,0 | 137,9 | 1,55 | 10,18 | 1,27 |
| 7 | -1933,28 | 8979,9 | 431,6 | 1,55 | 31,86 | 3,98 |
| 6 | -2450,01 | 12980,7 | 889,0 | 1,55 | 65,62 | 8,20 |
| 6 | -1625,95 | 12900,5 | 1505,8 | 1,55 | 111,14 | 13,89 |
| 5 | -2966,74 | 17508,3 | 1459,0 | 1,55 | 107,69 | 13,46 |
| 5 | -1966,62 | 17433,4 | 2212,3 | 1,55 | 163,29 | 20,41 |
| 4 | -3490,12 | 22630,0 | 2150,8 | 1,55 | 158,75 | 19,84 |
| 4 | -2312,3 | 22569,3 | 3043,8 | 1,55 | 224,66 | 28,08 |
| 3 | -3952,66 | 26175,2 | 2552,5 | 1,55 | 188,40 | 23,55 |
| 3 | -2624,3 | 26106,8 | 3559,7 | 1,55 | 262,74 | 32,84 |
| 2 | -4532,27 | 31459,7 | 3235,8 | 1,55 | 144,0 | 9,6 |
| 2 | -3013,6 | 31414,5 | 4394,3 | 1,55 | 209,2 | 13,0 |
| 1 | -5226,45 | 39450,0 | 4409,1 | 1,55 | 210,0 | 13,2 |
| 1 | -3488,8 | 39468,6 | 5749,8 | 1,55 | 273,8 | 17,2 |

*Nota de transcripción:* en el nivel 2, con P_u = −4532,27 KN, la tracción T = 3235,8 KN requiere 154,1 cm^2, y no los 144,0 cm^2 que figuran en el original. Las filas de los niveles 1 y 2 no están multiplicadas por φ_w^{o}.

**Armadura requerida en los distintos niveles del tabique**

Como antes se especificó, la armadura mínima a proveer en el nivel superior estará regida por la cuantía mínima establecida para dicho nivel, es decir:

La cuantía mínima total de armadura longitudinal a proveer en el último nivel: 

ρ_l ≥ 0.0017 b_i L_w; 0.0017 × (20 × 800) cm^2 = 27,2 cm^2

En este caso, al igual que para los tabiques ubicados según la dirección X-X, la disposición de la armadura longitudinal se realizará “uniformemente distribuida en dos capas a lo largo del tabique” según el criterio (a).

Por medio del método rigurosote [sic] las fajas antes empleado para verificar la armadura dispuesta en la base del tabique, se verifica la armadura en algunos niveles característicos del edificio, considerando el factor de sobrerresistencia flexional antes definido

**Nivel 3**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{26106{,}8\ KNm \times 1{,}55}{0{,}9} = 44961{,}7\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 3 | 1009,6 | 44814,0 |

El momento nominal de la armadura provista es: M_n^{w} = 44814 KNm

La armadura a disponer será: (88 φ20 = 27630 mm2)

Se precisa mayor armadura que la prevista en la base del tabique, por lo tanto dicha armadura se deberá prolongar hasta este sector

**Nivel 5**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{17508{,}3\ KNm \times 1{,}55}{0{,}9} = 30153{,}2\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 5 | 1074,1 | 36609,7 |

El momento nominal de la armadura provista es: M_n^{w} = 36609,7 KNm

Se reducirá la armadura a (44 φ20 + 44 φ16 = 22616 mm^2)

**Nivel 7**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{8979{,}9\ KNm \times 1{,}55}{0{,}9} = 15465{,}4\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 7 | 759,1 | 23007,4 |

El momento nominal de la armadura provista es: M_n^{w} = 23007,1 KNm

Se reducirá la armadura a (44 φ12 + 46 φ16 [sic: 42 φ16] = 13372 mm^2)

**Nivel 8**

$$ \text{La demanda de momento de flexión:} \quad M^w = \dfrac{5925\ KNm \times 1{,}55}{0{,}9} = 10204\ KNm $$

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| N 8 | 721,0 | 14345,7 |

El momento nominal de la armadura provista es: M_n^{w} = 14345,7 KNm

Se reducirá la armadura a (44 φ12 + 42 φ10 = 8269 mm^2)

##### 1.4.2.b. Interrupción en altura de la armadura longitudinal

**[3.5.5., R.P.II.]**

La reducción en altura de la armadura longitudinal, se realiza en una forma racional, cumpliendo con la demanda de momento en cada sección del tabique y con la longitud de anclaje (según lo establece el Reglamento CIRSOC 201), correspondiente de las barras dispuestas.

Desde la base hasta el Nivel 5 = + 15,45 m.

- Longitud de anclaje en la base (l_a = 0,75 m.)

- Longitud de empalme (l_e = 1,35 m)

Armadura total = 88 φ20 (separación = 188 mm) (A_{s total} = 27630 mm^2)

Desde el Nivel 5 (+ 15,45 m) hasta el Nivel 7 = + 21,65 m.

- Longitud de empalme (l_e = 1,35 m)

Armadura total = 46 φ20 + 42 φ16 (separación = 188 mm) (A_{s total} = 22844 mm^2)

Desde el Nivel 7 (+21,65 m) hasta el Nivel 9 = + 27,1 m.

- Longitud de empalme (l_e = 1,10 m)

Armadura total = 44 φ12 + 42 φ16 (separación = 188 mm) (A_{s total} = 13372 mm^2)

Desde el Nivel 9 (+27,1 m) hasta el Nivel Superior = + 32,5 m.

- Longitud de empalme (l_e = 0,63 m)

Armadura total = 44 φ12 + 42 φ10 (separación = 188 mm) (A_{s total} = 8269 mm^2)

En la siguiente figura se presentan los diagramas correspondientes a “Demanda flexional” y “Capacidad flexional” de la armadura realmente provista en el tabique, corregida por decalaje.

![](figuras/fig-p093-1.jpg)

*Descripción de la figura:* demanda y capacidad a flexión en la altura del tabique T5Y. Se dibujan el diagrama de momento, la variación sugerida, la resistencia nominal mínima a flexión (constante en una altura L_w desde la base) y, por fuera, la línea escalonada de la «resistencia real de la armadura dispuesta».

| Altura de la sección | Momento de demanda [KNm] |
|---|---|
| Base | 39450 |
| Nivel 1 | 31460 |
| Nivel 2 | 26175 |
| Nivel 3 | 22630 |
| Nivel 4 | 17508 |
| Nivel 5 | 12981 |
| Nivel 6 | 8980 |
| Nivel 7 | 5925 |
| Nivel 8 | 3091 |
| Nivel 9 | 1087 |

| Tramo | Armadura A_{sl} |
|---|---|
| Desde la base hasta 15,45 m | 88 φ20 |
| De 15,45 m a 21,65 m | 46 φ20 + 42 φ16 |
| De 21,65 m a 27,04 m | 44 φ12 + 42 φ16 |
| De 27,04 m al extremo superior | 44 φ12 + 42 φ10 |

**Fig. 27.a: ESQUEMA DE DEMANDA FLEXIONAL vs. CAPACIDAD (T5Y)**

![](figuras/fig-p093-3.jpg)

*Descripción de la figura:* cortes verticales de un tabique exterior y de uno interior, con las barras de cada cara y sus empalmes por yuxtaposición. Cuando el espesor se reduce, las barras se desvían con pendiente 6:1 (detalle). La longitud de anclaje en la base es L_a = 0,75 m. Tramos de armadura, a 15,45 m, 21,65 m y 27,05 m de la base: 88 φ20; 46 φ20 + 42 φ16; 44 φ12 + 42 φ16 y 44 φ12 + 42 φ10.

**Fig. 27.b: ARMADURA PROVISTA E INTERRUPCIÓN EN ALTURA - (T5Y)**
