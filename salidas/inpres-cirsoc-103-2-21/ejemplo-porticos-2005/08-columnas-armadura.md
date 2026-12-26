# 1.5.4 y 1.5.5. Columnas: armadura longitudinal y confinamiento

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas 173–190.*

##### 1.5.3.f. Esfuerzos axiales de diseño provocados por las cargas gravitatorias puras.

Por otro lado, en las últimas columnas de las planillas 1C, 2C y 3C, se pueden observar los valores de los esfuerzos axiales de diseño, en cada una de las direcciones de análisis, para el estado de cargas gravitatorias puras, es decir, 1,2D + 1,6L, los que se obtienen del análisis elástico:

**Direcciones de análisis X-X e Y-Y**

**Nivel 1:**

$$ P_{u\,(1{,}2D+1{,}6L)}^{(C3)} = 2268{,}9\ kN \downarrow $$

**Nivel 5:**

$$ P_{u\,(1{,}2D+1{,}6L)}^{(C403)} = 1255{,}5\ kN \downarrow $$

**Nivel 10:**

$$ P_{u\,(1{,}2D+1{,}6L)}^{(C903)} = 162{,}3\ kN \downarrow $$

#### 1.5.4. Diseño de las secciones de armadura longitudinal

**[2.3.8., R.II.]**

Las planillas 1.A; 2.A; 3.A y 4.A, tituladas Armadura Longitudinal de Columnas, resumen para cada columna, los valores de diseño. En ellas se han obtenido para cada estado de carga y para las dos direcciones principales de análisis, las cuantías correspondientes de armadura longitudinal de las columnas C3, C403 y C903, mostrándose sombreada la cuantía de diseño. Para la obtención de estas cuantías se han empleado los diagramas de interacción que figuran en el texto “Ejemplos de Aplicación del Reglamento Argentino de Estructuras de Hormigón Armado” CIRSOC 201, para f'_c = 25MPa; f_y = 420MPa; γ = 0,90.

En las planillas se muestra, además, la integración real de la armadura, es decir: A_{st real}.

**[2.3.8., R.II.]**

