# 1.4.6 y 1.4.7. Vigas: anclajes, pandeo, confinamiento y corte

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas 114–144.*

#### 1.4.6. Interrupción, anclaje y empalme de barras longitudinales

**[2.2.9., R.II.; 2.2.10., R.II.]**

**[2.2.9.1., R.II.]** La interrupción de las armaduras longitudinales en vigas permite disminuir la cantidad necesaria de acero, mejora constructivamente las tareas de armado y reduce, en general, los costos.

Para obtener una adecuada reducción del acero longitudinal el diseñador debe asegurarse que la capacidad de momento provista no esté por debajo de la capacidad demandada. Para ello, es necesario que la fluencia del acero longitudinal se restrinja a zonas preestablecidas, conocidas como “zonas de formación potencial de rótulas plásticas”, es decir, en este caso, las secciones de vigas en correspondencia con las caras de columnas.

El corte o interrupción de las armaduras longitudinales debe asegurar que se mantiene el mecanismo plástico que el diseñador ha previsto con anterioridad. Para conseguir esto último, necesariamente debe construirse la envolvente de los momentos flectores demandados en función de las acciones de sobrerresistencia.

**[2.2.9.2., R.II.]** La envolvente se genera considerando que en una rótula plástica se desarrolla la sobrerresistencia flexional M_b^o, mientras que la otra rótula está solicitada sólo por el momento de flexión nominal M_n

La Fig.16 muestra el diagrama envolvente de momentos de flexión nominales y de sobrerresistencia a caras de columnas, correspondiente a las vigas del nivel 1, del pórtico Y4, para los diferentes estados de cargas considerados. La envolvente de los momentos de flexión demandados debe considerar la acción sísmica actuando en ambos sentidos, es decir, sismo izquierda y sismo derecha.

**[2.2.9.3., R.II.]** Como puede observarse en la Fig.17 (V148), corte y longitud de anclaje de las armaduras flexionales la interrupción de la armadura superior está gobernada por M_c^{(−)o} y M_n^{(+)}, mientras que la correspondiente a la inferior por M_c^{(+)o} y M_n^{(−)}. Se indican para cada barra las longitudes de anclaje (consultar Anexo 1) más la altura útil de la viga d + l_d y la longitud 1,3d de la sección desde la cual ya no es necesaria.

$$ \text{Barras superiores: } d_b\, 16: l_d = 840\ mm;\; d_b\, 20: l_d = 1310\ mm $$

$$ \text{Barras inferiores: } d_b\, 16: l_d = 650\ mm;\; d_b\, 20: l_d = 1010\ mm $$

Altura útil viga: d = 750mm

Debido a que estas longitudes, considerando ambos sentidos de la acción sísmica, se superponen para las barras de 2d_b 20 indicadas, no es necesario realizar la interrupción de las mismas. La única interrupción conveniente, es la correspondiente a las barras de 1d_b 16 para ambos extremos de la viga.

En correspondencia con las caras de columnas se especifica el momento flector que absorben las armaduras, en función de la envolvente.

La Fig.18, muestra la envolvente de los momentos de flexión, correspondiente a las vigas del nivel 1, del pórtico Y4, y la capacidad de momento provista φM_n.

En la Fig.19, para la V148 del nivel 1, del pórtico Y4, puede observarse las curvas correspondientes a los “corrimientos máximos”, debidas a la inclinación de las grietas diagonales, producto de la interacción de la flexión con el esfuerzo de corte (la inclinación de las grietas hace que la fuerza de tracción en el acero debida a la flexión en una sección determinada, esté relacionada conservadoramente con el momento que se produce en otra sección ubicada a una distancia d, en la dirección de los momentos crecientes).

La reducción de la resistencia a lo largo de la longitud de anclaje de las barras, debe tenerse en cuenta en la verificación de la capacidad de momento provista φM_n después de la interrupción de las mismas, de manera que no sea excedida por el momento demandado para el caso de cargas gravitatorias solamente y por los estados de cargas que incluyen la acción sísmica, obtenidos luego de haberse realizado la redistribución.

![](figuras/fig-p116-1.jpg)

*Descripción de la figura:* envolvente de las vigas V148 a V153, con el sismo en los dos sentidos. A caras de columnas, en todas las vigas: M_n^{(+)} = M_n^{(−)} = 428,6 kNm y M_c^{(+)o} = 600,0 kNm. M_c^{(−)o} = 755,0 kNm en V148, V149, V152 y V153, y 823,6 kNm en V150 y V151. Cada curva une la sobrerresistencia en una cara con el momento nominal en la otra, para los estados 1,2 D + 0,5 L + E_V ± E_H y 0,9 D − E_V ± E_H.

**Fig. 16: ENVOLVENTE DE MOMENTO DE FLEXIÓN NOMINALES M_n^{(+)}; M_n^{(−)} [kNm]**  
**Y DE SOBRERRESISTENCIA M_c^{(+)o}; M_c^{(−)o} [kNm]**

**A CARAS DE COLUMNNAS**

![](figuras/fig-p117-1.jpg)

*Descripción de la figura:* viga V148 (4500 mm entre ejes) con la envolvente de momentos y las barras que la cubren.

| Barras | Ubicación | Momento que cubre hasta [kNm] | Longitudes de anclaje [mm] |
|---|---|---|---|
| 1 φ 16 | Superior, en cada extremo | 755,0 (M_c^{(−)o}) | d + l_d = 1590 desde la cara de la columna, o 1,3 d = 975 desde el punto en que deja de ser necesaria |
| 2 φ 20 | Superior, corridas | 672,2 | d + l_d = 2060 y 1,3 d = 975 |
| 2 φ 20 | Superior, corridas | 413,6 | d + l_d = 2060 y 1,3 d = 975 |
| φ 8 c/150 | Losa | 155,0 (λ_o M_{nl}^{(−)}) | – |
| 2 φ 20 | Inferior, corridas | 258,6 | d + l_d = 1760 y 1,3 d = 975 |
| 2 φ 20 | Inferior, corridas | 517,2 | d + l_d = 1760 y 1,3 d = 975 |
| 1 φ 16 | Inferior, en cada extremo | 600,0 (M_c^{(+)o}) | d + l_d = 1400 desde la cara de la columna, o 1,3 d = 975 desde el punto en que deja de ser necesaria |

M_n^{(+)} = M_n^{(−)} = 428,6 kNm.

**Fig.17: INTERRUPCIÓN Y LONGITUD DE ANCLAJE DE LAS ARMADURAS FLEXIONALES**  
**(Viga 148) [mm]**

El diagrama envolvente de la capacidad de momento de diseño provista φM_n, como puede verse en la Fig.19, indica que la fluencia de las barras longitudinales ocurrirá en las caras de las columnas, como estaba previsto. Es improbable que esto suceda en otra sección, debido a que las curvas envolventes de los corrimientos máximos de tracción de los momentos demandados es muy próxima a la envolvente de φM_n.

