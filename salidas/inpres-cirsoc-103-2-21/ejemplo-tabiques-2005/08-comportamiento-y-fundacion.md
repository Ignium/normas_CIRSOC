# 1.9 y 1.10. Comportamiento de la estructura y fundación

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «P.I.» es la Parte I-1991 y «R.P.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Tabiques en Voladizo de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (mayo 2008), páginas 124–129.*

### 1.9. EVALUACIÓN DEL COMPORTAMIENTO DE LA ESTRUCTURA

**Análisis estático lineal – Verificación de la armadura provista**

Mediante el programa ETABS 8.1.3, se realizó la evaluación del comportamiento lineal de la estructura con la armadura realmente dispuesta.

Con este objetivo, se definen las secciones con las tres variaciones previstas para los tabiques en la altura del edificio.

Cabe destacar que, considerando la regularidad que presenta la estructura en planta, se considera suficientemente representativo, asumir el diseño del tabique (T1X), para todos los tabiques dispuestos según la dirección (X – X), y con el mismo criterio; el diseño del tabique (T5Y) será el que se aplicará a todos los tabiques dispuestos según la dirección (Y – Y).

En la siguiente planilla se hace un detalle de las secciones adoptadas para llevar a cabo la evaluación ante cargas laterales (incrementales) para la estructura:

| Dirección | Nivel | Tabique | Espesor [mm] | Longitud [mm] | Armadura dispuesta (total) |
|---|---|---|---|---|---|
| X - X | 1 | TX11 a TX61 | 400 | 7000 | 106 φ25 |
| X - X | 4 | TX14 a TX64 | 300 | 7000 | 84 φ25 |
| X - X | 8 | TX18 a TX68 | 200 | 7000 | 56 φ16 |
| Y - Y | 1 | TY11 a TY81 | 400 | 8000 | 88 φ20 |
| Y - Y | 4 | TY14 a TY84 | 300 | 8000 | 58 φ20 |
| Y - Y | 8 | TY18 a TY88 | 200 | 8000 | 40 φ16 |

![](figuras/fig-p125-1.jpg)

*Descripción de la figura:* pantalla de ETABS con la elevación, la planta y el cuadro «General Reinforcing Pier Section – Flexural Check (UBC97)». Story ID: STORY1; Pier ID: PX11; X Loc: 8; Y Loc: 0; unidades KN-m; RLLF = 0,500.

Verificación a flexión (Flexural Check for P-M2-M3):

| Station Location | D/C Ratio | Flexural Combo | Pu | M2u | M3u |
|---|---|---|---|---|---|
| Top | 0,704 | COMB4 | 2162,208 | 0,000 | 37655,502 |
| Bottom | 1,004 | COMB4 | 2518,459 | 0,000 | 53703,047 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 17,226 | COMB10 | 1531,930 | 37649,159 | 3567,285 | 1172,886 | 3567,285 |
| Bot Leg 1 | 19,463 | COMB10 | 1799,119 | 53701,942 | 3567,285 | 862,011 | 3567,285 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | 1,050 | COMB10 | 1531,930 | 37649,159 | 3567,285 | 0,0190 |
| Bot Leg 1 | 1,050 | COMB10 | 1799,119 | 53701,942 | 3567,285 | 0,0223 |

Mensaje del programa: «Design Inadequacy Message: Pier is overstressed in flexure !!»

**Verificación de armadura longitudinal TABIQUE (T1X) – Nivel 1 Programa ETABS 8.1.3**

![](figuras/fig-p125-2.jpg)

*Descripción de la figura:* pantalla de ETABS con el cuadro «General Reinforcing Pier Section – Flexural Check (UBC97)». Story ID: STORY4; Pier ID: PX1; X Loc: 8; Y Loc: 0; unidades KN-m; RLLF = 1,000.

Verificación a flexión (Flexural Check for P-M2-M3):

| Station Location | D/C Ratio | Flexural Combo | Pu | M2u | M3u |
|---|---|---|---|---|---|
| Top | 0,485 | COMB4 | 1365,945 | 0,000 | 21116,584 |
| Bottom | 0,706 | COMB4 | 1555,946 | 0,000 | 30800,516 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 11,413 | COMB10 | 959,587 | 21110,831 | 3029,159 | 1046,237 | 3029,159 |
| Bot Leg 1 | 15,237 | COMB10 | 1102,088 | 30804,140 | 3029,159 | 911,210 | 3029,159 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB4 | 1365,945 | 21116,584 | 3026,229 | 0,0216 |
| Bot Leg 1 | 1,050 | COMB10 | 1102,088 | 30804,140 | 3029,159 | 0,0175 |