| Ítem | Dir. Y: 1,2 D + 0,5 L + E_V + E_H → | Dir. Y: 0,9 D − E_V + E_H → | Dir. Y: 1,2 D + 0,5 L + E_V − E_H ← | Dir. Y: 0,9 D − E_V − E_H ← | Dir. X: 1,2 D + 0,5 L + E_V + E_H → | Dir. X: 0,9 D − E_V + E_H → | Dir. X: 1,2 D + 0,5 L + E_V − E_H ← | Dir. X: 0,9 D − E_V − E_H ← |
|---|---|---|---|---|---|---|---|---|
| P_u [kN] | 1099,7 | −148,1 | 3488,5 | 2240,7 | 2891,3 | 1643,5 | 1696,9 | 449,1 |
| M_u [kNm] | 655,5 | 655,5 | 655,5 | 655,5 | 997,6 | 997,6 | 997,6 | 997,6 |
| φ | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 | 0,9 |
| P_u/(f'_c b_c h_c) | 0,08 | −0,01 | 0,25 | 0,16 | 0,21 | 0,12 | 0,12 | 0,03 |
| M_u/(f'_c b_c h_c^2) | 0,06 | 0,06 | 0,06 | 0,06 | 0,09 | 0,09 | 0,09 | 0,09 |
| ρ_t | 0,0080 | **0,0100** | 0,0080 | 0,0080 | 0,0080 | 0,0080 | 0,0080 | 0,0080 |
| A_{st} [mm^2] | 4500,0 | **5625,0** | 4500,0 | 4500,0 | 4500,0 | 4500,0 | 4500,0 | 4500,0 |

Integración de la armadura: **A_{st} = [20 d_b 25] (A_{st real} = 9820,0 mm^2; ρ_t = 0,0175)**

*Nota de transcripción:* M_u y M_u/(f'_c b_c h_c^2) tienen un solo valor por dirección en el original.

**[2.3.8., R.II.]**

| Ítem | Dir. Y: 1,2 D + 0,5 L + E_V + E_H → | Dir. Y: 0,9 D − E_V + E_H → | Dir. Y: 1,2 D + 0,5 L + E_V − E_H ← | Dir. Y: 0,9 D − E_V − E_H ← | Dir. X: 1,2 D + 0,5 L + E_V + E_H → | Dir. X: 0,9 D − E_V + E_H → | Dir. X: 1,2 D + 0,5 L + E_V − E_H ← | Dir. X: 0,9 D − E_V − E_H ← | Dir. Y: 1,2 D + 1,6 L | Dir. X: 1,2 D + 1,6 L |
|---|---|---|---|---|---|---|---|---|---|---|
| P_u [kN] | −583,5 | −1828,9 | 5063,9 | 3818,4 | −583,5 | −1828,9 | 5063,9 | 3818,4 | 2268,9 | 2268,9 |
| M_u [kNm] | 403,2 | 294,3 | 746,9 | 739,2 | 819,5 | 590,5 | 1178,5 | 1185,2 | 0,2 [sic] | 0,2 [sic] |
| φ | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 0,9 | 0,9 |
| P_u/(f'_c b_c h_c) | −0,041 | −0,130 | 0,360 | 0,272 | −0,041 | −0,130 | 0,360 | 0,272 | 0,161 | 0,161 |
| M_u/(f'_c b_c h_c^2) | 0,04 | 0,03 | 0,07 | 0,07 | 0,11 | 0,06 | 0,11 | 0,11 | 0,00 | 0,00 |
| ρ_t | 0,0080 | 0,0080 | 0,0080 | 0,0080 | **0,0175** | 0,0140 | 0,0080 | 0,0080 | 0,0080 | 0,0080 |
| A_{st} [mm^2] | 4500,0 | 4500,0 | 4500,0 | 4500,0 | **9843,8** | 7875,0 | 4500,0 | 4500,0 | 4500,0 | 4500,0 |

Integración de la armadura: **A_{st} = [20 d_b 25] (A_{st real} = 9820,0 mm^2; ρ_t = 0,0175)**

*Nota de transcripción:* la Planilla 1C da, para 1,2 D + 1,6 L, M_u = 19,0 kNm (dirección Y) y 16,9 kNm (dirección X), en lugar de 0,2. Para M_u = 819,5 kNm, M_u/(f'_c b_c h_c^2) da 0,08 y no 0,11.

**[2.3.8., R.II.]**

| Ítem | Dir. Y: 1,2 D + 0,5 L + E_V + E_H → | Dir. Y: 0,9 D − E_V + E_H → | Dir. Y: 1,2 D + 0,5 L + E_V − E_H ← | Dir. Y: 0,9 D − E_V − E_H ← | Dir. X: 1,2 D + 0,5 L + E_V + E_H → | Dir. X: 0,9 D − E_V + E_H → | Dir. X: 1,2 D + 0,5 L + E_V − E_H ← | Dir. X: 0,9 D − E_V − E_H ← |
|---|---|---|---|---|---|---|---|---|
| P_u [kN] | 12,1 | −670,3 | 2425,8 | 1743,3 | 12,1 | −670,3 | 2425,8 | 1743,3 |
| M_u [kNm] | 345,3 | 290,2 | 645,5 | 636,4 | 800,0 | 656,2 | 1048,9 | 1054,3 |
| φ | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 |
| P_u/(f'_c b_c h_c) | 0,00 | −0,05 | 0,20 | 0,14 | 0,00 | −0,05 | 0,20 | 0,14 |
| M_u/(f'_c b_c h_c^2) | 0,04 | 0,03 | 0,08 | 0,07 | 0,09 | 0,08 | 0,12 | 0,12 |
| ρ_t | 0,0080 | 0,0080 | 0,0080 | 0,0080 | **0,0175** | 0,0140 | 0,0105 | 0,0120 |
| A_{st} [mm^2] | 3920,0 | 3920,0 | 3920,0 | 3920,0 | **8575,0** | 6860,0 | 5145,0 | 5880,0 |

Integración de la armadura: **A_{st} = [12 d_b 25 + 8 d_b 20] (A_{st real} = 8404,0 mm^2; ρ_t = 0,0172)**

**[2.3.8., R.II.]**

| Ítem | Dir. Y: 1,2 D + 0,5 L + E_V + E_H → | Dir. Y: 0,9 D − E_V + E_H → | Dir. Y: 1,2 D + 0,5 L + E_V − E_H ← | Dir. Y: 0,9 D − E_V − E_H ← | Dir. X: 1,2 D + 0,5 L + E_V + E_H → | Dir. X: 0,9 D − E_V + E_H → | Dir. X: 1,2 D + 0,5 L + E_V − E_H ← | Dir. X: 0,9 D − E_V − E_H ← |
|---|---|---|---|---|---|---|---|---|
| P_u [kN] | 15,6 | −77,7 | 285,3 | 192,1 | 15,6 | −77,7 | 285,3 | 192,1 |
| M_u [kNm] | 286,2 | 295,0 | 52,1 | 504,7 | 595,0 | 587,9 | 574,7 | 572,8 |
| φ | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 |
| P_u/(f'_c b_c h_c) | 0,00 | −0,01 | 0,04 | 0,03 | 0,00 | −0,01 | 0,04 | 0,03 |
| M_u/(f'_c b_c h_c^2) | 0,07 | 0,07 | 0,01 | 0,12 | 0,14 | 0,14 | 0,14 | 0,14 |
| ρ_t | 0,0080 | 0,0105 | 0,0160 | 0,0150 | 0,0200 | **0,0205** | 0,0180 | 0,0190 |
| A_{st} [mm^2] | 2420,0 | 3176,3 | 4840,0 | 4537,5 | 6050,0 | **6201,3** | 5445,0 | 5747,5 |

Integración de la armadura: **A_{st} = [20 d_b 20] (A_{st real} = 6280,0 mm^2; ρ_t = 0,0208)**

*Nota de transcripción:* M_u = 52,1 kNm arrastra el error de la Planilla 3C (debería ser 521,2 kNm). No influye en la armadura adoptada.

Se transcribe para cada columna, las secciones necesarias de armadura resultantes del cálculo, como así también las secciones reales, resultantes de la integración.

**Columna C3 (sección de capitel)**

$$ A_{st} = 9843{,}0\ mm^2 $$

$$ A_{st\,real} = 9820{,}0\ mm^2 \; (20 d_b 25) $$

$$ \rho_t = 0{,}0175 $$

**Columna C3 (sección de base)**

$$ A_{st} = 5625{,}0\ mm^2 $$

$$ A_{st\,real} = 9820{,}0\ mm^2 \; (20 d_b 25) $$

$$ \rho_t = 0{,}0175 $$

Por razones constructivas se adopta la misma sección de armadura longitudinal que la correspondiente a la sección de capitel.

**Columna C403 (sección de capitel)**

$$ A_{st} = 8575{,}0\ mm^2 $$

$$ A_{st\,real} = 8404{,}0\ mm^2 \; (12 d_b 25 + 8 d_b 20) $$

$$ \rho_t = 0{,}0172 $$

**Columna C903 (sección de capitel)**

$$ A_{st} = 6201{,}0\ mm^2 $$

$$ A_{st\,real} = 6280{,}0\ mm^2 \; (20 d_b 20) $$

$$ \rho_t = 0{,}0208 $$

La disposición de las armaduras longitudinales de las diferentes columnas correspondientes a los niveles 1, 5 y 10, se puede observar en las Figs.35; 36 y 37.

##### 1.5.4.a. Cuantía de la armadura longitudinal

**[2.3.8., R.II.]**

En la planilla 1.V, se muestra la verificación de las cuantías máximas y mínimas permitidas, para las secciones de las columnas diseñadas.

Al respecto, es importante destacar que: a) el área A_{st} mínima es similar a la establecida por el Reglamento CIRSOC 201-2005, para elementos estructurales no diseñados para acciones sísmicas; b) las áreas A_{st} máximas son mayores que las correspondientes a elementos no diseñados para acciones sísmicas. Los límites especificados para empalmes por yuxtaposición son tales, que si se usa el valor máximo del área de armadura, solamente 1/3, podrá empalmarse por vez en una única sección, lo que asegura que se alternen los empalmes cuando se utilicen grandes secciones de armadura longitudinal; c) la limitación que en una misma fila de barras, el diámetro menor no debe ser inferior a 2/3 del diámetro mayor, conduce a lograr una adecuada distribución de esfuerzos.

**Planilla 1.V: Verificación cuantías mínimas y máximas en columnas**

| Columna | b_c [mm] | h_c [mm] | A_g [mm^2] | f_y [MPa] | Armadura longitudinal mínima, A_{st mín} = 0,008 A_g [mm^2] | Armadura longitudinal máxima, A_{st máx} = 18 A_g/f_y [mm^2] | Armadura longitudinal máxima en zonas de empalme, 24 A_g/f_y [mm^2] | A_{st real} [mm^2] | Integración |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 750 | 750 | 562500 | 420 | 4500 | 24107 | 32143 | 9820 | 20 d_b 25 |
| 403 | 700 | 700 | 490000 | 420 | 3920 | 21000 | 28000 | 8404 | 12 d_b 25 + 8 d_b 20 |
| 903 | 550 | 550 | 302500 | 420 | 2420 | 12964 | 17286 | 6280 | 20 d_b 20 |

Como puede observarse en la planilla, en todas las columnas se verifica que:

$$ A_{st\,mín} < A_{st\,real} < A_{st\,máx} $$

##### 1.5.4.b. Carga axial máxima de diseño en compresión

**[2.3.6.3., R.II.]**

La carga axial máxima de diseño no debe ser mayor que 0,70 φP_n, donde:

$$ P_n = \alpha_1 f'_c (A_g - A_{st}) + f_y A_{st} $$

$$ \alpha_1 = 0{,}85 - 0{,}004 (f'_c - 55) $$

Para la columna C3 (sección de capitel), resulta:

$$ f'_c = 25\ MPa $$

$$ f_y = 420\ MPa $$

$$ \alpha_1 = 0{,}97 $$

$$ A_g = (750 \times 750) mm^2 = 562500\ mm^2 $$

$$ A_{st} = 9820\ mm^2 $$

φ = 1,0

$$ P_u = 5063{,}9\ kN \; (\text{estado de carga: } 1{,}2D + 0{,}5L + E_V - E_H\text{; sismo derecha}) $$

P_n = [0,97 × 25MPa × (562500 − 9820) mm^2 + 420MPa × 9820mm^2] × 10^{−3}

$$ P_n = 17526{,}9\ kN $$

$$ \therefore 0{,}70 \phi P_n = 0{,}70 \times 1{,}0 \times 17526{,}9\ kN = 12268{,}8\ kN $$

En las planillas CM.1; CM.2; CM.3 y CM.4, se indican los valores obtenidos para todas las columnas diseñadas, incluyéndose, además, la verificación para el estado de cargas gravitatorias puro.

El límite P_u ≤ 0,70 φ P_n, se establece porque las secciones fuertemente cargadas requieren una gran cantidad de armadura transversal para que sean adecuadamente dúctiles. Se aplica tanto a columnas donde no se espera la formación de rótulas plásticas como en aquellas columnas donde si se espera que se formen rótulas plásticas.

Cuando las cargas en las columnas de pórticos se han obtenido siguiendo los principios del diseño por capacidad, el valor de φ debe tomarse igual a 1.

Se observa que en todas las columnas de los distintos niveles, los valores correspondientes de la carga axial máxima P_u, son menores que  
0,7φ P_n.

El límite P_u ≤ 0,9 φP_n corresponde a la verificación de la carga axial máxima para el estado de carga gravitatoria pura.

##### 1.5.4.c. Longitud de la zona de formación potencial de rótulas plásticas

**[2.3.7.(a)., R.II.]**

Para la determinación de la longitud de la zona de formación potencial de rótulas plásticas en columnas l_p, se debe tener en cuenta la amplificación dinámica y la sobrerresistencia en la sección transversal extrema. La amplificación dinámica modifica la posición del punto de inflexión y consecuentemente la magnitud de los momentos de flexión extremos.

Para el cálculo de la sobrerresistencia de la sección crítica de la columna, se debe emplear la expresión:

$$ M_c^o = \left[ \lambda_o + 2 \left(\dfrac{P_u}{f'_c A_g} - 0{,}10 \right)^2 \right] M_n^c $$

Cuando la carga axial en la columna es alta, la cantidad de armadura de confinamiento también será alta y resultará en un incremento de la resistencia del hormigón confinado. Así, la resistencia a flexión de las secciones fuertemente confinadas en las zonas de formación potencial de rótulas plásticas en los extremos del elemento puede ser significativamente mayor que la resistencia a flexión de las secciones menos confinadas que se encuentran fuera de la zona de formación potencial de rótulas plásticas. Por esta razón, la zona a ser confinada es mayor cuando el esfuerzo axial es alto.

**[2.3.7.(a)., R.II.]** **Planilla CM.1: Columna C_3 (sección base)**

| Ítem | Direcciones «X» e «Y», sismo derecha: 1,2 D + 0,5 L + E_V − E_H | Cargas gravitatorias: 1,2 D + 1,6 L |
|---|---|---|
| P_u [kN] | 5047,4 | 2341,5 |
| φ | 1,00 | 0,9 |
| f'_c [MPa] | 25 | 25 |
| f_y [MPa] | 420 | 420 |
| A_g [mm^2] | 562500 | 562500 |
| A_{st} [mm^2] | 9820 | 9820 |
| α_1 | 0,97 | 0,97 |
| P_n [kN] | 17526,9 | 17526,9 |
| 0,7 φ P_n [kN] | **12268,8** | – |
| 0,9 φ P_n [kN] | – | **14196,78** |
| Capacidad de compresión axial | P_u < 0,7 φ P_n | P_u < 0,9 φ P_n |

**Planilla CM.2: Columna C_3 (sección capitel)**

| Ítem | Direcciones «X» e «Y», sismo derecha: 1,2 D + 0,5 L + E_V − E_H | Cargas gravitatorias: 1,2 D + 1,6 L |
|---|---|---|
| P_u [kN] | 5063,9 | 2268,9 |
| φ | 1,00 | 0,9 |
| f'_c [MPa] | 25 | 25 |
| f_y [MPa] | 420 | 420 |
| A_g [mm^2] | 562500 | 562500 |
| A_{st} [mm^2] | 9820 | 9820 |
| α_1 | 0,97 | 0,97 |
| P_n [kN] | 17526,9 | 17526,9 |
| 0,7 φ P_n [kN] | **12268,8** | – |
| 0,9 φ P_n [kN] | – | **14196,78** |
| Capacidad de compresión axial | P_u < 0,7 φ P_n | P_u < 0,9 φ P_n |

**[2.3.7.(a)., R.II.]** **Planilla CM.3: Columna C_{403} (sección capitel)**

| Ítem | Direcciones «X» e «Y», sismo derecha: 1,2 D + 0,5 L + E_V − E_H | Cargas gravitatorias: 1,2 D + 1,6 L |
|---|---|---|
| P_u [kN] | 2425,8 | 1255,5 |
| φ | 1,00 | 0,9 |
| f'_c [MPa] | 25 | 25 |
| f_y [MPa] | 420 | 420 |
| A_g [mm^2] | 490000 | 490000 |
| A_{st} [mm^2] | 8404 | 8404 |
| α_1 | 0,97 | 0,97 |
| P_n [kN] | 15208,4 | 15208,4 |
| 0,7 φ P_n [kN] | **10645,9** | – |
| 0,9 φ P_n [kN] | – | **12318,79** |
| Capacidad de compresión axial | P_u < 0,7 φ P_n | P_u < 0,9 φ P_n |

**Planilla CM.4: Columna C_{903} (sección capitel)**

| Ítem | Direcciones «X» e «Y», sismo derecha: 1,2 D + 0,5 L + E_V − E_H | Cargas gravitatorias: 1,2 D + 1,6 L |
|---|---|---|
| P_u [kN] | 285,3 | 162,3 |
| φ | 1,00 | 0,9 |
| f'_c [MPa] | 25 | 25 |
| f_y [MPa] | 420 | 420 |
| A_g [mm^2] | 302500 | 302500 |
| A_{st} [mm^2] | 6280 | 6280 |
| α_1 | 0,97 | 0,97 |
| P_n [kN] | 9820,9 | 9820,9 |
| 0,7 φ P_n [kN] | **6874,7** | – |
| 0,9 φ P_n [kN] | – | **7954,96** |
| Capacidad de compresión axial | P_u < 0,7 φ P_n | P_u < 0,9 φ P_n |

Teniendo en cuenta, que en este caso, las columnas presentan un punto de inflexión dentro del piso, el diagrama de momento a considerar será el que se obtiene tomando la capacidad flexional de las columnas en la sección crítica superior (o inferior) y cero en el extremo opuesto, en correspondencia con el eje de la viga.

La longitud de las zonas de formación potencial de rótulas plásticas en las columnas, medida desde la cara de la viga, se toma como la mayor entre un múltiplo de la máxima dimensión de la sección transversal o del diámetro y la longitud donde el momento excede un porcentaje del momento máximo, es decir, se distinguen tres casos:

**[2.3.7.(i)., R.II.]**

$$ \text{I)}\quad P_u \leq 0{,}25 \phi f'_c A_g $$

Se debe tomar como l_p el mayor valor entre la máxima dimensión de la sección transversal de la columna y la longitud donde el momento supera el 80% M_c^o.

**[2.3.7.(ii)., R.II.]**

$$ \text{II)}\quad 0{,}25 \phi f'_c A_g < P_u \leq 0{,}50 \phi f'_c A_g $$

Se debe tomar como l_p el mayor valor entre dos veces la máxima dimensión de la sección transversal de la columna y la longitud donde el momento supera el 70% M_c^o.

**[2.3.7.(iii)., R.II.]**

$$ \text{III)}\quad 0{,}50 \phi f'_c A_g < P_u \leq 0{,}70 \phi f'_c A_g $$

Se debe tomar como l_p el mayor valor entre tres veces la máxima dimensión de la sección transversal de la columna y la longitud donde el momento supera el 60% M_c^o.

La Planilla LP, indica, para cada columna, las longitudes de plastificación resultantes.

En la Fig.34, se muestran las longitudes de plastificación obtenidas para las columnas C3, C403 y C903.

**[2.3.7.(a)., R.II.]** **Planilla LP: Longitud de plastificación en columnas**

| Ítem | C3 (sección capitel) | C403 (sección capitel) | C903 (sección capitel) | C3 (sección base) |
|---|---|---|---|---|
| P_u [kN] | 5063,9 | 2425,8 | 285,3 | 5047,4 |
| M_u [kNm] | 1178,5 | 0,2 [sic] | 574,7 | 3155 (*) |
| φ | 1,0 | 1,0 | 1,0 | 0,9 |
| f'_c [MPa] | 25 | 25 | 25 | 25 |
| b_c [mm] | 750 | 700 | 550 | 750 |
| h_c [mm] | 750 | 700 | 550 | 750 |
| A_g [mm^2] | 562500 | 490000 | 302500 | 562500 |
| h_{col} [mm] | 4100 | 2750 | 2700 | 4100 |
| I) 0,25 φ f'_c A_g [kN] | 3515,6 | 3062,5 | 1890,6 | 3164,1 |
| II) 0,50 φ f'_c A_g [kN] | 7031,3 | 6125,0 | 3781,3 | 6328,1 |
| III) 0,70 φ f'_c A_g [kN] | 9843,8 | 8575,0 | 5293,8 | 8859,4 |
| Comparación de «P_u» con I), II) y III) | I < P_u < II | P_u < I | P_u < I | I < P_u < II |
| Long. (0,6; 0,7; 0,8 M_u) [mm] | 1230 | 550 | 540 | 1230 |
| **Longitud de la zona de formación potencial de rótulas plásticas [mm]** | **l_p = 1500 (2 h_c)** | **l_p = 700 (h_c)** | **l_p = 550 (h_c)** | **l_p = 1500 (2 h_c)** |

*Nota de transcripción:* para la columna C403, la Planilla 2C da M_u = 1048,9 kNm con ese P_u. El valor no interviene en l_p.

\* Capacidad de sobrerresistencia (ver página 214)

#### 1.5.5. Diseño de la sección de armadura transversal

**[2.3.7.(a)., R.II.]**

La armadura transversal de las columnas se dispone de manera diferente según se trate de las zonas de formación potencial de rótulas plásticas o fuera de ellas.

**[2.3.9.1.(b).(i)., R.II.]** 1) En zonas de formación potencial de rótulas plásticas, el área total efectiva de estribos rectangulares y estribos suplementarios de una rama, en cada una de las direcciones principales de la sección transversal, no será menor que el mayor valor obtenido de la expresión (2.2-10) o (2.3-18), es decir:

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{6 d_b} \qquad (2.2\text{-}10) $$

$$ A_{sh} = \left[ \left(\dfrac{1{,}3 - \rho_t m}{3{,}30} \right) s\, h''\, \dfrac{A_g}{A_c}\, \dfrac{f'_c}{f_{yt}}\, \dfrac{P_u}{\phi f'_c A_g} \right] - 0{,}0060\, s\, h'' \qquad (2.3\text{-}18) $$

donde:

$$ \dfrac{A_g}{A_c} \geq 1{,}20;\quad \rho_t m \leq 0{,}40 $$

**[2.3.7.(a).(i).(ii)., R.II.]**

![](figuras/fig-p186-1.jpg)

| Columna | Sección b_c × h_c [mm] | Vigas que concurren arriba | Zona de formación potencial de rótulas plásticas l_p [mm] | Longitud donde el momento supera el porcentaje indicado [mm] |
|---|---|---|---|---|
| C903 (nivel 10) | 550 × 550 | V1002 y V1003 | l_p = h_c = 550, desde la cara inferior de las vigas | 540 (80 % M_u) |
| C403 (nivel 5) | 700 × 700 | V502 y V503 | l_p = h_c = 700, desde la cara inferior de las vigas | 550 (80 % M_u) |
| C3, capitel (nivel 1) | 750 × 750 | V102 y V103 | l_p = 2 h_c = 1500, desde la cara inferior de las vigas | 1230 (70 % M_u) |
| C3, base (nivel 0) | 750 × 750 | – | l_p = 2 h_c = 1500, desde la cara superior de las vigas de fundación | – (70 % M_u, diagrama desde M_{base}^o) |

*Descripción de la figura:* línea de columna 3 en los tres niveles estudiados. Al lado de cada columna está el diagrama triangular de momentos, con el máximo en la cara de la viga y cero en el eje de la viga del extremo opuesto.

**Fig. 34: LONGITUD DE LA ZONAS DE FORMACIÓN POTENCIAL DE RÓTULAS PLÁSTICAS [mm]**  
**Línea de columna 3**

Las planillas EP y EC, resumen para las columnas C3, C403 y C903 los valores de los parámetros que intervienen en las ecuaciones anteriores. En estas planillas se puede observar además, los valores resultantes de A_{te} y A_{sh} para cada columna, como así también las secciones reales de la armadura transversal empleada, correspondientes a la integración final de los estribos. Se puede apreciar que los efectos del confinamiento del hormigón y el pandeo de la armadura longitudinal, no son determinantes para estas columnas, ya que la armadura transversal que resulta más desfavorable se debe a la absorción de los esfuerzos de corte de diseño.

Con bajos niveles de la carga axial la necesidad de armadura transversal de confinamiento disminuye y los requerimientos relativos a la prevención del pandeo de las barras longitudinales se vuelven menos críticos.

**[2.3.9.1.(b).(ii)., R.II.]** La separación vertical entre capas de estribos, no deberá exceder el menor valor entre ¼ de la menor dimensión lateral de la sección (para lograr un confinamiento adecuado) y 6 veces el diámetro de la barra longitudinal 6d_b que restringe (para prevenir el pandeo). Para las columnas C3, C403 y C903 resulta:

**Columna C3 (sección de base)**

$$ h_c = 750\ mm \Rightarrow s = \dfrac{1}{4}\, 750\ mm = 187{,}5\ mm \; (\text{confinamiento}) $$

$$ d_b = 25\ mm \; (d_{b\,mín} \text{ arm. long.}) \Rightarrow s = 6 \times 25\ mm = 150{,}0\ mm \; (\text{pandeo}) $$

La separación vertical máxima entre estribos resulta:

$$ s_{máx} = 150{,}0\ mm $$

**Columna C3 (sección de capitel)**

$$ h_c = d_c = 750\ mm \Rightarrow s = \dfrac{1}{4}\, 750\ mm = 187{,}5\ mm \; (\text{confinamiento}) $$

$$ d_b = 25\ mm \; (d_{b\,mín} \text{ arm. long.}) \Rightarrow s = 6 \times 25\ mm = 150{,}0\ mm \; (\text{pandeo}) $$

La separación vertical máxima entre estribos resulta:

$$ s_{máx} = 150{,}0\ mm $$

**Columna C403 (sección de capitel)**

$$ h_c = d_c = 700\ mm \Rightarrow s = \dfrac{1}{4}\, 700\ mm = 175{,}0\ mm \; (\text{confinamiento}) $$

$$ d_b = 20\ mm \; (d_{b\,mín} \text{ arm. long.}) \Rightarrow s = 6 \times 20\ mm = 120{,}0\ mm \; (\text{pandeo}) $$

La separación vertical máxima entre estribos resulta:

$$ s_{máx} = 120{,}0\ mm $$

**Columna C903 (sección de capitel)**

$$ h_c = d_c = 550\ mm \Rightarrow s = \dfrac{1}{4}\, 550\ mm = 137{,}5\ mm \; (\text{confinamiento}) $$

$$ d_b = 20\ mm \; (d_{b\,mín} \text{ arm. long.}) \Rightarrow s = 6 \times 20\ mm = 120{,}0\ mm \; (\text{pandeo}) $$

La separación vertical máxima entre estribos resulta:

$$ s_{máx} = 120{,}0\ mm $$

**[2.3.9.1.(b).(i)., R.II.]** **Planilla EP: Integración armadura transversal (pandeo)**

| Columna | b_c [mm] | h_c [mm] | A_{st} [mm^2] | Armadura longitudinal | ∑A_b [mm^2] | A_{te} [mm^2] | N.º de ramas | d_b de los estribos [mm] | s [mm] | A_{te real} [mm^2] |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 (capitel) | 750 | 750 | 9820 | 20 d_b 25 | 490,9 | 30,7 | 5 | 10 y 8 | **150,0** | 50,3 |
| 403 (capitel) | 700 | 700 | 8404 | 12 d_b 25 + 8 d_b 20 | 490,9 | 30,7 | 5 | 10 y 8 | **120,0** | 50,3 |
| 903 (capitel) | 550 | 550 | 6280 | 20 d_b 20 | 314,2 | 19,6 | 5 | 10 y 8 | **120,0** | 50,3 |
| 3 (base) | 750 | 750 | 9820 | 20 d_b 25 | 490,9 | 30,7 | 5 | 12 y 10 | **150,0** | 78,5 |

En la planilla EP, se puede observar que los valores de s_{max} correspondientes a cada columna, son los empleados en el cálculo de A_{te}. Como se mencionó anteriormente, las separaciones máximas de los estribos en estas columnas son menores que las calculadas, pues el diseño más desfavorable de la armadura transversal resulta por el esfuerzo de corte.

**[2.3.9.1.(b)., R.II.]** Cada barra longitudinal debe estar restringida por la esquina de un estribo cerrado o por un estribo suplementario de una rama, exceptuándose aquellas barras longitudinales que se encuentren entre dos barras restringidas por el mismo estribo, siempre que la distancia entre las dos barras restringidas lateralmente no supere ¼ de la dimensión lateral adyacente de la sección transversal ó 200 mm, la mayor.

**[2.3.9.1.(b).(i)., R.II.]** **Planilla EC: Integración armadura transversal (confinamiento)**

| Ítem | C3 (sección capitel) | C403 (sección capitel) | C903 (sección capitel) | C3 (sección base) |
|---|---|---|---|---|
| P_u [kN] | 5063,9 | 2425,8 | 285,3 | 5047,4 |
| φ | 1,0 | 1,0 | 1,0 | 0,9 |
| f'_c [MPa] | 25 | 25 | 25 | 25 |
| f_y [MPa] | 420 | 420 | 420 | 420 |
| b_c [mm] | 750 | 700 | 550 | 750 |
| h_c [mm] | 750 | 700 | 550 | 750 |
| h'' [mm] | 690 | 640 | 490 | 690 |
| A_g [mm^2] | 562500 | 490000 | 302500 | 562500 |
| A_c [mm^2] | 476100 | 409600 | 240100 | 476100 |
| A_g/A_c | 1,18 | 1,20 | 1,26 | 1,18 |
| A_g/A_c (adoptado) | 1,20 | 1,20 | 1,26 | 1,20 |
| A_{st} [mm^2] | 9820 | 8404 | 6280 | 9820 |
| ρ_t = A_{st}/A_g | 0,0175 | 0,0172 | 0,0208 | 0,0175 |
| m = f_y/(0,85 f'_c) | 19,76 | 19,76 | 19,76 | 19,76 |
| ρ_t m | 0,35 | 0,34 | 0,41 | 0,35 |
| ρ_t m (adoptado) | 0,35 | 0,34 | 0,40 | 0,35 |
| d_b [mm] | 20 | 20 | 20 | 20 |
| s_h [mm] | 100 | 100 | 100 | 90 |
| A_{sh} [mm^2] | 99,6 | −120,4 | −256,2 | 139,3 |
| **Integración armadura de confinamiento** [mm^2] | **366,0** | **366,0** | **366,0** | **531,0** |

En la mayoría de las secciones rectangulares un solo estribo periférico resulta insuficiente para confinar apropiadamente al hormigón y para restringir lateralmente a las barras longitudinales. Por lo tanto es necesario disponer estribos yuxtapuestos o combinarlos con estribos suplementarios de una rama.

**[2.3.9.2., R.II.]** El Reglamento establece, que en las columnas de pórticos donde no se prevea la formación de rótulas plásticas, la cantidad de armadura transversal deberá ser el 70% de la requerida por la expresión (2.3-18) pero no menor que la requerida por la (2.2-10).

En los pórticos donde las columnas han sido diseñadas por capacidad a fin de disminuir la posibilidad de que se formen rótulas plásticas, se reduce la necesidad de armadura transversal ya que sólo pueden soportar fluencia limitada bajo condiciones extremas. Por lo tanto, se considera que la cantidad de armadura transversal de confinamiento puede reducirse al 70% de la requerida por la ecuación de A_{sh}. Esto posibilita que la columna logre un factor de ductilidad de curvatura de al menos μ_φ = 10 por si fuera necesario. Sin embargo, se requiere la protección contra el pandeo de las barras, y algún grado de confinamiento para el hormigón, y por lo tanto son necesarios todos los otros requerimientos de detallado, es decir no se puede reducir Ate.

Por otro lado, el Reglamento no permite la reducción de la armadura transversal, en el capitel de las columnas del primer piso.

La reducción anterior no se aplica al capitel y base en las columnas del primer piso ya que, en esas zonas, no puede prevenirse el desarrollo de las rótulas plásticas. El aumento de longitud de las vigas debido a la rotulación plástica puede conducir a la aparición de rótulas en el capitel de las columnas del primer piso. Tampoco puede aplicarse esta reducción a las columnas donde se espera la formación de las rótulas plásticas, como es el caso de pórticos de uno o dos pisos, o el piso superior de un pórtico de varios pisos, diseñados deliberadamente para que esto ocurra.
