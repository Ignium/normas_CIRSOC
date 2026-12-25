# Ejemplo 11. Columna armada del Grupo IV (con celosías) sometida a compresión axil y a flexo-compresión

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 59–68.*

**EJEMPLO N°11**

Columna armada del Grupo IV (con celosías) sometida a:  
(A) Compresión axil, (B) Flexocompresión  
Aplicación Capítulos B, E, H y Anexo 1

(A) Enunciado:

Verificar una columna armada sometida a una compresión axil P_u=600 kN. La sección está formada por dos perfiles UPN160 unidos por celosías planas soldadas (diagonales de perfiles ángulos 25x25x3,2). El acero del perfil UPN y de los perfiles ángulos tiene F_y=235 MPa y F_u=370 MPa.  
La altura de la columna es de 600 cm y se encuentra biarticulada con extremos indesplazables para el pandeo alrededor del eje x-x (k_x =1) y empotrada-libre para el pandeo alrededor del eje y-y (k_y =2). (ver Figura Ej.11-1)

La columna tiene la siguiente configuración:

![](figuras/fig-p059-1.jpg)

*Descripción de la figura:* columna armada de 6000 mm de altura con dos UPN 160 separados 400 mm entre caras externas, unidos por celosías planas soldadas en dos planos: módulo de 685 mm, diagonales a 49,4° del cordón y presillas extremas de 175 mm. Vínculos globales: $k_x$ = 1,0 (biarticulada) y $k_y$ = 2,0 (empotrada-libre). UPN 160: altura 160 mm, ancho de ala 65 mm, alma 7,5 mm, ala 10,5 mm. Dimensiones en mm.

**Figura Ej.11-1**

Las características del UPN 160 (Según IRAM-IAS U 500-509-2)son:  
A_{g1} = 24 cm^2 Area del perfil  
I_x = 925 cm^4 Momento de inercia alrededor de x-x  
r_x = 6,21 cm radio de giro alrededor de x-x  
e_x = 1,84 cm distancia del centro de gravedad del perfil PNU al borde del alma  
I_y = 85,3 cm^4 Momento de inercia alrededor de y’-y’  
r_y = 1,89 cm radio de giro alrededor de y’-y’.  
Las características del perfil ángulo 25x25x3,2 (Según IRAM-IAS U 500-588) son:  
A_g = 1,51 cm^2 Area del perfil  
r_{min} = 0,48 cm radio de giro alrededor del eje mínimo.  
r_x = 0,75 cm radio de giro alrededor del eje geométrico

**(1) Verificación de los cordones**

Se aplican especificaciones de la Sección E.6.3.

1.a.- Verificación al pandeo alrededor del eje x-x (material) (Sección E.6.3(a))

La esbeltez alrededor del eje x-x (λ_x) resulta:

$$ \lambda_{x} = \dfrac{k_{x} \cdot L_{x}}{r_{x}} = \dfrac{1 \times 600}{6{,}21} = 96{,}62 < 200 \qquad \text{VERIFICA Sección E.2} $$

De acuerdo a las Secciones E.1 y E.3, la Resistencia de Diseño a compresión para pandeo flexional de miembros sin elementos esbeltos resulta P_d = φ_c .P_n, dónde:  
φ_c = 0.85  
P_n = F_{cr}. A_g. (10^{-1}) Ec. (E.3-1)

Se supone Q = 1 (Sección no esbelta). Se calculan las relaciones ancho-espesor de ala y alma para verificar el tipo de sección [(Tabla B.4-1a)\*]

$$ \text{Esbeltez de ala : para el Caso 1} \qquad \lambda_{f} = \dfrac{b}{t} = \dfrac{b_{f}}{t_{f}} = \dfrac{65}{10{,}5} = 6{,}19 $$

$$ \lambda_{r} = \dfrac{250}{\sqrt{F_{y}}} = \dfrac{250}{\sqrt{235}} = 16{,}31 > 6{,}19 \qquad \text{Luego al ser } \lambda_{f} < \lambda_{r} \text{, el ala no es esbelta} \tag{Ej. 11-1} $$

$$ \text{Esbeltez del alma: para el Caso 5} \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{115}{7{,}5} = 15{,}33 $$

$$ \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}38 > 15{,}33 \text{ Luego al ser } \lambda_{w} < \lambda_{r} \text{, el alma no es esbelta} \tag{Ej. 11-2} $$

