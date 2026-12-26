# 1.3. Redistribución de momentos en vigas

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas 63–75.*

**[2.2.1., R.II.]**

“La redistribución de momentos de flexión conduce a la obtención de una mejor distribución de resistencias a lo largo de las vigas”.

Los propósitos principales de la redistribución de momentos son los siguientes:

Reducir el máximo momento absoluto, usualmente negativo y compensarlo incrementando los momentos, usualmente positivos, en las secciones no críticas. Cuando sea posible, el ajuste debe hacerse de manera tal que los momentos de diseño negativos y positivos en las secciones críticas tiendan a la igualdad. Esto conducirá a una disposición simple y a menudo simétrica de las armaduras longitudinales de flexión en estas secciones.

1. Igualar los requerimientos de momentos críticos para las secciones de vigas ubicadas en las caras opuestas de las columnas interiores, resultantes de la reversión de la dirección de las fuerzas sísmicas. Esto permitirá no terminar ni anclar las armaduras longitudinales en un nudo interno.

2. Utilizar la capacidad de momento positiva mínima requerida por el Reglamento, cuando ésta exceda las demandas derivadas de un análisis elástico.

3. Reducir las demandas de momento en las columnas críticas, particularmente aquellas sujetas a pequeñas compresiones o tracciones axiales. Esto es necesario, a veces, para evitar el uso de armadura longitudinal excesiva en las columnas.

**[2.2.3.3.(a);(b), R.II.]** Los puntos principales a considerar son:

A) Se debe mantener el equilibrio para las acciones de las cargas gravitatorias y sísmicas.

B) Los momentos de diseño no deben reducirse por debajo del 70% de los valores obtenidos del análisis elástico para cualquier combinación de estados de cargas.

C) El momento de flexión redistribuido no debe exceder el 30% del máximo absoluto obtenido del análisis elástico para cualquier combinación de estados de cargas.

La redistribución de momentos de flexión está asociada con la formación de dos rótulas plásticas en cada viga.

El procedimiento de redistribución de momentos de flexión de vigas que se desarrolla a continuación, está basado en la igualdad de los momentos superiores e inferiores a caras de columnas. El mismo se resume en planillas que corresponden a las vigas de un nivel determinado de la estructura, para el estado de carga considerado.

Esta metodología no necesariamente generará un aprovechamiento óptimo de las armaduras longitudinales para todas las situaciones consideradas. Los estados combinados que involucran sólo las cargas gravitatorias, en general, dependiendo de la zona sísmica de que se trate, podrán o no ser críticos. En este caso, por tratarse de un edificio ubicado en zona sísmica 4, con luces de vigas normales (no más de 7 m de longitud), el diseño de la estructura aporticada está regido por los estados que consideran combinaciones de las cargas gravitatorias mayoradas y el efecto sísmico. Posteriormente, la estructura con la capacidad flexional provista por los estados de diseño que involucran las acciones sísmicas, debe verificarse con los estados de cargas gravitatorias puros.

Existen otras técnicas que pueden consultarse en la referencia bibliográfica 3.

Cada planilla de “redistribución de momentos de flexión de vigas” se identifica con la letra R, el número que sigue indica el nivel al que pertenecen las vigas y el siguiente, el estado de cargas considerado. Por ejemplo, R1.1 corresponde a las vigas del nivel 1, del pórtico considerado (X1 ó Y4) y al estado de cargas 1 (ver página 29).

En ellas se identifican las vigas, las columnas con su ancho en [m], el nivel y el pórtico al que corresponden, el estado de cargas gravitatorias mayoradas, el estado de cargas sísmicas en la dirección considerada y el estado combinado resultante. Cada planilla de redistribución está asociada a una “planilla de cálculos auxiliares”.

El procedimiento a emplear se detallará, en general, para las vigas del nivel 1, pórtico Y4, y en particular para la viga 148 de ese nivel (ver planilla R1.1 y planilla de cálculos auxiliares correspondiente). El mismo procedimiento se utiliza para las vigas de los niveles 5 y 10, correspondientes a los pórticos Y4 y X1, que puede consultarse en el Anexo 1.

Los momentos de flexión obtenidos del análisis elástico (referidos a los ejes centrales de las columnas) de las vigas de los niveles 1, 5 y 10 para diferentes estados y combinaciones de cargas correspondientes a los pórticos Y4 y X1, que deben consultarse, se ilustran en las figuras de las páginas 37 a 53.

Las notas (a ÷ j) que a continuación se detallan, indican los pasos necesarios para la realización de la redistribución:

