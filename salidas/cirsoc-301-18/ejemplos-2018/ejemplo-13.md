# Ejemplo 13. Columna armada del Grupo II (con forros intermedios) sometida a compresión axil, y a compresión y tracción axil

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 77–82.*

**EJEMPLO N°13**

Columna armada del Grupo II (con forros intermedios) sometida a compresión axil y a  
compresión y tracción axil.  
Aplicación Capítulos B, C, D y E.

**Enunciado**

Dimensionar los cordones superior e inferior de una viga reticulada simplemente apoyada que forma parte de una estructura de cubierta. Las acciones nominales son Peso propio (D = 0,4  
KN/m^2), Sobrecarga de techo (mantenimiento de cubierta) (L_r = 0,6 kN/m^2) y Viento (succión W = 0,6 kN/m^2). La Sección de los cordones está formada por dos perfiles ángulo unidos por forros discontinuos soldados. El acero del perfil y de los forros tiene F_y=235 MPa y F_u=370 MPa.  
La luz de la viga es de 12 m y la altura entre ejes de cordones superior e inferior es de 0,80 m. (ver Figura Ej.13-1).  
En la Figura Ej.13-2 se observan los arriostramientos de los cordones superior e inferior.

![](figuras/fig-p077-1.jpg)

*Descripción de la figura:* viga reticulada simplemente apoyada de 1200 cm de luz y 80 cm de altura entre ejes de cordones, con ocho módulos de 150 cm. Cada cordón son dos ángulos espalda con espalda, unidos por las chapas de nudo y por forros intermedios. Detalle del cordón superior y sección A-A. Dimensiones en cm.

**Figura Ej.13-1**

![](figuras/fig-p077-2.jpg)

*Descripción de la figura:* planta del arriostramiento del cordón superior, con vigas VM cada 500 cm, módulos de 300 cm y cruces de arriostramiento en una de las franjas; y vista del arriostramiento del cordón inferior con tornapuntas desde la correa cada 300 cm. Dimensiones en cm.

**Figura Ej.13-2**

Los estados de carga que solicitan a la viga son D, L_r y W. Las acciones nominales sobre la viga, para cada estado son:

D = 0,4 x 5 m = 2 kN/m  
L_r = 0,6 x 5 m = 3 kN/m  
W = 0,6 x 5 m = 3 kN/m (succión)

Las combinaciones más desfavorables son: (Sección B.2.2)

Comb. 1) 1,2 D + 1,6 L_r (B.2-3)  
Comb. 2) 0,9 D - 1,5 W (B.2-6)  
Comb. 1) q_{u1} = 1,2 x 2 + 1,6 x 3 = 7,2 kN/m  
Comb. 2) q_{u2} = 0,9 x 2 – 1,5 x 3,0 = - 2,7 kN/m

Las acciones son transmitidas por las correas a los nudos superiores de la viga reticulada. Resultan en los nudos.

Comb. 1 P_u = 10,8 kN  
Comb. 2 P_u = - 4,05 kN

De acuerdo a Sección C.2.1, aplicando el Análisis Global Elástico, siendo la Viga VM una estructura isostática se obtiene:

| Combinación | Mom. Flector viga | $C_s$ (kN) | $C_i$ (kN) |
|---|---|---|---|
| 1 | 129,60 kNm | − 162 | + 151,8 |
| 2 | − 48,60 kNm | + 60,75 | − 57,0 |

siendo C_s el esfuerzo máximo en el cordón superior y C_i el esfuerzo máximo del cordón inferior

**(A).- Dimensionamiento a compresión del Cordón superior**

Las longitudes de pandeo se determinan de acuerdo a la Sección 7.2.3 (3). (ver Figura Ej.13- 1 y Ej. 13-2)

- alrededor del eje x-x (Pandeo en el Plano) L_{px} = k_x. L = 1x150 = 150 cm (Figura 7.2-4, Caso 1)
- alrededor del eje y-y (Pandeo fuera del plano) L_{py} = k_y. L,

k_y está en función de la carga normal, aplicando la Figura 7.2-1. k_y = 0,75 + 0,25 (P_2 / P_1)  
Del Análisis Estructural se obtiene que P_1= N_u = C_s = 162 kN y P_2 = 151,8 kN

k_y = 0,75 + 0,25 x 151,8 / 162 = 0,985  
y L_{py} = 0,985 x 300 = 295,5 cm = 2,955 m