**Verificación de armadura longitudinal TABIQUE (T1X) – Nivel 4 Programa ETABS 8.1.3**

![](figuras/fig-p126-1.jpg)

*Descripción de la figura:* pantalla de ETABS con el cuadro «General Reinforcing Pier Section – Flexural Design (UBC97)». Story ID: STORY8; Pier ID: PX1; X Loc: 8; Y Loc: 0; unidades KN-m; RLLF = 1,000.

Diseño a flexión (Flexural Design for P-M2-M3):

| Station Location | Required Reinf Ratio | Current Reinf Ratio | Flexural Combo | Pu | M2u | M3u | Pier Ag |
|---|---|---|---|---|---|---|---|
| Top | 0,0025 | 0,0106 | COMB10 | 318,674 | 0,000 | 3352,333 | 1,400 |
| Bottom | 0,0046 | 0,0106 | COMB10 | 410,706 | 0,000 | 8165,776 | 1,400 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 5,000 | COMB10 | 318,674 | 3352,333 | 1552,723 | 697,491 | 1392,482 |
| Bot Leg 1 | 5,000 | COMB10 | 410,706 | 8165,776 | 1552,723 | 697,491 | 1392,482 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB4 | 462,010 | 3358,226 | 1549,806 | 0,0113 |
| Bot Leg 1 | Not Needed | COMB4 | 584,719 | 8162,624 | 1549,806 | 0,0144 |

**Verificación de armadura longitudinal TABIQUE (T1X) – Nivel 8**  
**Programa ETABS 8.1.3**

El objetivo de presentar el análisis lineal estático realizado mediante el Programa ETABS 8.1.3. es poder visualizar la notable diferencia existente entre un diseño estructural que se ajusta a las solicitaciones actuantes, esto es, sin elección de un mecanismo de colapso adecuado; y el diseño por capacidad.

El primero, conduce a idénticas probabilidades de rotulación plástica en cualquier sección del tabique; mientras que en el segundo, es decir en el diseño por capacidad, se define el mecanismo de colapso deseado, diseñando los tabiques de manera que se garantice la rotulación de la zona elegida.

![](figuras/fig-p127-1.jpg)

*Descripción de la figura:* pantalla de ETABS con el cuadro «General Reinforcing Pier Section – Flexural Check (UBC97)». Story ID: STORY1; Pier ID: PY5; X Loc: 15,5; Y Loc: 8,5; unidades KN-m; RLLF = 1,000.

Verificación a flexión (Flexural Check for P-M2-M3):

| Station Location | D/C Ratio | Flexural Combo | Pu | M2u | M3u |
|---|---|---|---|---|---|
| Top | 0,697 | COMB8 | 3144,194 | 0,000 | 28131,472 |
| Bottom | 1,028 | COMB8 | 3449,553 | 0,000 | 39559,221 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 10,000 | COMB5 | 4779,450 | 28023,344 | 2559,091 | 1594,266 | 3182,816 |
| Bot Leg 1 | 10,000 | COMB5 | 5186,595 | 39539,254 | 2559,091 | 1287,419 | 2875,970 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB6 | 4779,450 | 25426,904 | 2342,400 | 0,0608 |
| Bot Leg 1 | Not Needed | COMB6 | 5186,595 | 35967,706 | 2342,400 | 0,0659 |

Mensaje del programa: «Design Inadequacy Message: Pier is overstressed in flexure !!»

**Verificación de armadura longitudinal TABIQUE (T5Y) – Nivel 1 Programa ETABS 8.1.3**

![](figuras/fig-p127-2.jpg)

*Descripción de la figura:* pantalla de ETABS con el cuadro «General Reinforcing Pier Section – Flexural Check (UBC97)». Story ID: STORY4; Pier ID: PY5; X Loc: 15,5; Y Loc: 8,5; unidades KN-m; RLLF = 0,600.

Verificación a flexión (Flexural Check for P-M2-M3):

