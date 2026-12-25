# 1.3. Diseño a flexión

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «P.I.» es la Parte I-1991 y «R.P.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Tabiques en Voladizo de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (mayo 2008), páginas 50–79.*

**[3.5., R.P.II.]**

**[3.5.1., R.P.II.]** Según el artículo 3.5.1. (R.P.II.), se podrá redistribuir las fuerzas sísmicas horizontales y los correspondientes momentos, entre tabiques sismorresistentes, siempre que la fuerza horizontal en cualquier tabique no se reduzca en más de un 30 %.

En el edificio del ejemplo, debido a la simetría de la planta, tal redistribución no se lleva a cabo.

#### 1.3.1. Momentos de diseño en la base

**[3.5.3., R.P.II.]**

Las solicitaciones de diseño en la base de un tabique sismorresistente deberán ser determinadas de acuerdo con las combinaciones de estados de cargas establecidas en el Artículo 1.3. (R.P.II.), teniendo en cuenta los factores de reducción de resistencia φ según 1.6. (R.P.II.).

A continuación se presentan los valores de momentos de flexión obtenidos con el programa ETABS 8.1.3, para las líneas de tabiques T1X y T5Y:

| Nivel | Tabique | Estado de cargas | Ubicación | Carga axial P [KN] | Corte V_x [KN] | Momento M_x [KNm] |
|---|---|---|---|---|---|---|
| 10 | T1X | COMB4 | Capitel | -74,14 | 553,29 | -180,1 |
| 10 | T1X | COMB4 | Base | -192,89 | 553,29 | 1479,8 |
| 10 | T1X | COMB10 | Capitel | -45,61 | 555,66 | -184,7 |
| 10 | T1X | COMB10 | Base | -134,68 | 555,66 | 1482,3 |
| 9 | T1X | COMB4 | Capitel | -263,39 | 1078,95 | 960,1 |
| 9 | T1X | COMB4 | Base | -382,14 | 1078,95 | 4197,0 |
| 9 | T1X | COMB10 | Capitel | -177,56 | 1082,42 | 952,2 |
| 9 | T1X | COMB10 | Base | -266,62 | 1082,42 | 4199,4 |
| 8 | T1X | COMB4 | Capitel | -452,58 | 1549,48 | 3340,0 |
| 8 | T1X | COMB4 | Base | -575,29 | 1549,48 | 8143,4 |
| 8 | T1X | COMB10 | Capitel | -309,46 | 1552,35 | 3332,1 |
| 8 | T1X | COMB10 | Base | -401,49 | 1552,35 | 8144,4 |
| 7 | T1X | COMB4 | Capitel | -617,06 | 1980,29 | 5989,7 |
| 7 | T1X | COMB4 | Base | -801,13 | 1980,29 | 12128,6 |
| 7 | T1X | COMB10 | Capitel | -424,49 | 1984,22 | 5980,4 |
| 7 | T1X | COMB10 | Base | -562,54 | 1984,22 | 12131,5 |
| 6 | T1X | COMB4 | Capitel | -863,72 | 2392,48 | 10150,1 |
| 6 | T1X | COMB4 | Base | -1047,78 | 2392,48 | 17566,8 |
| 6 | T1X | COMB10 | Capitel | -599,94 | 2396,02 | 10142,1 |
| 6 | T1X | COMB10 | Base | -737,99 | 2396,02 | 17569,8 |
| 5 | T1X | COMB4 | Capitel | -1110,37 | 2743,35 | 15249,1 |
| 5 | T1X | COMB4 | Base | -1294,44 | 2743,35 | 23753,5 |
| 5 | T1X | COMB10 | Capitel | -775,39 | 2746,6 | 15241,5 |
| 5 | T1X | COMB10 | Base | -913,44 | 2746,6 | 23756,0 |
| 4 | T1X | COMB4 | Capitel | -1356,89 | 3026,07 | 21099,5 |
| 4 | T1X | COMB4 | Base | -1546,89 | 3026,07 | 30782,9 |
| 4 | T1X | COMB10 | Capitel | -950,74 | 3029 | 21091,7 |
| 4 | T1X | COMB10 | Base | -1093,24 | 3029 | 30784,5 |
| 3 | T1X | COMB4 | Capitel | -1543,49 | 3245,19 | 24908,8 |
| 3 | T1X | COMB4 | Base | -1796,82 | 3245,19 | 35293,4 |
| 3 | T1X | COMB10 | Capitel | -1084,16 | 3248,57 | 24900,4 |
| 3 | T1X | COMB10 | Base | -1274,16 | 3248,57 | 35295,8 |
| 2 | T1X | COMB4 | Capitel | -1849,99 | 3438,79 | 31515,8 |
| 2 | T1X | COMB4 | Base | -2103,32 | 3438,79 | 42519,9 |
| 2 | T1X | COMB10 | Capitel | -1304,91 | 3441,5 | 31508,0 |
| 2 | T1X | COMB10 | Base | -1494,91 | 3441,5 | 42520,8 |
| 1 | T1X | COMB4 | Capitel | -2153,51 | 3574,23 | 37627,9 |
| 1 | T1X | COMB4 | Base | -2509,76 | 3574,23 | 53712,0 |
| 1 | T1X | COMB10 | Capitel | -1523,43 | 3575,4 | 37619,8 |
| 1 | T1X | COMB10 | Base | -1790,62 | 3575,4 | 53709,1 |

**Solicitaciones máximas en Tabique (T1X)**

| Nivel | Tabique | Estado de cargas | Ubicación | Carga axial P [KN] | Corte V_y [KN] | Momento M_y [KNm] |
|---|---|---|---|---|---|---|
| 10 | T5Y | COMB5 | Capitel | -411,87 | 651,33 | -867,2 |
| 10 | T5Y | COMB5 | Base | -547,58 | 651,33 | 1086,8 |
| 10 | T5Y | COMB8 | Capitel | -283,64 | 571,47 | -694,4 |
| 10 | T5Y | COMB8 | Base | -385,43 | 571,47 | 1020,0 |
| 9 | T5Y | COMB5 | Capitel | -869,13 | 934,33 | 287,9 |
| 9 | T5Y | COMB5 | Base | -1004,85 | 934,33 | 3090,9 |
| 9 | T5Y | COMB8 | Capitel | -578,14 | 875,86 | 397,1 |
| 9 | T5Y | COMB8 | Base | -679,93 | 875,86 | 3024,7 |
| 8 | T5Y | COMB5 | Capitel | -1326,33 | 1235,12 | 2096,2 |
| 8 | T5Y | COMB5 | Base | -1466,57 | 1235,12 | 5925,0 |
| 8 | T5Y | COMB8 | Capitel | -872,6 | 1184,43 | 2199,8 |
| 8 | T5Y | COMB8 | Base | -977,78 | 1184,43 | 5871,5 |
| 7 | T5Y | COMB5 | Capitel | -1722,92 | 1575,19 | 4096,8 |
| 7 | T5Y | COMB5 | Base | -1933,28 | 1575,19 | 8979,9 |
| 7 | T5Y | COMB8 | Capitel | -1127,52 | 1512,71 | 4212,2 |
| 7 | T5Y | COMB8 | Base | -1285,28 | 1512,71 | 8901,6 |
| 6 | T5Y | COMB5 | Capitel | -2239,65 | 1848,65 | 7249,9 |
| 6 | T5Y | COMB5 | Base | -2450,01 | 1848,65 | 12980,7 |
| 6 | T5Y | COMB8 | Capitel | -1468,18 | 1791,89 | 7345,7 |
| 6 | T5Y | COMB8 | Base | -1625,95 | 1791,89 | 12900,5 |
| 5 | T5Y | COMB5 | Capitel | -2756,38 | 2084,25 | 11047,2 |
| 5 | T5Y | COMB5 | Base | -2966,74 | 2084,25 | 17508,3 |
| 5 | T5Y | COMB8 | Capitel | -1808,85 | 2031,12 | 11137,0 |
| 5 | T5Y | COMB8 | Base | -1966,62 | 2031,12 | 17433,4 |
| 4 | T5Y | COMB5 | Capitel | -3272,98 | 2268,98 | 15369,3 |
| 4 | T5Y | COMB5 | Base | -3490,12 | 2268,98 | 22630,0 |
| 4 | T5Y | COMB8 | Capitel | -2149,41 | 2221,24 | 15461,3 |
| 4 | T5Y | COMB8 | Base | -2312,27 | 2221,24 | 22569,3 |
| 3 | T5Y | COMB5 | Capitel | -3663,13 | 2450,92 | 18332,3 |
| 3 | T5Y | COMB5 | Base | -3952,66 | 2450,92 | 26175,2 |
| 3 | T5Y | COMB8 | Capitel | -2407,13 | 2396,49 | 18438,1 |
| 3 | T5Y | COMB8 | Base | -2624,27 | 2396,49 | 26106,8 |
| 2 | T5Y | COMB5 | Capitel | -4242,74 | 2552,74 | 23290,9 |
| 2 | T5Y | COMB5 | Base | -4532,27 | 2552,74 | 31459,7 |
| 2 | T5Y | COMB8 | Capitel | -2796,41 | 2508,11 | 23388,5 |
| 2 | T5Y | COMB8 | Base | -3013,55 | 2508,11 | 31414,5 |
| 1 | T5Y | COMB5 | Capitel | -4819,31 | 2562,44 | 27919,0 |
| 1 | T5Y | COMB5 | Base | -5226,45 | 2562,44 | 39450,0 |
| 1 | T5Y | COMB8 | Capitel | -3183,41 | 2542,85 | 28025,8 |
| 1 | T5Y | COMB8 | Base | -3488,77 | 2542,85 | 39468,6 |