- Pandeo alrededor del eje material (x-x)

La sección del cordón superior se plantea como una barra armada del Grupo II.  
Para el pandeo alrededor del eje x-x (eje material) corresponde aplicar la Sección E.3 (ángulos con carga centrada) en la hipótesis que la sección es no esbelta (Q = 1,0).

Se predimensiona la sección con λ_x =100 ( < 200 verifica Sección E-2).

El radio de giro necesario mínimo para λ=100 es:

$$ r_{x} = \dfrac{k_{x} \cdot L_{x}}{\lambda_{x}} = \dfrac{1 \times 150}{100} = 1{,}5\text{ cm} $$

De acuerdo a las Secciones E.1 y E.3., la Resistencia de Diseño a compresión axil para pandeo flexional resulta P_d = φ_c .P_n, dónde:  
φ_c=0.85  
P_n =F_{cr}. A_g. (10^{-1}) Ec. (E.3-1)

Se determina el factor de esbeltez adimensional (λ_c) de acuerdo a la siguiente ecuación

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times 100 \times \sqrt{\dfrac{235}{200.000}} = 1{,}091 \qquad \text{Ec. (E.3-4)} $$

Se supone Q=1 (sección no esbelta).

Como λ_c < 1,5 la tensión crítica se determina por:

$$ F_{cr} = (0{,}658^{\lambda_{c}^{2}}) \cdot F_{y} = (0{,}658^{1{,}091^{2}}) \times 235 = 142{,}8\text{ MPa} \qquad \text{Ec. (E.3-2)} $$

La Resistencia de Diseño resulta:

R_d = C_s = 0,85 x 142,8 x (A_g) x 0,1 = 162 kN., de donde

$$ A_{g} = \dfrac{162}{0{,}85 \times 142{,}8 \times 0{,}1} = 13{,}35\text{ cm}^{2} $$

Se adoptan 2 perfiles “L” 64x64x6,4 mm cuyas propiedades, según IRAM-IAS U 500-558, son:

A_{g1} = 7,87 cm2 Area del perfil  
I_x = 29,43 cm^4 Momento de inercia alrededor de x-x = y-y  
r_x = 1,93 cm radio de giro alrededor de x-x = y-y.  
e_x = 1,80 cm distancia del centro de gravedad del perfil “L” al borde del ala  
I_z = 11,49 cm^4 Momento de inercia alrededor del eje de menor inercia  
r_z = 1,21 cm radio de giro alrededor del eje de menor inercia  
b = 6,35 cm ancho del ala  
t = 0,64 cm espesor del ala

Se calculan las relaciones ancho-espesor de alma y ala para verificar el Q adoptado

$$ \text{esbeltez del ala } \lambda_{f} = \dfrac{b}{t} = \dfrac{6{,}35}{0{,}64} = 9{,}92 $$

De acuerdo a Tabla B.4-1a (\*), para el caso 3

$$ \lambda_{r} = \dfrac{200}{\sqrt{F_{y}}} = \dfrac{200}{\sqrt{235}} = 13{,}05 > 9{,}92 $$

Por lo tanto al ser λ_f < λ_r, el ala no es esbelta, y Q=1.

El área total es A_g = 2 x 7,87 = 15,74 cm^2 > 13,35 cm^2 (área necesaria) y el radio de giro es  
r_x = 1,93 cm > 1,50 cm.

La esbeltez alrededor de x es

$$ \lambda_{x} = \dfrac{k_{x} \cdot L_{x}}{r_{x}} = \dfrac{1 \times 150}{1{,}93} = 77{,}72 \tag{Ej. 13-1} $$

- Verificación del pandeo alrededor del eje y-y (libre)

Se predimensionan los forros de espesor t_p = 7,94 mm.

El momento de inercia alrededor del eje y-y resulta de acuerdo al teorema de Steiner

I_y = [ 29,43 + 7,87 x (1,80 + 0,794 x 0,5 )^2] x 2 = 134,83 cm^4

y el radio de giro r_y= 2,927 cm

De acuerdo a la Sección E.6.2.1(b) (uniones intermedias soldadas) la esbeltez modificada de la barra armada λ_{my} es igual a:

Siendo (a/r_1) = 50/1,21 = 41,3 > 20

