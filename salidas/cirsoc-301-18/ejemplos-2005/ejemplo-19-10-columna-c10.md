# Ejemplo 19 (nave con entrepiso), parte 10: columna C10 del pórtico P3

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 72–77.*

**DIMENSIONAMIENTO DE LA COLUMNA DEL PORTICO P_3 (C_{10})**

![](figuras/fig-p251-1.jpg)

*Descripción de la figura:* columna C10 de 800 cm, articulada en los extremos, con la viga VT4 de 150 cm de altura en el apoyo. Fuerzas verticales $N_D$ y $N_{Lr}$ hacia abajo y $N_W$ hacia arriba; viento $W_{E-O}$ uniforme en toda la altura.

Los datos de carga son:

D: Peso Propio (cubierta y peso propio columna)  
L_r: sobrecarga de techo  
W: viento O-E (más desfavorable)  
Las acciones de la viga VT_4 sobre la columna C_{10} y el peso propio de la columna son

N_D = 5. 8,4 .(0,29 + 0,035)+(8,4. 0,325) + 2 = 18,38 kN

N_{Lr} = 0,30. 5. 8,4 = 12,6 kN

$$ N_{w} = [(0{,}90 \cdot 075 + 0{,}6 \cdot 0{,}25) \cdot 0{,}65 \cdot 8{,}4 \cdot 5] = 22{,}52 \text{ kN} $$

*Nota de transcripción:* «075» es del original [sic]; la cuenta corresponde a 0,75.

Debido al viento lateral, la columna está solicitada a flexión. La columna está biarticulada. Resulta:

q = 0,65. 1,10. 5= 3,58 kN/m

![](figuras/fig-p251-3.jpg)

*Descripción de la figura:* columna como viga biarticulada de 800 cm con carga uniforme q y reacciones $R_A$ y $R_B$; corte Q lineal, $Q_a$ y $Q_b$ en los apoyos; momento M parabólico con el máximo en el centro.

$$ M_{1} = \dfrac{q \cdot L^{2}}{8} = \dfrac{3{,}58 \cdot 8^{2}}{8} = 28{,}64\text{ kNm} $$

Las combinaciones de acciones según el Capítulo A Sección A.4.2, para este caso, son los siguientes.

**1,4 D (A.4-1) 1,2 D + 1,6 L_r (A.4-3) 0,9 D + 1,3 W + 0,5 L_r (A.4-4)**

0,9 D ± 1,3 W (A.4-6)

Se realizan las combinaciones de acciones para obtener la resistencia requerida para la columna C_{10}.

1- 1,4. N_D = 1,4. 18,38 = 25,73 kN(compresión)  
2- 1,2 N_D + 1,6 L_r = 1,2. 18,38 + 1,6. 12,6 = 42,22 kN (compresión) 3- 1,2 N_D - 1,3 N_w + 0,5 N_{Lr} = 1,2. 18,38 – 1,3. 22,62 + 0,5. 12,6 = 1,05 kN(tracción) 1,3 M = 1,3. 28,64 = 37,23 kNm  
4- 0,9 N_D - 1,3 N_W = 0,9. 18,38 – 1,3. 22,52 =12,73 kN(tracción)  
M = 37,23 kN.m  
Se plantea la columna como una sección armada de chapa, de forma rectangular.

Las dimensiones y propiedades mecánicas son

A_g = (14. 0,32. 2+ 34.0,32. 2) = 30,72 cm^2

![](figuras/fig-p252-1.jpg)

*Descripción de la figura:* sección armada de chapa, rectangular: dos platabandas de 14,00 × 0,32 y dos almas de 34,00 × 0,32, a 1,00 de los bordes de las platabandas y con 11,36 libres entre ellas. Ejes x-x e y-y. Dimensiones en cm.

$$ I_{x} = \left[14 \cdot 0{,}32 \cdot 17{,}16^{2} + \dfrac{34^{3} \cdot 0{,}32}{12}\right] \cdot 2 = 4\,735 \text{ cm}^{4} $$

i_x = 12,41cm Z_x = 338,7 cm^3 S_x = 273,4 cm^3

$$ I_{y} = \left[34 \cdot 0{,}32 \cdot 5{,}68^{2} + \dfrac{14^{3} \cdot 0{,}32}{12}\right] \cdot 2 = 848{,}4 \text{ cm}^{4} $$

S_y = 121,2 cm^3  
i_y = 5,26 cm

Se deberá verificar la combinación 2 (compresión centrada, Capítulo E) y la combinación 4 (flexotracción, Sección H.1.1 ;ecuaciones de interacción).

**I) Verificación combinación 2 (Compresión axil)**

Las esbelteces resultan

$$ \lambda_{x} = \dfrac{k_{x} \cdot L}{r_{x}} = \dfrac{1 \cdot 800}{12{,}41} \cong 64{,}5 < 200 \qquad \text{(\textbf{VERIFICA} Sección B.7)} $$