(a) Se muestra para cada viga los valores de los momentos de flexión referidos a los apoyos A y B, correspondientes al estado considerado de cargas gravitatorias mayoradas (1,2D + 0,5L + E_V).

(b) Se indica para cada viga en ambos apoyos los valores de los momentos de flexión correspondientes al estado de cargas sísmicas (E_H →). En esta línea se muestra además, la suma de los momentos sísmicos (valores últimos) en la columna final de la planilla. Para pórticos regulares donde los puntos de inflexión en las columnas para un piso en particular se encuentran aproximadamente a la misma altura, la suma de los momentos extremos de vigas son proporcionales al esfuerzo de corte de piso. Este valor debe mantenerse constante en todo el proceso de redistribución, para prevenir una pérdida del corte sísmico de piso.

(c) Se muestra para cada viga los valores de los momentos de flexión referidos a los apoyos A y B, correspondientes al estado combinado de cargas gravitatorias mayoradas y sísmicas, obtenidos del análisis elástico, Fig. 13(a).

**CÁLCULOS AUXILIARES (Vigas Nivel 1 – Pórtico Y4)**

**(Estado de carga: 1,2 D + 0,5 L + E_V + E_H; sismo izquierda)**

**[Determinación de «q» (kN/m)]**

| Viga | M_a (kNm) | M_b (kNm) | M_{l/2} (kNm) | h_{C1} (m) | h_{C2} (m) | l_e (m) | l_c (m) | M_{máx}^T (kNm) | q (kN/m) |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 41,5 | 33,4 | 22,6 | 0,75 | 0,85 | 4,5 | 3,70 | 60,1 | 23,7 |
| 149 | 37,0 | 41,5 | 20,8 | 0,85 | 0,95 | 4,5 | 3,60 | 60,1 | 23,7 |
| 150 | 96,6 | 93,6 | 52,8 | 0,95 | 0,95 | 6,5 | 5,55 | 147,9 | 28,0 |
| 151 | 93,6 | 96,6 | 52,8 | 0,95 | 0,95 | 6,5 | 5,55 | 147,9 | 28,0 |
| 152 | 41,5 | 37,0 | 20,8 | 0,95 | 0,85 | 4,5 | 3,60 | 60,1 | 23,7 |
| 153 | 33,4 | 41,5 | 22,6 | 0,85 | 0,75 | 4,5 | 3,70 | 60,1 | 23,7 |

**[Determinación de «Momentos a las caras de columnas»]**