La verificación de los casos de cargas gravitatorias puras, debe realizarse como parte del diseño flexional. Las armaduras de flexión requerirán mayor longitud que las previstas anteriormente, cuando la capacidad de las secciones de las vigas sean excedidas por las demandas provocadas por estos casos de cargas. Los casos de cargas gravitatorias considerados son:

A) 1,2D + 1,6L

B) 0,7(1,2D + 1,6L)

El diagrama de los momentos de flexión del caso A) puede redistribuirse (en este ejemplo no se ha realizado), mientras que el diagrama de los momentos de flexión del caso B) es un estado “límite de servicio” y no debe ser redistribuido. Los diagramas de ambos casos, deben ajustarse dentro de los valores de la envolvente de la capacidad de momentos de flexión provistos, es decir:

$$ \phi M_n = \phi A_s f_y (d - d') $$

#### 1.4.7. Armadura Transversal

**[2.2.7., R.II.]**

**[2.2.5.(a), R.II.]** Las zonas de formación potencial de rótulas plásticas están localizadas en las caras de las columnas. Las Figs.20 y 21, muestran para las vigas del nivel 1, 5 y 10, de los pórticos Y4 y X1, respectivamente, las longitudes de estas zonas.

##### 1.4.7.a. Pandeo y confinamiento

**[2.2.7.(a), R.II.]**

Las Figs.23; 24; 25; 26; 27 y 28, muestran la disposición de las barras longitudinales de las vigas, observándose que la separación existente entre las de esquina es mayor de 200 mm. Por ello, es necesario colocar un estribo suplementario de manera que restrinja las barras intermedias. Se indica en estas figuras, la integración de las secciones de armaduras correspondientes a las zonas de formación potencial de rótulas plásticas (“zonas críticas”) de las vigas de los niveles 1; 5 y 10, de los pórticos Y4 y X1.

Para posibilitar que se mantenga una respuesta histerética estable en las zonas críticas de la estructura, debe asegurarse que las barras comprimidas no pandeen en forma prematura. Cuando se imponen severas demandas de ductilidad, el hormigón del recubrimiento se desprende (descascaramiento), por lo que las barras comprimidas sólo deben confiar en el apoyo lateral provisto por las ramas de los estribos. La restricción al pandeo se realiza mediante un codo a 90° de un estribo.

**[2.2.7.(b), R.II.]** La capacidad resistente de una rama de un estribo, para que sea capaz de servir de apoyo lateral a una barra longitudinal comprimida, debe ser mayor que 1/16 del esfuerzo necesario para que la barra o conjunto de barras que se quiere restringir entre en fluencia, y con una separación igual a 6d_b, siendo d_b el diámetro de la barra longitudinal.

El área de la sección de una rama de estribo en la dirección del pandeo potencial de la barra longitudinal, se determina mediante:

$$ A_{te} = \dfrac{\sum A_b}{96}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{d_b} $$

siendo:

Σ A_b: suma de las áreas de las barras longitudinales que se encuentran restringidas por esa rama del estribo.

f_y: tensión de fluencia especificada de la armadura longitudinal, [Mpa]

f_{yt}: tensión de fluencia especificada de la armadura transversal, [Mpa]

s: separación de la armadura transversal según la dirección paralela al eje longitudinal del elemento, [mm]

d_b: diámetro de las barras longitudinales, [mm]

Para la V148 del nivel 1, pórtico Y4, considerando la integración de la armadura longitudinal en la zona de formación potencial de rótulas plásticas (4d_b 20 + 1d_b 16), la armadura transversal consistirá en un estribo perimetral y otro suplementario intermedio, es decir:

**Estribo perimetral**

$$ \sum A_b = A_b (d_b\, 20) = 314{,}2\ mm^2 $$

$$ f_y = f_{yt} = 420\ MPa $$

$$ d_b = 20\ mm $$

s = 6 × 20mm = 120mm

$$ A_{te} = \dfrac{314{,}2\ mm^2}{96}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{120\ mm}{20\ mm} $$

$$ A_{te} = 19{,}6\ mm^2 $$

Se adopta un estribo perimetral 1d_b 6 c/120mm (28,3mm^2)

**Estribo intermedio suplementario**

$$ \sum A_b = \sum (314{,}2 + 0{,}5 \times 201{,}1) mm^2 = 414{,}7\ mm^2 $$

$$ f_y = f_{yt} = 420\ MPa $$

$$ d_b = 16\ mm $$

s = 6 × 16mm = 96mm

$$ A_{te} = \dfrac{414{,}7\ mm^2}{96}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{96\ mm}{16\ mm} $$

$$ A_{te} = 25{,}9\ mm^2 $$

Se adopta como estribo intermedio 1d_b 6 c/96mm (28,3mm^2)

Teniendo en cuenta que la separación está gobernada por el estribo intermedio, se unifica la separación a 96 mm. De este modo, la armadura transversal por confinamiento y pandeo estará integrada por 4 ramas de estribos de 1d_b 6 c/96mm (28,3mm^2). Esta armadura contribuye, además, a la resistencia al esfuerzo de corte de la viga.

![](figuras/fig-p121-1.jpg)

*Descripción de la figura:* envolvente de los momentos de diseño y capacidad provista de las vigas V148 a V153. En todas las caras de columnas, φ M_n^{(+)} = φ M_n^{(−)} = 385,7 kNm y M_c^{(+)} = M_c^{(−)} = 371,3 kNm. Cerca del eje están los diagramas de 1,2 D + 1,6 L (llena) y 0,7 (1,2 D + 1,6 L) (de trazos), con momentos en los apoyos, a ejes, de 49,7 y 40,8 (V148); 45,1 y 50,1 (V149); 121,8 y 119,1 (V150); 119,1 y 121,8 (V151); 50,1 y 45,1 (V152); 40,8 y 49,7 kNm (V153). También están las curvas de «corrimiento máximo».

**Fig. 18: ENVOLVENTE DE MOMENTOS DE FLEXIÓN DE DISEÑO (φM_n)**

**(Vigas Nivel 1, Pórtico Y4)**

![](figuras/fig-p122-1.jpg)

*Descripción de la figura:* ampliación de la figura anterior para la viga V148. En las dos caras de columnas y para los dos signos, φ M_n = 385,7 kNm (1 φ 16 + 4 φ 20) y M_c = 371,3 kNm. En el centro del tramo, φ M_n corresponde a 4 φ 20. La curva de corrimiento máximo es constante hasta d = 750 mm de cada cara. Longitud de anclaje calculada del φ 16: 1608 mm arriba y 1420 mm abajo. Momentos de 1,2 D + 1,6 L a ejes: 49,7 kNm en la columna 3 y 40,8 kNm en la 8 (45,1 kNm del lado de V149).

**Fig. 19: ENVOLVENTE DE MOMENTOS DE FLEXIÓN DE DISEÑO (φM_n)**

**(Viga 148, Pórtico Y4)**

![](figuras/fig-p123-1.jpg)

| Vigas del pórtico Y4 | h_b [mm] | Zona crítica 2 h_b desde la cara de cada columna [mm] |
|---|---|---|
| Nivel 1 (V148, V149, V150) | 800 | 1600 |
| Nivel 5 (V548, V549, V550) | 700 | 1400 |
| Nivel 10 (V1048, V1049, V1050) | 600 | 1200 |

*Descripción de la figura:* elevación de las vigas de medio pórtico Y4 en los niveles 1, 5 y 10, con las zonas críticas en los dos extremos de cada viga.

**Fig.20: LONGITUD DE LAS ZONAS DE FORMACIÓN POTENCIAL DE RÓTULAS PLÁSTICAS [mm] –(Zonas críticas)**  
**(Vigas Pórtico Y4)**

![](figuras/fig-p124-1.jpg)

| Vigas del pórtico X1 | h_b [mm] | Zona crítica 2 h_b desde la cara de cada columna [mm] |
|---|---|---|
| Nivel 1 (V101, V102, V103) | 800 | 1600 |
| Nivel 5 (V501, V502, V503) | 700 | 1400 |
| Nivel 10 (V1001, V1002, V1003) | 600 | 1200 |

*Descripción de la figura:* elevación de las vigas del pórtico X1 en los niveles 1, 5 y 10, con las zonas críticas en los dos extremos de cada viga.

**Fig.21: LONGITUD DE LAS ZONAS DE FORMACIÓN POTENCIAL DE RÓTULAS PLÁSTICAS [mm] –(Zonas críticas)**  
**(Vigas Pórtico X1)**

Las planilla Pc.1, indican en función de la disposición de las barras longitudinales de las vigas del nivel 1, de los pórticos Y4 y X1 (Figs.23 y 26), los valores de las secciones necesarias A_{te}, y su integración A_{te real}. Los correspondientes a las vigas de los niveles 5 y 10, para los pórticos Y4 y X1 pueden consultarse en el Anexo 1.

##### 1.4.7.b. Esfuerzo de corte

Los máximos esfuerzos de corte que se generan en las vigas, provienen del desarrollo de la capacidad de sobrerresistencia en las zonas de formación potencial de rótulas plásticas.

Las deformaciones inelásticas provocadas por el esfuerzo de corte deben evitarse, ya que se asocian con limitadas capacidades de ductilidad, reducciones de resistencia y significativas pérdidas de disipación de energía. De acuerdo con ello, la resistencia nominal al corte debe ser igual o mayor que la demanda de corte obtenida por capacidad, es decir, la que resulta del desarrollo simultáneo de la sobrerresistencia flexional en las dos rótulas plásticas de las vigas. Es este el ejemplo más simple de aplicación de la filosofía del diseño por capacidad, donde las demandas se obtienen de las máximas solicitaciones posibles que se desarrollan en las zonas plastificadas, y no de las combinaciones de los estados de cargas correspondientes.

Cuando las solicitaciones demandadas se obtienen por capacidad, sería innecesariamente conservativo reducir la resistencia nominal de una sección usando factores de reducción de resistencia φ menores que la unidad. Por lo que, cuando las solicitaciones demandadas se obtengan por criterios de capacidad, el factor φ no necesita ser menor que 1.

Para la determinación del esfuerzo de corte de diseño, el factor de reducción de resistencia, será: φ= 1.

Las planillas resumen, que a continuación se presentan, muestran las capacidades de sobrerresistencia M_e^o para cada viga del nivel 1, pertenecientes a los pórticos Y4 y X1 para los estados de cargas considerados.

**ARMADURA TRANSVERSAL DE VIGAS EN ZONAS DE FORMACIÓN POTENCIAL DE RÓTULAS PLÁSTICAS (Vigas Nivel 1 – Pórtico Y4)**

**Planilla Pc.1: Pandeo y confinamiento**

| Viga | b_w [mm] | d [mm] | h_b [mm] | Armadura longitudinal arriba (n.º d_b) | Armadura longitudinal abajo (n.º d_b) | ∑A_b [mm^2] | A_{te} [mm^2] | Estribos: n.º de ramas | Estribos: d_b [mm] | s [mm] | A_{te} real [mm^2] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 400 | 750 | 800 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 414,7 | 25,9 | **4** | **8 y 6** | **96,0** | 28,3 |
| 149 | 400 | 750 | 800 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 414,7 | 25,9 | **4** | **8 y 6** | **96,0** | 28,3 |
| 150 | 400 | 750 | 800 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 414,7 | 25,9 | **4** | **8 y 6** | **96,0** | 28,3 |
| 151 | 400 | 750 | 800 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 414,7 | 25,9 | **4** | **8 y 6** | **96,0** | 28,3 |
| 152 | 400 | 750 | 800 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 414,7 | 25,9 | **4** | **8 y 6** | **96,0** | 28,3 |
| 153 | 400 | 750 | 800 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 414,7 | 25,9 | **4** | **8 y 6** | **96,0** | 28,3 |

**ARMADURA TRANSVERSAL DE VIGAS EN ZONAS DE FORMACIÓN POTENCIAL DE RÓTULAS PLÁSTICAS (Vigas Nivel 1 – Pórtico X1)**

**Planilla Pc.1: Pandeo y confinamiento**

| Viga | b_w [mm] | d [mm] | h_b [mm] | Armadura longitudinal arriba (n.º d_b) | Armadura longitudinal abajo (n.º d_b) | ∑A_b [mm^2] | A_{te} [mm^2] | Estribos: n.º de ramas | Estribos: d_b [mm] | s [mm] | A_{te} real [mm^2] |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | 400 | 750 | 800 | 5 d_b 20 | 5 d_b 20 | 471,2 | 29,5 | **4** | **8** | **120,0** | 50,3 |
| 102 | 400 | 750 | 800 | 5 d_b 20 | 5 d_b 20 | 471,2 | 29,5 | **4** | **8** | **120,0** | 50,3 |
| 103 | 400 | 750 | 800 | 5 d_b 20 | 5 d_b 20 | 471,2 | 29,5 | **4** | **8** | **120,0** | 50,3 |

La Fig.22, muestra la determinación de los esfuerzos de corte de diseño, que se obtienen como resultado de la superposición de una viga simplemente apoyada sometida a los momentos de sobrerresistencia M_e^o en los extremos, caso A); y a otra sometida a la acción de la carga gravitatoria q_w, caso B). Se indican, además, los esfuerzos de corte de diseño para la V148, correspondientes al estado de carga  
1,2D + 0,5L + E_V + E_H.

