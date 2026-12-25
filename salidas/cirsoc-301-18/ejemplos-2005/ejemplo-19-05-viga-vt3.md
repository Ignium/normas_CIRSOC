# Ejemplo 19 (nave con entrepiso), parte 5: viga reticulada VT3

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 34–38.*

**DIMENSIONAMIENTO DE VIGA VT3 (PÓRTICO P_2)**

Se propone la viga VT3 con una viga reticulada. La sección de los cordones, diagonales y montantes están formados por dos perfiles ángulo unidos por forros discontinuos soldados (sección armada del Grupo II). El acero del perfil y de los forros es de F_y = 235 MPa y F_u = 370 MPa.  
El esquema de la viga es el siguiente.

![](figuras/fig-p213-1.jpg)

*Descripción de la figura:* viga reticulada VT3 de 1680 cm de luz y 150 cm de altura, con paneles de 140 cm. Cordones, diagonales y montantes de dos ángulos en forma de T (ejes x-x e y-y), unidos por forros cada 46,9 cm entre chapas de nudo. Arriostramiento del cordón inferior con tornapuntas desde las correas, cada 300 cm. Dimensiones en cm.

**Figura Ej.19-21**

De acuerdo a la resolución del Pórtico P_2 (ver pág. Ej.19-25) desde las combinaciones de acciones resultarán las siguientes resistencias requeridas para cada elemento.

Cordón Inferior: N_c = -40,794 kN  
N_T = 105,82 kN

Cordón Superior: N_c = -110,83 kN

Diagonal: N_c = -26,24 kN  
N_T = 47,37 kN

Montante: N_c = -36,324 kN

**I- Dimensionamiento del cordón superior**

Las longitudes de pandeo se determinan de acuerdo a la Sección C.2.3. (ver Figura Ej.19-1 y Ej.19-3).  
Alrededor del eje x-x L_{px} = k_x. L = 1. 140 / cos(α) = 140,6 cm  
Alrededor del eje y-y L_{py} = k_y. L = 1. 420 / cos(α) = 421,8 cm

- Pandeo alrededor del eje x-x

Se predimensiona la sección con λ = 100 (λ<200 verifica Sección B.7).

Para el pandeo alrededor del eje x-x (eje material) (Ver Sección E.4.2.) el radio de giro necesario para λ=100 es

$$ r_{x} = \dfrac{k_{x} \cdot L_{x}}{\lambda_{x}} = \dfrac{1 \cdot 140{,}6}{100} = 1{,}41 \text{ cm.} $$

De acuerdo a Sección E.2., la resistencia de diseño a compresión para pandeo flexional resulta φ_c. P_n, donde  
φ_c = 0,85  
P_n = F_{crit}. A_g. (10^{-1})

Se determina el factor de esbeltez adimensional (λ_c) de acuerdo a la siguiente ecuación

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r} \cdot \sqrt{\dfrac{F_{y}}{E}} \;\to\; \lambda_{c} = \dfrac{1}{\pi} \cdot 100 \cdot \sqrt{\dfrac{235}{200\,000}} = 1{,}091 \tag{E.2-4} $$

Se supone Q=1 (sección no esbelta).  
Como λ_c < 1,5 la tensión crítica se determina por:

$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \tag{E.2-2} $$

$$ F_{cr} = \left(0{,}658^{1{,}091^{2}}\right) \cdot 235 = 142{,}8 \text{ MPa} $$

La resistencia de diseño resulta:

R_d = 0,85. 142,8. (A_g). 0,1 = 110,93 kN = N_c (resistencia requerida), de dónde

$$ A_{g} = \dfrac{110{,}93}{0{,}85 \cdot 142{,}8 \cdot 0{,}1} = 9{,}14\text{ cm}^{2} $$

Se adopta 2 perfiles “L” 63,5x63,5x6,35 mm. cuyas propiedades son:

A_{g1} = 7,66 cm2 Área del perfil  
I_x = 29,26 cm^4 Momento de inercia alrededor de x-x = y-y  
r_x = 1,954 cm radio de giro alrededor de x-x = y-y.  
e_x = 1,82 cm distancia del centro de gravedad del perfil “L” al borde del ala  
I_z = 12 cm^4 Momento de inercia alrededor del eje de menor inercia  
r_z = 1,25 cm radio de giro alrededor del eje de menor inercia.

Se calculan las relaciones ancho-espesor de alma y ala para verificar el Q adoptado

$$ \lambda_{f} = \dfrac{b}{t} = \dfrac{63{,}5}{6{,}35} = 10 \qquad \text{esbeltez del ala} $$