| Viga | M_{EHA} (kNm) | M_{EHB} (kNm) | M_A (kNm) | M_B (kNm) | (∑M_A)/6 | (∑M_B)/6 | V_{BC} (kN) | M_{AC}^c (kNm) | M_{BC}^c (kNm) | V_{SS} (kN) | M_{AS}^c (kNm) | M_{BS}^c (kNm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 467,8 | −470,5 | 426,3 | 503,8 | 392,7 | 507,2 | 199,97 | 317,68 | 422,20 | 53,38 | 18,3 | 20,5 |
| 149 | 498,8 | −510,7 | 461,7 | 552,2 | 392,7 | 507,2 | 199,97 | 307,68 | 412,20 | 53,38 | 20,5 | 22,7 |
| 150 | 375,1 | −376,9 | 278,5 | 470,5 | 392,7 | 507,2 | 138,44 | 326,91 | 441,43 | 91,02 | 40,1 | 40,1 |
| 151 | 376,8 | −375,1 | 283,2 | 471,7 | 392,7 | 507,2 | 138,44 | 326,91 | 441,43 | 91,02 | 40,1 | 40,1 |
| 152 | 510,6 | −498,7 | 469,2 | 535,7 | 392,7 | 507,2 | 199,97 | 297,68 | 422,20 | 53,38 | 22,7 | 20,5 |
| 153 | 470,4 | −467,7 | 437,1 | 509,2 | 392,7 | 507,2 | 199,97 | 307,68 | 432,20 | 53,38 | 20,5 | 18,3 |

**[Determinación de «Momentos a caras de columnas y esfuerzos de corte a caras y ejes de columnas»]**

| Viga | d [mm] | d' [mm] | φ | f_y | M_A^c (kNm) | M_B^c (kNm) | V_A^e (kN) | V_B^e (kN) | V_A^c (kN) | V_B^c (kN) |
|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 750 | 50 | 0,9 | 420 | 336,0 | 401,7 | 146,59 | 253,34 | 155,5 | 243,3 |
| 149 | 750 | 50 | 0,9 | 420 | 328,2 | 389,5 | 146,59 | 253,34 | 156,7 | 242,1 |
| 150 | 750 | 50 | 0,9 | 420 | 367,0 | 401,4 | 47,42 | 229,45 | 60,7 | 216,2 |
| 151 | 750 | 50 | 0,9 | 420 | 367,0 | 401,4 | 47,42 | 229,45 | 60,7 | 216,2 |
| 152 | 750 | 50 | 0,9 | 420 | 320,4 | 401,7 | 146,59 | 253,34 | 157,9 | 243,3 |
| 153 | 750 | 50 | 0,9 | 420 | 328,2 | 413,8 | 146,59 | 253,34 | 156,7 | 244,4 |

Sección de la armadura de la losa: 377; 543.

| Columnas | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Ancho de la columna | 0,75 | 0,85 | 0,95 | 0,95 | 0,95 | 0,85 | 0,75 |

**Planilla R 1.1: REDISTRIBUCIÓN DE MOMENTOS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V + E_H**

| Línea | Ítem | Nota | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B | (∑M)/6 | ∑M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,2 D + 0,5 L + E_V | a | −41,5 | −33,4 | −37,0 | −41,5 | −96,6 | −93,6 | −93,6 | −96,6 | −41,5 | −37,0 | −33,4 | −41,5 |  |  |
| 2 | E_H → | b | 467,8 | −470,5 | 498,8 | −510,7 | 375,1 | −376,9 | 376,8 | −375,1 | 510,6 | −498,7 | 470,4 | −467,7 |  | 5399,1 |
| 3 | 1,2 D + 0,5 L + E_V + E_H | c | 426,3 | 503,8 | 461,7 | 552,2 | 278,5 | 470,5 | 283,2 | 471,7 | 469,2 | 535,7 | 437,1 | 509,2 |  | 5399,1 |
| 4 | Máxima redistribución | d | 151,1 | 151,1 | 165,7 | 165,7 | 141,2 | 141,2 | 141,5 | 141,5 | 160,7 | 160,7 | 152,8 | 152,8 |  |  |
| 5 | Igualdad de M(−) y M(+) a ejes de columnas | e | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 |  | 5399,1 |
| 6 | Momentos a caras de columnas | f | 336,0 | 401,7 | 328,2 | 389,5 | 367,0 | 401,4 | 367,0 | 401,4 | 320,4 | 401,7 | 328,2 | 413,8 |  |  |
| 7 | Igualdad de M(−) y M(+) a caras de columnas, por viga | g | 368,8 | 368,8 | 358,9 | 358,9 | 384,2 | 384,2 | 384,2 | 384,2 | 361,0 | 361,0 | 371,0 | 371,0 | **371,3** |  |
| 8 | Igualdad de M(−) y M(+) a caras de columnas para todas las vigas | h | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 |  |  |
| 9 | Momentos resultantes a ejes de columnas | i | 428,0 | 476,9 | 435,8 | 489,0 | 397,0 | 477,2 | 397,0 | 477,2 | 443,7 | 476,9 | 435,8 | 464,7 |  | 5399,1 |
| 10 | Reducción de momentos a ejes de columnas | j | 26,9 | 26,9 | 63,2 | 63,2 | −6,7 | −6,7 | −5,5 | −5,5 | 58,8 | 58,8 | 44,5 | 44,5 |  |  |

Las líneas 4 y 10 tienen un solo valor por viga. Ancho de las columnas [m]: 3: 0,75; 8: 0,85; 14: 0,95; 20: 0,95; 26: 0,95; 32: 0,85; 37: 0,75.

**[2.2.3.3(a), R.II.]** (d) Se indica la mayor disminución permitida del valor máximo absoluto de los momentos de flexión correspondientes a cada viga. La redistribución de momentos, será tal que no se reduzca más del 30% el máximo momento de flexión de la viga considerada, para cualquier estado de carga. Los valores límites son:

(Vigas 148) → 30%503,8kNm = 151,1kNm

(Vigas 149) → 30%552,2kNm = 165,7kNm

(Vigas 150) → 30%470,5kNm = 141,2kNm

(Vigas 151) → 30%471,7kNm = 141,5kNm

(Vigas 152) → 30%535,7kNm = 160,7kNm

(Vigas 153) → 30%509,2kNm = 152,8kNm

(e) Se indica la igualdad (promedio) de los momentos M^{(+)} y M^{(−)} a ejes de columnas, Fig.13(b), es decir:

$$ M^{(+)} = \dfrac{1}{6}(426{,}3 + 461{,}7 + 278{,}5 + 283{,}2 + 469{,}2 + 437{,}1) = 392{,}7\ kNm $$

$$ M^{(-)} = \dfrac{1}{6}(503{,}8 + 552{,}2 + 470{,}5 + 471{,}7 + 535{,}7 + 509{,}2) = 507{,}2\ kNm $$

La suma de los momentos de flexión (última columna de la planilla) se mantiene constante.

(f) Se muestra para ambos extremos de las vigas, los valores de los momentos de flexión referidos a las caras de las columnas correspondientes. Estos, se pueden obtener gráficamente o mediante cálculos analíticos empleando los valores de los momentos a ejes de columnas. Es evidente que los valores obtenidos mediante cualquier procedimiento gráfico, más allá de sus aproximaciones, debe arrojar valores similares a los resultantes del procedimiento analítico.

Es necesario la determinación de los momentos a las caras de las columnas ya que allí es donde se ha supuesto, en el mecanismo de colapso adoptado, se producirán las rótulas plásticas.

![](figuras/fig-p069-1.jpg)

*Descripción de la figura:* tres diagramas de momentos de las vigas V148 a V153, con el sismo desde la izquierda, entre las columnas C3 a C37. (a) Momentos de flexión no redistribuidos [kNm], línea 3 de la planilla de redistribución. (b) Igualdad de momentos de flexión promedios a ejes de columnas y momentos no redistribuidos a caras de columnas [kNm], líneas 5 y 6. (c) Igualdad de momentos a caras de columnas y momentos redistribuidos a ejes de columnas [kNm], líneas 8 y 9. Los valores son los de la Planilla R 1.1: positivos en el extremo izquierdo de cada viga (A) y negativos en el derecho (B).

**Fig. 13: REDISTRIBUCIÓN DE MOMENTOS DE FLEXIÓN ESTADO DE CARGA: (1.2 D + 0.5 L + Ev + E⃗_H) [Sismo izquierda - Vigas Nivel 1]**

El procedimiento analítico empleado se detalla en la Fig.14, para la V148 y el estado de cargas (1,2D + 0,5L + E_V + E_H). (Consultar planilla de cálculos auxiliares para la V148 – Pórtico Y4).

La configuración resultante de los momentos de flexión de las vigas se determina por superposición de efectos, es decir, considerando dos vigas simplemente apoyadas, una sometida a momentos en sus extremos A) y la otra sujeta a la carga gravitatoria operante B). Ambos casos corresponden a un estado de carga determinado.

