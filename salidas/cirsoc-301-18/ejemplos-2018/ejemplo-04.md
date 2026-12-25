# Ejemplo 4. Miembro sometido a tracción con empalme. Unión abulonada tipo deslizamiento crítico

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 13–18.*

**EJEMPLO N°4**

Miembro sometido a tracción con empalme. Unión abulonada con unión tipo deslizamiento crítico.  
Aplicación Capítulos B, D y J.

**Enunciado:**

Dimensionar un perfil doble te (IPB) sometido a tracción; ejecutar un empalme a 3 m del apoyo, dimensionando los cubrejuntas y la unión abulonada. La unión se plantea sólo con cubrejuntas de ala con dos hileras de bulones. La longitud del tensor es de 9,00 m. La fuerza de tracción requerida es T_u=500 kN, la fuerza de tracción en servicio T=345 kN. El acero del perfil y de la chapa del cubrejunta tiene F_y=235 MPa y F_u=370 MPa.  
Los bulones son de calidad ISO 8.8.

![](figuras/fig-p013-1.jpg)

*Descripción de la figura:* tensor de 900 cm entre dos apoyos, traccionado con $T_u$ en los extremos, con el empalme (x) a 300 cm de un apoyo y 600 cm del otro. A la derecha, sección doble Te con cubrejuntas en las dos alas y dos filas de bulones. Dimensiones en cm.

**Figura Ej. 4-1**

**1) Dimensionamiento del perfil**

Se supone que las uniones extremas no determinan las dimensiones del tensor.

- Para el Estado Límite de fluencia en la sección bruta (Sección D.2.(a)), la mínima área bruta A_g se obtiene de la Ecuación (D.2-1).

$$ A_{g} = \dfrac{T_{u} \cdot 10}{\phi_{t} \cdot F_{y}} $$

$$ A_{g} = \dfrac{500 \times 10}{0{,}9 \times 235} = 23{,}64 \text{ cm}^{2} \tag{Ej. 4-1} $$

- Para el Estado Límite de rotura en la sección neta, la mínima área neta efectiva A_e necesaria se obtiene de la Ecuación (D. 2-2):

$$ A_{e} = \dfrac{T_{u} \cdot 10}{\phi_{t} \cdot F_{y}} \quad \text{[sic]} $$

*Nota de transcripción:* el original escribe $F_y$; para la rotura en la sección neta corresponde $F_u$, que es el valor (370 MPa) usado en la cuenta.

$$ A_{e} = \dfrac{500 \times 10}{0{,}75 \times 370} = 18{,}02 \text{ cm}^{2} \tag{Ej. 4-2} $$

Se adopta como criterio de proyecto (Sección D.3.(2)(a))

$$ U = 1 - \dfrac{\bar{x}}{L} = 0{,}85 $$

El área neta A_n mínima necesaria según Sección D.3.(2)(a) (la fuerza de tracción se trasmite sólo por las alas y por bulones.)

$$ A_{n} = \dfrac{A_{e}}{U} \qquad \text{de Ec. (D.3-1)} $$

de (Ej. 4-2)

$$ A_{n} = \dfrac{18{,}02}{0{,}85} = 21{,}20 \text{ cm}^{2} \tag{Ej. 4-3} $$

De acuerdo a Sección D.1, la esbeltez máxima de un elemento traccionado es 300. Luego el radio de giro mínimo del perfil será (con k=1 y L=900cm)

$$ r_{y} = \dfrac{900}{300} = 3{,}0 \text{ cm} $$

Se adopta un perfil IPB 120 (según IRAM-IAS U 500-215-2) con

A_g = 34 cm^2 Area del perfil > A_g = 23,64 de (Ej. 4-1) VERIFICA fluencia en sección bruta  
r_{min} = 3,06 cm radio de giro mínimo del perfil  
t_f = 11,0 mm espesor del ala del perfil

**Fig. Ej. 4-2**

![](figuras/fig-p014-4.jpg)