De acuerdo a tabla B.5-1(\*), para el caso 6

$$ \lambda_{r} = \dfrac{200}{\sqrt{F_{y}}} = \dfrac{200}{\sqrt{235}} = 13{,}05 > 10 $$

Por lo tanto al ser λ_f < λ_r, el ala no es esbelta, y Q=1.

El área total es A_g = 2. 7,66 = 15,32 cm^2 > 9,14 cm^2 (área necesaria) y el radio de giro es r_x = 1,954 cm > 1,41 cm.

La esbeltez alrededor de x es

$$ \lambda_{x} = \dfrac{k_{x} \cdot L_{x}}{r_{x}} = \dfrac{1 \cdot 140{,}6}{1{,}954} \cong 72{,}0 \tag{Ej. 19-1} $$

- Verificación del pandeo alrededor del eje y-y (libre)

Se predimensionan los forros de espesor 7,94 mm.  
El momento de inercia alrededor del eje y-y resulta de acuerdo al teorema de Steiner:

I_y = (29,26 + 7,66. (1,82 + 0,794. 0,5 )^2). 2 = 133,82 cm^4

y el radio de giro r_y = 2,96 cm

De acuerdo a la Sección E.4.2.(b) (uniones intermedias soldadas) la esbeltez modificada de la barra armada λ_{my} es igual a

$$ \lambda_{my} = \sqrt{\left(\dfrac{k \cdot L}{r}\right)_{0}^{2} + 0{,}82 \cdot \dfrac{\alpha^{2}}{(1 + \alpha^{2})} \cdot \left(\dfrac{a}{r_{ib}}\right)^{2}} \tag{E.4-2} $$

siendo:  
L = Longitud no arriostrada del cordón  
a = distancia entre ejes de forros continuos = 46,9 cm  
α = relación de separación

$$ \alpha = \dfrac{h}{2 \cdot r_{ib}} $$

h = distancia entre centros de gravedad de barras medido perpendicularmente al eje de pandeo analizado = (1,82. 2 + 0,794) = 4,434 cm  
r_{ib} = radio de giro de una barra respecto a su eje baricéntrico paralelo al eje y = 1,954 cm

$$ \alpha = \dfrac{4{,}434}{2 \cdot 1{,}954} = 1{,}135 $$

$$ \left(\dfrac{k \cdot L}{r}\right)_{o} = \dfrac{1 \cdot 421{,}8}{2{,}96} = 142{,}5 $$

Entonces

$$ \lambda_{my} = \sqrt{(142{,}5)^{2} + 0{,}82 \cdot \dfrac{1{,}135^{2}}{(1 + 1{,}135^{2})} \cdot \left(\dfrac{46{,}9}{1{,}954}\right)^{2}} = 143{,}4 \tag{Ej.19-2} $$

De (Ej. 19-1) y (Ej. 19-2) la mayor esbeltez es alrededor del eje y.  
Se calcula λ_c

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot 143{,}4 \cdot \sqrt{\dfrac{235}{200\,000}} \cong 1{,}565 $$

Como λ_c > 1,5 la tensión crítica se determina de la siguiente manera:

$$ F_{cr} = \left(\dfrac{0{,}887}{\lambda_{c}^{2}}\right) \cdot F_{y} \tag{E.2.3} $$

$$ F_{cr} = \left(\dfrac{0{,}887}{1{,}565^{2}}\right) \cdot 235 = 85{,}11 \text{ MPa} $$

La resistencia de diseño resulta:

R_d = 0,85. 84,91. 7,66. 2. 0,1 = 110,6 kN > N_u = 110,93 kN [sic: es menor, por 0,3 %] VERIFICA

**II- Dimensionamiento del cordón inferior**

La mayor solicitación en magnitud es de tracción; la solicitación de compresión es menor pero dada la esbeltez fuera del plano puede ser determinante.  
Se dimensionará a tracción y se verificará a compresión.  
Se arriostrará con tornapuntas a fin de lograr la esbeltez necesaria fuera del plano.

El dimensionado a tracción se realiza de acuerdo al Capítulo D.  
Siendo los perfiles del cordón continuos con una sola unión en el centro soldado, el área efectiva A_e es igual al área bruta A_g.  
Para el estado límite de fluencia de la sección bruta, la resistencia de diseño es φ_t.P_n, dónde φ_t = 0,90  
P_n = F_y. A_g. (10^{-1})  
R_d = 0,9. 235. A_g. 0,1 = 105,82 kN