**Solicitaciones máximas en Tabique (T5Y)**

Por otra parte, se muestran además, los valores de los momentos de flexión obtenidos mediante la aplicación del corte sísmico total (método estático), a una altura del edificio que se define en función de los cortes por piso y la altura relativa de los mismos respecto de la base, es decir:

$$ \text{Altura de aplicación del esfuerzo de corte total} \quad H_v = \dfrac{\sum V_i \times H_i}{\sum V_i} $$

| Nivel | Altura H_i [m] | Corte T1X V_i [KN] | Corte T5Y V_i [KN] | Altura H_v [m] | Momento T1X [KNm] | Momento T5Y [KNm] |
|---|---|---|---|---|---|---|
| 10 | 32,5 | 620,4 | 398,7 | 15,09 | 58660,0 | 37696 |
| 9 | 29,5 | 1217,1 | 782,1 | 15,09 | 58660,0 | 37696 |
| 8 | 26,5 | 1753,1 | 1126,6 | 15,09 | 58660,0 | 37696 |
| 7 | 23,4 | 2250,9 | 1446,5 | 15,09 | 58660,0 | 37696 |
| 6 | 20,3 | 2682,8 | 1724,0 | 15,09 | 58660,0 | 37696 |
| 5 | 17,2 | 3051,4 | 1960,9 | 15,09 | 58660,0 | 37696 |
| 4 | 14,1 | 3353,5 | 2155,0 | 15,09 | 58660,0 | 37696 |
| 3 | 10,9 | 3601,7 | 2314,5 | 15,09 | 58660,0 | 37696 |
| 2 | 7,7 | 3777,1 | 2427,2 | 15,09 | 58660,0 | 37696 |
| 1 | 4,5 | 3887,6 | 2498,3 | 15,09 | 58660,0 | 37696 |
| Suma |  | 26195,6 | 16833,8 |  |  |  |

Comparando estos resultados con los obtenidos mediante las combinaciones de estados de cargas, resueltas con el programa ETABS 8.1.3.; puede notarse la precisión alcanzada con esta metodología simple y sencilla.

Debe aclararse que tal situación obedece fundamentalmente a la simetría del edificio, tanto en planta como en elevación y a la favorable disposición de los tabiques.

Como ya se mencionó, el Diseño por Capacidad de tabiques en voladizo, se basa en la hipótesis de que se produzca una rótula plástica de flexión en la base de los mismos. Es por ello, que la solicitación de flexión, y el corte asociado a la misma, serán los efectos más importantes a la hora de definir el diseño de estos elementos.

Se observa otra de las ventajas que posee la utilización de tabiques en voladizo, como sistema sismorresistente en edificios de gran altura.

#### 1.3.2. Diseño de la armadura longitudinal

**[1.6., R.P.II.]**

Con las acciones provenientes del análisis se deben evaluar:

##### 1.3.2. a. Las acciones de diseño

**[3.5.4., R.P.II.]**

$$ S_n^{req} = \dfrac{S_u}{\phi} $$

donde φ = 0,90, para elementos sometidos a flexo-tracción o flexocompresión.

##### 1.3.2. b. Verificación del pandeo fuera del plano

El nivel de carga axial actuante en el tabique, regirá en cierta medida el tipo de comportamiento que el mismo presenta. El límite que divide los diferentes tipos de comportamientos que rigen a los tabiques se denomina “nivel de carga axial normalizada”, y está definido como:

$$ \text{Nivel de carga axial normalizada:} \quad P_u^* = \dfrac{P_u}{f'_c\, A_{gw}} $$

donde:  
P_u: Carga axial actuante en el tabique [KN] (planillas páginas. 51 y 52)

f_c': Resistencia especificada a compresión del hormigón [KN/m^2]

A_{gw}: Sección transversal del tabique [m^2]

De acuerdo a este valor se tiene:

Si P_u^* < 0.10 (Tabique controlado por tracción, actuando como una viga invertida)

Nivel de carga axial normalizada (Nivel 1 – T1X):

$$ P_u^* = \dfrac{2780{,}8\ KN}{25000\ KN/m^2\, (0{.}4 \times 7)\, m^2} = 0{.}04 $$

Nivel de carga axial normalizada (Nivel 1 – T5Y):

$$ P_u^* = \dfrac{6480{,}9\ KN}{25000\ KN/m^2\, (0{.}4 \times 8)\, m^2} = 0{.}081 $$

Nivel de carga axial normalizada (Nivel 4 – T1X):

$$ P_u^* = \dfrac{1745{,}4\ KN}{25000\ KN/m^2\, (0{.}3 \times 7)\, m^2} = 0{.}033 $$

Nivel de carga axial normalizada (Nivel 4 – T5Y):

$$ P_u^* = \dfrac{4375{,}3\ KN}{25000\ KN/m^2\, (0{.}3 \times 8)\, m^2} = 0{.}073 $$

Nivel de carga axial normalizada (Nivel 8 – T1X):

$$ P_u^* = \dfrac{665{,}5\ KN}{25000\ KN/m^2\, (0{.}2 \times 7)\, m^2} = 0{.}019 $$

Nivel de carga axial normalizada (Nivel 8 – T5Y):

$$ P_u^* = \dfrac{1814{,}1\ KN}{25000\ KN/m^2\, (0{.}2 \times 8)\, m^2} = 0{.}045 $$

##### 1.3.2. c. Estimación de la armadura longitudinal (Método Aproximado)

Para elementos gobernados por tracción, se puede obtener una estimación preliminar de la sección requerida de armadura vertical adoptando el criterio que se describe a continuación, junto con una profundidad del eje neutro aproximadamente igual a c = 0,10 L_w

![](figuras/fig-p055-4.jpg)

*Descripción de la figura:* sección del tabique de longitud L_w sometida a P_n^{req} y M_n^{req} aplicados en su centro. Debajo, el diagrama lineal de deformaciones con un eje neutro a 0.1 L_w del borde comprimido; X_T es el brazo entre la resultante de tracción y la de compresión, y X_C la distancia entre el centro de la sección y la resultante de compresión.

**Esquema aproximado de respuesta (tensiones y deformaciones) del tabique ante cargas exteriores**

De tal forma que:

T × X_T = M_n^{req} − P_n^{req} X_c

$$ X_C = \dfrac{L_W}{2} - \left(\dfrac{0{.}10 L_W}{2}\right) $$

$$ X_T \approx \dfrac{2}{3} (1 - 0{.}10) L_W + \dfrac{(0{.}10 L_W)}{2} $$

Lo que conduce a:  
X_C ≈ 0.45L_W

X_T ≈ 0.65L_W

Evaluando la fuerza de tracción T desarrollada puede obtenerse una estimación inicial de la cantidad de armadura longitudinal (traccionada) requerida. Simplemente a través de:

$$ A_{str}^{req} = \dfrac{T}{f_y} $$

Para la sección de base del tabique T1X se tiene, el momento máximo que surge de la combinación de estados de cargas, y la carga axial asociada a dicho momento, ver tabla de solicitaciones máximas en página 51

$$ M_n^{req} = \dfrac{M_u}{\phi} = \dfrac{53712\ KNm}{0{.}9} = 59680\ KNm \qquad \text{(Combinación 4)} $$

$$ P_n^{req} = \dfrac{P_u}{\phi} = \dfrac{2509{,}8\ KN}{0{.}9} = 2788{,}7\ KN \qquad \text{(Combinación 4)} $$

X_C ≈ 0.45L_W = 3,15 m

X_T ≈ 0.65L_W = 4,55 m

$$ T = \dfrac{M_n^{req} - P_n^{req} X_C}{X_T} = \dfrac{59680\ KNm - 2788{,}7\ KN \times 3{,}15\ m}{4{,}55\ m} = 11185{,}9\ KN $$

$$ A_{str}^{req} = \dfrac{T}{f_y} = \dfrac{11185{,}9\ KN}{42\ KN/cm^2} = 266{,}3\ cm^2 $$

Para la sección de base del tabique T1X se tiene, el segundo momento máximo que surge de la combinación de estados de cargas, y la carga axial asociada a dicho momento:

$$ M_n^{req} = \dfrac{M_u}{\phi} = \dfrac{53709{,}1\ KNm}{0{.}9} = 59677\ KNm \qquad \text{(Combinación 10)} $$

$$ P_n^{req} = \dfrac{P_u}{\phi} = \dfrac{1790{,}6\ KN}{0{.}9} = 1989{,}6\ KN \qquad \text{(Combinación 10)} $$

$$ T = \dfrac{M_n^{req} - P_n^{req} X_C}{X_T} = \dfrac{59677\ KNm - 1989{,}6\ KN \times 3{,}15\ m}{4{,}55\ m} = 11738{,}4\ KN $$

$$ A_{str}^{req} = \dfrac{T}{f_y} = \dfrac{11738{,}4\ KN}{42\ KN/cm^2} = 279{,}5\ cm^2 = 27950\ mm^2 $$

Por lo tanto, la armadura estimada preliminarmente para ser distribuida en toda la longitud del tabique es de: A_{total} = 2 × A_{str}^{req} ≅ 559 cm^2

Como ya se había establecido previamente, el tabique ha sido diseñado para que trabaje sin cabezales, por ello esta armadura podrá ser distribuida uniformemente en toda la longitud del tabique, repartida en dos capas.

Esto equivale a una armadura de: 110 φ25

Para la sección de base del tabique T5Y se tiene:

$$ M_n^{req} = \dfrac{M_u}{\phi} = \dfrac{39468{,}6\ KNm}{0{.}9} = 43854\ KNm \qquad \text{(Combinación 8)} $$

$$ P_n^{req} = \dfrac{P_u}{\phi} = \dfrac{3488{,}8\ KN}{0{.}9} = 3876{,}4\ KN \qquad \text{(Combinación 8)} $$

X_C ≈ 0,45 L_W = 3,6 m

X_T ≈ 0,65 L_W = 5,2 m

$$ T = \dfrac{M_n^{req} - P_n^{req} X_C}{X_T} = \dfrac{43854\ KNm - 3876{,}4\ KN \times 3{,}6\ m}{5{,}2\ m} = 5749{,}8\ KN $$

$$ A_{str}^{req} = \dfrac{T}{f_y} = \dfrac{5749{,}8\ KN}{42\ KN/cm^2} = 136{,}9\ cm^2 $$

Por lo tanto, la armadura estimada preliminarmente para ser distribuida en toda la longitud del tabique es de: A_{total} = 2 × A_{str}^{req} ≅ 273,8 cm^2

Como ya se había establecido previamente, el tabique ha sido diseñado para que trabaje sin cabezales, por ello esta armadura deberá distribuirse uniformemente en toda la longitud del tabique, repartida en dos capas.

Esto equivale a una armadura de: 86 φ20

No se verificó con la Combinación 5, debido a que si bien el valor del momento es comparable al de la combinación 8, la carga axial actuante es considerablemente superior a la correspondiente a esta última combinación. Esto conduce a una menor exigencia en el tabique.

##### 1.3.2. d. Armadura a proveer

Deberán considerarse las siguientes prescripciones reglamentarias para definir la disposición de armadura longitudinal:

La cuantía de la armadura longitudinal ρ_l en cualquier parte del tabique sismorresistente deberá cumplir con:

$$ \dfrac{0{,}70}{f_y} \leq \rho_l = \dfrac{\sum A_b}{b_i s_v} = \dfrac{A_s}{b_i s_v} \leq \dfrac{16}{f_y} $$

donde:  
A_b: Área de la sección de una barra individual [mm^2]

A_s: Área de la armadura vertical total de un tabique [mm^2]

b_i: Espesor del sector considerado del tabique [mm]  
s_v: Separación de la armadura vertical de un tabique [mm]

Para la sección de base del tabique T1X se tiene:

$$ 0{,}0017 \leq \dfrac{55900\ mm^2}{400\ mm \times 7000\ mm} = 0{,}02 \leq 0{,}038 $$

Para la sección de base del tabique T5Y se tiene:

$$ 0{,}0017 \leq \dfrac{27380\ mm^2}{400\ mm \times 8000\ mm} = 0{,}0086 \leq 0{,}038 $$

**[3.5.4.2., R.P.II.]** En tabiques sismorresistentes con espesores superiores a 200 mm, deberán proveerse al menos dos capas de armaduras, ubicadas próximas a cada cara del tabique.

**[3.5.4.3., R.P.II.]** El diámetro máximo de las barras verticales en cualquier zona del tabique sismorresistente no podrá ser mayor que el 10 % del espesor del tabique en la zona en que se ubica la barra.

Teniendo en cuenta lo anterior, para este edificio, el espesor mínimo utilizado es de 200 mm. Si bien, en los niveles del edificio en que los tabiques tienen mayor espesor se pueden emplear diámetros mayores de la armadura longitudinal, el criterio que se adopta es el de dos capas de armadura, con diámetros que no superen φ20 en toda la altura de los tabiques

#### 1.3.3. Verificación de la armadura propuesta a flexión

Se deberá realizar la verificación y ajuste de la armadura vertical propuesta, empleando cualquier método de análisis disponible hasta alcanzar el valor de la capacidad reducida igual o mayor que la demanda flexional Mn ø > Mu

Dos de los métodos que pueden aplicarse son los siguientes:

1) Bloque equivalente de tensiones, que presenta una solución que puede considerarse suficientemente precisa. Este método permite modelar el estado tensional del hormigón, evaluando al mismo tiempo los esfuerzos en el acero de acuerdo con su ubicación en el elemento estructural y asociados a un diagrama simplificado bi-lineal (carga– deformación). La solución se logra iterando la profundidad del eje neutro “c” hasta alcanzar las condiciones de equilibrio dadas por:

$$ P_U = 0{.}85 f'_c\, \beta_1 c b + \sum_{i=1}^{n} f_{si} A_{si} $$

$$ M_U = 0{.}85 f'_c\, \beta_1 c b \left(\dfrac{L_w}{2} - \dfrac{\beta_1 c}{2}\right) + \sum_{i=1}^{n} f_{si} A_{si} \left(\dfrac{L_w}{2} - d_i\right) $$

2) Método de las fajas (Park y Paulay), empleando ecuaciones constitutivas más precisas al momento de modelar la respuesta carga– deformación de los materiales constituyentes. Consecuentemente, la técnica analítica descripta a continuación puede ser empleada, ya que la respuesta teórica real se ajusta adecuadamente a los requerimientos provenientes del diseño de tabiques.

**Si bien éstos son de los más empleados, existe en el estado del arte actual, una gran variedad de métodos que utiliza procedimientos iterativos similares, que también pueden aplicarse.**

En este trabajo se ha utilizado para la verificación de la armadura longitudinal de los tabiques, el método del bloque equivalente de tensiones, cuyas hipótesis y desarrollo se describen a continuación.

##### 1.3.3.1. Diseño de elementos estructurales mediante el bloque equivalente de tensiones (ACI 318 – Proyecto del nuevo CIRSOC 201)

- Hipótesis de Diseño

1) Condiciones básicas:

- Equilibrio de acciones

- Compatibilidad de deformaciones

2) Vigencia del principio de Bernoulli

- La deformación en el hormigón y en el acero puede asumirse directamente proporcional a la distancia al eje neutro.

3) Se asume un diagrama bi-lineal elasto-plástico ideal para representar la respuesta del acero, tal que:

Campo elástico:

$$ \varepsilon_s < \varepsilon_{sy} = \dfrac{f_y}{E_s} \quad \Rightarrow \quad f_s = \varepsilon_s\, E_s $$

Respuesta inelástica:

$$ \varepsilon_s \geq \varepsilon_{sy} = \dfrac{f_y}{E_s} \quad \Rightarrow \quad f_s = f_y $$

4) Se desprecia la respuesta a tracción del hormigón

5) La resistencia nominal se obtiene asumiendo una deformación máxima en la fibra extrema comprimida del hormigón igual a 0,003.

6) La respuesta carga-deformación del hormigón se reemplaza por un bloque equivalente de tensiones con distribución rectangular.

- Procedimiento de Diseño.