*Descripción de la figura:* perfil IPB 120: altura 120 mm, ancho de ala 120 mm, $t_f$ = 11 mm, $t_w$ = 6,5 mm.

Se predimensiona la unión abulonada con dos filas de 5 bulones de diámetro 14mm,  
calidad ISO 8.8. (Ver Figura 4-3)  
Se adoptan agujeros normales. De Tabla J.3.3 → diámetro nominal del agujero= 16 mm.

Según Sección (B.4.2.2), el diámetro de cálculo (d_{cal}) es 2mm mayor que el diámetro nominal (d_{nom}) del agujero, por lo tanto:

d_{nom}=16 mm d_{cal}=16+2=18 mm = 1,8 cm

El área neta del perfil A_n = A_g – d_{cal}. t_f. N° = 34,0 – 1,8 x 1,1 x 4 = 26,08 cm^2 > 21,20 cm^2 de (Ej. 4-3) VERIFICA rotura en sección neta.

A partir del valor de U adoptado se determina la distancia mínima entre centros de bulones extremos (L). Se determina aproximadamente la distancia x̄ según Figura D.3-1(a) considerando como Te la mitad del perfil IPB. (Ver Figura 4-3)

A_1 = 12 x 1,1 = 13,2 cm^2  
A_2 = (34 – 13,2x2). 0,5 = 3,8 cm^2

$$ \bar{x} = \dfrac{13{,}2 \times 1{,}1 \times 0{,}5 + 3{,}80 \times (4{,}9 \times 0{,}5 + 1{,}1)}{13{,}2 + 3{,}80} = 1{,}22 \text{ cm} $$

El coeficiente de reducción es:

$$ U = 1 - \dfrac{1{,}22}{L} = 0{,}85 $$

de dónde

$$ L = \dfrac{1{,}22}{(1 - 0{,}85)} = 8{,}13 \text{ cm} $$

![](figuras/fig-p015-2.jpg)

*Descripción de la figura:* vista del ala superior con el cubrejunta de ancho $b_p$ y dos filas de cinco bulones a cada lado del empalme; $L$ es la distancia entre bulones extremos de cada lado y entre los dos grupos hay 5 cm. Media sección considerada como Te, con las áreas $A_1$ (ala) y $A_2$ (mitad del alma) y la distancia $\bar{x}$ de la cara exterior del ala a su centro de gravedad; $t_p$ es el espesor del cubrejunta.

**Figura Ej. 4-3**

Se adopta d_b =25 mm, s = 45 mm, L = 4 x 4,5 = 18 cm > 8,13 cm

Resulta

$$ U = 1 - \dfrac{1{,}22}{18} = 0{,}93 > 0{,}9 \qquad \text{Debe ser } U \le 0{,}9 \qquad \text{Se adopta } U = 0{,}9 $$

Se verifican separación y distancias mínimas y máximas (Sección J.3.3., J.3.4 y J.3.5)  
s_{MIN}= 3.d = 3 x 1,4 = 4,2 cm = 42 mm < 45 mm (VERIFICA)  
s_{MAX} = 24 x 11 x 0,1= 26,4 cm = 264 mm ó 300 mm > 45 mm (VERIFICA)  
d_{bmin} = 1,75. d = 1,75 x1,4 = 2,45 cm = 24,5 mm < 25 mm (VERIFICA)  
d_{bmax} = 12 .x1,1 = 13,2 cm =132 mm ó 150 mm > 25 mm (VERIFICA)

Con el perfil adoptado, las Resistencias de Diseño son:

- Para fluencia en la sección bruta

R_d = φ R_n = φ. A_g,F_y .0,1 = 0,9x34x235x0,1 = 719 kN > T_u = 500 kN ⇒ VERIFICA

- Para rotura en la sección neta

R_d = φR_n = φ.A_e.F_u.0,1= 0,75x(0,9.x26,08)x370x0,1 = 651 kN > T_u = 500 kN ⇒ VERIFICA