$$ \text{De donde } A_{g} = \dfrac{105{,}82}{0{,}9 \cdot 235 \cdot 0{,}1} = 5{,}00\text{ cm}^{2} $$

Se adoptan dos perfiles ángulo 50,8x50,8x3,2 cuyas propiedades son:

A_{g1} = 3,13 cm2 Área del perfil  
I_x = 7,91 cm^4 Momento de inercia alrededor de x-x = y-y  
r_x = 1,59 cm radio de giro alrededor de x-x = y-y.  
e_x = 1,39 cm distancia del centro de gravedad del perfil “L” al borde del ala  
I_z = 3,18 cm^4 Momento de inercia alrededor del eje de menor inercia  
r_z = 1 cm radio de giro alrededor del eje de menor inercia (z-z).

Se verifica a compresión

$$ \lambda = \dfrac{b}{t} = \dfrac{5{,}08}{0{,}32} = 15{,}88 > \lambda_{r} = 13{,}05 \;\to\; \text{Sección esbelta} $$

Se obtiene Q_s de Sección A-B.5.3.a

$$ \text{Para } \dfrac{200}{\sqrt{F_{y}}} < \dfrac{b}{t} < \dfrac{407}{\sqrt{F_{y}}} \qquad 13{,}05 < 15{,}88 < 26{,}55 $$

$$ Q_{s} = 1{,}34 - 0{,}0017 \cdot \left(\dfrac{b}{t}\right) \cdot \sqrt{F_{y}} \qquad \text{(A-B.5-3) *} $$

$$ Q_{s} = 1{,}34 - 0{,}0017 \cdot 15{,}88 \cdot \sqrt{235} = 0{,}926 $$

Q = Q_s = 0,926

- Pandeo alrededor del eje x-x L_x= 140,6 k_x.L_x=1. 140,6 = 140,6 cm

$$ \lambda_{x} = \dfrac{k_{x} \cdot L_{x}}{r_{x}} = \dfrac{140{,}6}{1{,}59} = 88{,}5 $$

- Pandeo alrededor del eje y-y k.L_y= 280/cosα = 281,3 cm Con forros de espesor 7,94 mm cada 46,9 cm

$$ I_{y} = \left[7{,}91 + 3{,}13 \cdot \left(1{,}39 + \dfrac{0{,}79}{2} \cdot 4\right)^{2}\right] \cdot 2 = 35{,}81\text{ cm}^{4} $$

*Nota de transcripción:* el factor 4 dentro del paréntesis es del original [sic]; el resultado corresponde a $1{,}39 + 0{,}79/2$.

$$ r_{y} = 2{,}39 \text{ cm} \qquad h = 1{,}39 \cdot 2 + 0{,}794 = 3{,}574 \text{ cm} \qquad \alpha = \dfrac{h}{2 \cdot r_{ib}} = \dfrac{3{,}574}{2 \cdot 1{,}59} = 1{,}12 $$

$$ \lambda_{my} = \sqrt{\left(\dfrac{281{,}3}{2{,}39}\right)^{2} + 0{,}82 \cdot \dfrac{1{,}12^{2}}{1 + 1{,}12^{2}} \cdot \left(\dfrac{46{,}9}{1{,}59}\right)^{2}} = 119{,}4 > \lambda_{x} $$

Manda pandeo alrededor de y-y

$$ \lambda_{cy} = \dfrac{1}{\pi} \cdot \lambda \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \cdot 119{,}6 \cdot \sqrt{\dfrac{235}{200\,000}} \cong 1{,}31 \tag{E.2-4} $$

$$ \text{De Sección A-B.5.3.a} \;\Rightarrow\; \lambda_{cy} \cdot \sqrt{Q} = 1{,}31 \cdot \sqrt{0{,}926} \cong 1{,}3 < 1{,}5 $$

$$ F_{cr} = Q \cdot \left(0{,}658^{Q \cdot \lambda_{c}^{2}}\right) \cdot F_{y} \tag{A-B.5-15} $$

$$ F_{cr} = 0{,}926 \cdot \left(0{,}658^{0{,}926 \cdot 1{,}31^{2}}\right) \cdot 235 = 111{,}9 \text{ MPa} $$

R_d = φ_c. A_g. F_{cr}.10^{-1} = 0,85. 2. 3,13. 111,9. 10^{-1}= 59,54 kN > N_c = 40,79 kN (VERIFICA)

**Con igual procedimiento se dimensionan el montante y la diagonal para las solicitaciones requeridas.**