$$ \lambda_{y} = \dfrac{k_{y} \cdot L}{r_{y}} = \dfrac{1 \cdot 450}{5{,}26} \cong 86 < 200 \qquad \text{(\textbf{VERIFICA} Sección B.7)} $$

Se verifica la esbeltez local para determinar el factor Q de la sección. De acuerdo al caso 12 de la Tabla B.5-1(\*)

$$ \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

$$ \text{Esbeltez del alma: } \lambda_{w} = \dfrac{34}{0{,}32} = 106{,}3 > 43{,}4 \;\to\; \lambda_{w} > \lambda_{r} \;\Rightarrow\; \text{alma esbelta} $$

$$ \text{Esbeltez del ala: } \lambda_{f} = \dfrac{13}{0{,}32} = 40{,}7 < 43{,}4 \;\to\; \lambda_{f} < \lambda_{r} \;\Rightarrow\; \text{ala no esbelta} $$

La sección tiene elementos con λ menores a λ_r luego es sección con elementos rigidizados esbeltos (Sección A-B.5.3.b). Para determinar el factor Q_a se procede por tanteos. Se propone Q_a=0,85

Se determina la esbeltez reducida λ_c para la mayor esbeltez

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \cdot 86 \cdot \sqrt{\dfrac{235}{200\,000}} \cong 0{,}94 $$

$$ \text{Para } \lambda_{c} \cdot \sqrt{Q} = 0{,}94 \cdot \sqrt{0{,}85} = 0{,}867 < 1{,}5 $$

$$ F_{cr} = Q \cdot \left(0{,}658^{Q \cdot \lambda_{c}^{2}}\right) \cdot F_{y} = 0{,}85 \cdot \left(0{,}658^{0{,}85 \cdot 0{,}94^{2}}\right) \cdot 235 = 145{,}87 \text{ MPa} \tag{A-B.5-15} $$

La máxima tensión será φ.F_{cr} = 0,85. 145,87 = 123,99 MPa, luego se determina b_e para el alma con la ecuación (A-B.5-12)\*

$$ b_{e} = \dfrac{855 \cdot t}{\sqrt{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right) \cdot \sqrt{f}}\right] = \dfrac{855 \cdot 0{,}32}{\sqrt{123{,}99}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{34}{0{,}32}\right) \cdot \sqrt{123{,}99}}\right] = 21{,}46 \text{ cm} $$

El área efectiva resulta A_{ef} = 30,72 – ( 34 – 21,46).0,32 .2 = 22,69 cm^2

$$ \text{El factor de reducción } Q_{a} = \dfrac{A_{ef}}{A_{g}} = \dfrac{22{,}69}{30{,}72} = 0{,}74 < Q_{a} \text{ supuesto.} $$

Se propone un segundo tanteo Q_a = 0,75

$$ \text{Para } \lambda_{c} \cdot \sqrt{Q} = 0{,}94 \cdot \sqrt{0{,}75} = 0{,}814 < 1{,}5 $$

$$ F_{cr} = Q \cdot \left(0{,}658^{Q \cdot \lambda_{c}^{2}}\right) \cdot F_{y} = 0{,}75 \cdot \left(0{,}658^{0{,}75 \cdot 0{,}94^{2}}\right) \cdot 235 = 133{,}56 \text{ MPa} \tag{A-B.5-15} $$

La máxima tensión será φ.F_{cr} = 0,85. 133,56 = 113,53 MPa  
El ancho efectivo resulta:

$$ b_{e} = \dfrac{855 \cdot 0{,}32}{\sqrt{113{,}53}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{34}{0{,}32}\right) \cdot \sqrt{113{,}53}}\right] = 22{,}28 \text{ cm} $$

El área efectiva resulta A_{ef} = 30,72 – ( 34 – 22,28).0,32 .2 = 23,22 cm^2

$$ \text{El factor de reducción } Q_{a} = \dfrac{A_{ef}}{A_{g}} = \dfrac{23{,}22}{30{,}72} = 0{,}756 \approx Q_{a} \text{ supuesto.} $$

Por lo tanto Q_a = 0,75 ⇒ Q= Q_a= 0,75 y F_{cr}=133,56 MPa

Se determina la resistencia de diseño de acuerdo a las Secciones E.2 y A-B.5.3.d, φ_c .P_n, dónde:

φ_c=0.85  
P_n =F_{cr}. A_g. (10^{-1}) (E.2-1)

Entonces la resistencia de diseño a compresión resulta:

R_d = φ_c .P_n = 0,85. 133,56. 30,72. 0,1 = 348,8 kN > N_u = 42,22 kN VERIFICA

**II) Verificación Combinación 4(flexotracción)**

**Resistencia nominal a Tracción**

De acuerdo a Sección D-1 los estados límites son la fluencia de la sección bruta y la rotura de la sección neta.  
Para la fluencia

φ_t=0,90  
P_n = F_y. A_g. (10^{-1}) = 235. 30,72. 0,1 =721,92 kN