El esfuerzo de corte V_{Eb}^o a ejes de columnas proveniente de la capacidad de sobrerresistencia de la V148, para el estado de carga mencionado, resulta:

$$ V_{Eb}^o = \dfrac{M_e^{(-)o} + M_e^{(+)o}}{l_e} $$

$$ V_{Eb}^o = \dfrac{720{,}9\ kNm + 929{,}3\ kNm}{4{,}50\ m} $$

$$ V_{Eb}^o = 366{,}7\ kN $$

El esfuerzo de corte V_w a ejes de las columnas proveniente de la acción de las cargas gravitatorias operantes, para la V148, será:

$$ V_w = q_w\, \dfrac{l_e}{2} $$

$$ V_w = 23{,}7\ kNm\, \dfrac{4{,}50\ m}{2} \quad \text{[sic: 23{,}7\ kN/m]} $$

$$ V_w = 53{,}4\ kN $$

Por lo que superponiendo V_{Eb}^o y V_w en cada extremo de la V148, los esfuerzos de corte de diseño resultan:

$$ \text{Apoyo «A»: } V_{Eb}^o - V_w = 366{,}7\ kN - 53{,}4\ kN = 313{,}3\ kN $$

$$ \text{Apoyo «B»: } V_{Eb}^o + V_w = 366{,}7\ kN + 53{,}4\ kN = 420{,}1\ kN $$