Por (Ej. 11-1) y (Ej. 11-2) la sección ES NO ESBELTA, y por lo tanto, el coeficiente Q=1.

Se determina el factor de esbeltez adimensional (λ_c) de acuerdo a la siguiente ecuación

$$ \lambda_{c} = \dfrac{1}{\pi}\dfrac{kL}{r}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.3-4)} $$

$$ \lambda_{c} = \dfrac{1}{\pi} \times 96{,}62 \times \sqrt{\dfrac{235}{200.000}} = 1{,}054 < 1{,}5 $$

Como λ_c < 1,5 la tensión crítica se determina de la siguiente manera:

$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \qquad \text{Ec. (E.3-2)} $$

$$ F_{cr} = \left(0{,}658^{1{,}054^{2}}\right) \times 235 = 147{,}6\text{ MPa} $$

La Resistencia de Diseño resulta

P_d = φ_c .P_n= 0,85x147,6x24x2x0,1= 602,2 kN < 600 kN = P_u VERIFICA

*Nota de transcripción:* 602,2 kN es mayor que 600 kN; el original escribe «<».


1.b.- Verificación alrededor del eje y-y (eje libre)

El Momento de Inercia alrededor del eje y-y resulta de acuerdo al teorema de Steiner

I_y = [ 85,3 + 24x(20 – 1,84)^2] x 2 = 16 000 cm^4

y el radio de giro r_y= 18,257 cm

De acuerdo a la Sección E.6.3.1.(a)(1) la esbeltez modificada de la columna armada es igual a:

$$ \lambda_{m} = \sqrt{\left(\dfrac{k \cdot L}{r}\right)_{0}^{2} + \lambda_{1}^{2}} \qquad \text{Ec. (E.6-7)} $$

El término λ_1 es un valor auxiliar relacionado con la rigidez a corte de la celosía de enlace y se obtiene de acuerdo a la Figura E.6-6, de acuerdo a la geometría de la celosía. En este caso vale:

$$ \lambda_{1} = \pi \sqrt{\dfrac{2A_{g} \cdot d^{3}}{n_{o} \cdot A_{d} \cdot a \cdot h^{2}}} $$

Siendo A_g= sección bruta total de la barra armada = 2 .x24 = 48 cm^2  
d = longitud de la diagonal = 49,90 cm  
n_o = número de planos de celosía = 2  
A_d = sección bruta de la diagonal = 1,51 cm^2  
a = 68,5 cm  
h = 40 – 2 x 1,84 = 36,32 cm

$$ \lambda_{1} = \pi \sqrt{\dfrac{2 \times 48 \times 49{,}90^{3}}{2 \times 1{,}51 \times 68{,}5 \times 36{,}32^{2}}} = 20{,}8 $$

Entonces la esbeltez λ_m resulta

$$ \lambda_{m} = \sqrt{\left(\dfrac{2 \times 600}{18{,}257}\right)^{2} + 20{,}8^{2}} \cong 69 $$

Para determinar la Resistencia de Diseño se aplica la metodología de la Sección E.6.3.1(a)(1). Cada cordón UPN tendrá un esfuerzo requerido igual a:

$$ P_{u1} = \dfrac{P_{u}}{n} + \dfrac{M_{s}}{n_{1} \cdot h} \cdot (10)^{2} \qquad \text{Ec. (E.6-3)} $$

siendo: P_u = carga axil requerida = 600 KN  
n = número de barras de la columna armada = 2  
n_1 = número de barras del cordón = 1  
h = distancias entre centros de gravedad = 36,32 cm

$$ M_{s} = \dfrac{P_{u} \cdot e_{o}}{1 - \dfrac{P_{u}}{P_{c.m}}}(10^{-2}) \text{ (kN.m)} \qquad \text{Ec. (E.6-4)} $$

$$ e_{0} = \dfrac{k \cdot L}{500} = \dfrac{2 \times 600}{500} = 2{,}4 \text{ cm (deformación inicial)} \qquad \text{Ec. (E.6-5)} $$

$$ P_{c.m} = \dfrac{\pi^{2} \cdot E \cdot A_{g}}{\left(\dfrac{k \cdot L}{r}\right)_{m}^{2}} \cdot (10^{-1}) \qquad \text{Ec. (E.6-6)} $$

$$ P_{c.m} = \dfrac{\pi^{2} \times 200000 \times 48}{69^{2}} \cdot (10^{-1}) = 1990\text{ kN} $$

