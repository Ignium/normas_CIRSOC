# 1.4. Diseño flexional de vigas

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas 76–113.*

**[2.2., R.II.]**

Como se observa en el diagrama de redistribución de momentos de flexión de la Fig.13, es obvio que las zonas de localización de las rótulas plásticas de vigas se ubican en las caras de las columnas, denominadas “secciones críticas”.

El mínimo recubrimiento de los estribos es de 20mm (ver pág.6). Asumiendo que el diámetro de los estribos que se emplearán es de 10mm, el recubrimiento mínimo de la armadura longitudinal será:

(20 + 10)mm = 30mm ⇒ se adopta 40mm

Admitiendo una configuración de las armaduras longitudinales superior e inferior de las vigas, y considerando que el diámetro máximo a emplear es de 20mm, la distancia d del baricentro de la armadura inferior de tracción a la fibra extrema de compresión del hormigón Fig.(I), resulta:

**[1.2.1., R.II.; 1.2.2., R.II.]**

![](figuras/fig-p076-1.jpg)

**DETALLE GENERAL DE VIGAS. Valores adoptados:**

- Materiales: hormigón **H 25 (f'_c = 25 MPa)**; acero **ADN 420 (f_y = f_{yt} = 420 MPa)**.
- Recubrimientos: armaduras superior e inferior, **40 mm**; armaduras laterales, **20 mm**.
- Distancia d': **d' = (30 + 10 + 20/2) mm = 50 mm**.

**Nota:** para la determinación de la distancia d' se ha asumido que el diámetro de las barras longitudinales es d_b = 20 mm y el diámetro de la barra del estribo exterior, d_s = 10 mm.

*Descripción de la figura:* sección de viga b_w × h_b con cuatro barras arriba (A'_s) y cuatro abajo (A_s) de diámetro d_b, barras laterales constructivas d_{b(const)}, estribo exterior d_{s(ext)} y estribo interior d_{s(int)} ≤ d_{s(ext)}. Medidas en mm: 30 de recubrimiento, 10 de estribo y 20 de barra arriba y abajo; 20 a los costados.

**Fig.(I) VALORES ADOPTADOS PARA EL DISEÑO FLEXIONAL DE VIGAS**

$$ d = 800 - 40 - \dfrac{20}{2} = 750\ mm $$

La distancia d' de la fibra extrema de compresión del hormigón al baricentro de la armadura longitudinal superior de las vigas, considerando el espesor de recubrimiento mínimo de las armaduras longitudinales de las losas, se obtiene:

$$ d' = 40 + \dfrac{20}{2} = 50\ mm $$

La separación mínima entre las barras longitudinales superiores e inferiores de las vigas debe ser mayor que 25mm o d_b (diámetro de las barras longitudinales).

**[2.2.3.1., R.II.]** La capacidad de momento φM_n de la sección de la viga en la zona de formación potencial de rótulas plásticas, puede calcularse en forma simplificada del siguiente modo:

$$ \phi M_n = \phi A_s f_y (d - d') $$

donde:

**[1.6., R.II.]** φ = 0,9 (factor de reducción de resistencia)

f_y = 420MPa (tensión de fluencia especificada de la armadura longitudinal)

A_s: armadura longitudinal inferior en vigas mm^2

Alternativamente φM_n, puede calcularse para una viga simplemente armada, con armadura longitudinal de tracción solamente.

De la misma manera, este procedimiento puede emplearse para el cálculo de los momentos de sobrerresistencia flexional M_b^o, en el diseño por capacidad.

Las planillas referidas a la determinación de la capacidad flexional real de vigas a caras de columnas, muestran los momentos M_c^{(+)}; M_c^{(−)} provenientes de la redistribución, las secciones necesarias de armaduras longitudinales A_s; A'_s, su integración, las capacidades flexionales de diseño φM_n^{(+)}; φM_n^{(−)} y las capacidades flexionales nominales o reales M_n^{(+)}; M_n^{(−)}, de las vigas correspondientes a los niveles 1, 5 y 10 de los pórticos Y4 y X1.

Cada planilla se identifica con la letra C, el número que sigue indica el nivel al que pertenecen las vigas y el siguiente, el estado de carga considerado. Por ejemplo, C1.1 corresponde a las vigas del nivel 1, del pórtico considerado (X1 ó Y4) y al estado de cargas 1 (ver página 79)

Para la V148 del pórtico Y4 (Planilla C1.1) resulta:

- Armadura inferior:

$$ A_s = \dfrac{371{,}3\ kNm}{0{,}9 \times 420\ MPa \times (750 - 50) mm} \times 100^3 $$

$$ A_s = 1403\ mm^2 $$

$$ \text{Integración: } (4 d_b 20 + 1 d_b 16) \Rightarrow A_{s\,real} = 1458\ mm^2 $$

Por lo tanto:

$$ \phi M_n^{(+)} = \dfrac{0{,}9 \times 1458\ mm^2 \times 420\ MPa \times (750 - 50) mm}{100^3} $$

$$ \phi M_n^{(+)} = 385{,}7\ kNm $$

- Armadura superior:

$$ A'_s = \dfrac{371{,}3\ kNm}{0{,}9 \times 420\ MPa \times (750 - 50) mm} \times 100^3 $$

$$ A'_s = 1403\ mm^2 $$

$$ \text{Integración: } (4 d_b 20 + 1 d_b 16) \Rightarrow A_{s\,real} = 1458\ mm^2 $$

Por lo tanto:

$$ \phi M_n^{(-)} = \dfrac{0{,}9 \times 1458\ mm^2 \times 420\ MPa \times (750 - 50) mm}{100^3} $$

$$ \phi M_n^{(-)} = 385{,}7\ kNm $$

**Planilla C1.1: CAPACIDAD FLEXIONAL REAL DE VIGAS (M_n^{(−)}; M_n^{(+)}) A CARAS DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V + E_H**

| Viga | M_c^{(+)} redistribuido [kNm] | M_c^{(−)} redistribuido [kNm] | d [mm] | d' [mm] | d − d' [mm] | φ | f_y [MPa] | A_s necesaria, arriba [mm^2] | A'_s necesaria, abajo [mm^2] | Armadura arriba (n.º d_b) | Armadura abajo (n.º d_b) | A_s real, arriba [mm^2] | A'_s real, abajo [mm^2] | φ M_n^{(+)} de diseño [kNm] | φ M_n^{(−)} de diseño [kNm] | M_n^{(+)} real [kNm] | M_n^{(−)} real [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 149 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 150 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 151 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 152 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 153 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |

Las capacidades flexionales nominales o reales a las caras de las columnas resultan:

$$ M_n^{(+)} = \dfrac{385{,}7\ kNm}{0{,}9} = 428{,}6\ kNm $$

$$ M_n^{(-)} = \dfrac{385{,}7\ kNm}{0{,}9} = 428{,}6\ kNm $$

Conocidos los momentos de flexión nominales M_n^{(+)}; M_n^{(−)} de las vigas a las caras de las columnas para diferentes combinaciones de cargas, un procedimiento gráfico sencillo para la determinación de los diagramas envolventes, consiste en graficar el diagrama de los momentos de flexión de las vigas (como simplemente apoyadas) para los estados de cargas gravitatorias mayoradas y luego trazar una recta que una los valores de los momentos de flexión nominales obtenidos en las caras de las columnas M_n^{(−)}; M_n^{(+)}.

Este procedimiento se realiza para sismo izquierda y sismo derecha. De esta manera se obtienen los diagramas envolventes de momentos de flexión de cargas gravitatorias y sísmicas. Estos diagramas envolventes para sismo izquierda y sismo derecha tienen como líneas de referencia a las curvas dadas por los estados de cargas gravitatorias mayoradas:  
1,2D + 0,5L + E_V; 0,9D − E_V.

A continuación, puede obtenerse el mismo diagrama envolvente pero referido al eje longitudinal de las vigas, es decir, midiendo en cada punto del diagrama envolvente anterior el valor del momento de flexión M_n y proyectarlo a partir del eje de las vigas.

De esta manera, se obtienen los diagramas envolventes de los estados combinados de cargas gravitatorias mayoradas y cargas sísmicas (sismo izquierda y sismo derecha).

Para mayor claridad, el procedimiento se desarrolla para las vigas del nivel 1 del pórtico Y4.

La Figura C, muestra los diagramas de momentos de flexión (como vigas simplemente apoyadas) para los estados de cargas gravitatorias mayoradas que posteriormente deberán combinarse con los estados de cargas sísmicas, es decir:

$$ (1{,}2 D + 0{,}5 L + E_V) $$

$$ (0{,}9 D - E_V) $$

En estos diagramas se indican los valores de los momentos de flexión obtenidos en las caras de las columnas (ver planilla C1.1, cálculos auxiliares).

La Figura D (1), muestra el diagrama envolvente (sismo izquierda E_H) de momentos de flexión nominales (empleando los diagramas de cargas gravitatorias mayoradas como líneas de referencia) obtenidos mediante la unión con una recta de los valores de los momentos nominales M_n^{(+)} y M_n^{(−)} en correspondencia con las caras de las columnas, hasta interceptar los ejes de las mismas.

La Figura D (2), muestra el mismo diagrama envolvente representado en la Figura D (1), pero referido al eje longitudinal de las vigas. Este se determina graficando a partir del eje longitudinal de las vigas el valor del momento de flexión para cada punto obtenido en el diagrama envolvente de la Figura D (1).

Procediendo de igual modo, las Figuras E (1) y E (2) muestran el diagrama envolvente para sismo derecha E_H.

Por último, la Figura F, muestra el diagrama envolvente de los momentos de flexión nominales, referidos al eje longitudinal de las vigas, para los estados de cargas combinados:

$$ \text{Sismo izquierda: } (1{,}2 D + 0{,}5 L + E_V + \overrightarrow{E}_H);\; (0{,}9 D - E_V + \overrightarrow{E}_H) $$

$$ \text{Sismo derecha: } (1{,}2 D + 0{,}5 L + E_V - \overleftarrow{E}_H);\; (0{,}9 D - E_V - \overleftarrow{E}_H) $$

En las figuras, se indican en correspondencia con las caras de las columnas los valores de los momentos de flexión nominales M_n^{(+)}; M_n^{(−)} de las vigas.

**Fig. C: Momentos de flexión a caras de columnas [kNm]**

![](figuras/fig-p082-1.jpg)

| Estado de carga | V148 izq. | V148 der. | V149 izq. | V149 der. | V150 izq. | V150 der. | V151 izq. | V151 der. | V152 izq. | V152 der. | V153 izq. | V153 der. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,2 D + 0,5 L + E_V (permanentes; sobrecargas; sismo vertical) | 18,3 | 20,5 | 20,5 | 22,7 | 40,1 | 40,1 | 40,1 | 40,1 | 22,7 | 20,5 | 20,5 | 18,3 |
| 0,9 D − E_V (permanentes; sismo vertical) | 7,6 | 8,5 | 8,5 | 9,3 | 16,1 | 16,1 | 16,1 | 16,1 | 9,3 | 8,5 | 8,5 | 7,6 |

*Descripción de la figura:* diagramas de momentos de las vigas V148 a V153 como simplemente apoyadas, para los dos estados de carga. Están dibujados del lado superior, para usarlos como líneas de referencia en las figuras D y E. El «Detalle 1» amplía el encuentro de V149 y V150 con la columna C14.

**Fig. D: Diagrama envolvente de momentos de flexión nominales «M_n» [kNm] (Sismo izquierda – E⃗_H)**

![](figuras/fig-p083-1.jpg)

*Descripción de la figura:* dos diagramas de las vigas V148 a V153. (1) Momentos de flexión a caras de columnas, con líneas de referencia 1,2 D + 0,5 L + E_V y 0,9 D − E_V. (2) Momentos de flexión a caras de columnas, con el eje longitudinal de las vigas como línea de referencia. En todas las vigas M_n = 428,6 kNm: positivo en la cara izquierda y negativo en la derecha.

**Fig. E: Diagrama envolvente de momentos de flexión nominales «M_n» [kNm] (Sismo derecha – E⃖_H)**

![](figuras/fig-p084-1.jpg)

*Descripción de la figura:* igual que la Fig. D, con el sismo desde la derecha. En todas las vigas M_n = 428,6 kNm: negativo en la cara izquierda y positivo en la derecha.

**Fig. F: Diagrama envolvente de momentos de flexión nominales «M_n» [kNm]**

**Estados de cargas: (1,2 D + 0,5 L + E_V + E⃗_H); (0,9 D − E_V + E⃗_H) [Sismo izquierda]. (1,2 D + 0,5 L + E_V − E⃖_H); (0,9 D − E_V − E⃖_H) [Sismo derecha]**

![](figuras/fig-p085-1.jpg)

*Descripción de la figura:* superposición de los diagramas (2) de las figuras D y E para las vigas V148 a V153. En las dos caras de todas las columnas M_n = 428,6 kNm, positivo y negativo.

**[2.2.4.2., R.II.]** Es importante señalar que para las vigas de sección T y L construidas íntegramente con las losas, las armaduras longitudinales de éstas últimas, paralelas al eje de las vigas e incluidas en el ancho efectivo, deben considerarse para el cálculo de los momentos de sobrerresistencia M_b^{(−)o}.

Se puede admitir que la sección de armadura de las losas incluidas en el ancho de colaboración de las mismas contribuye a absorber el φM_n^{(−)} que solicita a las vigas, siempre que al menos el 75% de la armadura longitudinal de estas pase a través del núcleo de la columna. Esto no ha sido considerado, pues es conservativo para el diseño posterior de las columnas. Por ello, las secciones de armaduras de las losas dispuestas según se indicó, deberán tenerse en cuenta en el cálculo de los momentos de sobrerresistencia M_b^{(−)o} de las vigas.

#### 1.4.1. Cuantía mínima en la zona de formación potencial de rótulas plásticas

**[2.2.6.(c)., R.II.]**

En cualquier sección de la viga la cuantía de la armadura traccionada ρ_{mín}, calculada usando el ancho del alma b_w, no será menor que:

$$ \rho_{mín} = \dfrac{\sqrt{f'_c}}{4 f_y} $$

donde:

$$ f'_c = 25\ MPa $$

$$ f_y = 420\ MPa $$

$$ \rho_{mín} = \dfrac{\sqrt{25\ MPa}}{4 \times 420\ MPa} $$

$$ \rho_{mín} = 0{,}0030 $$

#### 1.4.2. Cuantía máxima en la zona de formación potencial de rótulas plásticas

**[2.2.6.(a)., R.II.]**

En cualquier sección de la viga, la cuantía de la armadura traccionada, no deberá ser mayor que el menor de los siguientes valores:

$$ \rho_{máx} = \dfrac{f'_c + 10}{6 f_y} $$

$$ \rho_{máx} = \dfrac{25\ MPa + 10}{6 \times 420\ MPa} $$

$$ \rho_{máx} = 0{,}0139 $$

Por otro lado, el otro límite es ρ_{máx} = 0,025.

Para las vigas del nivel 1, del pórtico Y4, la cuantía ρ resulta:

$$ \rho = \dfrac{A_s}{b_w\, d} $$

$$ \rho = \dfrac{1458\ mm^2}{(400 \times 750) mm} $$

ρ = 0,00486

Puede observarse, que la cuantía ρverifica ambos límites, es decir:

$$ \rho_{mín} = 0{,}0030 < \rho = 0{,}00486 < \rho_{máx} = 0{,}0139 $$

En la planilla Ct.1 se indican las cuantías para las vigas del nivel 1 del pórticos Y4, para el resto de las vigas ver Anexo 1.

#### 1.4.3. Sobrerresistencia flexional de vigas

**[2.3.3., R.II.]**

Los principios del diseño por capacidad para estructuras dúctiles requiere determinar con precisión la diferencia existente entre la tensión de fluencia del acero especificada y la real, como así también el aumento de la resistencia, provocada por el proceso de endurecimiento del acero para elevadas demandas inelásticas de la estructura.

Para los aceros permitidos en el Reglamento, se especifica un factor de sobrerresistencia λ_o igual a 1,4.

**[2.3.3., R.II.]** El factor de sobrerresistencia flexional de vigas φ_b^o se calcula como:

$$ \phi_b^o = \dfrac{\sum M_e^o}{\sum M_E} = \dfrac{\sum \lambda_o M_n}{\sum M_E} $$

donde:

M_e^o es la capacidad resistente flexional de una viga referida al eje de la columna (M_e^o = λ_oM_n), M_E es el momento de flexión de la viga producido exclusivamente por la acción sísmica horizontal y M_n es el momento nominal de la sección de la viga.

El símbolo Σ se extiende a las dos vigas adyacentes que concurren a un nudo interno, o a una sola viga en el caso de un nudo externo.

Los momentos M_e^o y M_E se refieren a la sección de la viga en correspondencia con el eje de la columna y no a la sección crítica (cara de columna).

Los momentos de flexión de vigas producidos exclusivamente por la acción sísmica M_E, se pueden obtener, para los distintos niveles, de la línea 2 de las planillas de redistribución de momentos.

Se necesita determinar el factor φ_b^o en cada piso al eje de cada columna independientemente para ambas direcciones de la acción sísmica (izquierda y derecha). Este factor posibilita considerar el momento total impartido a las columnas por la acción combinada del sismo con la carga gravitatoria.

A causa de que el factor de sobrerresistencia del acero se toma igual a 1,40 y el factor de reducción de resistencia en flexión para vigas φ = 0,90, el factor de sobrerresistencia para una viga diseñada para que cubra “exactamente” la demanda combinada de acción sísmica y gravitatoria sería:

$$ \phi_b^o = \dfrac{1{,}4}{0{,}9} = 1{,}56 $$

Sin embargo a causa de la redistribución de momentos que puede emplearse y por la disponibilidad de diámetros normalizados, φ_b^o puede ser mayor o menor que 1,56.

Para asegurar que la resistencia flexional de una viga en un nivel particular de la estructura no sea menor que el factor de sobrerresistencia flexional promedio φ_s^o de estas para el nivel considerado, φ_b^o, necesariamente debe ser mayor o igual que:

$$ \phi_b^o \geq \dfrac{\lambda_o}{\phi} = \dfrac{1{,}4}{0{,}9} = 1{,}56 $$

#### 1.4.4. Sobrerresistencia flexional a ejes de columnas

**[2.3.3., R.II.]**

Para la determinación de los factores de sobrerresistencia φ_b^o de las vigas, es necesario calcular la sobrerresistencia flexional de las mismas a ejes de columnas.

Las planillas de “sobrerresistencia flexional de vigas (M_e^{(−)o} y M_e^{(+)o}) a ejes de columnas” se identifican con la letra S, el número que sigue indica el nivel al que pertenecen las vigas y el siguiente, el estado de cargas considerado. Por ejemplo, S1.1 corresponde a las vigas del nivel 1, del pórtico considerado (X1 ó Y4) y al estado de cargas 1 (ver página 29).

Las planillas S, utilizadas para la determinación de las capacidades flexionales a ejes de columnas, correspondientes a las vigas del nivel 1, del pórtico Y4, para los estados de cargas considerados, resumen las capacidades flexionales reales a las caras de las columnas M_n^{(+)} y M_n^{(−)} (Planillas C1).

**[2.2.4.2., R.II.]** Se indica también, la capacidad flexional real M_{nl}^{(−)} provista por las secciones de armaduras de las losas, las que se determinan empleando el ancho de colaboración "b" correspondiente (Fig.4) y considerando que están armadas con un 1d_b 8 c/150mm; ADN 420, en ambas direcciones

De la Fig.4, para las vigas de sección “T”, de los niveles 1º a 4º, para luces de vigas l_{ny} = l_x = 4,50m resulta un ancho de colaboración b = 1,13m.

Considerando sólo las barras de las losas paralelas al eje longitudinal de la viga, y asumiendo que en el ancho efectivo tienen anclaje total, resulta:

$$ A_{sl} = \dfrac{b}{sep.}\, A_b $$

donde:

b = 1,13m

$$ A_b (d_b\, 8) = 50\ mm^2 $$

sep. = 150mm

$$ A_{sl} = \dfrac{1130\ mm}{150\ mm} \times 50\ mm^2 $$

$$ A_{sl} = 377{,}0\ mm^2 $$

Por lo que la capacidad flexional negativa, provista por la armadura de las losas, resulta:

$$ M_{nl}^{(-)} = A_{sl} f_y (d - d') $$

$$ M_{nl}^{(-)} = \dfrac{377{,}0\ mm^2 \times 420\ MPa \times (750 - 50) mm}{100^3} $$

$$ M_{nl}^{(-)} = 110{,}7\ kNm $$

Del mismo modo, de la Fig.4, para las vigas de sección “T”, de los niveles 1º a 4º, para luces de vigas l_{ny} = l_x = 6,50m resulta un ancho de colaboración b = 1,63m.

$$ A_{sl} = \dfrac{1630\ mm}{150\ mm} \times 50\ mm^2 $$

$$ A_{sl} = 543{,}3\ mm^2 $$

**Planilla S1.1: SOBRERRESISTENCIA FLEXIONAL DE VIGAS (M_e^{(−)o}; M_e^{(+)o}) A EJES DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V + E_H**

| Viga | M_n^{(+)} real a caras [kNm] | M_n^{(−)} real a caras [kNm] | A_{sl} losa [mm^2] | M_{nl}^{(−)} losa [kNm] | M_c^{(+)o} a caras, sin carga gravitatoria [kNm] | M_c^{(−)o} a caras, sin carga gravitatoria [kNm] | L_n [m] | L_{p1} [m] | M^{(+)o} a ejes, sin carga gravitatoria [kNm] | M^{(−)o} a ejes, sin carga gravitatoria [kNm] | q_v [kN/m] | ΔM(c_v) columna izquierda [kNm] | ΔM(c_v) columna derecha [kNm] | M_e^{(+)o} a ejes, con carga gravitatoria [kNm] | M_e^{(−)o} a ejes, con carga gravitatoria [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,70 | 2,06 | 737,3 | 910,7 | 23,72 | 16,5 | 18,7 | **720,9** | **929,3** |
| 149 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,60 | 2,01 | 760,0 | 933,8 | 23,72 | 18,1 | 20,3 | **741,8** | **954,1** |
| 150 | 428,6 | 428,6 | 543 | 159,7 | 600,0 | 823,6 | 5,55 | 3,21 | 721,8 | 945,5 | 28,00 | 36,9 | 36,9 | **684,9** | **982,4** |
| 151 | 428,6 | 428,6 | 543 | 159,7 | 600,0 | 823,6 | 5,55 | 3,21 | 721,8 | 945,5 | 28,00 | 36,9 | 36,9 | **684,9** | **982,4** |
| 152 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,60 | 2,01 | 778,8 | 915,0 | 23,72 | 20,3 | 18,1 | **758,5** | **933,1** |
| 153 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,70 | 2,06 | 755,6 | 892,4 | 23,72 | 18,7 | 16,5 | **737,0** | **908,8** |

La capacidad flexional negativa, provista por la armadura de estas losas resulta:

$$ M_{nl}^{(-)} = A_{sl} f_y (d - d') $$

$$ M_{nl}^{(-)} = \dfrac{543{,}3\ mm^2 \times 420\ MPa \times (750 - 50) mm}{100^3} $$

$$ M_{nl}^{(-)} = 159{,}7\ kNm $$

La sobrerresistencia flexional negativa a la cara de las columnas M_c^{(−)o}, se determina:

$$ M_c^{(-)o} = \lambda_o \left(M_n^{(-)} + M_{nl}^{(-)} \right) $$

La sobrerresistencia flexional positiva a la cara de las columnas M_c^{(+)o}, se obtiene:

$$ M_c^{(+)o} = \lambda_o M_n^{(+)} $$

Para la V148 del pórtico Y4, para el estado de cargas (1,2D + 0,5L + E_V + E_H), planilla S1.1, las capacidades flexionales resultan:

- Capacidad flexional negativa a caras de columnas

$$ M_c^{(-)o} = 1{,}4 (428{,}6 + 110{,}7) kNm $$

$$ M_c^{(-)o} = 755{,}0\ kNm $$

- Capacidad flexional positiva a caras de columnas

$$ M_c^{(+)o} = 1{,}4 \times 428{,}6\ kNm $$

$$ M_c^{(+)o} = 600{,}0\ kNm $$

La obtención de la sobrerresistencia flexional a ejes de columnas sin considerar el efecto de las cargas gravitatorias M^{(+)o} y M^{(−)o}, y considerando el efecto de las mismas M_e^{(+)o} y M_e^{(−)o}, se realiza empleando el procedimiento que se ilustra en la Fig.15, que corresponde a la V148, del nivel 1, para el pórtico Y4, y el estado de cargas allí considerado, es decir, (1,2D + 0,5L + E_V + E_H).

Uniendo con una recta los valores correspondientes de M_c^{(+)o} y M_c^{(−)o}, se obtienen los valores a los ejes de columnas M^{(+)o} y M^{(−)o}, cuando esta recta intercepta a los mismos. Estas magnitudes se obtienen analíticamente por relación de triángulos, es decir:

Distancia al punto de inflexión L_{p1}

$$ L_{p1} = L_n\, \dfrac{M_c^{(-)o}}{(M_c^{(-)o} + M_c^{(+)o})} $$

$$ L_{p1} = 3{,}70\ m\, \dfrac{755{,}0\ kNm}{(755{,}0 + 600{,}0) kNm} $$

$$ L_{p1} = 2{,}06\ m $$

Conociendo L_{p1}, se determina:

$$ M^{(-)o} = M_c^{(-)o} \times \dfrac{L_{p1} + \dfrac{h_{c8}}{2}}{L_{p1}} $$

$$ M^{(-)o} = 755{,}0\ kNm \times \dfrac{2{,}06\ m + \dfrac{0{,}85\ m}{2}}{2{,}06\ m} $$

$$ M^{(-)o} = 910{,}7\ kNm $$

Considerando el efecto de las cargas gravitatorias, se obtiene:

$$ \Delta M_{(C_v)} = V_w (\text{cara col.}) \dfrac{h_{C8}}{2} $$

siendo:

$$ V_w = q\, \dfrac{L_n}{2} $$

![](figuras/fig-p094-1.jpg)

*Descripción de la figura:* momentos de sobrerresistencia de la viga V148 entre las columnas 3 y 8, para 1,2 D + 0,5 L + E_V + E⃗_H. Luz entre ejes l_e = 4,50 m; luz libre L_n = 3,70 m; h_c/2 = 375 mm en la columna 3 y 425 mm en la 8. La recta de trazos une los momentos a caras de columnas, M_c^{(+)o} = 600,0 kNm y M_c^{(−)o} = 755,0 kNm, y corta el eje de la viga a L_{p1} = 2,06 m de la cara de la columna 8; prolongada hasta los ejes da M^{(+)o} = 737,3 kNm y M^{(−)o} = 910,7 kNm. La curva llena suma la carga gravitatoria: ΔM(c_v) = 16,5 kNm en la columna 3 y 18,7 kNm en la 8, por lo que M_e^{(+)o} = 720,9 kNm y M_e^{(−)o} = 929,3 kNm. Momento máximo del tramo M_{máx}^T = 40,6 kNm.

**Fig. 15: MOMENTOS DE SOBRERRESISTENCIA**

**(Viga 148)**

por lo que:

$$ \Delta M_{(C_v)} = 23{,}7\ kNm \times \dfrac{3{,}70\ m}{2} \times \dfrac{0{,}85\ m}{2} \quad \text{[sic: 23{,}7\ kN/m]} $$

$$ \Delta M_{(C_v)} = 18{,}7\ kNm $$

por lo que la sobrerresistencia flexional negativa al eje de la columna  
C8, resulta:

$$ M_e^{(-)o} = M^{(-)o} + \Delta M_{(C_v)} $$

$$ M_e^{(-)o} = 910{,}7\ kNm + 18{,}7\ kNm $$

$$ M_e^{(-)o} = 929{,}3\ kNm $$

La sobrerresistencia flexional positiva al eje de la columna C3, se determina:

$$ M_e^{(+)o} = M^{(+)o} - \Delta M_{(C_v)} $$

donde:

$$ M^{(+)o} = M_c^{(+)o} \times \dfrac{L_n - L_{p1} + \dfrac{h_{c3}}{2}}{L_n - L_{p1}} $$

$$ M^{(+)o} = 600{,}0\ kNm \times \dfrac{3{,}70\ m - 2{,}06\ m + \dfrac{0{,}75\ m}{2}}{3{,}70\ m - 2{,}06\ m} $$

$$ M^{(+)o} = 737{,}3\ kNm $$

Considerando el efecto de las cargas gravitatorias, se obtiene:

$$ \Delta M_{(C_v)} = V_w (\text{cara col.}) \dfrac{h_{C3}}{2} $$

siendo:

$$ V_w = q\, \dfrac{L_n}{2} $$

por lo que:

$$ \Delta M_{(C_v)} = 23{,}7\ kNm \times \dfrac{3{,}70\ m}{2} \times \dfrac{0{,}75\ m}{2} \quad \text{[sic: 23{,}7\ kN/m]} $$

$$ \Delta M_{(C_v)} = 16{,}5\ kNm $$

por lo tanto, M_e^{(+)o} resulta:

$$ M_e^{(+)o} = 737{,}3\ kNm - 16{,}5\ kNm $$

$$ M_e^{(+)o} = 720{,}9\ kNm $$

El valor del momento de flexión máximo del tramo M_{tmáx}, resulta igual a 40,6kNm.

Las planillas correspondientes a las vigas del nivel 5 y 10, para los pórticos y estados de cargas considerados, se pueden consultar en el Anexo 1.

#### 1.4.5. Factor de sobrerresistencia flexional de vigas

**[2.3.3., R.II.]**

En la planilla F1.1, se resume para las vigas del nivel 1, pórtico Y4 y estados de cargas considerados, los valores de los momentos de flexión M_E y M_e^o.

Cada planilla de “factores de sobrerresistencia φ_b^o” se identifica con la letra F, el número que sigue indica el nivel al que pertenecen las vigas y el siguiente, el estado de cargas considerado. Por ejemplo, F1.1 corresponde a las vigas del nivel 1, del pórtico considerado (X1 ó Y4) y al estado de cargas 1 (ver página 29).

A continuación se observan los valores correspondientes de los factores de sobrerresistencia flexional de vigas φ_b^o para las diferentes columnas.

Para las columnas C3; C8; C14 y C20, para el estado de carga (1,2D + 0,5L + E_V + E_H) (sismo izquierda), resulta:

$$ \phi_{b(C_i)}^o = \dfrac{\sum M_e^{(+)o}}{\sum M_E^{(+)}} $$

**Columna C3**

$$ \phi_{b(C_3)}^o = \dfrac{720{,}9\ kNm}{467{,}8\ kNm} $$

$$ \phi_{b(C_3)}^o = 1{,}54 $$

**Columna C8**

$$ \phi_{b(C_8)}^o = \dfrac{741{,}8\ kNm + 929{,}3\ kNm}{498{,}8\ kNm + 470{,}5\ kNm} $$

$$ \phi_{b(C_8)}^o = 1{,}72 $$

**Columna C14**

$$ \phi^o_{b(C_{14})} = \dfrac{684{,}9\ kNm + 954{,}1\ kNm}{375{,}1\ kNm + 510{,}7\ kNm} $$

$$ \phi^o_{b(C_{14})} = 1{,}85 $$

**Columna C20**

$$ \phi^o_{b(C_{20})} = \dfrac{684{,}9\ kNm + 982{,}4\ kNm}{376{,}8\ kNm + 376{,}9\ kNm} $$

$$ \phi^o_{b(C_{20})} = 2{,}21 $$

Del mismo modo se procede para la obtención de los factores de sobrerresistencia para el otro sentido de la acción sísmica, es decir “sismo derecha”.

En las páginas siguientes se presentan las planillas de cálculos auxiliares, planillas R, planillas C, planillas S y planillas F, correspondientes a los estados de cargas 2, 3 y 4 de las vigas del nivel 1.

Las planillas correspondientes a los niveles 5 y 10 pueden consultarse en el Anexo 1.

**Planilla F1.1: FACTORES DE SOBRERRESISTENCIA φ^o (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V + E_H** (sismo izquierda)

| Viga | M_E^{(+)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_E^{(−)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_e^{(+)o} a ejes de columnas [kNm] | M_e^{(−)o} a ejes de columnas [kNm] |
|---|---|---|---|---|
| 148 | 467,8 | 470,5 | 720,9 | 929,3 |
| 149 | 498,8 | 510,7 | 741,8 | 954,1 |
| 150 | 375,1 | 376,9 | 684,9 | 982,4 |
| 151 | 376,8 | 375,1 | 684,9 | 982,4 |
| 152 | 510,6 | 498,7 | 758,5 | 933,1 |
| 153 | 470,4 | 467,7 | 737,0 | 908,8 |

| Columna | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Factor de sobrerresistencia φ^o | 1,54 | 1,72 | 1,85 | 2,21 | 1,97 | 1,72 | 1,94 |

Factor de sobrerresistencia del sistema de vigas (Nivel 1 – Pórtico Y4): φ_s^o = **1,86**.

**CÁLCULOS AUXILIARES (Vigas Nivel 1 – Pórtico Y4)**

**(Estado de carga: 0,9 D − E_V + E_H; sismo izquierda)**

**[Determinación de «q» (kN/m)]**

| Viga | M_a (kNm) | M_b (kNm) | M_{l/2} (kNm) | h_{C1} (m) | h_{C2} (m) | l_e (m) | l_c (m) | M_{máx}^T (kNm) | q (kN/m) |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 17,3 | 13,7 | 9,2 | 0,75 | 0,85 | 4,5 | 3,70 | **24,7** | **9,8** |
| 149 | 15,3 | 17,2 | 8,5 | 0,85 | 0,95 | 4,5 | 3,60 | **24,8** | **9,8** |
| 150 | 39,0 | 37,6 | 21,0 | 0,95 | 0,95 | 6,5 | 5,55 | **59,3** | **11,2** |
| 151 | 37,6 | 39,0 | 21,0 | 0,95 | 0,95 | 6,5 | 5,55 | **59,3** | **11,2** |
| 152 | 17,2 | 15,3 | 8,5 | 0,95 | 0,85 | 4,5 | 3,60 | **24,8** | **9,8** |
| 153 | 13,7 | 17,3 | 9,2 | 0,85 | 0,75 | 4,5 | 3,70 | **24,7** | **9,8** |

**[Determinación de «Momentos a las caras de columnas»]**

| Viga | M_{EHA} (kNm) | M_{EHB} (kNm) | M_A (kNm) | M_B (kNm) | (∑M_A)/6 | (∑M_B)/6 | V_{BC} (kN) | M_{AC}^c (kNm) | M_{BC}^c (kNm) | V_{SS} (kN) | M_{AS}^c (kNm) | M_{BS}^c (kNm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 467,8 | −470,5 | 450,4 | 484,2 | 426,6 | 473,3 | 199,96 | 351,56 | 388,30 | 21,96 | 7,5 | 8,4 |
| 149 | 498,8 | −510,7 | 483,5 | 527,9 | 426,6 | 473,3 | 199,96 | 341,57 | 378,30 | 22,00 | 8,5 | 9,3 |
| 150 | 375,1 | −376,9 | 336,1 | 414,5 | 426,6 | 473,3 | 138,44 | 360,79 | 407,53 | 36,49 | 16,1 | 16,1 |
| 151 | 376,8 | −375,1 | 339,2 | 414,1 | 426,6 | 473,3 | 138,44 | 360,79 | 407,53 | 36,49 | 16,1 | 16,1 |
| 152 | 510,6 | −498,7 | 493,4 | 514,0 | 426,6 | 473,3 | 199,96 | 331,57 | 388,30 | 22,00 | 9,3 | 8,5 |
| 153 | 470,4 | −467,7 | 456,7 | 485,0 | 426,6 | 473,3 | 199,96 | 341,57 | 398,30 | 21,96 | 8,4 | 7,5 |

**[Determinación de «Momentos a caras de columnas y esfuerzos de corte a caras y ejes de columnas»]**

| Viga | d [mm] | d' [mm] | φ | f_y | M_A^c (kNm) | M_B^c (kNm) | V_A^e (kN) | V_B^e (kN) | V_A^c (kN) | V_B^c (kN) |
|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 750 | 50 | 0,9 | 420 | 359,1 | 379,8 | 178,01 | 221,92 | 181,7 | 217,8 |
| 149 | 750 | 50 | 0,9 | 420 | 350,0 | 369,0 | 177,96 | 221,96 | 182,1 | 217,3 |
| 150 | 750 | 50 | 0,9 | 420 | 376,9 | 391,5 | 101,94 | 174,93 | 107,3 | 169,6 |
| 151 | 750 | 50 | 0,9 | 420 | 376,9 | 391,5 | 101,94 | 174,93 | 107,3 | 169,6 |
| 152 | 750 | 50 | 0,9 | 420 | 340,9 | 379,8 | 177,96 | 221,96 | 182,6 | 217,8 |
| 153 | 750 | 50 | 0,9 | 420 | 350,0 | 390,8 | 178,01 | 221,92 | 182,2 | 218,3 |

Sección de la armadura de la losa: 377; 543.

| Columnas | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Ancho de la columna | 0,75 | 0,85 | 0,95 | 0,95 | 0,95 | 0,85 | 0,75 |

**Planilla R 1.2: REDISTRIBUCIÓN DE MOMENTOS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V + E_H**

| Línea | Ítem | Nota | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B | (∑M)/6 | ∑M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0,9 D − E_V | a | −17,3 | −13,7 | −15,3 | −17,2 | −39 | −37,6 | −37,6 | −39 | −17,2 | −15,3 | −13,7 | −17,3 |  |  |
| 2 | E_H → | b | 467,8 | −470,5 | 498,8 | −510,7 | 375,1 | −376,9 | 376,8 | −375,1 | 510,6 | −498,7 | 470,4 | −467,7 |  | 5399,1 |
| 3 | 0,9 D − E_V + E_H | c | 450,4 | 484,2 | 483,5 | 527,9 | 336,1 | 414,5 | 339,2 | 414,1 | 493,4 | 514,0 | 456,7 | 485,0 |  | 5399,0 |
| 4 | Máxima redistribución | d | 145,3 | 145,3 | 158,4 | 158,4 | 124,4 | 124,4 | 124,2 | 124,2 | 154,2 | 154,2 | 145,5 | 145,5 |  |  |
| 5 | Igualdad de M(−) y M(+) a ejes de columnas | e | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 |  | 5399,0 |
| 6 | Momentos a caras de columnas | f | 359,1 | 379,8 | 350,0 | 369,0 | 376,9 | 391,5 | 376,9 | 391,5 | 340,9 | 379,8 | 350,0 | 390,8 |  |  |
| 7 | Igualdad de M(−) y M(+) a caras de columnas, por viga | g | 369,5 | 369,5 | 359,5 | 359,5 | 384,2 | 384,2 | 384,2 | 384,2 | 360,4 | 360,4 | 370,4 | 370,4 | **371,3** |  |
| 8 | Igualdad de M(−) y M(+) a caras de columnas para todas las vigas | h | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 |  |  |
| 9 | Momentos resultantes a ejes de columnas | i | 438,8 | 464,8 | 447,9 | 470,9 | 432,1 | 453,2 | 432,1 | 453,2 | 457,0 | 464,8 | 447,9 | 453,9 |  | 5399,0 |
| 10 | Reducción de momentos a ejes de columnas | j | 19,4 | 19,4 | 57,0 | 57,0 | −38,7 | −38,7 | −39,1 | −39,1 | 49,2 | 49,2 | 31,1 | 31,1 |  |  |

Las líneas 4 y 10 tienen un solo valor por viga. Ancho de las columnas [m]: 3: 0,75; 8: 0,85; 14: 0,95; 20: 0,95; 26: 0,95; 32: 0,85; 37: 0,75.

*Nota de transcripción:* en la línea 9 hay valores que no cumplen el paso (i) (línea 5 + 371,3 − línea 6): V149 B debería ser 475,6 en lugar de 470,9; V150 A y V151 A, 421,0 en lugar de 432,1. Con esos valores la suma da los 5399,0 indicados; con los impresos, 5416,6.

**Planilla C1.2: CAPACIDAD FLEXIONAL REAL DE VIGAS (M_n^{(−)}; M_n^{(+)}) A CARAS DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V + E_H**

| Viga | M_c^{(+)} redistribuido [kNm] | M_c^{(−)} redistribuido [kNm] | d [mm] | d' [mm] | d − d' [mm] | φ | f_y [MPa] | A_s necesaria, arriba [mm^2] | A'_s necesaria, abajo [mm^2] | Armadura arriba (n.º d_b) | Armadura abajo (n.º d_b) | A_s real, arriba [mm^2] | A'_s real, abajo [mm^2] | φ M_n^{(+)} de diseño [kNm] | φ M_n^{(−)} de diseño [kNm] | M_n^{(+)} real [kNm] | M_n^{(−)} real [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 149 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 150 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 151 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 152 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 153 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |

**Planilla S1.2: SOBRERRESISTENCIA FLEXIONAL DE VIGAS (M_e^{(−)o}; M_e^{(+)o}) A EJES DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V + E_H**

| Viga | M_n^{(+)} real a caras [kNm] | M_n^{(−)} real a caras [kNm] | A_{sl} losa [mm^2] | M_{nl}^{(−)} losa [kNm] | M_c^{(+)o} a caras, sin carga gravitatoria [kNm] | M_c^{(−)o} a caras, sin carga gravitatoria [kNm] | L_n [m] | L_{p1} [m] | M^{(+)o} a ejes, sin carga gravitatoria [kNm] | M^{(−)o} a ejes, sin carga gravitatoria [kNm] | q_v [kN/m] | ΔM(c_v) columna izquierda [kNm] | ΔM(c_v) columna derecha [kNm] | M_e^{(+)o} a ejes, con carga gravitatoria [kNm] | M_e^{(−)o} a ejes, con carga gravitatoria [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,70 | 2,06 | 737,3 | 910,7 | 9,76 | 6,8 | 7,7 | **730,6** | **918,3** |
| 149 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,60 | 2,01 | 760,0 | 933,8 | 9,78 | 7,5 | 8,4 | **752,5** | **942,2** |
| 150 | 428,6 | 428,6 | 543 | 159,7 | 600,0 | 823,6 | 5,55 | 3,21 | 721,8 | 945,5 | 11,23 | 14,8 | 14,8 | **707,0** | **960,3** |
| 151 | 428,6 | 428,6 | 543 | 159,7 | 600,0 | 823,6 | 5,55 | 3,21 | 721,8 | 945,5 | 11,23 | 14,8 | 14,8 | **707,0** | **960,3** |
| 152 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,60 | 2,01 | 778,8 | 915,0 | 9,78 | 8,4 | 7,5 | **770,4** | **922,5** |
| 153 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,70 | 2,06 | 755,6 | 892,4 | 9,76 | 7,7 | 6,8 | **748,0** | **899,1** |

**Planilla F1.2: FACTORES DE SOBRERRESISTENCIA φ^o (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V + E_H** (sismo izquierda)

| Viga | M_E^{(+)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_E^{(−)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_e^{(+)o} a ejes de columnas [kNm] | M_e^{(−)o} a ejes de columnas [kNm] |
|---|---|---|---|---|
| 148 | 467,8 | 470,5 | 730,6 | 918,3 |
| 149 | 498,8 | 510,7 | 752,5 | 942,2 |
| 150 | 375,1 | 376,9 | 707,0 | 960,3 |
| 151 | 376,8 | 375,1 | 707,0 | 960,3 |
| 152 | 510,6 | 498,7 | 770,4 | 922,5 |
| 153 | 470,4 | 467,7 | 748,0 | 899,1 |

| Columna | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Factor de sobrerresistencia φ^o | 1,56 | 1,72 | 1,86 | 2,21 | 1,95 | 1,72 | 1,92 |

Factor de sobrerresistencia del sistema de vigas (Nivel 1 – Pórtico Y4): φ_s^o = **1,86**.

**CÁLCULOS AUXILIARES (Vigas Nivel 1 – Pórtico Y4)**

**(Estado de carga: 1,2 D + 0,5 L + E_V − E_H; sismo derecha)**

**[Determinación de «q» (kN/m)]**

| Viga | M_a (kNm) | M_b (kNm) | M_{l/2} (kNm) | h_{C1} (m) | h_{C2} (m) | l_e (m) | l_c (m) | M_{máx}^T (kNm) | q (kN/m) |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 41,5 | 33,4 | 22,6 | 0,75 | 0,85 | 4,50 | 3,70 | **60,1** | **23,7** |
| 149 | 37,0 | 41,5 | 20,8 | 0,85 | 0,95 | 4,50 | 3,60 | **60,1** | **23,7** |
| 150 | 96,6 | 93,6 | 52,8 | 0,95 | 0,95 | 6,50 | 5,55 | **147,9** | **28,0** |
| 151 | 93,6 | 96,6 | 52,8 | 0,95 | 0,95 | 6,50 | 5,55 | **147,9** | **28,0** |
| 152 | 41,5 | 37,0 | 20,8 | 0,95 | 0,85 | 4,50 | 3,60 | **60,1** | **23,7** |
| 153 | 33,4 | 41,5 | 22,6 | 0,85 | 0,75 | 4,50 | 3,70 | **60,1** | **23,7** |

**[Determinación de «Momentos a las caras de columnas»]**

| Viga | M_{EHA} (kNm) | M_{EHB} (kNm) | M_A (kNm) | M_B (kNm) | (∑M_A)/6 | (∑M_B)/6 | V_{BC} (kN) | M_{AC}^c (kNm) | M_{BC}^c (kNm) | V_{SS} (kN) | M_{AS}^c (kNm) | M_{BS}^c (kNm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | −467,8 | 470,5 | 509,3 | 437,1 | 507,2 | 392,7 | 199,97 | 432,23 | 307,68 | 53,38 | 18,3 | 20,5 |
| 149 | −498,8 | 510,7 | 535,8 | 469,3 | 507,2 | 392,7 | 199,97 | 422,23 | 297,68 | 53,38 | 20,5 | 22,7 |
| 150 | −375,1 | 376,9 | 471,8 | 283,2 | 507,2 | 392,7 | 138,44 | 441,46 | 326,91 | 91,02 | 40,1 | 40,1 |
| 151 | −376,8 | 375,1 | 470,5 | 278,5 | 507,2 | 392,7 | 138,44 | 441,46 | 326,91 | 91,02 | 40,1 | 40,1 |
| 152 | −510,6 | 498,7 | 552,1 | 461,7 | 507,2 | 392,7 | 199,97 | 412,23 | 307,68 | 53,38 | 22,7 | 20,5 |
| 153 | −470,4 | 467,7 | 503,8 | 426,2 | 507,2 | 392,7 | 199,97 | 422,23 | 317,68 | 53,38 | 20,5 | 18,3 |

**[Determinación de «Momentos a caras de columnas y esfuerzos de corte a caras y ejes de columnas»]**

| Viga | d [mm] | d' [mm] | φ | f_y | M_A^c (kNm) | M_B^c (kNm) | V_A^e (kN) | V_B^e (kN) | V_A^c (kN) | V_B^c (kN) |
|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 750 | 50 | 0,9 | 420 | 413,9 | 328,2 | 253,35 | 146,60 | 244,5 | 156,7 |
| 149 | 750 | 50 | 0,9 | 420 | 401,7 | 320,4 | 253,35 | 146,60 | 243,3 | 157,9 |
| 150 | 750 | 50 | 0,9 | 420 | 401,4 | 367,0 | 229,46 | 47,43 | 216,2 | 60,7 |
| 151 | 750 | 50 | 0,9 | 420 | 401,4 | 367,0 | 229,46 | 47,43 | 216,2 | 60,7 |
| 152 | 750 | 50 | 0,9 | 420 | 389,6 | 328,2 | 253,35 | 146,60 | 242,1 | 156,7 |
| 153 | 750 | 50 | 0,9 | 420 | 401,7 | 336,0 | 253,35 | 146,60 | 243,3 | 155,5 |

Sección de la armadura de la losa: 377; 543.

| Columnas | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Ancho de la columna | 0,75 | 0,85 | 0,95 | 0,95 | 0,95 | 0,85 | 0,75 |

**Planilla R 1.3: REDISTRIBUCIÓN DE MOMENTOS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V − E_H**

| Línea | Ítem | Nota | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B | (∑M)/12 | ∑M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,2 D + 0,5 L + E_V | a | −41,5 | −33,4 | −37,0 | −41,5 | −96,6 | −93,6 | −93,6 | −96,6 | −41,5 | −37,0 | −33,4 | −41,5 |  |  |
| 2 | E_H ← | b | −467,8 | 470,5 | −498,8 | 510,7 | −375,1 | 376,9 | −376,8 | 375,1 | −510,6 | 498,7 | −470,4 | 467,7 |  | 5399,1 |
| 3 | 1,2 D + 0,5 L + E_V − E_H | c | 509,3 | 437,1 | 535,8 | 469,3 | 471,8 | 283,2 | 470,5 | 278,5 | 552,1 | 461,7 | 503,8 | 426,2 |  | 5399,3 |
| 4 | Máxima redistribución | d | 140,3 | 140,3 | 149,6 | 149,6 | 112,5 | 112,5 | 113,0 | 113,0 | 153,2 | 153,2 | 141,1 | 141,1 |  |  |
| 5 | Igualdad de M(−) y M(+) a ejes de columnas | e | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 |  | 5399,3 |
| 6 | Momentos a caras de columnas | f | 413,9 | 328,2 | 401,7 | 320,4 | 401,4 | 367,0 | 401,4 | 367,0 | 389,6 | 328,2 | 401,7 | 336,0 | **371,4** |  |
| 7 | Igualdad de M(−) y M(+) a caras de columnas, por viga | g | 371,0 | 371,0 | 361,0 | 361,0 | 384,2 | 384,2 | 384,2 | 384,2 | 358,9 | 358,9 | 368,9 | 368,9 |  |  |
| 8 | Igualdad de M(−) y M(+) a caras de columnas para todas las vigas | h | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 |  |  |
| 9 | Momentos resultantes a ejes de columnas | i | 464,7 | 435,8 | 476,9 | 443,7 | 477,2 | 397,0 | 477,2 | 397,0 | 489,0 | 435,8 | 476,9 | 428,0 |  | 5399,3 |
| 10 | Reducción de momentos a ejes de columnas | j | 44,6 | 44,6 | 58,9 | 58,9 | −5,4 | −5,4 | −6,7 | −6,7 | 63,1 | 63,1 | 26,9 | 26,9 |  |  |

Las líneas 4 y 10 tienen un solo valor por viga. Ancho de las columnas [m]: 3: 0,75; 8: 0,85; 14: 0,95; 20: 0,95; 26: 0,95; 32: 0,85; 37: 0,75.

*Nota de transcripción:* la línea 4 contiene el 30 % de los momentos A de la línea 2 (solo E_H), no del máximo de la línea 3, como indica el paso (d) y como se hizo en las planillas R 1.1 y R 1.2; con la línea 3 serían 152,8; 160,7; 141,5; 141,2; 165,6 y 151,1.

**Planilla C1.3: CAPACIDAD FLEXIONAL REAL DE VIGAS (M_n^{(−)}; M_n^{(+)}) A CARAS DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V − E_H**

| Viga | M_c^{(−)} redistribuido [kNm] | M_c^{(+)} redistribuido [kNm] | d [mm] | d' [mm] | d − d' [mm] | φ | f_y [MPa] | A_s necesaria, arriba [mm^2] | A'_s necesaria, abajo [mm^2] | Armadura arriba (n.º d_b) | Armadura abajo (n.º d_b) | A_s real, arriba [mm^2] | A'_s real, abajo [mm^2] | φ M_n^{(+)} de diseño [kNm] | φ M_n^{(−)} de diseño [kNm] | M_n^{(−)} real [kNm] | M_n^{(+)} real [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 149 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 150 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 151 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 152 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 153 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |

**Planilla S1.3: SOBRERRESISTENCIA FLEXIONAL DE VIGAS (M_e^{(−)o}; M_e^{(+)o}) A EJES DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V − E_H**

| Viga | M_n^{(−)} real a caras [kNm] | M_n^{(+)} real a caras [kNm] | A_{sl} losa [mm^2] | M_{nl}^{(−)} losa [kNm] | M_c^{(−)o} a caras, sin carga gravitatoria [kNm] | M_c^{(+)o} a caras, sin carga gravitatoria [kNm] | L_n [m] | L_{p1} [m] | M^{(−)o} a ejes, sin carga gravitatoria [kNm] | M^{(+)o} a ejes, sin carga gravitatoria [kNm] | q_v [kN/m] | ΔM(c_v) columna izquierda [kNm] | ΔM(c_v) columna derecha [kNm] | M_e^{(−)o} a ejes, con carga gravitatoria [kNm] | M_e^{(+)o} a ejes, con carga gravitatoria [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,7 | 2,06 | 892,4 | 755,6 | 23,72 | 16,5 | 18,7 | **908,8** | **737,0** |
| 149 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,6 | 2,01 | 915,0 | 778,8 | 23,72 | 18,1 | 20,3 | **933,1** | **758,5** |
| 150 | 428,6 | 428,6 | 543 | 159,7 | 823,6 | 600,0 | 5,55 | 3,21 | 945,5 | 721,8 | 28,00 | 36,9 | 36,9 | **982,4** | **684,9** |
| 151 | 428,6 | 428,6 | 543 | 159,7 | 823,6 | 600,0 | 5,55 | 3,21 | 945,5 | 721,8 | 28,00 | 36,9 | 36,9 | **982,4** | **684,9** |
| 152 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,6 | 2,01 | 933,8 | 760,0 | 23,72 | 20,3 | 18,1 | **954,1** | **741,8** |
| 153 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,7 | 2,06 | 910,7 | 737,3 | 23,72 | 18,7 | 16,5 | **929,3** | **720,9** |

**Planilla F1.3: FACTORES DE SOBRERRESISTENCIA φ^o (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V − E_H** (sismo derecha)

| Viga | M_E^{(−)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_E^{(+)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_e^{(−)o} a ejes de columnas [kNm] | M_e^{(+)o} a ejes de columnas [kNm] |
|---|---|---|---|---|
| 148 | 467,8 | 470,5 | 908,8 | 737,0 |
| 149 | 498,8 | 510,7 | 933,1 | 758,5 |
| 150 | 375,1 | 376,9 | 982,4 | 684,9 |
| 151 | 376,8 | 375,1 | 982,4 | 684,9 |
| 152 | 510,6 | 498,7 | 954,1 | 741,8 |
| 153 | 470,4 | 467,7 | 929,3 | 720,9 |

| Columna | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Factor de sobrerresistencia φ^o | 1,94 | 1,72 | 1,97 | 2,21 | 1,85 | 1,72 | 1,54 |

Factor de sobrerresistencia del sistema de vigas (Nivel 1 – Pórtico Y4): φ_s^o = **1,86**.

**CÁLCULOS AUXILIARES (Vigas Nivel 1 – Pórtico Y4)**

**(Estado de carga: 0,9 D − E_V − E_H; sismo derecha)**

**[Determinación de «q» (kN/m)]**

| Viga | M_a (kNm) | M_b (kNm) | M_{l/2} (kNm) | h_{C1} (m) | h_{C2} (m) | l_e (m) | l_c (m) | M_{máx}^T (kNm) | q (kN/m) |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 17,3 | 13,7 | 9,2 | 0,75 | 0,85 | 4,50 | 3,70 | **24,7** | **9,8** |
| 149 | 15,3 | 17,2 | 8,5 | 0,85 | 0,95 | 4,50 | 3,60 | **24,8** | **9,8** |
| 150 | 39,0 | 37,6 | 21 | 0,95 | 0,95 | 6,50 | 5,55 | **59,3** | **11,2** |
| 151 | 37,6 | 39,0 | 21 | 0,95 | 0,95 | 6,50 | 5,55 | **59,3** | **11,2** |
| 152 | 17,2 | 15,3 | 8,5 | 0,95 | 0,85 | 4,50 | 3,60 | **24,8** | **9,8** |
| 153 | 13,7 | 17,3 | 9,2 | 0,85 | 0,75 | 4,50 | 3,70 | **24,7** | **9,8** |

**[Determinación de «Momentos a las caras de columnas»]**

| Viga | M_{EHA} (kNm) | M_{EHB} (kNm) | M_A (kNm) | M_B (kNm) | (∑M_A)/6 | (∑M_B)/6 | V_{BC} (kN) | M_{AC}^c (kNm) | M_{BC}^c (kNm) | V_{SS} (kN) | M_{AS}^c (kNm) | M_{BS}^c (kNm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | −467,8 | 470,5 | 485,1 | 456,8 | 473,3 | 426,6 | 199,98 | 398,33 | 341,59 | 21,96 | 7,5 | 8,4 |
| 149 | −498,8 | 510,7 | 514,1 | 493,5 | 473,3 | 426,6 | 199,98 | 388,33 | 331,59 | 22,00 | 8,5 | 9,3 |
| 150 | −375,1 | 376,9 | 414,2 | 339,3 | 473,3 | 426,6 | 138,45 | 407,55 | 360,82 | 36,49 | 16,1 | 16,1 |
| 151 | −376,8 | 375,1 | 414,5 | 336,1 | 473,3 | 426,6 | 138,45 | 407,55 | 360,82 | 36,49 | 16,1 | 16,1 |
| 152 | −510,6 | 498,7 | 527,8 | 483,4 | 473,3 | 426,6 | 199,98 | 378,33 | 341,59 | 22,00 | 9,3 | 8,5 |
| 153 | −470,4 | 467,7 | 484,2 | 450,4 | 473,3 | 426,6 | 199,98 | 388,33 | 351,59 | 21,96 | 8,4 | 7,5 |

**[Determinación de «Momentos a caras de columnas y esfuerzos de corte a caras y ejes de columnas»]**

| Viga | d [mm] | d' [mm] | φ | f_y | M_A^c (kNm) | M_B^c (kNm) | V_A^e (kN) | V_B^e (kN) | V_A^c (kN) | V_B^c (kN) |
|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 750 | 50 | 0,9 | 420 | 390,8 | 350,0 | 221,93 | 178,02 | 218,3 | 182,2 |
| 149 | 750 | 50 | 0,9 | 420 | 379,9 | 340,9 | 221,98 | 177,98 | 217,8 | 182,6 |
| 150 | 750 | 50 | 0,9 | 420 | 391,5 | 376,9 | 174,94 | 101,95 | 169,6 | 107,3 |
| 151 | 750 | 50 | 0,9 | 420 | 391,5 | 376,9 | 174,94 | 101,95 | 169,6 | 107,3 |
| 152 | 750 | 50 | 0,9 | 420 | 369,0 | 350,1 | 221,98 | 177,98 | 217,3 | 182,1 |
| 153 | 750 | 50 | 0,9 | 420 | 379,9 | 359,1 | 221,93 | 178,02 | 217,8 | 181,7 |

Sección de la armadura de la losa: 377; 543.

| Columnas | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Ancho de la columna | 0,75 | 0,85 | 0,95 | 0,95 | 0,95 | 0,85 | 0,75 |

**Planilla R 1.4: REDISTRIBUCIÓN DE MOMENTOS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V − E_H**

| Línea | Ítem | Nota | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B | (∑M)/6 | ∑M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0,9 D − E_V | a | −17,3 | −13,7 | −15,3 | −17,2 | −39,0 | −37,6 | −37,6 | −39,0 | −17,2 | −15,3 | −13,7 | −17,3 |  |  |
| 2 | E_H ← | b | −467,8 | 470,5 | −498,8 | 510,7 | −375,1 | 376,9 | −376,8 | 375,1 | −510,6 | 498,7 | −470,4 | 467,7 |  | 5399,1 |
| 3 | 0,9 D − E_V − E_H | c | 485,1 | 456,8 | 514,1 | 493,5 | 414,2 | 339,3 | 414,5 | 336,1 | 527,8 | 483,4 | 484,2 | 450,4 |  | 5399,4 |
| 4 | Máxima redistribución | d | 140,3 | 140,3 | 149,6 | 149,6 | 112,5 | 112,5 | 113,0 | 113,0 | 153,2 | 153,2 | 141,1 | 141,1 |  |  |
| 5 | Igualdad de M(−) y M(+) a ejes de columnas | e | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 |  | 5399,4 |
| 6 | Momentos a caras de columnas | f | 390,8 | 350,0 | 379,9 | 340,9 | 391,5 | 376,9 | 391,5 | 376,9 | 369,0 | 350,1 | 379,9 | 359,1 | **371,4** |  |
| 7 | Igualdad de M(−) y M(+) a caras de columnas, por viga | g | 370,4 | 370,4 | 360,4 | 360,4 | 384,2 | 384,2 | 384,2 | 384,2 | 359,5 | 359,5 | 369,5 | 369,5 |  |  |
| 8 | Igualdad de M(−) y M(+) a caras de columnas para todas las vigas | h | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 |  |  |
| 9 | Momentos resultantes a ejes de columnas | i | 453,9 | 447,9 | 464,8 | 457,0 | 453,2 | 432,1 | 453,2 | 432,1 | 470,9 | 447,9 | 464,8 | 438,8 |  | 5399,4 |
| 10 | Reducción de momentos a ejes de columnas | j | 31,2 | 31,2 | 49,3 | 49,3 | −39,0 | −39,0 | −38,7 | −38,7 | 56,9 | 56,9 | 19,4 | 19,4 |  |  |

Las líneas 4 y 10 tienen un solo valor por viga. Ancho de las columnas [m]: 3: 0,75; 8: 0,85; 14: 0,95; 20: 0,95; 26: 0,95; 32: 0,85; 37: 0,75.

*Nota de transcripción:* la línea 4 contiene el 30 % de los momentos A de la línea 2 (solo E_H), no del máximo de la línea 3, como indica el paso (d); con la línea 3 serían 145,5; 154,2; 124,3; 124,4; 158,3 y 145,3. En la línea 9 hay valores que no cumplen el paso (i) (línea 5 + 371,4 − línea 6): V150 B y V151 B deberían ser 421,1 en lugar de 432,1, y V152 A, 475,7 en lugar de 470,9.

**Planilla C1.4: CAPACIDAD FLEXIONAL REAL DE VIGAS (M_n^{(−)}; M_n^{(+)}) A CARAS DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V − E_H**

| Viga | M_c^{(−)} redistribuido [kNm] | M_c^{(+)} redistribuido [kNm] | d [mm] | d' [mm] | d − d' [mm] | φ | f_y [MPa] | A_s necesaria, arriba [mm^2] | A'_s necesaria, abajo [mm^2] | Armadura arriba (n.º d_b) | Armadura abajo (n.º d_b) | A_s real, arriba [mm^2] | A'_s real, abajo [mm^2] | φ M_n^{(+)} de diseño [kNm] | φ M_n^{(−)} de diseño [kNm] | M_n^{(−)} real [kNm] | M_n^{(+)} real [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 149 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 150 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 151 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 152 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 153 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |

**Planilla S1.4: SOBRERRESISTENCIA FLEXIONAL DE VIGAS (M_e^{(−)o}; M_e^{(+)o}) A EJES DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V − E_H**

| Viga | M_n^{(−)} real a caras [kNm] | M_n^{(+)} real a caras [kNm] | A_{sl} losa [mm^2] | M_{nl}^{(−)} losa [kNm] | M_c^{(−)o} a caras, sin carga gravitatoria [kNm] | M_c^{(+)o} a caras, sin carga gravitatoria [kNm] | L_n [m] | L_{p1} [m] | M^{(−)o} a ejes, sin carga gravitatoria [kNm] | M^{(+)o} a ejes, sin carga gravitatoria [kNm] | q_v [kN/m] | ΔM(c_v) columna izquierda [kNm] | ΔM(c_v) columna derecha [kNm] | M_e^{(−)o} a ejes, con carga gravitatoria [kNm] | M_e^{(+)o} a ejes, con carga gravitatoria [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,7 | 2,06 | 892,4 | 755,6 | 9,76 | 6,8 | 7,7 | **899,1** | **748,0** |
| 149 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,6 | 2,01 | 915,0 | 778,8 | 9,78 | 7,5 | 8,4 | **922,5** | **770,4** |
| 150 | 428,6 | 428,6 | 543 | 159,7 | 823,6 | 600,0 | 5,55 | 3,21 | 945,5 | 721,8 | 11,23 | 14,8 | 14,8 | **960,3** | **707,0** |
| 151 | 428,6 | 428,6 | 543 | 159,7 | 823,6 | 600,0 | 5,55 | 3,21 | 945,5 | 721,8 | 11,23 | 14,8 | 14,8 | **960,3** | **707,0** |
| 152 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,6 | 2,01 | 933,8 | 760,0 | 9,78 | 8,4 | 7,5 | **942,2** | **752,5** |
| 153 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,7 | 2,06 | 910,7 | 737,3 | 9,76 | 7,7 | 6,8 | **918,3** | **730,6** |

**Planilla F1.4: FACTORES DE SOBRERRESISTENCIA φ^o (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V − E_H** (sismo derecha)

| Viga | M_E^{(−)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_E^{(+)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_e^{(−)o} a ejes de columnas [kNm] | M_e^{(+)o} a ejes de columnas [kNm] |
|---|---|---|---|---|
| 148 | 467,8 | 470,5 | 899,1 | 748,0 |
| 149 | 498,8 | 510,7 | 922,5 | 770,4 |
| 150 | 375,1 | 376,9 | 960,3 | 707,0 |
| 151 | 376,8 | 375,1 | 960,3 | 707,0 |
| 152 | 510,6 | 498,7 | 942,2 | 752,5 |
| 153 | 470,4 | 467,7 | 918,3 | 730,6 |

| Columna | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Factor de sobrerresistencia φ^o | 1,92 | 1,72 | 1,95 | 2,21 | 1,86 | 1,72 | 1,56 |

Factor de sobrerresistencia del sistema de vigas (Nivel 1 – Pórtico Y4): φ_s^o = **1,86**.