**Esfuerzos de corte a las caras de las columnas**

El esfuerzo de corte a ejes de columnas, se obtiene:

$$ V^e = V_{BC} \pm V_{SS} $$

donde:

V_{BC} = 200,0kN [(esfuerzo de corte a ejes de columnas, caso A)]

V_{SS} = ±53,4kN [(esfuerzo de corte a ejes de columnas, caso B)]

Los esfuerzos de corte resultantes a los ejes de las columnas C_3 y C_8 resultan:

$$ V_{C_3}^e = 200\ kN - 53{,}4\ kN = 146{,}6\ kN $$

$$ V_{C_8}^e = 200\ kN + 53{,}4\ kN = 253{,}4\ kN $$

- El esfuerzo de corte a la cara de la columna C_3 se obtiene como:

$$ V_{C_3}^c = V_{C_3}^e + q\, \dfrac{h_{C_3}}{2} $$

$$ V_{C_3}^c = 146{,}6\ kN + \dfrac{23{,}7\ kN/m \times 0{,}75\ m}{2} $$

$$ V_{C_3}^c = 155{,}5\ kN $$

![](figuras/fig-p071-1.jpg)

*Descripción de la figura:* viga V148 entre las columnas 3 y 8 (l_e = 4,50 m), con el sismo desde la izquierda y el estado de carga 1,2 D + 0,5 L + E_V + E_H.