Para la rotura  
φ_t=0,75  
P_n = F_u. A_e. (10^{-1})

De acuerdo Sección B.2. y A_n = A_g y por Sección B.3., A_e = A_n, por lo tanto A_e = A_g

P_n = 370. 30,72. 0,1 = 1136,64 kN

Por lo tanto, la resistencia de diseño a tracción resulta el menor valor de:

R_d = 0,9. 721,92 = 649,73 kN  
R_d = 0,75. 1136,64 = 852,48 kN

**R_d = 649,73 kN**

**Resistencia nominal a flexión**

**a - Pandeo local de ala**

De acuerdo a Tabla B-5-1(\*) - Caso 10

$$ \lambda = \dfrac{b}{t} = \dfrac{13}{0{,}32} = 40{,}7 $$

$$ \lambda_{p} = \dfrac{500}{\sqrt{F_{y}}} = \dfrac{500}{\sqrt{235}} = 32{,}61 \qquad \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

λ_p <λ < λ_r ⇒ Ala no compacta⇒Sección A-F.1 de Tabla A-F.1.1

$$ M_{n} = M_{p} - (M_{p} - M_{r})\left(\dfrac{\lambda - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right) \le M_{p} \tag{A-F.1-3} $$

M_p = Z_x. F_y. 10^{-3} = 338,7. 235. 10^{-3} = 79,59 kN m

M_r = F_y. S_{eff}. 10^{-3}

Se determina el modulo resistente S_{eff}. La máxima tensión f = F_y =235 MPa.

El ancho efectivo b_e = b por ser (b/t) < λ_r

Por lo tanto S_{eff} = S_x = 121,2 cm^3 [sic: 121,2 es S_y; en la cuenta siguiente se usa S_x = 273,4]

M_r = 235. 273,4. 10^{-3} = 64,25 kN m

$$ M_{n} = 79{,}59 - (79{,}59 - 64{,}25)\left(\dfrac{40{,}7 - 32{,}61}{43{,}4 - 32{,}61}\right) = 68{,}09 \text{ kNm } \le M_{p} $$

**M_n= 68,09 kN m**

**b - Pandeo local de alma**

Aplicamos Tabla B.5-1(\*) - caso 9, conservadoramente para flexotracción.

Se debe verificar según la observación (h) de la tabla que:

$$ \dfrac{A_{f}}{A_{w}} = \dfrac{14 \cdot 0{,}32 \cdot 2}{29 \cdot 0{,}20 \cdot 2} = 0{,}77 < 2 \qquad \textbf{VERIFICA} $$

*Nota de transcripción:* «29 · 0,20» es del original [sic]; el alma adoptada es de 34 × 0,32, con la que la relación da 0,41 y también verifica.

$$ \dfrac{h}{t_{w}} = \dfrac{34}{0{,}32} = 106{,}3 $$

Por lo tanto

$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}} = 109{,}59 $$

λ< λ_p ⇒ La sección se plastifica

De Tabla A-F.1.1.

$$ M_{n} = M_{p} $$

M_p = Z_x. F_y. 10^{-3} = 338,7. 235. 10^{-3} = 79,59 kN m

**M_n= 79,59 kN m**

**c - Pandeo lateral Torsional**

Cargas en el alma

L_b = 4,5 m

$$ \lambda_{p} = \dfrac{L_{p}}{r_{y}} \;\Rightarrow\; L_{p} = \lambda_{p} \cdot r_{y} \qquad \lambda_{p} \text{ de Tabla A-F.1-1} $$

$$ L_{p} = \dfrac{26 \cdot r_{y}}{M_{p}} \cdot \sqrt{J \cdot A} = \dfrac{26 \cdot 5{,}26}{79{,}59} \cdot \sqrt{2700{,}6 \cdot 30{,}72} = 495\text{ cm} \qquad \text{(F.1-5)*} $$

$$ \text{dónde: } J = \dfrac{2 \cdot (b \cdot h)^{2}}{(b/t_{1}) + (h/t_{2})} = 2700{,}6 \text{ cm}^{3} $$

*Nota de transcripción:* «cm³» es del original [sic]; J se mide en cm⁴.

Por lo tanto L_b =450< L_p=495 ⇒ M_n = M_p=79,59 kN.m (A.F.1-1)

De a, b y c la menor resistencia nominal es la que corresponde a “a” ( Pandeo local de ala)

**M_{nx} = 68,09 kN m**

**Verificación de la ecuación de interacción**

De acuerdo a la Sección H.1.1:

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{12{,}73\text{ kN}}{649{,}73} = 0{,}02 < 0{,}2 \qquad \text{se aplica la Ecuación H.1-1b} $$

$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \left(\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}}\right) \le 1{,}0 $$

$$ \dfrac{0{,}02}{2} + \dfrac{37{,}23}{0{,}9 \cdot 68{,}09} = 0{,}63 < 1{,}0 \;\Rightarrow\; \textbf{VERIFICA} $$