$$ \left(\dfrac{k_{y} \cdot L_{y}}{r_{y}}\right)_{my} = \sqrt{\left(\dfrac{k_{y}L_{y}}{r_{y}}\right)_{o}^{2} + \left(\dfrac{k_{i} \cdot a}{r_{1}}\right)^{2}} \qquad \text{Ec. (E.6-2b)} $$

siendo L_y = Longitud no arriostrada del cordón= 300 cm  
r_y = radio de giro respecto de y-y de la columna actuando como una unidad = 2,927 cm  
a = distancia entre ejes de forros = 50 cm  
r_1 = radio de giro mínimo de una barra componente = 1,21 cm  
k_I = coeficiente (para ángulos con forros intermedios)= 0,86

$$ \left(\dfrac{k_{y} \cdot L_{y}}{r_{y}}\right)_{my} = \sqrt{\left(\dfrac{0{,}985 \times 300}{2{,}927}\right)_{o}^{2} + \left(\dfrac{0{,}86 \times 50}{1{,}21}\right)^{2}} = 107{,}1 \tag{Ej. 13-2} $$

Se verifica la separación de forros propuesta según Sección E.6.2.2(b) (Figura E.6-4)

De (Ej. 13-1) y (Ej. 13-2) la mayor esbeltez es alrededor del eje y = 107,1

Se verifica. (a/r_1) = 50/1,21 = 41,3 < 80,3 = (3/4)x107,1 VERIFICA

Se calcula λ_{cy}

$$ \lambda_{cy} = \dfrac{1}{\pi} \cdot \left(\dfrac{k_{y}L_{y}}{r_{y}}\right)_{m} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times 107{,}1 \times \sqrt{\dfrac{235}{200.000}} = 1{,}17 \qquad \text{Ec. (E.3-4)} $$

Como λ_c < 1,5 la tensión crítica se determina por:

$$ F_{cr} = (0{,}658^{\lambda_{c}^{2}}) \cdot F_{y} = (0{,}658^{1{,}17^{2}}) \times 235 = 132{,}5\text{ MPa} \qquad \text{Ec. (E.3-2)} $$

La Resistencia de Diseño resulta:

R_d = 0,85 x 132,5 x 15,74 x 0,1 = 177,2 kN > C_s = 162 kN VERIFICA

**(B). Dimensionamiento del cordón inferior**

La mayor solicitación es de tracción pero dada la esbeltez fuera del plano resultante de colocar tornapuntas cada 300 cm puede ser determinante la compresión.  
Pero siendo la tracción (151,8 kN) mucho mayor a la compresión (-57kN) se dimensiona a tracción y se verifica la sección a compresión.

- Dimensionado a tracción (Capítulo D)

Siendo los perfiles del cordón continuos sin uniones intermedias la sección neta efectiva A_e es igual a la sección bruta A_g. (Sección D.3.1). Luego se considera solo el Estado Límite de  
Fluencia en la Sección bruta (Sección D.2(a)).

R_d = φ F_y A_g (10^{-1}) Ec. (D.2-1)

haciendo R_d = T_u = 151,8 kN resulta la sección bruta necesaria

A_g = T_u/ φ F_y (10^{-1}) = 151,8 / 0,9x235x0,1 = 7,18 cm^2

Para una sección armada del Grupo II con dos perfiles la sección bruta necesaria de cada perfil será: A_{g1} = 7,18/2 = 3,59 cm^2

Se propone una sección armada del Grupo II con dos perfiles L 57x57x3,2, cuyas propiedades según la IRAM-IAS U 500-558 son:  
A_{g1} = 3,61 cm^2 > 3,59 cm^2 VERIFICA  
I_x = 10,88 cm^4  
r_x = 1,73cm  
e_x = 1,48 cm  
r_z = 1,06 cm

- Verificación a compresión

Se aplica el procedimiento desarrollado en la Sección (A) para el Cordón Superior

Verificación esbelteces locales

λ_f = (b / t) = (57,1/ 3,2) = 17,84 >λ_r = 13,05 → ala esbelta → Q < 1

De Sección E.7.1(c). Caso 3, (Tabla B.4-1a)^\*

$$ \text{Para } \dfrac{200}{\sqrt{F_{y}}} = 13{,}05 < \dfrac{b}{t} = 17{,}84 < \dfrac{407}{\sqrt{F_{y}}} = 26{,}55 $$