**PLANILLAS RESUMEN (Vigas Nivel 1 – Pórtico Y4)**

**Capacidad de sobrerresistencia flexional en rótulas plásticas de vigas: sobrerresistencia flexional de vigas a ejes de columnas [kNm]**

| Viga | 1,2 D + 0,5 L + E_V + E_H: M_e^{(+)o} | 1,2 D + 0,5 L + E_V + E_H: M_e^{(−)o} | 1,2 D + 0,5 L + E_V − E_H: M_e^{(−)o} | 1,2 D + 0,5 L + E_V − E_H: M_e^{(+)o} | 0,9 D − E_V + E_H: M_e^{(+)o} | 0,9 D − E_V + E_H: M_e^{(−)o} | 0,9 D − E_V − E_H: M_e^{(−)o} | 0,9 D − E_V − E_H: M_e^{(+)o} |
|---|---|---|---|---|---|---|---|---|
| 148 | 720,9 | 929,3 | 908,8 | 737,0 | 730,6 | 918,3 | 899,1 | 748,0 |
| 149 | 741,8 | 954,1 | 933,1 | 758,5 | 752,5 | 942,2 | 922,5 | 770,4 |
| 150 | 684,9 | 982,4 | 982,4 | 684,9 | 707,0 | 960,3 | 960,3 | 707,0 |
| 151 | 684,9 | 982,4 | 982,4 | 684,9 | 707,0 | 960,3 | 960,3 | 707,0 |
| 152 | 758,5 | 933,1 | 954,1 | 741,8 | 770,4 | 922,5 | 942,2 | 752,5 |
| 153 | 737,0 | 908,8 | 929,3 | 720,9 | 748,0 | 899,1 | 918,3 | 730,6 |

**Esfuerzos de corte provenientes de la capacidad de sobrerresistencia flexional de vigas y esfuerzos de corte provocados por las cargas gravitatorias, a ejes de columnas**

| Viga | Luz entre ejes [m] | V_{Eb}^o [kN], 1,2 D + 0,5 L + E_V + E_H | V_{Eb}^o [kN], 1,2 D + 0,5 L + E_V − E_H | V_{Eb}^o [kN], 0,9 D − E_V + E_H | V_{Eb}^o [kN], 0,9 D − E_V − E_H | q_w [kN/m], 1,2 D + 0,5 L + E_V | V_w [kN], 1,2 D + 0,5 L + E_V | q_w [kN/m], 0,9 D − E_V | V_w [kN], 0,9 D − E_V |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 4,5 | 366,7 | 365,7 | 366,4 | 366,0 | 23,72 | 53,4 | 9,76 | 22,0 |
| 149 | 4,5 | 376,9 | 375,9 | 376,6 | 376,2 | 23,72 | 53,4 | 9,78 | 22,0 |
| 150 | 6,5 | 256,5 | 256,5 | 256,5 | 256,5 | 28,00 | 91,0 | 11,23 | 36,5 |
| 151 | 6,5 | 256,5 | 256,5 | 256,5 | 256,5 | 28,00 | 91,0 | 11,23 | 36,5 |
| 152 | 4,5 | 375,9 | 376,9 | 376,2 | 376,6 | 23,72 | 53,4 | 9,78 | 22,0 |
| 153 | 4,5 | 365,7 | 366,7 | 366,0 | 366,4 | 23,72 | 53,4 | 9,76 | 22,0 |

**PLANILLAS RESUMEN (Vigas Nivel 1 – Pórtico X1)**

**Capacidad de sobrerresistencia flexional en rótulas plásticas de vigas: sobrerresistencia flexional de vigas a ejes de columnas [kNm]**

| Viga | 1,2 D + 0,5 L + E_V + E_H: M_e^{(+)o} | 1,2 D + 0,5 L + E_V + E_H: M_e^{(−)o} | 1,2 D + 0,5 L + E_V − E_H: M_e^{(−)o} | 1,2 D + 0,5 L + E_V − E_H: M_e^{(+)o} | 0,9 D − E_V + E_H: M_e^{(+)o} | 0,9 D − E_V + E_H: M_e^{(−)o} | 0,9 D − E_V − E_H: M_e^{(−)o} | 0,9 D − E_V − E_H: M_e^{(+)o} |
|---|---|---|---|---|---|---|---|---|
| 101 | 773,9 | 906,2 | 906,2 | 773,9 | 781,0 | 899,1 | 899,1 | 781,0 |
| 102 | 718,2 | 889,3 | 889,3 | 718,2 | 730,2 | 877,3 | 877,3 | 730,2 |
| 103 | 773,9 | 906,2 | 906,2 | 773,9 | 781,0 | 899,1 | 899,1 | 781,0 |

**Esfuerzos de corte provenientes de la capacidad de sobrerresistencia flexional de vigas y esfuerzos de corte provocados por las cargas gravitatorias, a ejes de columnas**

| Viga | Luz entre ejes [m] | V_{Eb}^o [kN], 1,2 D + 0,5 L + E_V + E_H | V_{Eb}^o [kN], 1,2 D + 0,5 L + E_V − E_H | V_{Eb}^o [kN], 0,9 D − E_V + E_H | V_{Eb}^o [kN], 0,9 D − E_V − E_H | q_w [kN/m], 1,2 D + 0,5 L + E_V | V_w [kN], 1,2 D + 0,5 L + E_V | q_w [kN/m], 0,9 D − E_V | V_w [kN], 0,9 D − E_V |
|---|---|---|---|---|---|---|---|---|---|
| 101 | 4,5 | 373,4 | 373,4 | 373,4 | 373,4 | 18,0 | 40,5 | 7,9 | 17,8 |
| 102 | 6,5 | 247,3 | 247,3 | 247,3 | 247,3 | 19,5 | 63,4 | 8,4 | 27,3 |
| 103 | 4,5 | 373,4 | 373,4 | 373,4 | 373,4 | 18,0 | 40,5 | 7,9 | 17,8 |