- Momentos en apoyos (línea 5 de la planilla de redistribución): M_{C3} = 392,7 kNm y M_{C8} = 507,2 kNm. Distancia del eje a la cara de la columna: h_c/2 = 375 mm en la 3 y 425 mm en la 8.
- Caso A), momentos de extremo: diagrama lineal de 392,7 kNm (positivo) a 507,2 kNm (negativo); a caras de columnas, M_{AC}^c = 317,7 kNm y M_{BC}^c = 422,2 kNm. Corte constante V_{BC} = (M_{C3} + M_{C8})/l_e = (392,7 + 507,2)/4,50 = 200,0 kN.
- Caso B), viga simplemente apoyada con q = 23,7 kN/m: momentos a caras de columnas M_{AS}^c = 18,3 kNm y M_{BS}^c = 20,5 kNm. Corte V_{SS} = q l_e/2 = 53,4 kN, negativo en la columna 3 y positivo en la 8.
- A) + B), diagramas finales: a caras de columnas, M_{C3}^c = 336,0 kNm y M_{C8}^c = 401,7 kNm. Cortes a ejes: V_{C3}^e = 200,0 − 53,4 = 146,6 kN y V_{C8}^e = 200,0 + 53,4 = 253,4 kN; a caras: V_{C3}^c = 146,6 + q h_c/2 = 155,5 kN y V_{C8}^c = 253,4 − q h_c/2 = 243,3 kN.

**Fig. 14: CONSTRUCCIÓN DE DIAGRAMAS DE MOMENTOS DE FLEXIÓN Y ESFUERZOS DE CORTE**  
**(Viga 148)**

- El esfuerzo de corte a la cara de la columna C_8 resulta, entonces:

$$ V_{C_8}^c = V_{C_8}^e - q\, \dfrac{h_{C_8}}{2} $$

$$ V_{C_8}^c = 253{,}4\ kN - 23{,}7\ kN/m \times \dfrac{0{,}85\ m}{2} $$

$$ V_{C_8}^c = 243{,}3\ kN $$

**Momentos de flexión a las caras de las columnas**

El momento de flexión a la cara de la columna C_3 [caso A)], resulta:

$$ M_{AC}^c = M_{C_3} - V_{BC}\, \dfrac{h_{C_3}}{2} $$

$$ M_{AC}^c = 392{,}7\ kNm - 200{,}0\ kN \times \dfrac{0{,}75\ m}{2} $$

$$ M_{AC}^c = 317{,}7\ kNm $$

El momento de flexión a la cara de la columna C_3 [caso B)], resulta:

$$ M_{AS}^c = q\, \dfrac{l_e}{2}\, \dfrac{h_{C_3}}{2} - \dfrac{q}{2} \left(\dfrac{h_{C_3}}{2} \right)^2 $$

$$ M_{AS}^c = 23{,}7\ kN/m \times \dfrac{4{,}50\ m}{2} \times \dfrac{0{,}75\ m}{2} - \dfrac{23{,}7\ kN/m}{2} \times \left(\dfrac{0{,}75\ m}{2} \right)^2 $$

$$ M_{AS}^c = 18{,}3\ kNm $$

- El momento de flexión resultante a la cara de la columna C_3, Fig.13(b), se obtiene como:

$$ M_{C_3}^c = M_{AC}^c + M_{AS}^c $$

$$ M_{C_3}^c = 317{,}7\ kNm + 18{,}3\ kNm $$

$$ M_{C_3}^c = 336{,}0\ kNm $$

Operando de igual modo, se obtiene el momento de flexión a la cara de la columna C_8:

El momento de flexión a la cara de la columna C_8 [caso A)], resulta:

$$ M_{BC}^c = M_{C8} - V_{BC}\, \dfrac{h_{C8}}{2} $$

$$ M_{BC}^c = 507{,}2\ kNm - 200{,}0\ kN \times \dfrac{0{,}85\ m}{2} $$

$$ M_{BC}^c = 422{,}2\ kNm $$

El momento de flexión a la cara de la columna C_8 [caso B)] resulta:

$$ M_{BS}^c = q\, \dfrac{l_e}{2}\, \dfrac{h_{C8}}{2} - \dfrac{q}{2} \left(\dfrac{h_{C8}}{2} \right)^2 $$

$$ M_{BS}^c = 23{,}7\ kN/m \times \dfrac{4{,}50\ m}{2} \times \dfrac{0{,}85\ m}{2} - \dfrac{23{,}7\ kN/m}{2} \times \left(\dfrac{0{,}85\ m}{2} \right)^2 $$

$$ M_{BS}^c = 20{,}5\ kNm $$

- El momento de flexión resultante a la cara de la columna C_8, Fig.13(b), se obtiene como:

$$ M_{C8}^c = M_{BC}^c - M_{BS}^c $$

$$ M_{C8}^c = 422{,}2\ kNm - 20{,}5\ kNm $$