$$ M_{s} = \dfrac{600 \times 2{,}4}{1 - \dfrac{600}{1990}}(10^{-2}) = 20{,}62\text{ kNm} $$

Entones la Resistencia Requerida para un cordón resulta:

$$ P_{u1} = \dfrac{600}{2} + \dfrac{20{,}62}{1 \times 36{,}32} \times 100 = 356{,}77\text{ kN} $$

La Resistencia de Diseño local de la barra es igual a: P_{d1} = φ_c. F_{cr}. A_{g1}. (10^{-1}) siendo φ_c = 0,85 y F_{cr} se obtiene de acuerdo a E.3. con el factor de esbeltez λ_{c1} obtenido de acuerdo a:

$$ \lambda_{c1} = \left(\dfrac{L_{1}}{r_{1}}\right)\dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.6-9)} $$

con L_1 = a = 68,5 cm  
r_1 = radio de giro mínimo del cordón = r_y = 1,89 cm  
Entonces

$$ \lambda_{c1} = \left(\dfrac{68{,}5}{1{,}89}\right)\dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 0{,}4 < 1{,}5 $$

$$ F_{cr} = (0{,}658^{0{,}40^{2}}) \times 235 = 219{,}8\text{ MPa} $$

Entonces la Resistencia de Diseño a compresión de l cordón resulta:

P_{d1} = 0,85 x 219,8 x (24) x 0,1 = 448,3 kN > P_{u1} = 356,77 kN VERIFICA

**(2) Verificación de las barras de celosía**

De acuerdo a sección E.6.3.1(a)(2), se verifican las diagonales con una fuerza V_{eu} igual a:

V_{eu} = β. P_u Ec. (E.6-10)

$$ \text{con:} \quad \beta = \dfrac{\pi}{400}\left[\dfrac{1}{1 - \dfrac{P_{u}}{P_{c.m}}}\right] = \dfrac{\pi}{400}\left[\dfrac{1}{1 - \dfrac{600}{1990}}\right] = 0{,}0112 \qquad \text{Ec. (E.6-11)} $$

Por lo tanto: V_{eu} = 0,0112 x 600 = 6,74 kN

El esfuerzo que solicita a la diagonal es:

$$ D_{u} = \dfrac{V_{eu}}{2 \times \operatorname{sen}\alpha} = \dfrac{6{,}74}{2 \times \operatorname{sen}(46{,}88)} = 4{,}62\text{ kN} $$

Se determina la Resistencia de Diseño del perfil ángulo simple. Se aplica la Sección E.5.(b)

La longitud de la diagonal es d = 49,90 cm

(d/r_x) = (49,90/0,75) = 66,6 < 75

$$ \left(\dfrac{k \cdot d}{r}\right)_{m} = 60 + 0{,}8 (d/r_{x}) = 60 + 0{,}8 \times 66{,}6 = 113{,}3 < 200 \qquad \text{VERIFICA Sección E.2} $$

La Resistencia de Diseño del perfil ángulo es igual a: P_{d1} = φ_c. F_{cr}. A_{g1}. (10^{-1}) con φ_c = 0,85 y F_{cr} se obtiene de acuerdo a E.3. con el factor de esbeltez λ_{c1} obtenido de acuerdo a:

$$ \lambda_{c1} = \left(\dfrac{kd}{r}\right)_{m}\dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.6-9)} $$

Entonces

$$ \lambda_{c1} = 113{,}3\dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 1{,}24 < 1{,}5 $$

$$ F_{cr} = (0{,}658^{1{,}24^{2}}) \times 235 = 124\text{ MPa} $$

Entonces la Resistencia de Diseño a compresión de la diagonal resulta:

R_d = 0,85 x 124 x 1,51 x 0,1 = 15,9 kN > D_u = 4,62 kN VERIFICA

**(3) Dimensionamiento de las presillas extremas (superior e inferior)**

De acuerdo a Sección E.6.3.2(a), en los extremos de la barra armada se dispondrán presillas que cumplan:

$$ \dfrac{n_{p}I_{p}}{h} \ge \dfrac{10 \cdot I_{1}}{a} \qquad \text{Ec. (E.6-19)} $$

siendo: n_p = planos de presillas = 2  
I_p = momento de inercia de una presilla en su plano (cm^4)  
I_1 = momento de inercia del cordón con respecto al eje paralelo al eje libre analizado = 85,3 cm^4  
a = 68,5 cm  
h = 36,32 cm

De la Ec. (E.6-19) despejando el término I_p se obtiene:

$$ I_{p} = \dfrac{10 \cdot I_{1} \cdot h}{n \cdot a} = \dfrac{10 \times 85{,}3 \times 36{,}32}{2 \times 68{,}5} = 226{,}2\text{ cm}^{4} $$

Fijando un espesor de la presilla t_p = 0,64 cm, entonces:

$$ h = \sqrt[3]{\dfrac{I_{p} \cdot 12}{t_{p}}} = \sqrt[3]{\dfrac{226{,}2 \times 12}{0{,}64}} = 16{,}19 \text{ cm (altura de las presillas extremas)} $$

Se adoptan presillas de #175 x 6,4 mm

Para completar la verificación quedaría por verificar la unión soldada de las diagonales a los cordones.

**(B) Enunciado**

Verificar una columna armada sometida a una flexocompresión con P_u=250 kN, M_u= 50 kNm y  
V_u = 10 kN. Las dimensiones de la columna y el material son iguales al caso (A) (Ver Figura Ej.11-1).

**(1) Verificación de los cordones**

Se aplican especificaciones de la Sección H.5.

1.a.- Verificación alrededor del eje y-y (eje libre)

El Momento de Inercia alrededor del eje y-y resulta de acuerdo al teorema de Steiner

I_y = [ 85,3 + 24 x (20 – 1,84)^2] x 2 = 16 000 cm^4

y el radio de giro r_y= 18,257 cm

De acuerdo a la Sección E.6.3.1.(a)(1) la esbeltez modificada de la columna armada es igual a:

$$ \lambda_{m} = \sqrt{\left(\dfrac{k \cdot L}{r}\right)_{0}^{2} + \lambda_{1}^{2}} \qquad \text{Ec. (E.6-7)} $$

El término λ_1 es un valor auxiliar relacionado con la rigidez a corte de la celosía de enlace y se obtiene de acuerdo a la Figura E.6-6, de acuerdo a la geometría de la celosía. En este caso vale:

$$ \lambda_{1} = \pi \sqrt{\dfrac{2A_{g} \cdot d^{3}}{n_{o} \cdot A_{d} \cdot a \cdot h^{2}}} $$

Siendo A_g= sección bruta total de la barra armada = 2 .x24 = 48 cm^2  
d = longitud de la diagonal = 49,90 cm  
n_o = número de planos de celosía = 2  
A_d = sección bruta de la diagonal = 1,51 cm^2  
a = 68,5 cm  
h = 40 – 2 x 1,84 = 36,32 cm

$$ \lambda_{1} = \pi \sqrt{\dfrac{2 \times 48 \times 49{,}90^{3}}{2 \times 1{,}51 \times 68{,}5 \times 36{,}32^{2}}} = 20{,}8 $$

Entonces la esbeltez λ_m resulta

$$ \lambda_{m} = \sqrt{\left(\dfrac{2 \times 600}{18{,}257}\right)^{2} + 20{,}8^{2}} \cong 69 $$

Para determinar la Resistencia de Diseño se aplica la metodología de la Sección H.5  
Cada cordón UPN tendrá un esfuerzo requerido igual a:

$$ P_{u1} = \dfrac{P_{u}}{n} + \dfrac{M_{s}}{n_{1} \cdot h} \cdot (10)^{2} \qquad \text{Ec. (E.6-3)} $$

siendo: P_u = carga axil requerida = 250 KN  
n = número de barras de la columna armada = 2  
n_1 = número de barras del cordón = 1  
h = distancias entre centros de gravedad = 36,32 cm

$$ M_{s} = \dfrac{\left[P_{u} \cdot e_{o}(10)^{-2} + M_{u}\right]}{1 - \dfrac{P_{u}}{P_{c.m}}} \text{ (kN.m)} \qquad \text{Ec. (H.5-1)} $$

$$ e_{0} = \dfrac{k \cdot L}{500} = \dfrac{2 \times 600}{500} = 2{,}4 \text{ cm (deformación inicial)} \qquad \text{Ec. (E.6-5)} $$

$$ P_{c.m} = \dfrac{\pi^{2} \cdot E \cdot A_{g}}{\left(\dfrac{k \cdot L}{r}\right)_{m}^{2}} \cdot (10^{-1}) \qquad \text{Ec. (E.6-6)} $$

$$ P_{c.m} = \dfrac{\pi^{2} \times 200000 \times 48}{69^{2}} \cdot (10^{-1}) = 1990\text{ kN} $$