![](figuras/fig-p131-1.jpg)

*Descripción de la figura:* secuencia para obtener los cortes de diseño, con el sismo desde la izquierda:

- Caso A), momentos de extremo M_e^{(+)o} y M_e^{(−)o}: corte constante V_E^o = (M_e^{(−)o} + M_e^{(+)o})/l_e.
- Caso B), carga gravitatoria: corte V_w = q_w l_e/2, negativo a la izquierda y positivo a la derecha.
- A) + B), diagrama final: V_E^o − V_w en el eje izquierdo y V_E^o + V_w en el derecho.
- Esfuerzos de corte de diseño de la viga 148 (l_e = 4,50 m), entre las columnas 3 y 8: V_E^o = 366,7 kN; V_w = 53,4 kN. A caras de columnas, V^{o(c)} = 322,2 kN y 410,0 kN. A 2 h_b = 1,60 m de las caras, V^{o(2hb)} = 360,2 kN y 372,0 kN.

**Fig.22: DETERMINACIÓN ESFUERZOS DE CORTE DE DISEÑO**

Las tensiones de corte nominales v_n en las zonas de formación potencial de rótulas plásticas (zonas críticas), se obtienen:

$$ v_n^{(A)} = \dfrac{V_{Eb}^o - V_w}{\phi\, b_w\, d} $$

φ= 1

$$ b_w = 400\ mm $$

d = 750mm

$$ v_n^{(A)} = \dfrac{313{,}3\ kN}{1 (400 \times 750) mm^2} \times 1000 $$

$$ v_n^{(A)} = 1{,}04\ MPa $$

$$ v_n^{(B)} = \dfrac{420{,}1\ kN}{1 (400 \times 750) mm^2} \times 1000 $$

$$ v_n^{(B)} = 1{,}40\ MPa $$

Las planillas Ce.1 y Cc.1 muestran para las vigas del nivel 1, pórtico Y4, para los estados de cargas considerados, los esfuerzos de corte de diseño y las tensiones nominales de corte a ejes y caras de columnas, respectivamente. En ellas, se han sombreado las tensiones nominales más desfavorables para cada viga, en correspondencia con las columnas. Los esfuerzos de corte de diseño y las tensiones nominales a 2h_b de las caras de columnas, figuran en la planillas Ch.1 y Ct.1. Para los otros niveles de los pórticos Y4 y X1, consultar Anexo 1.

Los números que siguen a las letras que identifican las planillas indican el nivel al que corresponden las vigas.

En zonas de formación potencial de rótulas plásticas se supone que la contribución del hormigón a la resistencia al corte es nula, debido a que la trabazón de los agregados a través de anchas grietas es inefectiva, por lo que, todo el corte debe absorberse con armadura transversal.

**Planilla Ce.1: Esfuerzos de corte y tensiones nominales «v_n» a ejes de columnas**

| Línea | Estado de carga | Valor | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,2 D + 0,5 L + E_V + E_H → | V^o [kN] | 313,3 | **420,1** | 323,5 | **430,2** | 165,5 | **347,5** | 165,5 | **347,5** | 322,5 | **429,3** | 312,4 | **419,1** |
| 1 | 1,2 D + 0,5 L + E_V + E_H → | v_n [MPa] | 1,04 | **1,40** | 1,08 | **1,43** | 0,55 | **1,16** | 0,55 | **1,16** | 1,08 | **1,43** | 1,04 | **1,40** |
| 2 | 1,2 D + 0,5 L + E_V − E_H ← | V^o [kN] | **419,1** | 312,4 | **429,3** | 322,5 | **347,5** | 165,5 | **347,5** | 165,5 | **430,2** | 323,5 | **420,1** | 313,3 |
| 2 | 1,2 D + 0,5 L + E_V − E_H ← | v_n [MPa] | **1,40** | 1,04 | **1,43** | 1,08 | **1,16** | 0,55 | **1,16** | 0,55 | **1,43** | 1,08 | **1,40** | 1,04 |
| 3 | 0,9 D − E_V + E_H → | V^o [kN] | **344,5** | 388,4 | **354,6** | 398,6 | **220,0** | 293,0 | **220,0** | 293,0 | **354,2** | 398,2 | **344,1** | 388,0 |
| 3 | 0,9 D − E_V + E_H → | v_n [MPa] | **1,15** | 1,29 | **1,18** | 1,33 | **0,73** | 0,98 | **0,73** | 0,98 | **1,18** | 1,33 | **1,15** | 1,29 |
| 4 | 0,9 D − E_V − E_H ← | V^o [kN] | 388,0 | **344,1** | 398,2 | **354,2** | 293,0 | **220,0** | 293,0 | **220,0** | 398,6 | **354,6** | 388,4 | **344,5** |
| 4 | 0,9 D − E_V − E_H ← | v_n [MPa] | 1,29 | **1,15** | 1,33 | **1,18** | 0,98 | **0,73** | 0,98 | **0,73** | 1,33 | **1,18** | 1,29 | **1,15** |

Dimensiones: b_w = 400 mm; d = 750 mm; h_b = 800 mm. En negrita, los valores sombreados en el original (los más desfavorables para cada viga).

**Planilla Cc.1: Esfuerzos de corte y tensiones nominales «v_n» a caras de columnas**

| Línea | Estado de carga | Valor | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,2 D + 0,5 L + E_V + E_H → | V^o [kN] | 322,2 | **410,0** | 333,6 | **419,0** | 178,8 | **334,2** | 178,8 | **334,2** | 333,8 | **419,2** | 322,4 | **410,2** |
| 1 | 1,2 D + 0,5 L + E_V + E_H → | v_n [MPa] | 1,07 | **1,37** | 1,11 | **1,40** | 0,60 | **1,11** | 0,60 | **1,11** | 1,11 | **1,40** | 1,07 | **1,37** |
| 2 | 1,2 D + 0,5 L + E_V − E_H ← | V^o [kN] | **410,2** | 322,4 | **419,2** | 333,8 | **334,2** | 178,8 | **334,2** | 178,8 | **419,0** | 333,6 | **410,0** | 322,2 |
| 2 | 1,2 D + 0,5 L + E_V − E_H ← | v_n [MPa] | **1,37** | 1,07 | **1,40** | 1,11 | **1,11** | 0,60 | **1,11** | 0,60 | **1,40** | 1,11 | **1,37** | 1,07 |
| 3 | 0,9 D − E_V + E_H → | V^o [kN] | **348,1** | 384,2 | **358,8** | 394,0 | **225,3** | 287,7 | **225,3** | 287,7 | **358,8** | 394,0 | **348,2** | 384,3 |
| 3 | 0,9 D − E_V + E_H → | v_n [MPa] | **1,16** | 1,28 | **1,20** | 1,31 | **0,75** | 0,96 | **0,75** | 0,96 | **1,20** | 1,31 | **1,16** | 1,28 |
| 4 | 0,9 D − E_V − E_H ← | V^o [kN] | 384,3 | **348,2** | 394,0 | **358,8** | 287,7 | **225,3** | 287,7 | **225,3** | 394,0 | **358,8** | 384,2 | **348,1** |
| 4 | 0,9 D − E_V − E_H ← | v_n [MPa] | 1,28 | **1,16** | 1,31 | **1,20** | 0,96 | **0,75** | 0,96 | **0,75** | 1,31 | **1,20** | 1,28 | **1,16** |