- Para el Estado Límite de Rotura de bloque de corte se aplica Sección J.4-3 (Figura Ej. 4-4).

Las áreas netas y brutas de corte y tracción por ala son

A_{nv} = (4,5x4+2,5-4,5 x1,8) x 1,1x2 = 27,28 cm^2 área neta de corte  
A_{gv} = (4,5x4+2,5) x 1,1x2 = 45,1 cm^2 área bruta de corte  
A_{nt} = (2,75 – 1,8x0,5) x 1,1x2 = 4,07 cm^2 área neta a tracción  
A_{gt} = 2,75x1,1x2 = 6,05 cm^2 área bruta a tracción

La Resistencia de Diseño a la Rotura de bloque de corte se determina de acuerdo a la siguiente ecuación:

$$ \phi \cdot R_{n} = \phi [(0{,}6F_{u}A_{nv} + U_{bs}F_{u}A_{nt})(10^{-1}) \le (0{,}6F_{y}A_{gv} + U_{bs}F_{u}A_{nt})(10^{-1})] \qquad \text{Ec. (J.4-5)} $$

U_{bs}= 1,0 (tracción uniforme) φ = 0,75

$$ \left[(0{,}6 \times 370 \times 27{,}28 + 1{,}0 \times 370 \times 4{,}07)(10^{-1}) = 756{,}20 \text{ kN}\right] $$

$$ \left[(0{,}6 \times 235 \times 45{,}1 + 1{,}0 \times 370 \times 4{,}07)(10^{-1}) = 786{,}5 \text{ kN} > 756{,}2 \text{ kN}\right] $$

$$ \text{Luego por ala } \phi R_{n} = 0{,}75 \times 756{,}2 \text{ kN} = 567{,}15 \text{ kN } > T_{u}/2 = 250 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

Rotura de bloque de corte

![](figuras/fig-p016-4.jpg)

*Descripción de la figura:* ala del perfil con los bloques de corte rayados en los dos bordes, de 27,5 mm de ancho cada uno, con las filas de bulones separadas 65 mm.

**Figura Ej. 4-4**

**2) Dimensionamiento del cubrejunta de ala**

Se proponen las siguientes dimensiones para la chapa del cubrejunta (ver Figura Ej. 4-3)

$b^c_f$ = 12 cm = (igual ancho que el perfil)  
$t^c_f$ = 1,42 cm = (9/16 “)

Se adoptó una unión abulonada con 2 filas de 5 bulones de diámetro 14 mm (ver Figura Ej. 4-3).

Las áreas bruta y neta del cubrejunta (superior e inferior) son  
A_g = 12 .x1,42 x2 = 34,08 cm^2  
A_n = ( 34,08 – 4 x 1,8 x1,42) = 23,86 cm^2

Las Resistencias de Diseño son:

- Fluencia en la sección bruta

R_d = φ R_n = φ. A_g F_y .0,1 Ec. (D.2-1)

$$ R_{d} = \phi R_{n} = 0{,}9 \times 34{,}08 \times 235 \times 0{,}1 = 720{,}8 \text{ KN } > T_{u} = 500 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

- Rotura en la sección neta

R_d = φ R_n = φ. A_n F_u .0,1 Ec. (D.2-2)

$$ R_{d} = \phi R_{n} = 0{,}75 \times 23{,}86 \times 370 \times 0{,}1 = 662{,}6 \text{ kN } > T_{u} = 500 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

- Por Rotura de bloque de corte (Sección J.4.3.)

Siendo $b^c_f$ = b_f y el espesor del cubrejunta $t^c_f$ mayor que el espesor del ala del perfil, la Resistencia de Diseño para el Estado Límite será mayor que la del ala del perfil por lo que no es necesario verificarla.

**3) Verificación de los medios de unión**