| Station Location | D/C Ratio | Flexural Combo | Pu | M2u | M3u |
|---|---|---|---|---|---|
| Top | 0,458 | COMB8 | 2108,798 | 0,000 | 15571,755 |
| Bottom | 0,717 | COMB8 | 2271,656 | 0,000 | 22679,567 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 7,500 | COMB5 | 3231,696 | 15478,309 | 2268,919 | 1195,699 | 2387,112 |
| Bot Leg 1 | 7,500 | COMB5 | 3448,840 | 22738,850 | 2268,919 | 1195,699 | 2387,112 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB6 | 3231,696 | 14030,637 | 2074,635 | 0,0541 |
| Bot Leg 1 | 1,200 | COMB7 | 2271,656 | −1167,428 | −44,727 | 0,0380 |

**Verificación de armadura longitudinal TABIQUE (T5Y) – Nivel 4 Programa ETABS 8.1.3**

![](figuras/fig-p128-1.jpg)

*Descripción de la figura:* pantalla de ETABS con el cuadro «Uniform Reinforcing Pier Section – Flexural Design (UBC97)». Story ID: STORY8; Pier ID: PY55; X Loc: 15,5; Y Loc: 8,5; unidades KN-m; RLLF = 0,600.

Diseño a flexión (Flexural Design for P-M2-M3):

| Station Location | Required Reinf Ratio | Current Reinf Ratio | Flexural Combo | Pu | M2u | M3u | Pier Ag |
|---|---|---|---|---|---|---|---|
| Top | 0,0025 | 0,0029 | COMB10 | 830,481 | 0,000 | −21,475 | 1,600 |
| Bottom | 0,0025 | 0,0029 | COMB10 | 935,660 | 0,000 | 410,141 | 1,600 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 5,000 | COMB5 | 1283,522 | 2239,487 | 1228,941 | 797,133 | 1591,408 |
| Bot Leg 1 | 5,000 | COMB5 | 1423,761 | 6049,203 | 1228,941 | 797,133 | 1591,408 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB6 | 1283,522 | 2002,820 | 1129,031 | 0,0361 |
| Bot Leg 1 | Not Needed | COMB6 | 1423,761 | 5502,817 | 1129,031 | 0,0400 |

**Verificación de armadura longitudinal TABIQUE (T5Y) – Nivel 8**  
**Programa ETABS 8.1.3**

### 1.10. CONSIDERACIONES GENERALES SOBRE EL DISEÑO DE LA FUNDACIÓN DEL EDIFICIO

En edificios configurados con tabiques de hormigón armado en voladizo, en los cuales el mecanismo de colapso deseable es mediante rótula flexional en la base, el diseño de la fundación es un punto fundamental para el comportamiento de la estructura.

Las solicitaciones críticas en tabiques en voladizo sometidos a cargas laterales, son evidentemente:

- El punzonamiento del borde comprimido del elemento

- El levantamiento del extremo traccionado.

Se supone a los tabiques empotrados en su base, trabajando como “vigas cantilever”.

Lo importante es lograr materializar en obra el empotramiento supuesto en el diseño.

Según ensayos publicados en, un criterio para definir la altura de la viga de fundación del tabique es tomar como mínimo una altura igual a la longitud de anclaje de la armadura longitudinal.

- En este caso, se hacen zapatas corridas, admitiendo que la fundación de la estructura trabaja en forma “monolítica”. Se otorga la rigidez suficiente a la zapata de manera que la estructura trabaje en bloque y que los esfuerzos generados en la base sean soportados por el “sistema de fundación” planteado.

De esta manera los efectos individuales en los tabiques (punzonamiento del borde comprimido y levantamiento del extremo traccionado) pueden ser distribuidos en una superficie mucho mayor.

Por lo tanto, es necesario verificar el vuelco generalizado de la estructura, tal que no se vulnere la estabilidad global del edificio.

- Otra alternativa sería prolongar los tabiques por debajo del nivel de fundación, una longitud suficiente como para poder considerar que los mismos sirven como empotramiento efectivo de la super estructura.

Lo que generalmente es recomendable en edificios con tabiques es plantear “uno o dos subsuelos”, ya que se considera que con una profundidad de fundación similar a la longitud del tabique (para relaciones de esbeltez – entre 4 y 5 - como las que se están empleando en el ejemplo), es suficiente para garantizar dicho comportamiento.

En todos los casos, el diseño de la fundación del edificio debe ser tal que resista todas las solicitaciones transmitidas por la superestructura, considerando los factores de sobrerresistencia correspondientes.