$$ M_{s} = \dfrac{\left[250 \times 2{,}4(10)^{-2} + 50\right]}{1 - \dfrac{250}{1990}} = 64{,}05 \text{ kNm} \qquad \text{Ec. (H.5-1)} $$

Entones la Resistencia Requerida para un cordón resulta:

$$ P_{u1} = \dfrac{250}{2} + \dfrac{64{,}05}{1 \times 36{,}32} \times 100 = 301{,}3\text{ kN} $$

La Resistencia de Diseño local de la barra es igual a: P_{d1} = φ_c. F_{cr}. A_{g1}. (10^{-1}) con φ_c = 0,85 F_{cr} se obtiene de acuerdo a la Sección E.3. y según la Sección H.5.(b) con el mayor factor de esbeltez entre λ_{c1} y el factor de esbeltez correspondiente al pandeo alrededor del eje material (x-x).

$$ \lambda_{c1} = \left(\dfrac{L_{1}}{r_{1}}\right)\dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.6-9)} $$

con L_1 = a =68,5 cm  
r_1 = radio de giro mínimo del cordón = r_y = 1,89 cm  
Entonces

$$ \lambda_{c1} = \left(\dfrac{68{,}5}{1{,}89}\right)\dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 0{,}4 < 1{,}5 $$

La esbeltez alrededor del eje material x-x (λ_x) resulta:

λ_x = k_x.L_x/r_x = 1x600/6,21 = 96,62 < 200

y el factor de esbeltez:

$$ \lambda_{cx} = 96{,}62 \times \dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 1{,}054 < 1{,}5 $$

Resulta λ_{cx} = 1,054 > λ_{c1} = 0,40 Luego la Tensión Crítica se determina con λ_{cx} = 1,054

$$ \text{La tensión crítica es } F_{cr} = (0{,}658^{1{,}054^{2}}) \times 235 = 147{,}62\text{ MPa} $$

Entonces la Resistencia de Diseño a compresión del cordón resulta:

P_{d1} = 0,85 x 147,62 x (24) x 0,1 = 301,2 ≅ P_{u1} = 301,3 kN VERIFICA

**(2) Verificación de las barras de celosía**

De acuerdo a la Sección H.5(h) se verifican las diagonales con una fuerza V_{eu} igual a:

V_{eu} = β. P_u + V_u Ec.(H.5-4)

$$ \text{con:} \quad \beta = \dfrac{\pi}{400}\left[\dfrac{1}{1 - \dfrac{P_{u}}{P_{c.m}}}\right] = \dfrac{\pi}{400}\left[\dfrac{1}{1 - \dfrac{250}{1990}}\right] = 0{,}009 \qquad \text{Ec. (E.6-11)} $$

Por lo tanto: V_{eu} = 0,009 x 250 + 10= 12,25 kN

El esfuerzo que solicita a la diagonal es:

$$ D_{u} = \dfrac{V_{eu}}{2 \times \operatorname{sen}\alpha} = \dfrac{12{,}25}{2 \times \operatorname{sen}(46{,}88)} = 8{,}40\text{ kN} $$

Se determina la Resistencia de Diseño del perfil ángulo simple. Se aplica la Sección E.5.(b)

La longitud de la diagonal es d = 49,90 cm

(d/r_x) = (49,90/0,75) = 66,6 < 75

$$ \left(\dfrac{k \cdot d}{r}\right)_{m} = 60 + 0{,}8 (d/r_{x}) = 60 + 0{,}8 \times 66{,}6 = 113{,}3 < 200 \qquad \text{VERIFICA Sección E.2} $$

La Resistencia de Diseño del perfil ángulo es igual a: P_{d1} = φ_c. F_{cr}. A_{g1}. (10^{-1}) con φ_c = 0,85 y F_{cr} se obtiene de acuerdo a E.3. con el factor de esbeltez λ_{c1} obtenido de acuerdo a:

$$ \lambda_{c1} = \left(\dfrac{kd}{r}\right)_{m}\dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.6-9)} $$

Entonces

$$ \lambda_{c1} = 113{,}3\dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 1{,}24 < 1{,}5 $$

$$ F_{cr} = (0{,}658^{1{,}24^{2}}) \times 235 = 124\text{ MPa} $$

Entonces la Resistencia de Diseño a compresión de la diagonal resulta:

R_d = 0,85 x 124 x 1,51 x 0,1 = 15,9 kN > D_u = 8,40 kN VERIFICA