$$ \text{ELEMENTOS CON BAJA CARGA AXIAL:} \quad \dfrac{P_i}{A_g\, f'_{co}} \leq 0{,}10 $$

![](figuras/fig-p061-2.jpg)

*Descripción de la figura:* diagrama de flujo con cuatro pasos sucesivos:

1. Evaluar el par M_N − φ'_N
2. Obtener M'_y = 0,75 M_N
3. Calcular φ'_y
4. Obtener $\phi_y = \left(\dfrac{M_N}{M'_y}\right) \phi'_y$

- Análisis de momento - curvatura nominal y última

![](figuras/fig-p062-1.jpg)

*Descripción de la figura:* diagrama de flujo del análisis de momento – curvatura. Pasos numerados en el original:

(1) Se eligen la curvatura φ_i y la profundidad del eje neutro c.

(2) Deformaciones: ε_c = −φ_i c; ε_{si} = φ_i (d'_i − c).

(3) Fuerzas:

1) Acero:

$$ \text{si } \varepsilon_{si} < \varepsilon_{sy} = \phi_y / E_s \rightarrow \phi_{si} = (\varepsilon_{si} E_s) A_{si} $$

$$ \text{si } \varepsilon_{si} \geq \varepsilon_{sy} = \phi_y / E_s \rightarrow \phi_{si} = \phi_y A_{si} $$

2) Hormigón:

$$ \text{Nominal: si } \varepsilon_{ci} < \varepsilon_{Nominal} \rightarrow C_c = -\phi'_{co}\, \alpha\, \beta\, c\, b \text{ (No confinado)} $$

$$ \text{Último: si } \varepsilon_{si} \geq \varepsilon_{sy} = \phi_y / E_s \rightarrow \phi_{si} = \phi_y A_{si} $$

(4) Momentos:

$$ \text{1) Acero:} \quad M_{si} = \sum \phi_{si} \left(d'_i - h/2\right) $$

$$ \text{2) Hormigón:} \quad M_c = C_c \left[(h/2) - (\beta c/2)\right] $$

con C_c y β del horigón [sic] No confinado o Confinado según corresponda.

(5) Equilibrio de cargas axiales:

$$ \pm P_i = -C_c + \sum F_{si} \quad \text{(+) Tracción ó (−) Compresión} $$

¿Equilibrio? Si la respuesta es NO, se vuelve al paso (1), al eje neutro c. Si es SI, sigue: ¿se alcanzó la deformación deseada? Si la respuesta es NO, se vuelve al paso (1), a la curvatura φ_i. Si es afirmativa:

$$ (6) \quad M_i = M_c + \sum M_{si} $$

*Nota de transcripción:* en el original las tensiones y fuerzas del acero y del hormigón de este diagrama están escritas con la letra φ (φ_y, φ_{si}, φ'_{co}) donde el resto del texto usa f (f_y, f_{si}, f'_{co}), y la línea «Último» repite la condición del acero.

- Equilibrio de momentos usado para la determinación de la curvatura de fluencia

$$ \text{Elementos con baja carga axial:} \quad \dfrac{P_i}{A_g\, f'_{co}} \leq 0{,}10 $$

$$ \text{El equilirbio [sic] viene dado por:} \quad 0{,}75\, M_N = M_C + \sum_{1}^{n} M_{si} $$

- Derivación de la expresión de diseño provista por el ACI

Se asume un elemento con falla dúctil, es decir, con un contenido bajo de acero tal que éste llegue a la resistencia de fluencia f_y antes que el hormigón alcance su resistencia nominal (ε_{cn} = 0,003)

![](figuras/fig-p063-4.jpg)

*Descripción de la figura:* de izquierda a derecha: sección del tabique de ancho b con su armadura y la altura útil d; diagrama de deformación unitaria, con ε_c = 0,003 en el borde comprimido y el eje neutro a una profundidad c; esfuerzos reales, con el bloque curvo de compresión y la fuerza F_s en la armadura; y esfuerzos equivalentes, con un bloque rectangular de tensión 0,85 f'_c y altura a = β_1 c, cuya resultante C_c actúa a a/2 del borde. El brazo de palanca entre C_c y F_s es Z.

**Esquema aproximado de tensiones y deformaciones en el tabique**

La condición de equilibrio establece que:

C_c = F_s

$$ (f'_c\, \alpha)(\beta_1 c)\, b = f_y A_s \quad \Rightarrow \quad a = \beta_1 c = \dfrac{f_y A_s}{f'_c\, \alpha b} $$

donde:  
C_c: Resultante de las fuerzas de compresión del bloque de hormigón [KN]  
F_s: Resultante de las fuerzas de tracción de la armadura longitudinal [KN]  
f'_c: Tensión característica del hormigón [MPa]  
α = 0,85: Coeficiente de reducción del diagrama de tensiones a compresión  
β_1 = 0,85: Coeficiente de reducción del diagrama de tensiones a compresión  
b: Ancho del elemento  
f_y: Tensión de fluencia del acero [MPa]

A_s: Sección de la armadura de acero traccionada [mm^2]

El brazo de palanca es:

$$ z = d - \dfrac{\beta_1 c}{2} = d - \dfrac{f_y A_s}{2 f'_c\, \alpha b} $$

Finalmente, el momento nominal se expresa como:

$$ M_N = F_s\, z = A_s f_y \left[d - \dfrac{f_y A_s}{2 f'_c\, \alpha b}\right] $$

También puede expresarse en función de la cuantía de armadura traccionada:

$$ M_N = b\, d^2 f'_c \left(\rho \dfrac{f_y}{f'_c}\right) \left[1 - 0{,}59\, \rho \dfrac{f_y}{f'_c}\right] $$

donde:

$$ \rho = \dfrac{A_s}{b\, d} $$

- Aplicación del método

Para cada una de las secciones que han sido elegidas para el diseño en altura de los tabiques, la armadura requerida, antes determinada mediante la aproximación presentada en el apartado 1.3.2.c., fue posteriormente verificada mediante el procedimiento del “Bloque equivalente de tensiones”. De este modo, puede comprobarse que las mismas posean un momento nominal resistente compatible con el requerido.

Se desarrolla a continuación, la metodología simplificada para la sección de base del tabique T1X, de donde se obtienen las planillas que, aplicando el mismo procedimiento, se presentan para todas las secciones previamente elegidas.

**Sección de base – Tabique (T1X)**

(1) Se parte de la hipótesis de que la sección está sub armada (ρ < ρ_b), es decir que la armadura traccionada está en fluencia (ε_s > ε_y) cuando se alcanza la deformación máxima en la fibra extrema comprimida del hormigón (ε_c = 0,003). Así, con este punto extremo fijo del diagrama, se varía la curvatura φ, obteniendo distintos valores de profundidad del eje neutro c, hasta alcanzar el equilibrio de fuerzas deseado.

En la sección de análisis, para una curvatura φ = 0,0000028 [ rad / mm]

c = 1424 [ mm]

(2) Se evalúan las deformaciones: ε_c = −φ_i c = 0,003

ε_{si} = φ_i (d'_i −c) = −0,0038

(3) Se evalúan las fuerzas resultantes que absorben tanto el bloque equivalente de hormigón como la armadura

(4) Se determina la colaboración del momento nominal resistente del acero y del bloque de hormigón

(5) Se verifica haber alcanzado el equilibrio de cargas axiales.

La condición de equilibrio establece que:

C_c = F_s

$$ (f'_c\, \alpha)(\beta_1 c)\, b = f_y A_s \quad \Rightarrow \quad a = \beta_1 c = \dfrac{f_y A_s}{f'_c\, \alpha b} $$

donde:  
A_{s total} = 55900 mm^2 ⇒ 110φ25 (Armadura total requerida determinada mediante el método aproximado)

A_s = 45172 mm^2 ⇒ 92φ25 (Armadura traccionada requerida determinada mediante el método aproximado)

(6) Finalmente se determina el momento nominal resistente de la sección, el cual se expresa como:

$$ M_N = F_s\, z = A_s f_y \left[d - \dfrac{f_y A_s}{2 f'_c\, \alpha b}\right] $$

$$ z = \left[d - \dfrac{f_y A_s}{2 f'_c\, \alpha b}\right] = \left[4550\ mm - \dfrac{420\ mm^2 \times 45172\ mm^2}{2 \times 25\ MPa \times 0{,}85 \times 400\ mm}\right] = 3433\ mm $$

*Nota de transcripción:* el original escribe «420 mm²»; es la tensión f_y = 420 MPa.

M_N = A_s f_y z = 45172 mm^2 × 420 MPa × 3433 mm = 65150,4 KNm

donde:  
d = 0,65 L_w ⇒ 4550 mm (Altura útil de la sección, definida mediante el método aproximado)

Este momento resistente es bastante superior al Momento Nominal de diseño para esta sección:

$$ M_n^{req} = \dfrac{M_u}{\phi} = \dfrac{53712\ KNm}{0{.}9} = 59680\ KNm $$

Considerando que el mecanismo de colapso adoptado para esta tipología estructural es mediante la formación de rótula plástica flexional en la base de los tabiques, se considera conveniente que la armadura a proveer en dicha sección, sea tal, que el Momento Nominal resistente resulte lo más cercano posible al Momento requerido. De esta manera, se garantiza la formación de la rótula plástica en el lugar previsto en el diseño.

(7) Optimización de la armadura longitudinal

A_{s total} = 50082mm^2 ⇒ 102φ25 (Armadura total reducida para lograr aproximar el momento resistente)

A_s = 42226mm^2 ⇒ 86φ25 (Armadura traccionada reducida para lograr aproximar el momento resistente)

La condición de equilibrio establece que:

C_c = F_s

$$ (f'_c\, \alpha)(\beta_1 c)\, b = f_y A_s \quad \Rightarrow \quad a = \beta_1 c = \dfrac{f_y A_s}{f'_c\, \alpha b} $$

Momento Nominal resistente de la sección:

$$ z = \left[d - \dfrac{f_y A_s}{2 f'_c\, \alpha b}\right] = \left[4550\ mm - \dfrac{420\ mm^2 \times 42226\ mm^2}{2 \times 25\ MPa \times 0{,}85 \times 400\ mm}\right] = 3507\ mm $$

*Nota de transcripción:* el original escribe «420 mm²»; es la tensión f_y = 420 MPa.

M_N = A_s f_y z = 42226 mm^2 × 420 MPa × 3507 mm = 62192 KNm

Como se puede apreciar, con esta armadura (A_{s total} = 50082 mm^2 ⇒ 102φ25) se ha logrado una adecuada precisión:

M_n^{resistente} = 62192 KNm ≅ M_n^{req} = 59680 KNm

##### 1.3.3.2. Resultados del método numérico aproximado

En la siguiente planilla se presentan los resultados obtenidos mediante la aplicación de este método. La misma indica la ubicación del eje neutro y el Momento Nominal establecidos en la sección de base del tabique (T1X, con la aproximación de armadura planteada anteriormente).

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| Base | 1424,0 | 62192,0 |

- Verificación de la armadura longitudinal propuesta - Tabique T1X

Variando la cantidad de armadura dispuesta en la sección de base del tabique, se pretende obtener un ajuste adecuado entre la capacidad realmente provista y la demanda actuante en dicha sección.

Procediendo de esta manera, se obtiene para una sección de armadura distribuida de: A_{total} = 50080 mm^2 (102φ25); el momento nominal resistente que se presenta en la planilla: M_{nom}^{res} = 62192,0 KNm, el cual es cercano al valor de máxima demanda, generado por la combinación de estados de cargas Nº 10 (Comb 10; ver tabla “Solicitaciones máximas en tabique T1X”, página 51:

$$ M_n^{req} = \dfrac{M_u}{\phi} = \dfrac{53712\ KNm}{0{.}9} = 59680\ KNm $$

Esto comprueba que con la estimación original, se logró definir una sección de acero longitudinal algo sobreestimada aunque bastante similar 110 φ25 (ver página 57)

Finalmente, la armadura a disponer será: (102 φ25)

En la siguiente planilla se presentan los resultados obtenidos mediante la aplicación de este método. La misma indica la ubicación del eje neutro, deformaciones y solicitaciones para cada uno de los límites de deformación establecidos en la sección de base del tabique (T5Y, con la aproximación de armadura planteada anteriormente).

| Nivel | Profundidad del eje neutro c [mm] | Momento nominal de la sección M_n [KNm] |
|---|---|---|
| Base | 994,7 | 43813,4 |

- Verificación de la armadura longitudinal propuesta - Tabique T5Y

Variando la cantidad de armadura dispuesta en la sección de base del tabique, se pretende obtener un ajuste adecuado entre la capacidad realmente provista y la demanda actuante en dicha sección.

Procediendo de esta manera, se obtiene para una sección de armadura distribuida de: A_{total} = 27004 mm^2 (86 φ20); el momento nominal resistente que se presenta resaltado en la planilla: M_{nom}^{res} = 43813 KNm, el cual es cercano al valor de máxima demanda, generado por la combinación de estados de cargas Nº 10 [sic] (Comb 8; ver tabla Solicitaciones máximas en Tabique T5Y, página 52):

$$ M_n^{req} = \dfrac{M_u}{\phi} = \dfrac{39468{,}6\ KNm}{0{.}9} = 43854\ KNm $$

Esto comprueba que con la estimación original 86 φ20; (ver página 58), se logró definir una sección de acero longitudinal igual a la obtenida con este procedimiento.

NOTA: Esto es así, debido a la proximidad del valor de la profundidad del eje neutro obtenida mediante ambos procedimientos.

Finalmente, la armadura a disponer será: (86 φ20)

#### 1.3.4. Verificación de las limitaciones dimensionales

**[3.3.1., R.P.II.]**

Una vez definida la armadura longitudinal a proveer efectivamente, se deberá verificar el dimensionamiento adoptado en el punto (1.2.2. c.), ya que el factor ξ depende de la cuantía longitudinal realmente provista en las zonas comprimidas ρ_l.

En caso de no verificar las condiciones asumidas originalmente (secciones exentas de cabezales), se deberá redimensionar la sección del elemento, lo cual requiere de un nuevo análisis de armadura longitudinal a proveer.

En este caso, los tabiques han sido verificados sin cabezales, por lo tanto la cuantía en la zona comprimida que se tomará será equivalente a la distribución adoptada para toda la longitud del tabique.

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} $$

donde:

$$ \xi = 0{.}30 - \dfrac{\rho_l f_y}{2{.}50 f'_c} > 0{.}10 $$

donde:

ρ_l: Cuantía de la armadura vertical del elemento de borde solamente

k_{cr} = 1.0 (Se adopta este valor en forma conservadora, ya que sólo para tabiques excepcionalmente largos k_{cr} resulta menor que 1)

Artículo 3.3.3. Cuando b_{cr}, calculado según 3.3.1., sea mayor que el espesor del alma b_w, se deberá proveer un elemento de borde con área A_{wb} tal que:

$$ b_{cr}^2 \leq A_{wb} \geq \dfrac{b_{cr} L_w}{10} $$

Para el ejemplo, se ha tomado tres espesores de tabiques que se reducen a medida que ascendemos en el edificio. Lo que habrá que definir es si existe la necesidad de cabezales.

Espesor:  
Del piso 1 al piso 3 = 0,40 m  
Del piso 4 al piso 7 = 0,30 m  
Del piso 8 al piso 10 = 0,20 m

**Tabiques según X–X:**

$$ A_r = \dfrac{32{,}5\ m}{7\ m} = 4{,}64 $$

Para la determinación de b_{cr}, se deberá primero calcular ξ_x

Considerando que la armadura fue distribuida uniformemente a lo largo de la sección del tabique (Ver detalle de armado, página 87) se disponen en el borde comprimido (21φ25 = 10310 mm^2)

Para (C = 1424 mm); (b_w = 400 mm) ρ_l = 0,018

$$ \xi = 0{,}30 - \dfrac{0{,}018 \times 420}{2{,}50 \times 25} = 0{,}179 > 0{.}10 $$

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} \qquad 0{,}388\ m = \dfrac{1 (4 + 2)(4{,}64 + 2)\, 7}{1700 \sqrt{0{,}179}} $$

b_w > b_{cr} → No necesita cabezales

**Tabiques según Y – Y:**

$$ A_r = \dfrac{32{,}5\ m}{8\ m} = 4{,}06 $$

Determinación de ξ_y

Considerando que la armadura fue distribuida uniformemente a lo largo de la sección del tabique (Ver detalle de armado, página 93), se disponen en el borde comprimido (11φ20 = 3454 mm^2)

Para (C = 994,7 mm) ;(b_w = 400 mm) ρ_l = 0,0087

$$ \xi = 0{,}30 - \dfrac{0{,}0087 \times 420}{2{,}50 \times 25} = 0{,}242 > 0{,}10 $$

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} \qquad 0{,}348\ m = \dfrac{1 (4 + 2)(4{,}06 + 2)\, 8}{1700 \sqrt{0{,}242}} $$

b_w > b_{cr} → No necesita cabezales

#### 1.3.5. Factor de sobrerresistencia flexional

**[3.5.6.3., R.P.II.]**

Luego de haber definido la capacidad de momento nominal de acuerdo con la armadura flexional provista, el factor de sobrerresistencia en tabiques se define como:

$$ \phi_w^o = \dfrac{M_w^o}{M_E^w} = \dfrac{\lambda_o M_n^{w}}{M_E^w} $$

El factor de sobrerresistencia del acero: λ_o = λ_1 λ_2 ≈1,40 (según el R.P.II.)

Este factor de sobrerresistencia está compuesto por dos parámetros que contemplan lo siguiente:

λ_1 = 1,15 (Variaciones en los valores de tensión de fluencia y última, especificadas para el acero)

λ_2 = 1,22 (Endurecimiento post fluencia del acero)

#### 1.3.6. Longitud de la rótula plástica e interrupción de la armadura longitudinal

**[3.5.5., R.P.II.]**

**[3.5.6.2.a.i), R.P.II.]** Se asume que la altura de la zona potencial de rótula plástica medida desde la sección crítica, se extiende una longitud igual a la mayor entre L_w o (h_w/6).

Si la armadura vertical se interrumpiera exactamente siguiendo el diagrama de momentos que se obtiene de las fuerzas sísmicas horizontales especificadas, podrían formarse entonces rótulas plásticas con igual probabilidad en cualquier lugar a lo largo de la altura del tabique durante un terremoto severo. Esto sería indeseable desde el punto de vista del diseño porque las rótulas plásticas requieren un detallado especial y necesariamente más oneroso.

Por otro lado, si se formaran las rótulas plásticas a cierta altura por encima de la base del tabique, aumenta fuertemente la ductilidad de curvatura demandada para obtener una misma ductilidad de desplazamiento. Más aún, como en el caso de vigas, la resistencia al corte de tabiques de hormigón armado disminuye en las zonas donde la armadura flexional entra en fluencia. Esto necesitaría armadura de corte adicional en todos los niveles. Es más racional asegurar que una rótula plástica pueda desarrollarse sólo en una ubicación predeterminada, lógicamente ésta sería en la base del tabique, proveyendo resistencia flexional en el resto del tabique en exceso de las máximas demandas probables.

Las envolventes de momentos de la respuesta dinámica, elástica e inelástica, de tabiques sismorresistentes sometidos a terremotos severos, muestran una variación aproximadamente lineal de las demandas de momentos. Como consecuencia se ha estipulado que la armadura flexional en tabiques sismorresistentes en voladizo se interrumpa de modo tal de dar una variación lineal de la resistencia a momentos con la altura no menor que la demanda de momento. Esta variación lineal se obtiene a partir del momento nominal en la base del tabique y momento igual a cero en la parte superior del mismo, como se indica con la línea de trazos figura 24.

Cuando se interrumpe la armadura vertical, debe considerarse también el fenómeno de corrimiento de la tracción. De acuerdo con ello, este corrimiento se supone igual a la longitud del tabique L_w. Por lo tanto, las barras a interrumpir deben extenderse una distancia no menor que la longitud de anclaje l_d, por encima del nivel en el cual se requieren para que desarrollen su tensión de fluencia, figura 24.

La demanda de armadura flexional en un tabique en voladizo, no es proporcional a la demanda de momento, como la suministrada por la envolvente lineal descripta, por la presencia de compresión axial. Si la cantidad de armadura vertical se mantuviera constante con la altura, la resistencia a flexión de la sección se reduciría con la altura, porque la compresión axial disminuye.

Los tabiques sismorresistentes en voladizo están normalmente sometidos a compresiones axiales bien por debajo del nivel correspondiente a la carga balanceada, y los diagramas de interacción Momento Carga Axial, claramente muestran que en este campo la sección es más bien sensible a la intensidad de la compresión axial. Este aspecto rara vez es crítico, pero igual se justifica ser conservador con la interrupción de la armadura vertical.

**[3.5.5., R.P.II.]** La armadura longitudinal podrá interrumpirse en altura siempre que se cumpla con los siguientes puntos:  
a) – La armadura longitudinal debe cubrir, como mínimo, un diagrama envolvente dado por la variación lineal de la resistencia nominal en la base, asociada a la combinación de carga crítica y teniendo en cuenta la variación de la carga axial.  
b) – Se debe considerar un decalaje vertical igual a L_w a partir de la sección de base, para contemplar el fenómeno de corrimiento de la tracción.  
c) – Se debe prolongar la barra longitudinal, desde la sección donde se requiera que desarrollen su resistencia, una longitud de anclaje al menos igual a l_d.

d) – En la sección superior del tabique se debe alcanzar una resistencia flexional (compatible con los valores de cargas axiales correspondientes) igual o mayor que la asociada con la armadura mínima.

![](figuras/fig-p073-1.jpg)

*Descripción de la figura:* a la izquierda, sobre la altura del tabique, tres curvas: el «diagrama de momento» (sombreado), la «variación sugerida de momento» (recta desde la base hasta el extremo superior) y la «resistencia nominal mínima a flexión», que se mantiene constante en una altura L_w desde la base con el valor M_{nw base} y luego decrece linealmente hasta la «armadura mínima» en el extremo superior. A la derecha, el tabique de longitud L_w con las alturas de piso desde la base: 4,5 m; 3,2 m; 3,2 m; 3,2 m; 3,1 m; 3,1 m; 3,1 m; 3,1 m; 3,0 m y 3,0 m.

**Fig. 24: ENVOLVENTE DE MOMENTOS DE DISEÑO PARA TABIQUES EN VOLADIZO**

#### 1.3.7. Empalmes y anclajes

La “longitud de anclaje” es la longitud necesaria para desarrollar la resistencia de diseño de la armadura en una sección crítica, y la “longitud de transferencia” es la longitud necesaria para transferir al hormigón, la fuerza existente en dicha armadura.

En las siguientes planillas se presentan las longitudes de anclajes y empalmes para diferentes diámetros y posiciones de la armadura longitudinal y para hormigón H-25, según lo establecido en el Reglamento CIRSOC 201.

**Anclajes [mm]**

| Diámetro | Zona I: barras de columnas y barras inferiores de vigas | Zona II: barras superiores de vigas |
|---|---|---|
| 8 | 300 | 600 |
| 10 | 375 | 750 |
| 12 | 450 | 900 |
| 16 | 600 | 1200 |
| 20 | 750 | 1500 |

**Empalmes [mm]**

| Diámetro | Zona I: barras de columnas y barras inferiores de vigas | Zona II: barras superiores de vigas |
|---|---|---|
| 8 | 420 | 630 |
| 10 | 525 | 788 |
| 12 | 630 | 945 |
| 16 | 1080 | 1620 |
| 20 | 1350 | 2025 |
| 25 | 1688 | 2531 |

Como consecuencia de que una gran cantidad de armadura vertical pueda tener que extenderse a través de varios pisos, pueden ser inevitables algunos empalmes en la zona de formación potencial de rótula plástica. Estos empalmes deben escalonarse de manera que no más de un tercio de la armadura se empalme en el mismo nivel, en la zona de formación potencial de rótula plástica.

En cualquier otra zona donde no se espera fluencia de la armadura, no existe ninguna restricción para los empalmes. Como regla general los empalmes de cualquier tipo deben escalonarse.

- **[3.7.1., R.P.II.]** Deberán evitarse, en la medida de lo posible, los empalmes de la armadura vertical de flexión en la zona de formación potencial de rótulas plásticas. En esta zona no deberá empalmarse más de 1/3 de dicha armadura en la misma sección.

- **[3.7.2., R.P.II.]** El escalonamiento entre empalmes por yuxtaposición deberá ser no menor que dos veces la longitud de empalme. Cuando se empalmen barras por yuxtaposición con diámetros mayores que 16 mm, deberá disponerse al menos una rama de un estribo con separación no mayor que 10 veces el diámetro de la barra longitudinal. Los estribos deberán satisfacer los siguientes requerimientos:

**[2.2.10.3., R.P.II.]** La armadura de tabiques no deberá empalmarse por yuxtaposición en una zona donde las tensiones reversibles puedan exceder 0,60 f_y en tracción o compresión, a menos que cada barra empalmada se confine con estribos de forma que:

$$ A_{tr} = \dfrac{d_b f_y\, s}{48 f_{yt}} $$

![](figuras/fig-p075-2.jpg)

*Descripción de la figura:* esquema de las barras verticales entre el «Nivel de suelo» y el «Nivel de piso superior a la ZPRP» (zona de potencial formación de rótulas plásticas). Los empalmes, de longitud L_p, se escalonan en tres alturas distintas, con 2 L_p entre los arranques de empalmes consecutivos, de modo que en cada sección se empalma una de cada tres barras; en el nivel superior a la ZPRP se empalman todas las barras en la misma sección.

**Fig. 25: ESQUEMA DE EMPALMES POR YUXTAPOSICIÓN**

- **[2.2.10.4., R.P.II.]** En zonas de formación potencial de rótulas plásticas podrán usarse conectores mecánicos y empalmes soldados que satisfagan los siguientes requerimientos, siempre que no más de ½ de la armadura se empalme en una sección y el escalonamiento sea no menor a 600 mm:

**[2.2.10.2., R.P.II.]** Los empalmes soldados, a tope o por yuxtaposición, deberán desarrollar al menos la resistencia de rotura de la barra. Los empalmes con conectores mecánicos deberán desarrollar, en tracción o compresión, al menos la resistencia de rotura de la barra.

Estos empalmes deberán ensayarse con 8 ciclos completos de carga a una tensión máxima de 0,95 f_y en la barra, y en la máxima carga en tracción y compresión deberán mostrar un cambio de longitud, medida en la longitud del sistema de unión, no mayor al 10 % de la deformación, en una longitud igual de una barra no empalmada.

Los empalmes que no satisfagan este requerimiento de rigidez, sólo deberán usarse si, cuando se los ensaye en tracción o compresión, el cambio de longitud a una tensión de 0,70 f_y en la barra, medida en toda la longitud del sistema de unión, sea menor que el doble del producido en una longitud igual de una barra no empalmada y, además, deberán escalonarse de manera que no más de 2/3 del área de la armadura se empalme dentro de cualquier longitud de 900 mm en el elemento.

##### 1.3.7. a. Determinación de longitudes de anclaje

**[12.2.3., CIRSOC 201]** Según se especifica en el Reglamento CIRSOC 201, la longitud de anclaje para barras conformadas solicitadas a tracción se determina mediante la siguiente expresión:  

$$ l_d = \left[\dfrac{9}{10}\, \dfrac{f_y}{\sqrt{f'_c}}\, \dfrac{\alpha \beta \gamma \lambda}{\left(\dfrac{c + K_{tr}}{d_b}\right)}\right] d_b $$

donde deberá adoptarse:

$$ \left(\dfrac{c + K_{tr}}{d_b}\right) \leq 2{,}5 $$

dado que si se adopta $\left(\dfrac{c + K_{tr}}{d_b}\right) > 2{,}5$ puede llegar a producirse una falla por arrancamiento y es poco probable que un aumento del recubrimiento, o de la armadura transversal, incremente la capacidad de anclaje.

Los factores involucrados en la expresión anterior son los siguientes:

α = factor por ubicación de la armadura

- Armadura vertical = 1,0

β = factor por recubrimiento

- Armadura con recubrimiento < 3 d_b = 1,5 < 3

γ = factor por diámetro de la armadura

- Barras conformadas con diámetro d_b = 16 mm = 0,8

- Barras conformadas con d_b > 16 mm = 1,0

λ = factor por hormigón con agregado liviano

- Para hormigón de densidad normal = 1,0

c = separación o recubrimiento, en mm

- Se adoptará la menor distancia entre el centro de la barra y la superficie de hormigón más próxima, o la mitad de la separación entre los ejes de las barras que se anclan.

$$ K_{tr} = \text{índice de la armadura transversal} = \dfrac{A_{tr} \times f_{yt}}{10\, s\, n} $$

La constante 10 tiene dimensiones de (MPa)

Se permite adoptar el valor de K_{tr} = 0 como una simplificación de diseño, aún cuando exista armadura transversal.

**Para barras φ25mm:**

$$ l_d = \left[\dfrac{9}{10}\, \dfrac{420\ MPa}{5\ MPa}\, \dfrac{1 \times 1{,}5 \times 1 \times 1}{\left(\dfrac{35\ mm + 0}{25\ mm}\right)}\right] 25\ mm = 2025\ mm $$

**Para barras φ20mm:**

$$ l_d = \left[\dfrac{9}{10}\, \dfrac{420\ MPa}{5\ MPa}\, \dfrac{1 \times 1{,}5 \times 1 \times 1}{\left(\dfrac{35\ mm + 0}{20\ mm}\right)}\right] 20\ mm = 1296\ mm $$

**Para barras φ16mm:**

$$ l_d = \left[\dfrac{9}{10}\, \dfrac{420\ MPa}{5\ MPa}\, \dfrac{1 \times 1{,}5 \times 0{,}8 \times 1}{\left(\dfrac{30\ mm + 0}{16\ mm}\right)}\right] 16\ mm = 775\ mm $$

**Para barras φ12mm:**

$$ l_d = \left[\dfrac{9}{10}\, \dfrac{420\ MPa}{5\ MPa}\, \dfrac{1 \times 1{,}5 \times 0{,}8 \times 1}{\left(\dfrac{30\ mm + 0}{12\ mm}\right)}\right] 12\ mm = 437\ mm $$

**Para barras φ10mm:**

$$ l_d = \left[\dfrac{9}{10}\, \dfrac{420\ MPa}{5\ MPa}\, \dfrac{1 \times 1{,}5 \times 0{,}8 \times 1}{\left(\dfrac{30\ mm + 0}{10\ mm}\right)}\right] 10\ mm = 363\ mm $$

*Nota de transcripción:* el resultado 363 mm corresponde a limitar (c + K_{tr})/d_b a 2,5, como se indicó antes; con el valor 30/10 = 3 escrito en la fórmula daría 302 mm.

##### 1.3.7. b. Determinación de longitudes de empalme por yuxtaposición

**[12.15.2., CIRSOC201]**

Según especifica el Reglamento CIRSOC 201, la longitud mínima de los empalmes de tracción por yuxtaposición deberá ser la mínima requerida según el tipo de empalme (Clase A o B), pero como mínimo 300 mm:  
Empalme Clase A ⇒ 1,0 l_d

Empalme Clase B ⇒ 1,3 l_d

Los empalmes por yuxtaposición de barras conformadas solicitadas a tracción son empalmes Clase B.

Las longitudes de empalmes requeridas para los distintos diámetros de barras en los dos tabiques diseñados (T1X y T5Y) serán:

**Para barras φ25mm:** l_e = 1,3 × l_d = 1,3 × 2025 mm = 2633 mm

**Para barras φ20mm:** l_e = 1,3 × l_d = 1,3 × 1296 mm = 1685 mm

**Para barras φ16mm:** l_e = 1,3 × l_d = 1,3 × 775 mm = 1008 mm

**Para barras φ12mm:** l_e = 1,3 × l_d = 1,3 × 437 mm = 568 mm

**Para barras φ10mm:** l_e = 1,3 × l_d = 1,3 × 363 mm = 472 mm

**Para barras φ8mm:** l_e = 1,3 × l_d = 1,3 × 290 mm = 377 mm

- En los dos tabiques diseñados (T1X y T5Y), la armadura longitudinal de flexión ha sido dispuesta de manera que sólo un tercio de la armadura deberá empalmarse en la zona de formación potencial de rótulas plásticas.
- El escalonamiento entre empalmes por yuxtaposición será en todos los casos mayor que dos veces la longitud de empalme, que especifica el Proyecto CIRSOC 201. En el caso del tabique (T1X), en los sectores donde se empalman barras por yuxtaposición con diámetros mayores a 16 mm, se dispondrá una rama de un estribo con separación no mayor que 10 veces el diámetro de la barra longitudinal (separación < 200 mm). Los estribos deberán satisfacer los siguientes requerimientos:

**[2.2.10.3., R.P.II.]** La armadura de tabiques no deberá empalmarse por yuxtaposición en una zona donde las tensiones reversibles puedan exceder 0,60 f_y en tracción o compresión.

Considerando que en este caso, cuando el tabique alcanza el estado último, el eje neutro se encuentra muy cercano al extremo, y por lo tanto, puede asumirse que la totalidad de la armadura se encuentra trabajando a tracción con tensiones superiores a 0,60 f_y_; cada barra empalmada se confinará con estribos de forma que las secciones de armadura transversal necesaria en zona de empalmes de acuerdo con el diámetro de la barra resultan:

**Para barras φ25mm:**

$$ A_{tr} = \dfrac{d_b f_y\, s}{48 f_{yt}} = \dfrac{25\ mm \times 420\ MPa \times 150\ mm}{48 \times 420\ MPa} = 78\ mm^2 $$

**Para barras φ20mm:**

$$ A_{tr} = \dfrac{d_b f_y\, s}{48 f_{yt}} = \dfrac{20\ mm \times 420\ MPa \times 120\ mm}{48 \times 420\ MPa} = 50\ mm^2 $$

**Para barras φ16mm:**

$$ A_{tr} = \dfrac{d_b f_y\, s}{48 f_{yt}} = \dfrac{16\ mm \times 420\ MPa \times 120\ mm}{48 \times 420\ MPa} = 40\ mm^2 $$

**Para barras φ12mm:**

$$ A_{tr} = \dfrac{d_b f_y\, s}{48 f_{yt}} = \dfrac{12\ mm \times 420\ MPa \times 120\ mm}{48 \times 420\ MPa} = 30\ mm^2 $$

**Para barras φ10mm:**

$$ A_{tr} = \dfrac{d_b f_y\, s}{48 f_{yt}} = \dfrac{10\ mm \times 420\ MPa \times 120\ mm}{48 \times 420\ MPa} = 25\ mm^2 $$