Se verificarán los bulones predimensionados de la unión de DESLIZAMIENTO CRITICO para cargas de servicio. Los bulones propuestos son de diámetro 14 mm, tipo ISO 8.8 (su longitud será tal que la rosca quede excluida del plano de corte). (ver Sección J.3.) (Figura Ej. 4-5).

![](figuras/fig-p017-1.jpg)

*Descripción de la figura:* cubrejunta de ala con dos filas de cinco bulones a cada lado del empalme: 230 mm por lado; en la dirección de la fuerza, 25 mm al borde, cuatro separaciones de 45 mm y 25 mm al eje del empalme; en la transversal, 27,5 mm, 65 mm y 27,5 mm.

**Figura Ej. 4-5**

- La Resistencia de Diseño al deslizamiento (corte) de bulones de alta resistencia en uniones de deslizamiento crítico es (Sección J.3.8) para un bulón:

R_{d1} = φ R_{str} = φ.D_u.μ.h_f.T_b.N_s Ec. (J.3-4)

siendo:  
D_u = 1,13 μ = 0,30 (Superficie clase A) h_f = 1,0 (no hay chapas de relleno)  
T_b = 67 kN (Tabla J.3-1, bulones ISO 8.8, diámetro 14 mm)  
N_s = 1,0 (una superficie de rozamiento)  
φ = 1,0 (agujeros normales)

R_{d1} = 1x1,13x0,30x1,0x67x1,0 = 22,71 kN por bulón.

Siendo (5 x 2 x 2 = 20 ) bulones,

R_d = 22,71 x 20 = 454,2 kN > 345 kN (T servicio) (VERIFICA)

- Se verifican los bulones como unión TIPO APLASTAMIENTO para cargas mayoradas con Secciones J.3.6 (Resistencia al corte) y J.3.10 (Resistencia al aplastamiento de la chapa en los agujeros).

(a) Resistencia de diseño al corte (Sección J.3.6) (Tabla J.3-2)

R_d= φ. F_{nv}. A_b. (10^{-1}) para un bulón

R_d= 0,75 x 415 x 1,539 x 10^{-1} = 47,90 kN/bulón (Ej. 4-4)

(b) La Resistencia al aplastamiento de la chapa en los agujeros (ver Sección J.3.10.) es:

Por ser los agujeros normales y al considerar en el proyecto la deformación alrededor del agujero para cargas de servicio (deformación no permitida), se adopta la siguiente ecuación (Sección J.3.10(a))

R_d = φ.R_n φ = 0,75  
R_n = 1,2. L_c. t. F_u. 0,1 ≤ 2,4. d. t. F_u. 0,1 por cada bulón Ec.(J.3-6a)

Para bulón extremo del perfil (ala de menor espesor que chapa de empalme):

R_n = 1,2 x (2,5 – 0,5x1,6) x 1,1 x 370x 0,1= 83,03 kN < 136,75 = 2,4 x 1,4 x1,1x370 x 0,1

R_d = 0,75x83,03 = 62,27 kN (Ej. 4-5)

Para bulones internos del perfil:

R_n = 1,2 x (4,5 – 1,4) x 1,1 x 370x 0,1= 151,4 kN > 136,75 = 2,4 x 1,4 x1,1x370 x 0,1

R_d = 0,75x136,75 = 102,56 kN (Ej. 4-6)

La Resistencia efectiva de cada bulón es la menor entre la Resistencia al corte y la Resistencia al aplastamiento de la chapa

Para bulón extremo De (Ej. 4-4) y (Ej. 4-5) R_{d1} = 47,90 kN  
Para bulones internos De (Ej. 4-4) y (Ej. 4-6) R_{d2} = 47,90 kN

Para la unión la Resistencia Efectiva del grupo de bulones es la suma de las Resistencias efectivas de los bulones individuales. (Sección J.3.10).

$$ R_{d} = 4 \cdot R_{d1} + 16 \cdot R_{d2} = 4 \times 47{,}90 + 16 \times 47{,}90 = 958 \text{ kN } > T_{u} = 500 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$