Dimensiones: b_w = 400 mm; d = 750 mm; h_b = 800 mm. En negrita, los valores sombreados en el original (los más desfavorables para cada viga).

**Planilla Ch.1: Esfuerzos de corte y tensiones nominales «v_n» a 2h_b de la cara de las columnas**

| Línea | Estado de carga | Valor | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,2 D + 0,5 L + E_V + E_H → | V^o [kN] | 360,2 | **372,0** | 371,5 | **381,0** | 223,6 | **289,4** | 223,6 | **289,4** | 371,8 | **381,3** | 360,4 | **372,3** |
| 1 | 1,2 D + 0,5 L + E_V + E_H → | v_n [MPa] | 1,20 | **1,24** | 1,24 | **1,27** | 0,75 | **0,96** | 0,75 | **0,96** | 1,24 | **1,27** | 1,20 | **1,24** |
| 2 | 1,2 D + 0,5 L + E_V − E_H ← | V^o [kN] | **372,3** | 360,4 | **381,2** | 371,8 | **289,4** | 223,6 | **289,4** | 223,6 | **381,0** | 371,5 | **372,0** | 360,2 |
| 2 | 1,2 D + 0,5 L + E_V − E_H ← | v_n [MPa] | **1,24** | 1,20 | **1,27** | 1,24 | **0,96** | 0,75 | **0,96** | 0,75 | **1,27** | 1,24 | **1,24** | 1,20 |
| 3 | 0,9 D − E_V + E_H → | V^o [kN] | **363,7** | 368,6 | **374,4** | 378,3 | **243,3** | 269,7 | **243,3** | 269,7 | **374,5** | 378,4 | **363,8** | 368,7 |
| 3 | 0,9 D − E_V + E_H → | v_n [MPa] | **1,21** | 1,23 | **1,25** | 1,26 | **0,81** | 0,90 | **0,81** | 0,90 | **1,25** | 1,26 | **1,21** | 1,23 |
| 4 | 0,9 D − E_V − E_H ← | V^o [kN] | 368,7 | **363,8** | 378,4 | **374,5** | 269,7 | **243,3** | 269,7 | **243,3** | 378,3 | **374,4** | 368,6 | **363,7** |
| 4 | 0,9 D − E_V − E_H ← | v_n [MPa] | 1,23 | **1,21** | 1,26 | **1,25** | 0,90 | **0,81** | 0,90 | **0,81** | 1,26 | **1,25** | 1,23 | **1,21** |

Dimensiones: b_w = 400 mm; d = 750 mm; h_b = 800 mm. En negrita, los valores sombreados en el original (los más desfavorables para cada viga).

**Planilla Ct.1: Esfuerzos de corte y tensiones nominales totales «v_n» a 2h_b de la cara de las columnas**

| Línea | Ítem | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | V^o → [kN] | 363,7 | 372,0 | 374,4 | 381,0 | 243,3 | 289,4 | 243,3 | 289,4 | 374,5 | 381,3 | 363,8 | 372,3 |
| 2 | v_n → [MPa] | 1,21 | 1,24 | 1,25 | 1,27 | 0,81 | 0,96 | 0,81 | 0,96 | 1,25 | 1,27 | 1,21 | 1,24 |
| 3 | V^o ← [kN] | 372,3 | 363,8 | 381,2 | 374,5 | 289,4 | 243,3 | 289,4 | 243,3 | 381,0 | 374,4 | 372,0 | 363,7 |
| 4 | v_n ← [MPa] | 1,24 | 1,21 | 1,27 | 1,25 | 0,96 | 0,81 | 0,96 | 0,81 | 1,27 | 1,25 | 1,24 | 1,21 |
| 5 | ρ_w | 0,00486 | 0,00486 | 0,00486 | 0,00486 | 0,00486 | 0,00486 | 0,00486 | 0,00486 | 0,00486 | 0,00486 | 0,00486 | 0,00486 |
| 6 | v_c [MPa] | 0,59 | 0,59 | 0,59 | 0,59 | 0,59 | 0,59 | 0,59 | 0,59 | 0,59 | 0,59 | 0,59 | 0,59 |
| 7 | (v_n − v_c) → [MPa] | 0,62 | 0,65 | 0,65 | 0,68 | 0,22 | 0,37 | 0,22 | 0,37 | 0,66 | 0,68 | 0,62 | 0,65 |
| 8 | (v_n − v_c) ← [MPa] | 0,65 | 0,62 | 0,68 | 0,66 | 0,37 | 0,22 | 0,37 | 0,22 | 0,68 | 0,65 | 0,65 | 0,62 |

Las líneas 5 y 6 tienen un solo valor por viga. Dimensiones: b_w = 400 mm; d = 750 mm; h_b = 800 mm.

