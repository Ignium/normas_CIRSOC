# 1.5.5.a y 1.5.6. Columnas: resistencia al corte y empalmes

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas 191–226.*

##### 1.5.5.a. Resistencia al corte

**[2.3.11., R.II.]**

##### 1.5.5.a.1. Contribución del hormigón a la resistencia al corte.

**[2.3.11.1., R.II.]**

En las zonas de formación potencial de rótulas plásticas, cuando el esfuerzo axial de compresión es pequeño, esto es, cuando P_u / A_gf'_c < 0,10 el valor de v_c debe tomarse igual a cero como en el caso de vigas sin carga axial. Para esfuerzos de compresión mayores, la expresión:

$$ v_c = 4 v_b \sqrt{\dfrac{P_u}{A_g f'_c} - 0{,}10} \qquad (2.3\text{-}24) $$

da un incremento gradual de la contribución del hormigón a medida que aumenta el esfuerzo de compresión. Como para el caso de vigas, el valor de v_b resulta para cada columna:

$$ v_b = (0{,}07 + 10 \rho_w) \sqrt{f'_c}\;;\qquad f'_c = 25\ MPa $$

Para evaluar la cuantía de la armadura longitudinal traccionada en secciones de columnas, se considera un valor aproximadamente igual al 40% de la cuantía total, es decir, ρ_w ≅ 0,40ρ_t.

**Columna C3 (sección base)**

$$ \rho_w = 0{,}0065 \Rightarrow v_b = (0{,}07 + 10 \times 0{,}0065) \times \sqrt{25} = 0{,}68 $$

**Columna C3 (sección capitel)**

$$ \rho_w = 0{,}0065 \Rightarrow v_b = (0{,}07 + 10 \times 0{,}0065) \times \sqrt{25} = 0{,}68 $$

**Columna C403 (sección capitel)**

$$ \rho_w = 0{,}0064 \Rightarrow v_b = (0{,}07 + 10 \times 0{,}0064) \times \sqrt{25} = 0{,}67 $$

**Columna C903 (sección capitel)**

$$ \rho_w = 0{,}0078 \Rightarrow v_b = (0{,}07 + 10 \times 0{,}0078) \times \sqrt{25} = 0{,}74 $$

Cuando se compute v_c y P_u, es necesario asegurar que correspondan a la mismas combinaciones de estados de carga. En la expresión anterior, P_u deberá ser el valor mínimo coexistente con el esfuerzo de corte actuante.

##### 1.5.5.a.2. Diseño armadura transversal de corte en zona crítica Columna C 3 (sección capitel)

**[2.3.11.1.(a)., R.II.]**

Para el estado de carga 0,9D − E_V + E_H (estado más desfavorable), correspondiente a la dirección X, el valor de v_c coexistente con  
P_{u mín} = −1828,9 KN, resulta de la expresión (2.3-24):

$$ v_c = 4 v_b \sqrt{\dfrac{P_{u\,mín}}{A_g f'_c} - 0{,}10}\;;\qquad \dfrac{P_{u\,mín}}{A_g f'_c} = -0{,}13 < 0{,}10 \Rightarrow v_c = 0\ MPa $$

siendo:

$$ v_b = 0{,}68\ MPa\;;\quad A_g = (750 \times 750) mm^2 = 562500\ mm^2;\quad f'_c = 25\ MPa $$

por lo tanto el valor de v_c resulta:

$$ v_c = 4 \times 0{,}68\ MPa \sqrt{\dfrac{-1828{,}9\ KN}{562500 \times 25} \times 1000 - 0{,}10} $$

$$ v_c = 0\ MPa $$

El valor de la tensión nominal de corte v_n, siendo V_{u máx} = 859,8KN el esfuerzo de corte de diseño para ese estado de carga (Planilla 1C, página 157), se obtiene:

$$ v_n = \dfrac{V_{u\,máx}}{\phi\, b_c\, 0{,}8 h_c} $$

donde:

$$ \phi = 1\;;\quad b_c = 750\ mm\;;\quad h_c = 750\ mm $$

por lo que v_n resulta:

$$ v_n = \dfrac{859{,}8\ KN}{1 \times 750\ mm \times 0{,}8 \times 750\ mm} \times 10^3 $$

v_n = 1,91MPa

La armadura transversal resultante de corte se obtiene mediante:

$$ A_v = \dfrac{(v_n - v_c)\, b_c\, s_h}{f_{yt}} $$

donde:

$$ f_{yt} = f_y = 420\ MPa $$

Para una separación de estribos s_h = 100mm, resulta:

$$ A_v = \dfrac{(1{,}91 - 0) MPa \times 750\ mm \times 100\ mm}{420\ MPa} $$

$$ A_v = 341\ mm^2 $$

La integración de la armadura transversal (estribos) se adopta:

$$ \text{Estribos: 4 ramas } d_b\, 10 + \text{1 rama } d_b\, 8 \; (A_{v\,real} = 366\ mm^2) $$

Se establecen separaciones máximas de estribos para asegurar que los planos potenciales de falla por tracción diagonal estén cruzados por suficientes conjuntos de estribos.

**[2.3.11.2.1., R.II.]** La separación máxima de estribos debe cumplir con:

$$ \dfrac{P_u}{A_g f'_c} < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 0{,}50 b_c \text{ ó } 600\ mm \\ \text{(b)}\; (v_n - v_c) > 0{,}07 f'_c :\; 0{,}25\, b_c \text{ ó } 300\ mm \end{cases} $$

$$ \text{(a)}\quad s_h = 0{,}50 \times 750\ mm = 375\ mm $$

(b) (1,91 − 0)MPa > 0,07 × 25MPa = 1,75MPa ⇒ s_h = 0,25 × 750mm = 188mm

$$ \dfrac{P_u}{A_g f'_c} = -0{,}13 < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 375\ mm \\ \text{(b)}\; 188\ mm \end{cases} $$

Por lo tanto, la máxima separación permitida por el Reglamento es s_h ≤ 188mm.

Por otro lado, se verifica que:

$$ v_n < 0{,}16\, f'_c \quad\text{ó}\quad 0{,}85 \sqrt{f'_c} $$

v_n = 1,91MPa < 0,16 × 25MPa = 4,0MPa

$$ v_n = 1{,}91\ MPa < 0{,}85 \times \sqrt{25} = 4{,}25\ MPa $$

Las limitaciones de la tensión nominal de corte son las mismas que para vigas. Por otro lado, los requerimientos de confinamiento pueden ser mayores que los de corte.

**[2.3.7., R.II.]** La separación máxima permitida por confinamiento en zonas críticas debe ser:

$$ s_h < 6 d_b \quad\text{ó}\quad s_h < \dfrac{1}{4}\, (h_c \text{ ó } b_c) $$

Teniendo en cuenta que el diámetro de la armaduras longitudinales de la columna es d_b = 25mm ⇒ s_h < 6 × 25mm = 150mm.

Por otro lado, siendo $h_c = b_c = 750$ mm $\Rightarrow s_h < \dfrac{1}{4} \times 750$ mm = 188 mm

La separación adoptada s_h = 100mm verifica todas las condiciones.

##### 1.5.5.a.3. Diseño armadura transversal de corte en zona normal Columna C 3 (sección capitel)

**[2.3.11.1.(b)., R.II.]**

La contribución del hormigón a la resistencia al corte en zonas normales, viene dada por las expresiones (2.3-25) y (2.3-26). Esta contribución aumenta cuando existe compresión axial y disminuye en presencia de tracción axial. El segundo término de la expresión (2.3-26) es siempre negativo.

**[2.3.11.1.(b)(i)., R.II.]** Columnas con compresión axial:

$$ v_c = \left[ 1 + \dfrac{3 P_{u\,máx}}{A_g f'_c} \right] v_b \qquad (2.3\text{-}25) $$

**[2.3.11.1.(b)(ii)., R.II.]** Columnas con tracción axial; P_u con signo negativo:

$$ v_c = \left[ 1 + \dfrac{12 P_{u\,mín}}{A_g f'_c} \right] v_b \qquad (2.3\text{-}26) $$

Para la columna C_3, estado de carga 0,9D − E_V + E_H (estado más desfavorable), correspondiente a la dirección X, el valor de v_c coexistente con P_{u mín} = −1828,9KN, resulta de la expresión (2.3-26):

$$ v_c = \left[ 1 + \dfrac{12 P_{u\,mín}}{A_g f'_c} \right] v_b\;;\qquad \dfrac{P_{u\,mín}}{A_g f'_c} = -0{,}13 < 0{,}10 $$

siendo:

$$ v_b = 0{,}68\ MPa\;;\quad A_g = (750 \times 750) mm^2 = 562500\ mm^2;\quad f'_c = 25\ MPa $$

por lo tanto el valor de v_c resulta:

$$ v_c = \left[ 1 + \dfrac{12 \times (-1828{,}9\ kN)}{562500\ mm^2 \times 25\ MPa} \times 10^3 \right] \times 0{,}68\ MPa $$

$$ v_c = -0{,}38\ MPa \Rightarrow v_c = 0 $$

Esto indica que no se puede efectuar ninguna reducción de la sección de armadura transversal (estribos) en la zona normal. Es decir, que la sección de armadura transversal correspondiente a la zona crítica debe extenderse en toda la altura de la columna C_3.

El detalle de armado de la columna C_3 puede verse en la Fig.35.

![](figuras/fig-p196-1.jpg)

Sección: 750 × 750 mm. Armadura longitudinal en todas las secciones: 20 d_b 25, 6 por cara (A_{st} = 9820,0 mm^2; ρ_t = 0,0175).

| Sección | Armadura transversal (en cada dirección) | A_v [mm^2] | Área de estribos [mm^2/m] |
|---|---|---|---|
| 1-1 y 2-2 (nudo y zona crítica del capitel) | (4 d_b 10 + 1 d_b 8) c/100 mm | 366,0 | 3660,0 |
| 3-3 (zona normal) | (4 d_b 12 + 1 d_b 8) c/100 mm | 502,0 | 5020,0 |
| 4-4 y 5-5 (zona crítica de la base y nudo inferior) | (4 d_b 12 + 1 d_b 8) c/100 mm | 502,0 | 5020,0 |

*Descripción de la figura:* elevación de la columna C3 entre los niveles 0 y 1, con las vigas V102 y V103 arriba y V2 y V3 abajo, zonas críticas l_p = 1500 mm en los dos extremos y los cinco cortes. La armadura transversal de cada sección se compone de un estribo perimetral, un estribo interior rectangular en cada dirección y uno octogonal, el de d_b 8.

**Fig. 35: DETALLE DE ARMADO COLUMNA 3 (Nivel 1 –Pórticos X1 –Y4) [mm]**

##### 1.5.5.a.4. Diseño armadura transversal de corte en zona crítica Columna C 403 (sección capitel)

**[2.3.11.1.(a)., R.II.]**

Para el estado de carga 1,2D + 0,5L + E_v + E_H (estado más desfavorable), correspondiente a la dirección X, el valor de v_c coexistente con  
P_{u mín} = 12,1KN, resulta de la expresión (2.3-24):

$$ v_c = 4 v_b \sqrt{\dfrac{P_{u\,mín}}{A_g f'_c} - 0{,}10}\;;\qquad \dfrac{P_{u\,mín}}{A_g f'_c} = 0{,}001 < 0{,}10 \Rightarrow v_c = 0\ MPa $$

siendo:

$$ v_b = 0{,}67\ MPa\;;\quad A_g = (700 \times 700) mm^2 = 490000\ mm^2;\quad f'_c = 25\ MPa $$

por lo tanto el valor de v_c resulta:

$$ v_c = 4 \times 0{,}67\ MPa \sqrt{\dfrac{12{,}1\ KN}{490000 \times 25} \times 1000 - 0{,}10} $$

$$ v_c = 0\ MPa $$

El valor de la tensión nominal de corte v_n, siendo V_{u máx} = 850,0KN

(Planilla 2C, página 158), el esfuerzo de corte de diseño para ese estado de carga, se obtiene:

$$ v_n = \dfrac{V_{u\,máx}}{\phi\, b_c\, 0{,}8 h_c} $$

donde:

$$ \phi = 1\;;\quad b_c = 700\ mm\;;\quad h_c = 700\ mm $$

por lo que v_n resulta:

$$ v_n = \dfrac{850{,}0\ KN}{1 \times 700\ mm \times 0{,}8 \times 700\ mm} \times 10^3 $$

v_n = 2,17MPa

La armadura transversal resultante de corte se obtiene mediante:

$$ A_v = \dfrac{(v_n - v_c)\, b_c\, s_h}{f_{yt}} $$

donde:

$$ f_{yt} = f_y = 420\ MPa $$

Para una separación de estribos s_h = 100mm, resulta:

$$ A_v = \dfrac{(2{,}17 - 0) MPa \times 700\ mm \times 100\ mm}{420\ MPa} $$

$$ A_v = 361\ mm^2 $$

La integración de la armadura transversal (estribos) se adopta:

$$ \text{Estribos: 4 ramas } d_b\, 10 + \text{1 rama } d_b\, 8 \; (A_{v\,real} = 366\ mm^2) $$

**[2.3.11.2.1., R.II.]** La separación máxima de estribos debe cumplir con:

$$ \dfrac{P_u}{A_g f'_c} < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 0{,}50 b_c \text{ ó } 600\ mm \\ \text{(b)}\; (v_n - v_c) > 0{,}07 f'_c :\; 0{,}25\, b_c \text{ ó } 300\ mm \end{cases} $$

$$ \text{(a)}\quad s_h = 0{,}50 \times 700\ mm = 350\ mm $$

(b) (2,17 − 0) MPa > 0,07 × 25MPa = 1,75MPa ⇒ s_h = 0,25 × 700mm = 175mm

$$ \dfrac{P_u}{A_g f'_c} = 0{,}001 < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 350\ mm \\ \text{(b)}\; 175\ mm \end{cases} $$

Por lo tanto, la máxima separación permitida por el Reglamento es s_h ≤ 175mm.

**[2.2.8.3.2., R.II.]** Por otro lado, se verifica que:

$$ v_n < 0{,}16\, f'_c \quad\text{ó}\quad 0{,}85 \sqrt{f'_c} $$

v_n = 2,17MPa < 0,16 × 25MPa = 4,0MPa

$$ v_n = 2{,}17\ MPa < 0{,}85 \times \sqrt{25} = 4{,}25\ MPa $$

No se considera lo establecido en el artículo 2.2.8.3.2, debido a que las barras verticales en la columna se encuentran distribuidas en todas las caras de la sección.

Las rótulas plásticas que puedan desarrollarse en columnas no se espera que estén sometidas a grandes demandas de ductilidad y, por lo tanto, a fluencia por tracción cíclica reversible. Más aún, al menos para una dirección de la acción sísmica, existirá una considerable compresión axial que cerraría las grandes grietas. También, es probable que la acción de pasador de un número considerable de las barras longitudinales de las columnas, sea más efectiva en las zonas extremas confinadas. Por esta razón los requerimientos de 2.2.8.3.2. no se aplicarán cualquiera sea el nivel de compresión axial cuando las barras verticales, que se consideran que actúan como pasadores, estén uniformemente distribuidas en todas las caras de la sección de la columna o estén dispuestas en forma circular.

De no ser así, y cuando el esfuerzo de compresión sea bajo (menor que 0,10f'_c) la columna deberá ser tratada como una viga. Estas columnas normalmente corresponden a edificios bajos o al piso superior de edificios de varios pisos. En la mayoría de los casos es probable que la tensión total de corte en tales columnas no supere $0{,}25\sqrt{f'_c}$.

Las zonas de rótulas plásticas de columnas sometidas a momento y tracción axial, deberán ser tratadas como las zonas similares de vigas. De esta manera, deberá proveerse armadura de corte diagonal en las zonas críticas extremas de dichas columnas cuando la tensión total de corte sea mayor que $0{,}25\sqrt{f'_c}$.

Debe notarse que para esta situación se intenta permitir que se forme una rótula plástica y, por lo tanto, debe esperarse una fluencia considerable de la armadura de la columna. Con una gran tracción axial, la profundidad del eje neutro puede ser tan pequeña que el hormigón estará en contacto en la sección crítica. La recomendación implica que hasta una tensión de corte de $0{,}25\sqrt{f'_c}$ puede absorberse sólo por acción de pasador.

**[2.3.9.1.(b)(ii)., R.II.]** La separación máxima permitida por confinamiento en zonas críticas debe ser:

$$ s_h < 6 d_b \quad\text{ó}\quad s_h < \dfrac{1}{4}\, (h_c \text{ ó } b_c) $$

Teniendo en cuenta que el diámetro de la armaduras longitudinales de la columna es d_b = 25mm ⇒ s_h < 6 × 25mm = 150mm.

Por otro lado, siendo $h_c = b_c = 700$ mm $\Rightarrow s_h < \dfrac{1}{4} \times 700$ mm = 175 mm

La separación adoptada s_h = 100mm verifica todas las condiciones.

##### 1.5.5.a.5. Diseño armadura transversal en zona normal Columna C 403 (sección capitel)

**[2.3.11.1.(b)., R.II.]**

La contribución del hormigón a la resistencia al corte en zonas normales, viene dada por las expresiones (2.3-25) y (2.3-26). Esta contribución aumenta cuando existe compresión axial y disminuye en presencia de tracción axial. El segundo término de la expresión (2.3-26) es siempre negativo.

**[2.3.11.1.(b).(i), R.II.]** Columnas con compresión axial:

$$ v_c = \left[ 1 + \dfrac{3 P_{u\,máx}}{A_g f'_c} \right] v_b \qquad (2.3\text{-}25) $$

Para la columna C_{403}, estado de carga 1,2D + 0,5L + E_v + E_H (estado más desfavorable), correspondiente a la dirección X, el valor de v_c coexistente con P_{u mín} = 12,1KN, resulta de la expresión (2.3-25):

$$ v_c = \left[ 1 + \dfrac{3 P_{u\,mín}}{A_g f'_c} \right] v_b\;;\qquad \dfrac{P_{u\,mín}}{A_g f'_c} = 0{,}001 < 0{,}10 $$

siendo:

v_b = 0,67MPa; A_g = (700 × 700)mm^2 = 490000mm^2; f'_c = 25MPa

por lo tanto el valor de v_c resulta:

$$ v_c = \left[ 1 + \dfrac{3 \times 12{,}1\ kN}{490000\ mm^2 \times 25\ MPa} \times 10^3 \right] \times 0{,}67\ MPa $$

$$ v_c = 0{,}67\ MPa $$

El valor de la tensión nominal de corte v_n, siendo V_{u máx} = 850,0KN el esfuerzo de corte de diseño para ese estado de carga, se obtiene:

$$ v_n = \dfrac{V_{u\,máx}}{\phi\, b_c\, 0{,}8 h_c} $$

donde:

$$ \phi = 1\;;\quad b_c = 700\ mm\;;\quad h_c = 700\ mm $$

por lo que v_n resulta:

$$ v_n = \dfrac{850{,}0\ KN}{1 \times 700\ mm \times 0{,}8 \times 700\ mm} \times 10^3 $$

v_n = 2,17MPa

La armadura transversal resultante de corte se obtiene mediante:

$$ A_v = \dfrac{(v_n - v_c)\, b_c\, s_h}{f_{yt}} $$

donde:

$$ f_{yt} = f_y = 420\ MPa $$

Para una separación de estribos s_h = 140mm, resulta:

$$ A_v = \dfrac{(2{,}17 - 0{,}67) MPa \times 700\ mm \times 140\ mm}{420\ MPa} $$

$$ A_v = 350\ mm^2 $$

La integración de la armadura transversal (estribos) en la zona normal de la columna C_{403} resulta ser igual que la correspondiente a la zona crítica, sólo que con una separación s_h = 140mm, es decir:

$$ \text{Estribos: 4 ramas } d_b\, 10 + \text{1 rama } d_b\, 8 \; (A_{v\,real} = 366\ mm^2) $$

**[2.3.11.2.1., R.II.]** La separación máxima de estribos debe cumplir con:

$$ \dfrac{P_u}{A_g f'_c} < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 0{,}50 b_c \text{ ó } 600\ mm \\ \text{(b)}\; (v_n - v_c) > 0{,}07 f'_c :\; 0{,}25\, b_c \text{ ó } 300\ mm \end{cases} $$

$$ \text{(a)}\quad s_h = 0{,}50 \times 700\ mm = 350\ mm $$

$$ \text{(b)}\quad (2{,}17 - 0{,}67) MPa = 1{,}50\ MPa < 0{,}07 \times 25\ MPa = 1{,}75\ MPa $$

$$ \dfrac{P_u}{A_g f'_c} = 0{,}001 < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 350\ mm \end{cases} $$

Por lo tanto, la máxima separación permitida por el Reglamento es s_h ≤ 350mm.

**[2.3.9.2.(i)., R.II.]** La separación máxima permitida por confinamiento en zonas normales debe ser:

$$ s_h < 10 d_b \quad\text{ó}\quad s_h < \dfrac{1}{3}\, (h_c \text{ ó } b_c) $$

Teniendo en cuenta que el diámetro de la armaduras longitudinales de la columna es d_b = 25mm ⇒ s_h < 10 × 25mm = 250mm.

Por otro lado, siendo $h_c = b_c = 700$ mm $\Rightarrow s_h < \dfrac{1}{3} \times 700$ mm = 233 mm

Es decir, que la separación adoptada s_h = 140mm en la zona normal verifica estas condiciones.

El detalle de armado de la columna C_{403} puede verse en la Fig.36.

![](figuras/fig-p203-1.jpg)

Sección: 700 × 700 mm. Armadura longitudinal en todas las secciones: 12 d_b 25 + 8 d_b 20, con 4 d_b 25 + 2 d_b 20 por cara (A_{st} = 8404,0 mm^2; ρ_t = 0,0172).

| Sección | Armadura transversal (en cada dirección) | A_v [mm^2] | Área de estribos [mm^2/m] |
|---|---|---|---|
| 1-1 (nudo) | (4 d_b 10 + 1 d_b 8) c/100 mm | 366,0 | 3660,0 |
| 2-2 (zona crítica) | (4 d_b 10 + 1 d_b 8) c/100 mm | 366,0 | 3660,0 |
| 3-3 (zona normal) | (4 d_b 10 + 1 d_b 8) c/140 mm | 366,0 | 2614,0 |

*Descripción de la figura:* elevación de la columna C403 bajo el nivel 5, con las vigas V502 y V503, zonas críticas l_p = h_c = 700 mm en los dos extremos y los tres cortes. La armadura transversal de cada sección se compone de un estribo perimetral, un estribo interior rectangular en cada dirección y uno octogonal, el de d_b 8.

**Fig. 36: DETALLE DE ARMADO COLUMNA 3 (Nivel 5 –Pórticos X1 –Y4) [mm]**

##### 1.5.5.a.6. Diseño armadura transversal de corte en zona crítica Columna C 903 (sección capitel)

**[2.3.11.1.(a)., R.II.]**

Para el estado de carga 1,2D + 0,5L + E_v + E_H (estado más desfavorable), correspondiente a la dirección X, el valor de v_c coexistente con  
P_{u mín} = 15,6 KN, resulta de la expresión (2.3-24):

$$ v_c = 4 v_b \sqrt{\dfrac{P_{u\,mín}}{A_g f'_c} - 0{,}10}\;;\qquad \dfrac{P_{u\,mín}}{A_g f'_c} = 0{,}002 < 0{,}10 \Rightarrow v_c = 0\ MPa $$

siendo:

$$ v_b = 0{,}74\ MPa\;;\quad A_g = (550 \times 550) mm^2 = 302500\ mm^2;\quad f'_c = 25\ MPa $$

por lo tanto el valor de v_c resulta:

$$ v_c = 4 \times 0{,}74\ MPa \sqrt{\dfrac{15{,}6\ KN}{302500 \times 25} \times 1000 - 0{,}10} $$

$$ v_c = 0\ MPa $$

El valor de la tensión nominal de corte v_n, siendo V_{u máx} = 554,4KN

(Planilla 3C, página 159), el esfuerzo de corte de diseño para ese estado de carga, se obtiene:

$$ v_n = \dfrac{V_{u\,máx}}{\phi\, b_c\, 0{,}8 h_c} $$

donde:

$$ \phi = 1\;;\quad b_c = 550\ mm\;;\quad h_c = 550\ mm $$

por lo que v_n resulta:

$$ v_n = \dfrac{554{,}4\ KN}{1 \times 550\ mm \times 0{,}8 \times 550\ mm} \times 10^3 $$

v_n = 2,29MPa

La armadura transversal resultante de corte se obtiene mediante:

$$ A_v = \dfrac{(v_n - v_c)\, b_c\, s_h}{f_{yt}} $$

donde:

$$ f_{yt} = f_y = 420\ MPa $$

Para una separación de estribos s_h = 100mm, resulta:

$$ A_v = \dfrac{(2{,}29 - 0) MPa \times 550\ mm \times 100\ mm}{420\ MPa} $$

$$ A_v = 300\ mm^2 $$

La integración de la armadura transversal (estribos) se adopta:

$$ \text{Estribos: 4 ramas } d_b\, 10 + \text{1 rama } d_b\, 8 \; (A_{v\,real} = 366\ mm^2) $$

**[2.3.11.2.1., R.II.]** La separación máxima de estribos debe cumplir con:

$$ \dfrac{P_u}{A_g f'_c} < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 0{,}50 b_c \text{ ó } 600\ mm \\ \text{(b)}\; (v_n - v_c) > 0{,}07 f'_c :\; 0{,}25\, b_c \text{ ó } 300\ mm \end{cases} $$

$$ \text{(a)}\quad s_h = 0{,}50 \times 550\ mm = 275\ mm $$

(b) (2,29 − 0) MPa > 0,07 × 25MPa = 1,75MPa ⇒ s_h = 0,25 × 550mm = 138mm

$$ \dfrac{P_u}{A_g f'_c} = 0{,}002 < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 275\ mm \\ \text{(b)}\; 138\ mm \end{cases} $$

Por lo tanto, la máxima separación permitida por el Reglamento es s_h ≤ 138mm.

**[2.2.8.3.2., R.II.]** Por otro lado, se verifica que:

$$ v_n < 0{,}16\, f'_c \quad\text{ó}\quad 0{,}85 \sqrt{f'_c} $$

v_n = 2,29MPa < 0,16 × 25MPa = 4,0MPa

$$ v_n = 2{,}29\ MPa < 0{,}85 \times \sqrt{25} = 4{,}25\ MPa $$

No se considera lo establecido en el artículo 2.2.8.3.2, debido a que las barras verticales en la columna se encuentran distribuidas en todas las caras de la sección.

**[2.3.9.1.(b).(ii)., R.II.]** La separación máxima permitida por confinamiento en zonas críticas debe ser:

$$ s_h < 6 d_b \quad\text{ó}\quad s_h < \dfrac{1}{4}\, (h_c \text{ ó } b_c) $$

Teniendo en cuenta que el diámetro de la armaduras longitudinales de la columna es d_b = 20mm ⇒ s_h < 6 × 20mm = 120mm.

Por otro lado, siendo $h_c = b_c = 550$ mm $\Rightarrow s_h < \dfrac{1}{4} \times 550$ mm = 138 mm

La separación adoptada s_h = 100mm verifica todas las condiciones.

##### 1.5.5.a.7. Diseño armadura transversal de corte en zona normal Columna C 903 (sección capitel)

**[2.3.11.1.(b)., R.II.]**

La contribución del hormigón a la resistencia al corte en zonas normales, viene dada por las expresiones (2.3-25) y (2.3-26). Esta contribución aumenta cuando existe compresión axial y disminuye en presencia de tracción axial. El segundo término de la expresión (2.3-26) es siempre negativo.

**[2.3.11.1.(b).(i)., R.II.]** Columnas con compresión axial:

$$ v_c = \left[ 1 + \dfrac{3 P_{u\,máx}}{A_g f'_c} \right] v_b \qquad (2.3\text{-}25) $$

Para la columna C_{903}, estado de carga 1,2D + 0,5L + E_v + E_H (estado más desfavorable), correspondiente a la dirección X, el valor de v_c coexistente con P_{u mín} = 15,6 KN, resulta de la expresión (2.3-25):

$$ v_c = \left[ 1 + \dfrac{3 P_{u\,mín}}{A_g f'_c} \right] v_b\;;\qquad \dfrac{P_{u\,mín}}{A_g f'_c} = 0{,}002 < 0{,}10 $$

siendo:

$$ v_b = 0{,}74\ MPa\;;\quad A_g = (550 \times 550) mm^2 = 302500\ mm^2;\quad f'_c = 25\ MPa $$

por lo tanto el valor de v_c resulta:

$$ v_c = \left[ 1 + \dfrac{3 \times 15{,}6\ kN}{302500\ mm^2 \times 25\ MPa} \times 10^3 \right] \times 0{,}74\ MPa $$

$$ v_c = 0{,}74\ MPa $$

El valor de la tensión nominal de corte v_n, siendo V_{u máx} = 554,4KN el esfuerzo de corte de diseño para ese estado de carga, se obtiene:

$$ v_n = \dfrac{V_{u\,máx}}{\phi\, b_c\, 0{,}8 h_c} $$

donde:

$$ \phi = 1\;;\quad b_c = 550\ mm\;;\quad h_c = 550\ mm $$

por lo que v_n resulta:

$$ v_n = \dfrac{554{,}4\ KN}{1 \times 550\ mm \times 0{,}8 \times 550\ mm} \times 10^3 $$

v_n = 2,29MPa

La armadura transversal resultante de corte se obtiene mediante:

$$ A_v = \dfrac{(v_n - v_c)\, b_c\, s_h}{f_{yt}} $$

donde:

$$ f_{yt} = f_y = 420\ MPa $$

Para una separación de estribos s_h = 170mm, resulta:

$$ A_v = \dfrac{(2{,}29 - 0{,}74) MPa \times 550\ mm \times 170\ mm}{420\ MPa} $$

$$ A_v = 345\ mm^2 $$

La integración de la armadura transversal (estribos) en la zona normal de la columna C_{903} resulta ser igual que la correspondiente a la zona crítica, sólo que con una separación s_h = 170mm, es decir:

$$ \text{Estribos: 4 ramas } d_b\, 10 + \text{1 rama } d_b\, 8 \; (A_{v\,real} = 366\ mm^2) $$

**[2.3.11.2.1., R.II.]** La separación máxima de estribos debe cumplir con:

$$ \dfrac{P_u}{A_g f'_c} < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 0{,}50 b_c \text{ ó } 600\ mm \\ \text{(b)}\; (v_n - v_c) > 0{,}07 f'_c :\; 0{,}25\, b_c \text{ ó } 300\ mm \end{cases} $$

$$ \text{(a)}\quad s_h = 0{,}50 \times 550\ mm = 275\ mm $$

(b) (2,29 − 0,74) MPa = 1,55MPa < 0,07 × 25MPa = 1,75MPa

$$ \dfrac{P_u}{A_g f'_c} = 0{,}002 < 0{,}12 \Rightarrow s_h \begin{cases} \text{(a)}\; 275\ mm \end{cases} $$

Por lo tanto, la máxima separación permitida por el Reglamento es s_h ≤ 275mm.

**[2.3.9.2.(i)., R.II.]** La separación máxima permitida por confinamiento en zonas normales debe ser:

$$ s_h < 10 d_b \quad\text{ó}\quad s_h < \dfrac{1}{3}\, (h_c \text{ ó } b_c) $$

Teniendo en cuenta que el diámetro de la armaduras longitudinales de la columna es d_b = 20mm ⇒ s_h < 10 × 20mm = 200mm.

Por otro lado, siendo $h_c = b_c = 550$ mm $\Rightarrow s_h < \dfrac{1}{3} \times 550$ mm = 183 mm

Es decir, que la separación adoptada s_h = 170mm en la zona normal verifica estas condiciones.

El detalle de armado de la columna C_{903} puede verse en la Fig.37.

Las Planillas 1V; 2V y 3V, tituladas Armadura Transversal de Columnas, resumen para las secciones de capitel de cada columna, los valores de P_u y V_u de diseño para cada estado de carga y para las dos direcciones principales de análisis. En ellas figuran, además, las dimensiones de la sección de las columnas, b_c y h_c, la resistencia especificada a la compresión del hormigón y la tensión de fluencia especificada de la armadura longitudinal y transversal, f'_c, f_y y f_{yt}, la cuantía ρ_w correspondiente a la armadura longitudinal, las tensiones de corte v_b y v_c, la sección necesaria de armadura transversal por corte A_v, mostrándose sombreada la sección necesaria más desfavorable.

##### 1.5.5.a.8. Diseño armadura transversal de corte en zona de rótula plástica Columna C 3 (sección base)

**[2.3.11., R.II.]**

**[2.3.10.1.(b).(i)., R.II.]** Para las columnas del primer piso, aunque el análisis convencional indique que los momentos en el capitel son menores que en la base, como resultado del aumento de longitud de las vigas sometidas a grandes demandas de ductilidad en el nivel 2 y por encima del mismo, debe preverse la formación de una rótula plástica también en el capitel. Consecuentemente, el esfuerzo de corte de diseño viene dado por la expresión (2.3-21).

En el cómputo de la capacidad flexional de secciones de columnas, deberá tenerse en cuenta no sólo la sobrerresistencia del acero, sino también la provista por el hormigón confinado de acuerdo con la expresión (2.3-23).

![](figuras/fig-p210-1.jpg)

Sección: 550 × 550 mm. Armadura longitudinal en todas las secciones: 20 d_b 20, 6 por cara (A_{st} = 6280,0 mm^2; ρ_t = 0,0208).

| Sección | Armadura transversal (en cada dirección) | A_v [mm^2] | Área de estribos [mm^2/m] |
|---|---|---|---|
| 1-1 (nudo) | (4 d_b 10 + 1 d_b 8) c/100 mm | 366,0 | 3660,0 |
| 2-2 (zona crítica) | (4 d_b 10 + 1 d_b 8) c/100 mm | 366,0 | 3660,0 |
| 3-3 (zona normal) | (4 d_b 10 + 1 d_b 8) c/170 mm | 366,0 | 2153 |

*Descripción de la figura:* elevación de la columna C903 bajo el nivel 10, con zona crítica l_p = h_c = 550 mm y los tres cortes. La armadura transversal de cada sección se compone de un estribo perimetral, un estribo interior rectangular en cada dirección y uno octogonal, el de d_b 8.

*Nota de transcripción:* el original rotula las vigas del nivel 10 como «V 902» y «V 903». En el resto del ejemplo son V1002 y V1003.

**Fig. 37: DETALLE DE ARMADO COLUMNA 3 (Nivel 10 –Pórticos X1 –Y4) [mm]**

**[2.3.9., R.II.; 2.3.11., R.II.]**

**ARMADURA TRANSVERSAL DE COLUMNAS**

**Planilla 1.V – Columna «C3» (sección capitel)**

| Ítem | Dir. Y: 1,2 D + 0,5 L + E_V + E_H → | Dir. Y: 0,9 D − E_V + E_H → | Dir. Y: 1,2 D + 0,5 L + E_V − E_H ← | Dir. Y: 0,9 D − E_V − E_H ← | Dir. X: 1,2 D + 0,5 L + E_V + E_H → | Dir. X: 0,9 D − E_V + E_H → | Dir. X: 1,2 D + 0,5 L + E_V − E_H ← | Dir. X: 0,9 D − E_V − E_H ← |
|---|---|---|---|---|---|---|---|---|
| P_u [kN] | −583,5 | −1828,9 | 5063,9 | 3818,4 | −583,5 | −1828,9 | 5063,9 | 3818,4 |
| b_c [mm] | 750 | 750 | 750 | 750 | 750 | 750 | 750 | 750 |
| h_c [mm] | 750 | 750 | 750 | 750 | 750 | 750 | 750 | 750 |
| A_g [mm^2] | 562500 | 562500 | 562500 | 562500 | 562500 | 562500 | 562500 | 562500 |
| f'_c [MPa] | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| f_y = f_{yt} [MPa] | 420 | 420 | 420 | 420 | 420 | 420 | 420 | 420 |
| P_u/(f'_c A_g) | −0,041 | −0,130 | 0,360 | 0,272 | −0,041 | −0,130 | 0,360 | 0,272 |
| φ | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 |
| P_u/(φ A_g) [MPa] | −1,04 | −3,25 | 9,00 | 6,79 | −1,04 | −3,25 | 9,00 | 6,79 |
| A_{st} [mm^2] | 9820,0 | 9820,0 | 9820,0 | 9820,0 | 9820,0 | 9820,0 | 9820,0 | 9820,0 |
| ρ_w | 0,0065 | 0,0065 | 0,0065 | 0,0065 | 0,0065 | 0,0065 | 0,0065 | 0,0065 |
| v_b [MPa] | 0,68 | 0,68 | 0,68 | 0,68 | 0,68 | 0,68 | 0,68 | 0,68 |
| v_c [MPa] | 0,34 | −0,38 | 1,41 | 1,23 | 0,34 | −0,38 | 1,41 | 1,23 |
| V_u [kN] | 460,28 | 466,25 | 579,83 | 573,85 | 859,82 | 859,82 | 840,82 | 845,57 |
| v_n [MPa] | 1,02 | 1,04 | 1,29 | 1,28 | 1,91 | 1,91 | 1,87 | 1,88 |
| v_n − v_c [MPa] | 0,68 | 1,42 | −0,12 | 0,05 | 1,57 | 2,29 | 0,46 | 0,65 |
| s_h [mm] | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| A_v [mm^2] | 122 | 253 | −22 | 8 | 280 | **409** | 82 | 116 |

Integración de la armadura: **estribos: 4 ramas d_b 10 + 1 rama d_b 8 (A_{v real} = 366,0 mm^2)**

*Nota de transcripción:* el valor sombreado (409 mm^2) supera el área adoptada (366 mm^2) porque la planilla resta el v_c negativo (−0,38 MPa). En el desarrollo, con v_c = 0, resulta A_v = 341 mm^2.

**[2.3.9., R.II.; 2.3.11., R.II.]**

**ARMADURA TRANSVERSAL DE COLUMNAS**

**Planilla 2.V – Columna «C403» (sección capitel)**

| Ítem | Dir. Y: 1,2 D + 0,5 L + E_V + E_H → | Dir. Y: 0,9 D − E_V + E_H → | Dir. Y: 1,2 D + 0,5 L + E_V − E_H ← | Dir. Y: 0,9 D − E_V − E_H ← | Dir. X: 1,2 D + 0,5 L + E_V + E_H → | Dir. X: 0,9 D − E_V + E_H → | Dir. X: 1,2 D + 0,5 L + E_V − E_H ← | Dir. X: 0,9 D − E_V − E_H ← |
|---|---|---|---|---|---|---|---|---|
| P_u [kN] | 12,1 | −670,3 | 2425,8 | 1743,3 | 12,1 | −670,3 | 2425,8 | 1743,3 |
| b_c [mm] | 700 | 700 | 700 | 700 | 700 | 700 | 700 | 700 |
| h_c [mm] | 700 | 700 | 700 | 700 | 700 | 700 | 700 | 700 |
| A_g [mm^2] | 490000 | 490000 | 490000 | 490000 | 490000 | 490000 | 490000 | 490000 |
| f'_c [MPa] | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| f_y = f_{yt} [MPa] | 420 | 420 | 420 | 420 | 420 | 420 | 420 | 420 |
| P_u/(f'_c A_g) | 0,001 | −0,055 | 0,198 | 0,142 | 0,001 | −0,055 | 0,198 | 0,142 |
| φ | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 |
| P_u/(φ A_g) [MPa] | 0,02 | −1,37 | 4,95 | 3,56 | 0,02 | −1,37 | 4,95 | 3,56 |
| A_{st} [mm^2] | 8404,0 | 8404,0 | 8404,0 | 8404,0 | 8404,0 | 8404,0 | 8404,0 | 8404,0 |
| ρ_w | 0,0064 | 0,0064 | 0,0064 | 0,0064 | 0,0064 | 0,0064 | 0,0064 | 0,0064 |
| v_b [MPa] | 0,67 | 0,67 | 0,67 | 0,67 | 0,67 | 0,67 | 0,67 | 0,67 |
| v_c [MPa] | 0,00 | 0,23 | 1,07 | 0,55 | 0,00 | 0,00 | 0,84 | 0,55 |
| V_u [kN] | 369,60 | 376,80 | 511,20 | 504,00 | 850,02 | 845,81 | 824,77 | 828,98 |
| v_n [MPa] | 0,94 | 0,96 | 1,30 | 1,29 | 2,17 | 2,16 | 2,10 | 2,11 |
| v_n − v_c [MPa] | 0,94 | 0,73 | 0,23 | 0,73 | 2,17 | 2,16 | 1,26 | 1,56 |
| s_h [mm] | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| A_v [mm^2] | 157 | 122 | 39 | 122 | **361** | 360 | 210 | 260 |

Integración de la armadura: **estribos: 4 ramas d_b 10 + 1 rama d_b 8 (A_{v real} = 366,0 mm^2)**

**[2.3.9., R.II.; 2.3.11., R.II.]**

**ARMADURA TRANSVERSAL DE COLUMNAS**

**Planilla 3.V – Columna «C903» (sección capitel)**

| Ítem | Dir. Y: 1,2 D + 0,5 L + E_V + E_H → | Dir. Y: 0,9 D − E_V + E_H → | Dir. Y: 1,2 D + 0,5 L + E_V − E_H ← | Dir. Y: 0,9 D − E_V − E_H ← | Dir. X: 1,2 D + 0,5 L + E_V + E_H → | Dir. X: 0,9 D − E_V + E_H → | Dir. X: 1,2 D + 0,5 L + E_V − E_H ← | Dir. X: 0,9 D − E_V − E_H ← |
|---|---|---|---|---|---|---|---|---|
| P_u [kN] | 15,6 | −77,7 | 285,3 | 192,1 | 15,6 | −77,7 | 285,3 | 192,1 |
| b_c [mm] | 550 | 550 | 550 | 550 | 550 | 550 | 550 | 550 |
| h_c [mm] | 550 | 550 | 550 | 550 | 550 | 550 | 550 | 550 |
| A_g [mm^2] | 302500 | 302500 | 302500 | 302500 | 302500 | 302500 | 302500 | 302500 |
| f'_c [MPa] | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| f_y = f_{yt} [MPa] | 420 | 420 | 420 | 420 | 420 | 420 | 420 | 420 |
| P_u/(f'_c A_g) | 0,002 | −0,010 | 0,038 | 0,025 | 0,002 | −0,010 | 0,038 | 0,025 |
| φ | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 | 1,0 |
| P_u/(φ A_g) [MPa] | 0,05 | −0,26 | 0,94 | 0,64 | 0,05 | −0,26 | 0,94 | 0,64 |
| A_{st} [mm^2] | 6280,0 | 6280,0 | 6280,0 | 6280,0 | 6280,0 | 6280,0 | 6280,0 | 6280,0 |
| ρ_w | 0,0078 | 0,0078 | 0,0078 | 0,0078 | 0,0078 | 0,0078 | 0,0078 | 0,0078 |
| v_b [MPa] | 0,74 | 0,74 | 0,74 | 0,74 | 0,74 | 0,74 | 0,74 | 0,74 |
| v_c [MPa] | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| V_u [kN] | 229,75 | 238,08 | 407,51 | 398,78 | 554,37 | 550,73 | 521,65 | 525,29 |
| v_n [MPa] | 0,95 | 0,98 | 1,68 | 1,65 | 2,29 | 2,28 | 2,16 | 2,17 |
| v_n − v_c [MPa] | 0,95 | 0,98 | 1,68 | 1,65 | 2,29 | 2,28 | 2,16 | 2,17 |
| s_h [mm] | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| A_v [mm^2] | 124 | 129 | 221 | 216 | **300** | 298 | 282 | 284 |

Integración de la armadura: **estribos: 4 ramas d_b 10 + 1 rama d_b 8 (A_{v real} = 366,0 mm^2)**

Para el cálculo del esfuerzo de corte V_{u máx} de diseño es necesario considerar la sobrerresistencia flexional localizada en las rótulas plásticas ubicadas en la parte inferior y superior de la columna:

$$ V_{u\,máx} = \left(M_{col(base)}^o + M_{col(capitel)}^o \right) / L_n \qquad (2.3\text{-}21) $$

donde los momentos de sobrerresistencia M_c^o se calculan:

$$ M_c^o = \left\{ \lambda_o + 2 \left(\dfrac{P_u}{f'_c A_g} - 0{,}10 \right)^2 \right\} M_n^c \qquad (2.3\text{-}23) $$

donde λ_o = 1,4 es el factor de sobrerresistencia del acero y M_n^c es el momento nominal de la sección de la columna, el cual se determina, utilizando los ábacos de los diagramas de interacción, empleando la carga axial de compresión máxima P_{u máx} y la cuantía de la armadura longitudinal de la columna, esto es:

$$ P_{u\,máx}^{(C_3)} = 5047{,}4\ kN \quad (1{,}2D + 0{,}5L + E_V - E_H) $$

Con los valores de P_{u máx}^{(C3)} = 5047,4kN y ρ_t = 0,0175 (cuantía geométrica total) se entra al ábaco del diagrama de interacción correspondiente (referencia bibliográfica 11), obteniéndose $M_{n(base)}^c \cong 2056{,}6$ kNm para el estado de carga considerado.

Por lo tanto la capacidad de sobrerresistencia en la base de la columna C_3, resulta:

$$ M_{c(base)}^o = \left\{ 1{,}4 + 2 \left(\dfrac{5047{,}4\ kN}{25\ MPa \times 562500\ mm} \times 1000 - 0{,}10 \right)^2 \right\} \times 2056{,}6\ kNm \quad \text{[sic: 562500\ mm}^2\text{]} $$

$$ M_{c(base)}^o = 3155\ kNm $$

El esfuerzo de corte V_{u máx} inducido por el efecto sísmico, asumiendo que la capacidad de sobrerresistencia de la sección de capitel de la columna C_3 del primer piso es aproximadamente igual que la correspondiente a la base, resulta:

$$ V_{u\,máx} = (3155\ kNm + 3155\ kNm) / 3{,}70\ m $$

$$ V_{u\,máx} = 1705{,}4\ kN $$

donde L_n = 3,70m es la altura libre de la columna C_3.

Los valores de los momentos de sobrerresistencia (provenientes de la expresión 2.3-23) contemporáneos con los esfuerzos axiales de tracción (sismo izquierda) resultan significativamente menores que los obtenidos del análisis precedente.

**[2.3.10.2., R.II.]** Teniendo en cuenta que la sobrerresistencia de un pórtico es al menos igual al 50% por encima del nivel mínimo especificado, se requiere que la capacidad nominal al corte mínima de una columna sea un poco mayor, por lo que debe verificarse:

$$ V_{u\,máx} \geq 1{,}70\, V_E^c $$

Los valores del esfuerzo de corte sísmico V_E^c para la columna C_3 en las direcciones X e Y se obtienen de las Figs.10; 11 y 12, esto es:

$$ V_{E(X)}^{C_3} = 296{,}9\ kN\;;\qquad V_{E(Y)}^{C_3} = 186{,}8\ kN $$

Por lo tanto

$$ V_{u\,máx} = 1705{,}4\ kN \geq 1{,}70 \times 296{,}9\ kN = 504{,}7\ kN $$

$$ V_{u\,máx} = 1705{,}4\ kN \geq 1{,}70 \times 186{,}8\ kN = 317{,}6\ kN $$

El valor de la tensión nominal de corte v_n, siendo V_{u máx} = 1705,4kN el esfuerzo de corte de diseño para ese estado de carga, se obtiene:

$$ v_n = \dfrac{V_{u\,máx}}{\phi\, b_c\, 0{,}8 h_c} $$

donde:

$$ \phi = 1\;;\quad b_c = 750\ mm\;;\quad h_c = 750\ mm $$

por lo que v_n resulta:

$$ v_n = \dfrac{1705{,}4\ KN}{1 \times 750\ mm \times 0{,}8 \times 750\ mm} \times 10^3 $$

v_n = 3,79MPa

**[2.3.11.1.(a)., R.II.]** En las zonas críticas de columnas se debe tener en cuenta la contribución del hormigón al corte sólo si el esfuerzo axial de diseño genera una tensión de compresión mayor que 0,10f_c'. Para el estado de carga 1,2D + 0,5L + E_v − E_H (estado más desfavorable), el valor de v_c coexistente con P_u = 5047,4 KN, resulta de la expresión (2.3-24):

$$ v_c = 4 v_b \sqrt{\dfrac{P_u}{A_g f'_c} - 0{,}10}\;;\qquad \dfrac{P_u}{A_g f'_c} = 0{,}36 > 0{,}10 $$

siendo:

$$ v_b = 0{,}68\ MPa\;;\quad A_g = (750 \times 750) mm^2 = 562500\ mm^2;\quad f'_c = 25\ MPa $$

por lo tanto el valor de v_c resulta:

$$ v_c = 4 \times 0{,}68\ MPa \sqrt{\dfrac{5047{,}4\ KN}{562500 \times 25} \times 1000 - 0{,}10} $$

$$ v_c = 1{,}38\ MPa $$

La armadura transversal resultante de corte se obtiene mediante:

$$ A_v = \dfrac{(v_n - v_c)\, b_c\, s_h}{f_{yt}} $$

donde:

$$ f_{yt} = f_y = 420\ MPa $$

Para una separación de estribos s_h = 100mm, resulta:

$$ A_v = \dfrac{(3{,}79 - 1{,}38) MPa \times 750\ mm \times 100\ mm}{420\ MPa} $$

$$ A_v = 430\ mm^2 $$

La integración de la armadura transversal (estribos) se adopta:

$$ \text{Estribos: 4 ramas } d_b\, 12 + \text{1 rama } d_b\, 8 \; (A_{v\,real} = 502\ mm^2) $$

**[2.3.11.2.1., R.II.]** La separación máxima de estribos debe cumplir con:

$$ \dfrac{P_u}{A_g f'_c} > 0{,}12 \Rightarrow s_h \begin{cases} 0{,}75 h_c \text{ ó } 600\ mm \end{cases} $$

$$ s_h = 0{,}75 \times 750\ mm = 562{,}5\ mm < 600\ mm $$

Por lo tanto, la máxima separación permitida por el Reglamento es s_h ≤ 562,5mm.

Por otro lado, se verifica que:

$$ v_n < 0{,}16\, f'_c \quad\text{ó}\quad 0{,}85 \sqrt{f'_c} $$

v_n = 3,79MPa < 0,16 × 25MPa = 4,0MPa

$$ v_n = 3{,}79\ MPa < 0{,}85 \times \sqrt{25} = 4{,}25\ MPa $$

**[2.3.9.1.(b).(ii)., R.II.]** La separación máxima permitida por confinamiento en zonas críticas debe ser:

$$ s_h < 6 d_b \quad\text{ó}\quad s_h < \dfrac{1}{4}\, (h_c \text{ ó } b_c) $$

Teniendo en cuenta que el diámetro de la armaduras longitudinales de la columna es d_b = 25mm ⇒ s_h < 6 × 25mm = 150mm.

Por otro lado, siendo $h_c = b_c = 750$ mm $\Rightarrow s_h < \dfrac{1}{4} \times 750$ mm = 188 mm

La separación adoptada s_h = 100mm verifica todas las condiciones.

##### 1.5.5.a.9. Diseño armadura transversal de corte en zona normal Columna C 3 (sección base)

**[2.3.9.2., R.II.]**

**[2.3.11.1., R.II.]** La contribución del hormigón a la resistencia al corte en zonas normales, viene dada por las expresiones (2.3-25) y (2.3-26). Esta contribución aumenta cuando existe compresión axial y disminuye en presencia de tracción axial. El segundo término de la expresión (2.3-25) es siempre negativo.

**[2.3.11.1.(b).(i)., R.II.]** Columnas con compresión axial:

$$ v_c = \left[ 1 + \dfrac{3 P_u}{A_g f'_c} \right] v_b \qquad (2.3\text{-}25) $$

Para la columna C_3, estado de carga 1,2D + 0,5L + E_v − E_H (estado más desfavorable), el valor de v_c coexistente con P_u = 5047,4 KN, resulta de la expresión (2.3-25):

$$ v_c = \left[ 1 + \dfrac{3 P_u}{A_g f'_c} \right] v_b\;;\qquad \dfrac{P_u}{A_g f'_c} = 0{,}36 > 0{,}10 $$

siendo:

$$ v_b = 0{,}68\ MPa\;;\quad A_g = (750 \times 750) mm^2 = 562500\ mm^2;\quad f'_c = 25\ MPa $$

por lo tanto el valor de v_c resulta:

$$ v_c = \left[ 1 + \dfrac{3 \times 5047{,}4\ kN}{562500\ mm^2 \times 25\ MPa} \times 10^3 \right] \times 0{,}68\ MPa $$

$$ v_c = 1{,}41\ MPa $$

El valor de la tensión nominal de corte v_n, siendo V_{u máx} = 1705,4KN el esfuerzo de corte de diseño para ese estado de carga, se obtiene:

$$ v_n = \dfrac{V_{u\,máx}}{\phi\, b_c\, 0{,}8 h_c} $$

donde:

$$ \phi = 1\;;\quad b_c = 750\ mm\;;\quad h_c = 750\ mm $$

por lo que v_n resulta:

$$ v_n = \dfrac{1705{,}4\ KN}{1 \times 750\ mm \times 0{,}8 \times 750\ mm} \times 10^3 $$

v_n = 3,79MPa

La armadura transversal resultante de corte se obtiene mediante:

$$ A_v = \dfrac{(v_n - v_c)\, b_c\, s_h}{f_{yt}} $$

donde:

$$ f_{yt} = f_y = 420\ MPa $$

Para una separación de estribos s_h = 110mm, resulta:

$$ A_v = \dfrac{(3{,}79 - 1{,}41) MPa \times 750\ mm \times 110\ mm}{420\ MPa} $$

$$ A_v = 468\ mm^2 $$

La integración de la armadura transversal (estribos) en la zona normal de la columna C_3 se adopta igual que la correspondiente a la zona crítica s_h = 100mm, es decir:

$$ \text{Estribos: 4 ramas } d_b\, 12 + \text{1 rama } d_b\, 8 \; (A_{v\,real} = 502\ mm^2) $$

**[2.3.11.2.1., R.II.]** La separación máxima de estribos debe cumplir con:

$$ \dfrac{P_u}{A_g f'_c} > 0{,}12 \Rightarrow s_h \begin{cases} 0{,}75 h_c \text{ ó } 600\ mm \end{cases} $$

$$ s_h = 0{,}75 \times 750\ mm = 562{,}5\ mm < 600\ mm $$

Por lo tanto, la máxima separación permitida por el Reglamento es s_h ≤ 562,5mm.

**[2.3.9.2.(i)., R.II.]** La separación máxima permitida por confinamiento en zonas normales debe ser:

$$ s_h < 10 d_b \quad\text{ó}\quad s_h < \dfrac{1}{3}\, (h_c \text{ ó } b_c) $$

Teniendo en cuenta que el diámetro de la armaduras longitudinales de la columna es d_b = 25mm ⇒ s_h < 10 × 25mm = 250mm.

Por otro lado, siendo $h_c = b_c = 750$ mm $\Rightarrow s_h < \dfrac{1}{3} \times 750$ mm = 250 mm

Es decir, que la separación adoptada s_h = 100mm en la zona normal verifica estas condiciones.

Es importante destacar, que la armadura transversal de la columna C_3 será la misma que la correspondiente a la sección de base hasta donde comienza la zona crítica de la sección de capitel. Esto es:

$$ \text{Estribos: } [\text{4 ramas } d_b\, 12 + \text{1 rama } d_b\, 8]\ \text{c}/100\ mm \; (A_{v\,real} = 5020\ mm^2/\text{m}) $$

La Planilla 4.V, titulada Armadura Transversal de Columnas, resume para la sección de base de la columna C_3, los valores de P_u y V_u de diseño para cada estado de carga y para las dos direcciones principales de análisis. En ella figuran, además, las dimensiones de la sección de las columnas, b_c y h_c, la resistencia especificada a la compresión del hormigón y la tensión de fluencia especificada de la armadura longitudinal y transversal, f'_c, f_y y f_{yt}, la cuantía ρ_w correspondiente a la armadura longitudinal, las tensiones de corte v_b y v_c, las capacidades de sobrerresistencia flexional M^o, los momentos nominales M_n, la sección necesaria de armadura transversal por corte A_v, mostrándose sombreada la sección necesaria más desfavorable.

El diseñador debe asegurar que la disposición de la armadura transversal sea la más adecuada para prevenir el pandeo en la cercanía del nudo, de las barras longitudinales de las columnas por encima y por debajo del mismo. Es por ello, que la ubicación del primer estribo de la columna superior, debe estar separado una longitud no mayor de 75mm por encima de la losa; mientras que el último estribo de la columna inferior debe ubicarse a una distancia de no más de 75mm de la armadura longitudinal de flexión de la viga, como se indica en el esquema siguiente:

![](figuras/fig-p221-1.jpg)

*Descripción de la figura:* encuentro de la viga con la columna inferior. El último estribo de la columna está a 75 mm de la armadura longitudinal de la viga: 40 mm de recubrimiento de las barras longitudinales de la viga y 35 mm desde la cara inferior de la viga hasta el estribo.

Es importante que el diseñador asegure mediante la cantidad y disposición de la armadura transversal (estribos) que no se producirá el pandeo de las barras longitudinales de columnas ubicadas entre los estribos del nudo viga-columna y los de la columna.

En las columnas donde apoyan vigas en ambas direcciones, el pandeo de las barras longitudinales en esas zonas es prácticamente imposible que se produzca.

En las columnas donde apoyan vigas de ancho menor que el de aquellas, y donde no existen vigas en la dirección transversal, es necesario que las barras longitudinales de columnas ubicadas en las caras externas fuera del nudo viga-columna, tengan suficiente armadura transversal para evitar el pandeo.

Con el propósito de simplificar el diseño de la armadura transversal (estribos) en columnas, se incluye la Tabla A que resume los criterios principales.

**[2.3.9., R.II.; 2.3.11., R.II.]**

**ARMADURA TRANSVERSAL DE COLUMNAS**

**Planilla 4.V – Columna «C3» (sección base)**

| Ítem | Dir. Y, sismo derecha: 1,2 D + 0,5 L + E_V − E_H | Dir. Y, sismo derecha: 0,9 D − E_V − E_H | Dir. X, sismo derecha: 1,2 D + 0,5 L + E_V − E_H | Dir. X, sismo derecha: 0,9 D − E_V − E_H |
|---|---|---|---|---|
| P_u [kN] | 5047,4 | 3801,9 | 5047,4 | 3801,9 |
| b_c [mm] | 750 | 750 | 750 | 750 |
| h_c [mm] | 750 | 750 | 750 | 750 |
| A_g [mm^2] | 562500 | 562500 | 562500 | 562500 |
| f'_c [MPa] | 25 | 25 | 25 | 25 |
| f_y = f_{yt} [MPa] | 420 | 420 | 420 | 420 |
| P_u/(A_g f'_c) | 0,359 | 0,270 | 0,359 | 0,270 |
| φ | 1,0 | 1,0 | 1,0 | 1,0 |
| P_u/(φ A_g) [MPa] | 8,97 | 6,76 | 8,97 | 6,76 |
| A_{st} (capitel) [mm^2] | 9820,0 | 9820,0 | 9820,0 | 9820,0 |
| A_{st} (base) [mm^2] | 9820,0 | 9820,0 | 9820,0 | 9820,0 |
| ρ_w | 0,0065 | 0,0065 | 0,0065 | 0,0065 |
| v_b [MPa] | 0,68 | 0,68 | 0,68 | 0,68 |
| v_c [MPa] | 1,38 | 1,12 | 1,38 | 1,12 |
| M_n (capitel) [kNm] | 2056,6 | 1951,2 | 2056,6 | 1951,2 |
| M_n (base) [kNm] | 2056,6 | 1951,2 | 2056,6 | 1951,2 |
| M_{col}^o (capitel) | 3155,1 | 2844,9 | 3155,1 | 2844,9 |
| M_{col}^o (base) | 3155,1 | 2844,9 | 3155,1 | 2844,9 |
| V_u [kN] | 1705,4 | 1537,8 | 1705,4 | 1537,8 |
| 1,7 V_E [kN] | V_u > 1,7 × 186,8 = 317,6 kN | V_u > 1,7 × 186,8 = 317,6 kN | V_u > 1,7 × 296,9 = 504,7 kN | V_u > 1,7 × 296,9 = 504,7 kN |
| v_n [MPa] | 3,79 | 3,42 | 3,79 | 3,42 |
| v_n − v_c [MPa] | 2,41 | 2,30 | 2,41 | 2,30 |
| s_h [mm] | 90 | 90 | 90 | 90 |
| A_v [mm^2] | **388** | 369 | **388** | 369 |

Integración de la armadura: **estribos: 4 ramas d_b 12 + 1 rama d_b 10 (A_{v real} = 531,0 mm^2)**

*Nota de transcripción:* el desarrollo de la zona crítica de la base adopta, en cambio, 4 ramas d_b 12 + 1 rama d_b 8 cada 100 mm (A_{v real} = 502 mm^2), que es lo que muestra la Fig. 35.

**Tabla A: Resumen de los criterios principales para el diseño de**  
**la armadura transversal (estribos) en columnas.**

| Zona de diseño de la columna | Confinamiento: A_{sh} | Confinamiento: s_{h,máx} | Pandeo: A_{te} | Corte: v_c |
|---|---|---|---|---|
| **Zona Crítica (I)**: «zona de formación potencial de rótulas plásticas» | Se calcula A_{sh} con la expresión **(2.3-18) R.II.** Artículo: **[2.3.9.1.(b)(i)] R.II.** P_u: carga axial máxima de diseño | s_h < 6 d_b y s_h < ¼ d_c ó ¼ h_c. Emplear el valor de s_h que resulte menor. Artículo: **[2.3.9.1.(b)(ii)] R.II.** | Se calcula A_{te} con la expresión **(2.2-10) R.II.** Artículo: **[2.2.7.(a)(b)]; [2.3.9.1.(b)(iii)] R.II.** | Si $\dfrac{P_u}{\phi A_g} < 0{,}1 f'_c \Rightarrow v_c = 0$. Si $\dfrac{P_u}{\phi A_g} > 0{,}1 f'_c$, v_c se calcula con la expresión **(2.3-24) R.II.** Artículo: **[2.3.11.1.(a)] R.II.** |
| **Zona Crítica (II)**: «zona protegida de la formación potencial de rótulas plásticas» | Se calcula A_{sh} con el 70% del valor que se obtiene de la expresión **(2.3-18) R.II.** Artículo: **[2.3.9.1.(c)] R.II.** P_u: carga axial máxima de diseño | s_h < 6 d_b y s_h < ¼ d_c ó ¼ h_c. Emplear el valor de s_h que resulte menor. Artículo: **[2.3.9.1.(b)(ii)] R.II.** | Se calcula A_{te} con la expresión **(2.2-10) R.II.** Artículo: **[2.2.7.(a)(b)]; [2.3.9.1.(d)] R.II.** | Si $\dfrac{P_u}{\phi A_g} < 0{,}1 f'_c \Rightarrow v_c = 0$. Si $\dfrac{P_u}{\phi A_g} > 0{,}1 f'_c$, v_c se calcula con la expresión **(2.3-24) R.II.** Artículo: **[2.3.11.1.(a)] R.II.** |
| **Zona Normal**: «entre las zonas críticas» | Se calcula A_{sh} como el 70% de la correspondiente a la zona crítica. **Zona Crítica (I):** se calcula con el 70% del valor de A_{sh} que se obtiene de la expresión **(2.3-18) R.II.** **Zona Crítica (II):** se calcula con el 50% del valor de A_{sh} que se obtiene de la expresión **(2.3-18) R.II.** Artículo: **[2.3.9.2.(ii)] R.II.** P_u: carga axial máxima de diseño | s_h < 10 d_b y s_h < 1/3 d_c ó 1/3 h_c. Emplear el valor de s_h que resulte menor. Artículo: **[2.3.9.2.(i)] R.II.** | Se calcula A_{te} con el 70% del valor que se obtiene de la expresión **(2.2-10) R.II.** Artículo: **[2.2.7.(a)(b)]; [2.3.9.2.(ii)] R.II.** | Se calcula v_c mediante las ecuaciones **(2.3-25)** o **(2.3-26) R.II.**, según corresponda. Artículo: **[2.3.11.1.(b)(i)(ii)] R.II.** |

**Nota:** La sección de armadura transversal (estribos) a colocar en la columna, será la mayor que resulte por confinamiento Ash, por pandeo Ate o por corte Av. Es importante destacar que los estribos dispuestos para confinamiento y pandeo contribuyen a la resistencia al corte (2.3.9.3.)R.II.

#### 1.5.6. Empalmes

**[2.3.13., R.II.]**

No se permiten los empalmes de las barras longitudinales de columnas en zonas de formación potencial de rótulas plásticas. En las zonas críticas de columnas protegidas contra la formación de rótulas plásticas si es permitido.

**[2.3.13.1., R.II.]** Es conveniente que las barras longitudinales de las columnas del primer piso donde se espera se formen rótulas plásticas en el capitel y base de las mismas, no se empalmen en toda la altura de la columna. En caso que sea necesario empalmar las barras longitudinales, los empalmes deberán realizarse dentro del cuarto medio de la altura de la columna.

Por encima del primer piso, en general, en los extremos (capitel y base) de las columnas no se espera que se formen rótulas plásticas, pues estas zonas están protegidas para tal fin. En estos casos, los empalmes pueden realizarse en las zonas denominadas críticas.

En la Fig.38, se indica esquemáticamente las zonas reglamentarias de ejecución de los empalmes correspondientes a columnas del primer piso y por encima de este.

![](figuras/fig-p224-1.jpg)

*Descripción de la figura:* columna entre los niveles 0 y 2, con los empalmes alternados. En el primer piso, donde la base es «zona con rótula plástica», los empalmes se ubican en la «zona de centros de empalme», cerca de la mitad de la altura. Encima de los niveles 1 y 2, «zona sin rótula plástica», los empalmes se hacen apenas por encima de la losa. A la derecha, detalle de la barra φ doblada: pendiente máxima 1:6 (ángulo α con el eje de la columna) y dos estribos en el doblez.

**Fig. 38: ZONAS DE EMPALMES DE ARMADURAS**  
**LONGITUDINALES EN COLUMNAS**

**[2.3.12.5., R.II.]** El Proyecto del nuevo Reglamento establece que cuando se desarrollen rótulas plásticas en las columnas, las barras longitudinales que pasen por un nudo deberán extenderse rectas a través de los mismos. En los casos en que no se desarrollen rótulas plásticas en las columnas, la pendiente de las barras inclinadas con el eje de la columna no deberá exceder de 1:6. En estos casos deberán disponerse estribos horizontales en el doblez que soporten 1,5 veces el empuje horizontal desarrollado por las barras de la columna a la tensión de fluencia; los estribos a incluir deberán agregarse a los necesarios para resistir el esfuerzo de corte.

Se intenta con esta prescripción prevenir la posibilidad del pandeo lateral de barras en el doblez de salientes cuando las barras están en compresión, o la pérdida del recubrimiento de hormigón cuando las barras están en tracción.

El empuje horizontal desarrollado por las barras de las columna a la tensión de fluencia, viene dado por:

$$ E_h (\text{Empuje horizontal}) = 1{,}5 A_s f_y\, \text{sen}\, \alpha $$

donde:

$$ A_s = 491\ mm^2 \; (d_b\, 25) $$

$$ f_y = 420\ MPa $$

α ≅ 9,5º ángulo de inclinación de la barra (p = 1: 6)

$$ E_h = 1{,}5 \times 420\ MPa \times 10^{-3} \times 491\ mm^2 \times \text{sen } 9{,}5^\circ $$

$$ E_h = 51{,}1\ kN $$

Si se adopta un estribo de d_b = 10mm, resulta:

$$ \text{N.º ramas} = \dfrac{E_h}{A_{est} f_y} $$

$$ \text{N.º ramas} = \dfrac{51{,}1\ kN \times 10^3}{78\ mm^2 \times 420\ MPa} $$

Nº ramas = 1,56 ⇒ 2ramas

Por lo tanto, cuando se empalmen las barras longitudinales de columnas de diámetro d_b = 25mm, es necesario colocar dos ramas de estribos  
d_b = 10mm en el comienzo del doblez (inclinación) de la barra, como se indica en el siguiente esquema:

![](figuras/fig-p226-2.jpg)

*Descripción de la figura:* empalme de dos barras de columna: la barra de d_b = 25 mm se dobla con pendiente máxima p_{máx} = 1:6 (ángulo α) para quedar junto a la barra inferior. En el comienzo del doblez hay 2 ramas de estribos d_b 10.

Cuando las barras longitudinales de columnas a empalmar sean de diámetro d_b = 20mm el número de ramas de estribos a colocar en el doblez de la barra resulta igual a 1.