$$ \text{Resulta } Q_{s} = 1{,}34 - 0{,}0017 \cdot \left(\dfrac{b}{t}\right) \cdot \sqrt{F_{y}} = 1{,}34 - 0{,}0017 \times 17{,}84 \times \sqrt{235} = 0{,}875 \qquad \text{Ec. (E.7-11)*} $$

- Pandeo alrededor de x-x (eje material) L_{px} = k_x. L_x = 1x150 = 150 cm.

$$ \lambda_{x} = \dfrac{k_{x} \cdot L_{x}}{r_{x}} = \dfrac{1 \times 150}{1{,}73} = 86{,}70 \tag{Ej. 13-3} $$

- Pandeo alrededor de y-y (eje libre )

Las compresiones en las barras son P_1 = C_i = -57,0 y P_2 = - 45,5 kN (Sección C.2.3)  
k_y = 0,75 + 0,25 x 45,5 / 57,0 = 0,95  
L_{py} = k_yL_y = 0,95x300 = 285 cm

El momento de inercia alrededor del eje y con chapa de nudo y forros de espesor 7,94 mm

I_y = [10,88 + 3,61 x (1,48 + 0,794 x 0,5 )^2] x 2 = 47,20 cm^4

y el radio de giro r_y= 2,557 cm

Siendo (a/r_1) = 50/1,06 = 47,17 > 20

$$ \left(\dfrac{k_{y} \cdot L_{y}}{r_{y}}\right)_{my} = \sqrt{\left(\dfrac{k_{y}L_{y}}{r_{y}}\right)_{o}^{2} + \left(\dfrac{k_{i} \cdot a}{r_{1}}\right)^{2}} \qquad \text{Ec. (E.6-2b)} $$

siendo L_y = Longitud no arriostrada del cordón= 300 cm  
r_y = radio de giro respecto de y-y de la columna actuando como una unidad = 2,557 cm  
a = distancia entre ejes de forros = 50 cm  
r_1 = radio de giro mínimo de una barra componente = 1,06 cm  
k_I = coeficiente (para ángulos con forros intermedios)= 0,86

$$ \left(\dfrac{k_{y} \cdot L_{y}}{r_{y}}\right)_{my} = \sqrt{\left(\dfrac{0{,}95 \times 300}{2{,}557}\right)_{o}^{2} + \left(\dfrac{0{,}86 \times 50}{1{,}06}\right)^{2}} = 118{,}6 \tag{Ej. 13-4} $$

Se verifica la separación de forros propuesta según Sección E.6.2.2(b) (Figura E.6-4)

De (Ej. 13-3) y (Ej. 13-4) la mayor esbeltez es alrededor del eje y = 118,6

Se verifica. (a/r_1) = 50/1,06 = 47,2 < 89 = (3/4)x118,6 VERIFICA

$$ \text{Se calcula } \lambda_{cy} \qquad \lambda_{cy} = \dfrac{1}{\pi} \cdot \left(\dfrac{k_{y}L_{y}}{r_{y}}\right)_{m} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times 118{,}6 \times \sqrt{\dfrac{235}{200.000}} = 1{,}294 \qquad \text{Ec. (E.3-4)} $$

$$ \text{Como } \lambda_{cy}\sqrt{Q} = 1{,}294\sqrt{0{,}875} = 1{,}21 < 1{,}5 \text{ la tensión crítica se determina por:} $$

$$ F_{cr} = Q \cdot (0{,}658^{Q\lambda_{c}^{2}}) \cdot F_{y} = 0{,}875 \times (0{,}658^{0{,}875 \times 1{,}294^{2}}) \times 235 = 111{,}4\text{ MPa} \qquad \text{Ec. (E.7-2)} $$

La Resistencia de Diseño resulta:

R_d = 0,85 x 111,4 x 2 x 3,61 x 0,1 = 68,4 kN > C_i = 57 kN VERIFICA

- Para completar faltaría la verificación de la unión soldada de los forros discontinuos a los perfiles ángulos.

De acuerdo a Sección E.6.2.2(b). los cordones de soldadura serán dimensionados para transmitir una fuerza resultante de un corte ideal igual a: V = 0,02 R_d = 0,02. φ_c. P_n  
Para cordón superior.: V = 0,02 x 177,2 = 3,55 kN  
Para cordón inferior: V = 0,02 x 68,4 = 1,37 kN