Cuando la tensión nominal de corte exceda $0{,}25 (2 + r) \sqrt{f'_c}$, deberá proveerse armadura de corte diagonal en el alma de la viga, en una o ambas direcciones para resistir una fracción del esfuerzo de corte. Esta armadura intenta evitar una falla de corte por deslizamiento.

En la planilla Cx.1, se muestran los valores de V^o y v_n a las caras de columnas (sección prevista para la formación de las rótulas plásticas) que resultaron más desfavorables para cada dirección de la acción sísmica. En ella, se observa que los valores de las líneas 2 y 4, resultan menores que los obtenidos en la línea 6, es decir que no se necesita armadura de corte diagonal. Por otro lado, puede verificarse que las tensiones nominales en todos los casos son menores que los valores de las líneas 7 y 8. Para las vigas de los otros niveles, consultar Anexo 1.

En las zonas comprendidas entre las críticas, para la V148, es necesario considerar la contribución del hormigón a la resistencia al corte, es decir:

$$ v_c = (0{,}07 + 10 \rho_w) \sqrt{f'_c} \leq 0{,}20 \sqrt{f'_c} $$

donde:

$$ \rho_w = \dfrac{A_s}{b_w\, d} $$

$$ A_s = 4 \times 314{,}2\ mm^2 $$

$$ b_w = 400\ mm $$

d = 750mm

$$ \rho_w = \dfrac{4 \times 314{,}2\ mm^2}{(400 \times 750) mm^2} $$

$$ \rho_w = 0{,}004188 $$

por lo tanto:

$$ v_c = (0{,}07 + 10 \times 0{,}004188) \sqrt{25}\ MPa $$

$$ v_c = 0{,}56\ MPa $$

**Planilla Cx.1: Verificación de armaduras en «X» en zonas de formación potencial de rótulas plásticas**

| Línea | Ítem | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | V^o → [kN] | 348,1 | 410,0 | 358,8 | 419,0 | 225,3 | 334,2 | 225,3 | 334,2 | 358,8 | 419,2 | 348,2 | 410,2 |
| 2 | v_n → [MPa] | 1,16 | 1,37 | 1,20 | 1,40 | 0,75 | 1,11 | 0,75 | 1,11 | 1,20 | 1,40 | 1,16 | 1,37 |
| 3 | V^o ← [kN] | 410,2 | 348,2 | 419,2 | 358,8 | 334,2 | 225,3 | 334,2 | 225,3 | 419,0 | 358,8 | 410,0 | 348,1 |
| 4 | v_n ← [MPa] | 1,37 | 1,16 | 1,40 | 1,20 | 1,11 | 0,75 | 1,11 | 0,75 | 1,40 | 1,20 | 1,37 | 1,16 |
| 5 | r | −0,85 | −0,85 | −0,86 | −0,86 | −0,67 | −0,67 | −0,67 | −0,67 | −0,86 | −0,86 | −0,85 | −0,85 |
| 6 | 0,25 (2 + r) √f'_c [MPa] | 1,44 | 1,44 | 1,43 | 1,43 | 1,66 | 1,66 | 1,66 | 1,66 | 1,43 | 1,43 | 1,44 | 1,44 |
| 7 | 0,16 f'_c [MPa] | 4,00 | 4,00 | 4,00 | 4,00 | 4,00 | 4,00 | 4,00 | 4,00 | 4,00 | 4,00 | 4,00 | 4,00 |
| 8 | 0,85 √f'_c [MPa] | 4,25 | 4,25 | 4,25 | 4,25 | 4,25 | 4,25 | 4,25 | 4,25 | 4,25 | 4,25 | 4,25 | 4,25 |

Las líneas 7 y 8 tienen un solo valor por viga. Dimensiones: b_w = 400 mm; d = 750 mm; h_b = 800 mm.

La planilla Ct.1, muestra los valores de (v_n − v_c) para cada dirección de la acción sísmica, y para cada viga del nivel 1.  
El cálculo de las armaduras transversales correspondientes a las zonas de formación potencial de rótulas plásticas, resulta:

$$ A_v = \dfrac{v_n b_w s}{f_{yt}} $$

$$ A_v = \dfrac{1{,}37\ MPa \times 400\ mm \times 96\ mm}{420\ MPa} $$

$$ A_v = 125{,}3\ mm^2 $$

Se adopta como estribo perimetral 1d_b 8 (100,6mm^2), y como estribo suplementario intermedio 1d_b 6 (56,6mm^2). Es decir que la armadura transversal para absorber el esfuerzo de corte resulta estar integrada por 2 estribos de 2 ramas cada uno, siendo la separación adoptada 96 mm, siendo la sección real igual a 157,1 mm^2.

$$ [\text{Estribo adoptado: } (1 d_b 8 + 1 d_b 6)\ \text{c}/96\ mm] $$

Se observa que la sección de estribos para absorber corte resulta mayor que la obtenida por confinamiento y pandeo, aunque la separación de los mismos está gobernada por estos últimos

Para las zonas comprendidas entre las críticas (zonas normales), y asumiendo una separación igual al doble de la empleada en la zona crítica (192mm), se obtiene:

$$ A_v = \dfrac{(v_n - v_c) b_w s}{f_{yt}} $$

$$ A_v = \dfrac{(1{,}24 - 0{,}59) MPa \times 400\ mm \times 192\ mm}{420\ MPa} $$

$$ A_v = 118{,}9\ mm^2 $$

$$ [\text{Estribo adoptado: } (1 d_b 8 + 1 d_b 6)\ \text{c}/192\ mm] $$

La planilla Ec.1, muestra para las vigas del nivel 1, pórtico Y4, las secciones necesarias A_v y A_{v real} de armadura transversal (estribos), para las zonas de formación potencial de rótulas plásticas (zonas críticas) y para las comprendidas entre ellas (zonas normales). Para las vigas de los otros niveles de los pórticos Y4 y X1, consultar Anexo 1.

**ARMADURA TRANSVERSAL DE VIGAS EN ZONAS DE FORMACIÓN POTENCIAL DE RÓTULAS PLÁSTICAS Y ZONAS NORMALES (Vigas Nivel 1 – Pórtico Y4)**

**Planilla Ec.1: Esfuerzo de corte**

*Estribos en zonas de formación potencial de rótulas plásticas*

| Viga | b_w [mm] | d [mm] | h_b [mm] | v_n [MPa] | A_v [mm^2] | N.º de ramas | d_b [mm] | s [mm] | A_v real [mm^2] |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 400 | 750 | 800 | 1,37 | 125,3 | 4 | 8 y 6 | 96,0 | 157,1 |
| 149 | 400 | 750 | 800 | 1,40 | 128,0 | 4 | 8 y 6 | 96,0 | 157,1 |
| 150 | 400 | 750 | 800 | 1,11 | 101,5 | 4 | 8 y 6 | 96,0 | 157,1 |
| 151 | 400 | 750 | 800 | 1,11 | 101,5 | 4 | 8 y 6 | 96,0 | 157,1 |
| 152 | 400 | 750 | 800 | 1,40 | 128,0 | 4 | 8 y 6 | 96,0 | 157,1 |
| 153 | 400 | 750 | 800 | 1,37 | 125,3 | 4 | 8 y 6 | 96,0 | 157,1 |

*Estribos en zonas normales (longitud > 2 h_b de la cara de la columna)*

| Viga | (v_n − v_c) [MPa] | A_v [mm^2] | N.º de ramas | d_b [mm] | s [mm] | A_v real [mm^2] |
|---|---|---|---|---|---|---|
| 148 | 0,65 | 118,9 | 4 | 8 y 6 | 192,0 | 157,1 |
| 149 | 0,68 | 124,3 | 4 | 8 y 6 | 192,0 | 157,1 |
| 150 | 0,37 | 67,7 | 4 | 8 y 6 | 192,0 | 157,1 |
| 151 | 0,37 | 67,7 | 4 | 8 y 6 | 192,0 | 157,1 |
| 152 | 0,68 | 124,3 | 4 | 8 y 6 | 192,0 | 157,1 |
| 153 | 0,65 | 118,9 | 4 | 8 y 6 | 192,0 | 157,1 |

![](figuras/fig-p139-1.jpg)

| Zona | Sección [mm] | Armadura arriba | Armadura abajo | Estribos | Barras laterales |
|---|---|---|---|---|---|
| Zona crítica (sección 1-1), 1600 mm desde la cara de cada columna | 400 × 800 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | d_b 8 c/95 mm + d_b 6 c/95 mm | d_b 10 (constructivas) |
| Zona normal (sección 2-2) | 400 × 800 | 4 d_b 20 | 4 d_b 20 | d_b 8 c/190 mm + d_b 6 c/190 mm | d_b 10 (constructivas) |

*Descripción de la figura:* elevación de las vigas V148, V149 y V150 (el pórtico es simétrico respecto de la columna 20), con las zonas críticas y los cortes 1-1 y 2-2. El d_b 16 se interrumpe a d + l_d de la cara de la columna: 1600 mm arriba y 1400 mm abajo.

**Fig.23: DETALLE DE ARMADO DE VIGAS (Vigas Nivel 1 - Pórtico Y4); [mm]**

![](figuras/fig-p140-1.jpg)

| Zona | Sección [mm] | Armadura arriba | Armadura abajo | Estribos | Barras laterales |
|---|---|---|---|---|---|
| Zona crítica (sección 1-1), 1400 mm desde la cara de cada columna | 350 × 700 | 4 d_b 20 + 1 d_b 16 [sic] | 4 d_b 20 + 1 d_b 16 [sic] | d_b 8 c/95 mm + d_b 6 c/95 mm | d_b 10 (constructivas) |
| Zona normal (sección 2-2) | 350 × 700 | 4 d_b 16 | 4 d_b 16 | d_b 8 c/190 mm + d_b 6 c/190 mm | d_b 10 (constructivas) |

*Descripción de la figura:* elevación de las vigas V548, V549 y V550 (el pórtico es simétrico respecto de la columna 20), con las zonas críticas y los cortes 1-1 y 2-2. La quinta barra se interrumpe a d + l_d de la cara de la columna: 1500 mm arriba y 1300 mm abajo.

*Nota de transcripción:* en la sección 1-1, la Planilla N1 (nudos) y las planillas de estas vigas en el anexo del original dan 5 d_b 16 (1005 mm²) arriba y abajo, que coincide con los 4 d_b 16 de la sección 2-2.

**Fig.24: DETALLE DE ARMADO DE VIGAS (Vigas Nivel 5 - Pórtico Y4); [mm]**

![](figuras/fig-p141-1.jpg)

| Zona | Sección [mm] | Armadura arriba | Armadura abajo | Estribos | Barras laterales |
|---|---|---|---|---|---|
| Zona crítica (sección 1-1), 1200 mm desde la cara de cada columna | 300 × 600 | 2 d_b 16 + 1 d_b 12 | 2 d_b 16 + 1 d_b 12 | d_b 6 c/70 mm (perimetral y gancho intermedio) | d_b 10 (constructivas) |
| Zona normal (sección 2-2) | 300 × 600 | 2 d_b 16 + 1 d_b 12 | 2 d_b 16 + 1 d_b 12 | d_b 6 c/140 mm (perimetral y gancho intermedio) | d_b 10 (constructivas) |

*Descripción de la figura:* elevación de las vigas V1048, V1049 y V1050 (el pórtico es simétrico respecto de la columna 20), con las zonas críticas y los cortes 1-1 y 2-2. Todas las barras longitudinales son corridas.

**Fig.25: DETALLE DE ARMADO DE VIGAS (Vigas Nivel 10 - Pórtico Y4); [mm]**

![](figuras/fig-p142-1.jpg)

| Zona | Sección [mm] | Armadura arriba | Armadura abajo | Estribos | Barras laterales |
|---|---|---|---|---|---|
| Zona crítica (sección 1-1), 1600 mm desde la cara de cada columna | 400 × 800 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 2 d_b 8 c/95 mm | d_b 10 (constructivas) |
| Zona normal (sección 2-2) | 400 × 800 | 4 d_b 20 | 4 d_b 20 | 2 d_b 8 c/190 mm | d_b 10 (constructivas) |

*Descripción de la figura:* elevación de las vigas V101, V102 y V103, con las zonas críticas y los cortes 1-1 y 2-2. Las barras se dibujan corridas.

*Nota de transcripción:* la Planilla Pc.1 del pórtico X1 indica, para estas vigas, 5 d_b 20 arriba y abajo y estribos cada 120 mm.

**Fig.26: DETALLE DE ARMADO DE VIGAS (Vigas Nivel 1 - Pórtico X1); [mm]**

![](figuras/fig-p143-1.jpg)

| Zona | Sección [mm] | Armadura arriba | Armadura abajo | Estribos | Barras laterales |
|---|---|---|---|---|---|
| Zona crítica (sección 1-1), 1400 mm desde la cara de cada columna | 350 × 700 | 4 d_b 20 | 4 d_b 20 | d_b 8 c/95 mm + d_b 6 c/95 mm | d_b 10 (constructivas) |
| Zona normal (sección 2-2) | 350 × 700 | 4 d_b 20 | 4 d_b 20 | d_b 8 c/190 mm + d_b 6 c/190 mm | d_b 10 (constructivas) |

*Descripción de la figura:* elevación de las vigas V501, V502 y V503, con las zonas críticas y los cortes 1-1 y 2-2. Todas las barras longitudinales son corridas.

**Fig.27: DETALLE DE ARMADO DE VIGAS (Vigas Nivel 5 - Pórtico X1); [mm]**

![](figuras/fig-p144-1.jpg)

| Zona | Sección [mm] | Armadura arriba | Armadura abajo | Estribos | Barras laterales |
|---|---|---|---|---|---|
| Zona crítica (sección 1-1), 1200 mm desde la cara de cada columna | 300 × 600 | 2 d_b 16 + 1 d_b 12 | 2 d_b 16 + 1 d_b 12 | d_b 6 c/70 mm (perimetral y gancho intermedio) | d_b 10 (constructivas) |
| Zona normal (sección 2-2) | 300 × 600 | 2 d_b 16 + 1 d_b 12 | 2 d_b 16 + 1 d_b 12 | d_b 6 c/140 mm (perimetral y gancho intermedio) | d_b 10 (constructivas) |

*Descripción de la figura:* elevación de las vigas V1001, V1002 y V1003, con las zonas críticas y los cortes 1-1 y 2-2. Todas las barras longitudinales son corridas.

**Fig.28: DETALLE DE ARMADO DE VIGAS (Vigas Nivel 10 - Pórtico X1); [mm]**