$$ M_{C8}^c = 401{,}7\ kNm $$

El procedimiento empleado se realiza para todas las vigas que componen ese nivel del pórtico, y para los diferentes estados de cargas considerados.

(g) Se indica para cada viga la igualdad de los momentos M^{(−)} y M^{(+)} a las caras de columnas, obtenidos mediante:

$$ \text{Valor promedio V148: } \dfrac{(336{,}0 + 401{,}7) kNm}{2} = 368{,}8\ kNm $$

$$ \text{Valor promedio V149: } \dfrac{(328{,}2 + 389{,}5) kNm}{2} = 358{,}9\ kNm $$

$$ \text{Valor promedio V150: } \dfrac{(367{,}0 + 401{,}4) kNm}{2} = 384{,}2\ kNm $$

$$ \text{Valor promedio V151: } \dfrac{(367{,}0 + 401{,}4) kNm}{2} = 384{,}2\ kNm $$

$$ \text{Valor promedio V152: } \dfrac{(320{,}4 + 401{,}7) kNm}{2} = 361{,}0\ kNm $$

$$ \text{Valor promedio V153: } \dfrac{(328{,}2 + 413{,}8) kNm}{2} = 371{,}0\ kNm $$

(h) Puede observarse que los valores promedios de los momentos a las caras de columnas son distintos para cada viga debido a las diferencias de luces y anchos de columnas. Como el objetivo de la redistribución es igualar los valores de los momentos de flexión a las caras de las columnas, de manera que la cantidad y disposición de armaduras longitudinales se aproxime al óptimo, se procede a sumar los valores promedios de cada viga y se los divide en el número de vanos correspondientes, Fig.13(c), es decir:

$$ \dfrac{1}{6}(368{,}8 + 358{,}9 + 384{,}2 + 384{,}2 + 361{,}0 + 371{,}0) kNm = 371{,}3\ kNm $$

(i) Para obtener los momentos de flexión resultantes a ejes de columnas (línea 9), la diferencia entre el valor promedio obtenido (371,3kNm) con los correspondientes valores de la línea 6 para cada apoyo, debe sumarse y restarse a los valores de la línea 5, es decir, para la V148 resulta:

$$ \text{Diferencia: } (|371{,}3 - 336{,}0|) kNm = 35{,}3\ kNm $$

$$ \text{Diferencia: } (|371{,}3 - 401{,}7|) kNm = 30{,}4\ kNm $$

**Momentos a ejes, Fig.13(c):**

(392,7 + 35,3)kNm = 428,0kNm

(507,2 − 30,4)kNm = 476,9kNm

Se verifica que el equilibrio se mantiene, ya que la sumatoria de los momentos resultantes a ejes de columnas permanece invariable (última columna de la planilla).

(j) Se indican los valores correspondientes a la reducción de momentos realizada, los que no deben superar los obtenidos para cada viga en la línea 4.

La verificación se efectúa restando el máximo valor para cada viga de la línea 9, con el máximo de la línea 3. Para el caso de la V148 resulta:

(503,8 − 476,9)kNm = 26,9kNm < 151,1kNm

Las planillas de redistribución de momentos de flexión y planillas de cálculos auxiliares para las vigas de los niveles 5 y 10 correspondientes a los pórticos Y4 y X1, para los diferentes estados de cargas considerados, se pueden consultar en el Anexo 1.

#### 1.3.1. Comentarios:

En el caso particular de este ejemplo la posición de las rótulas plásticas se han previsto que ocurran en las caras de las columnas (ver pag.69).

**[2.2.5., R.II.]** Si la sección crítica de la zona de formación potencial de rótula plástica se ubica a una distancia igual a 2h_b de las caras de las columnas, el estructuralista debe considerar el aumento de la demanda de ductilidad local y detallar en consecuencia.

Es importante destacar, que en aquellas situaciones donde el diseño está gobernado por las acciones debidas a las cargas gravitatorias, es muy posible que las rótulas plásticas se produzcan lejos de las caras de las columnas. En estos casos, el diseñador puede aceptar esta ubicación de las rótulas plásticas o rediseñarlas, ubicándolas en lugares más adecuados a la resistencia flexional provista a lo largo de la viga, utilizando para ello especiales detalles de las armaduras longitudinales y transversales.

Nota: Para el caso de las vigas del nivel 10 (Anexo I) la redistribución no tiene mayor sentido, ya que las dimensiones de estas requieren una armadura mínima mucho mayor que la que resulta por cálculo, luego de efectuar la redistribución.
