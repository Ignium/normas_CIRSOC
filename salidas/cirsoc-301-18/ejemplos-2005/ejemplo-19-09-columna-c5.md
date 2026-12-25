# Ejemplo 19 (nave con entrepiso), parte 9: columna central biarticulada C5

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 67–71.*

**DIMENSIONAMIENTO DE LA COLUMNA CENTRAL BIARTICULADA (C_5) DEL PORTICO P_1**

Se plantea una columna armada formada por 4 perfiles ángulos ∟ 2¼”x1/4” (57,1x57,1x6,35)

unidos por celosías planas soldadas con diagonales simples de perfiles ángulos ∟ 5/8”x1/8”

(15,9 x 15,9 x 3.2).

El acero de los perfiles tiene  
F_y=235 MPa y F_u=370 MPa.  
El esquema de la columna es la siguiente (Ver Ejemplo 11).

![](figuras/fig-p246-3.jpg)

*Descripción de la figura:* columna armada de sección cuadrada de 190 × 190, con cuatro ángulos en las esquinas (156,4 entre centros de gravedad) y ejes x-x e y-y; celosía simple en las caras con paso de 35 cm y presillas extremas de 20 cm. Longitudes de pandeo de 450 cm con $k_x$ = 1 y $k_y$ = 1. Sección en mm.

**Figura Ej.19-21** [sic: número repetido, ya usado en la viga VT3]

Los datos de los perfiles ángulos de las barras de los cordones ( 2 ¼ ”x ¼ “) son:  
A_{g1} = 6,85 cm^2 Área del perfil  
I_{x1} = 21,23 cm^4 Momento de inercia alrededor de x-x  
I_1 = 8,62 cm^4 Momento de menor inercia  
r_x = 1,76 cm radio de giro alrededor de x-x  
e_{x1} = 1,68 cm distancia del centro de gravedad del perfil PNU al borde del alma  
r_{mín} = 1,12 cm radio de giro alrededor de y’-y’.  
l_d=23,5 cm  
h =15,64 cm α = 42°

Los datos del perfil ángulo ∟ 5/8 “ x 1/8” (diagonal) son:

A_g = 0,91 cm^2 Area del perfil  
r_{min} = 0,31 cm radio de giro alrededor del eje mínimo.

**Verificación de los cordones**

- Determinación de la resistencia requerida

Al estar solicitado a esfuerzos axiales solamente (compresión centrada) la combinación más desfavorable es la (A.4-3) 1,2 D + 1,6 L, porque la sobrecarga del entrepiso es mucho mayor en magnitud que el peso propio (D).

1,2 D + 1,6 L = 1,2. (-42,44) + 1,6. (-236,43) = -429,22 kN

Se adopta P_u = -430 kN.  
Por ser α < 60° según E.4.3., grupo IV (5), no son aplicables especificaciones de E.4. Se aplica Apéndice E Sección A-E.4.

La sección es cuadrada y ambos ejes son libres por lo cual se realiza una sola verificación.

El momento de inercia de la sección compuesta alrededor del eje x-x (idem eje y-y) de acuerdo al teorema de Steiner resulta:

I_x = [ 21,23 + 6,85. (9,5 – 1,68)^2]. 4 = 1760,5 cm^4

A_j = 4 x 6,85 = 27,4 cm^2

Radio de giro de la sección compuesta alrededor del eje x-x

$$ r_{x} = \sqrt{\dfrac{1760{,}5}{27{,}4}} = 8{,}01\text{ cm} $$

Aplicando Sección A-E.4.2.1.(a) la esbeltez modificada de la columna armada es igual a:

$$ \lambda_{m} = \sqrt{\left(\dfrac{k \cdot L}{r}\right)_{0}^{2} + \lambda_{1}} $$

Siendo λ_1 un valor auxiliar relacionado con la rigidez a corte de la celosía de enlace que se obtiene de acuerdo a la Figura A-E.4-2 de acuerdo a la geometría de esta.

$$ \lambda_{1} = \pi \cdot \sqrt{\dfrac{2 \cdot A_{g} \cdot d^{3}}{n_{o} \cdot A_{d} \cdot a \cdot h^{2}}} $$

Siendo A_g= sección bruta total de la barra armada = 27,4 cm^2  
d = longitud de la diagonal = 23,15 cm  
n_o = número de planos de celosía = 2  
A_d = sección bruta de la diagonal = 0,91 cm^2  
a = 35 cm  
h = 15,64 cm

$$ \lambda_{1} = \pi \cdot \sqrt{\dfrac{2 \cdot 27{,}4 \cdot 23{,}15^{3}}{2 \cdot 0{,}91 \cdot 35 \cdot 15^{2}}} = 21{,}64 $$

La esbeltez λ_{,m} resulta

$$ \lambda_{m} = \sqrt{\left(\dfrac{450}{8{,}01}\right)^{2} + (21{,}64)^{2}} \cong 60{,}2 $$

Aplicando la Sección A-E.4.2.1. Cada barra tendrá un esfuerzo requerido igual a

$$ P_{u1} = \dfrac{P_{u}}{n} + \dfrac{M_{s}}{n_{1} \cdot h} \tag{A-E.4-1} $$

siendo:  
P_u = carga axil requerida = 430 kN  
n = número de barras de la columna armada = 4  
n_1 = número de barras del cordón = 2  
h = distancia entre centros de gravedad = 15,64 cm

$$ e_{o} = \dfrac{k \cdot L}{500} = \dfrac{450}{500} = 0{,}9 \text{ cm} \qquad \text{(deformación inicial)} $$

$$ M_{s} = \dfrac{P_{u} \cdot e_{o}}{1 - \dfrac{P_{u}}{P_{c.m}}} \cdot (10^{-2}) \tag{A-E.4-2} $$

$$ P_{c.m.} = \dfrac{\pi^{2} \cdot E \cdot A_{g}}{\lambda_{m}^{2}} \cdot (10^{-1}) = \dfrac{\pi^{2} \cdot 200\,000 \cdot 27{,}4}{60{,}2^{2}} \cdot (10^{-1}) \cong 1492 \text{ kN} \tag{A-E.4-3} $$

$$ M_{s} = \dfrac{430 \cdot 0{,}9}{1-\dfrac{430}{1492}} \cdot (10^{-2}) = 5{,}44 \text{ kN.m.} $$

$$ \textbf{Resistencia requerida} \;\Rightarrow\; P_{u1} = \dfrac{430}{4} + \dfrac{5{,}44 \cdot 100}{15{,}64 \cdot 2} = 124{,}9\text{ kN} \cong 125 \text{ kN} $$

- Determinación de la resistencia de Diseño

P_{d1} = φ_c.F_{cr} A_{g1}.(10^{-1})  
Siendo:  
φ_c = 0,85  
F_{cr} se obtiene aplicando Sección E.2 con el factor de esbeltez λ_{c1}:

$$ \lambda_{c1} = \left(\dfrac{L_{1}}{r_{1}}\right) \cdot \dfrac{1}{\pi} \cdot \sqrt{\dfrac{F_{y}}{E}} $$

con L_1 = a = 35 cm  
r_1 = radio de giro mínimo del cordón = 1,12 cm

Entonces

$$ \lambda_{c1} = \left(\dfrac{35}{1{,}12}\right) \cdot \dfrac{1}{\pi} \cdot \sqrt{\dfrac{235}{200\,000}} = 0{,}341 \le 1{,}5 $$

$$ F_{cr} = \left(0{,}658^{0{,}341^{2}}\right) \cdot 235 = 223{,}84 \text{ MPa} \tag{E.2-2} $$

Resistencia de diseño ⇒ P_{d1} = 0,85. 223,84. 6,85. 10^{-1} = 130,3 kN. < [sic: >] P_{u1} = 124,8 kN

**VERIFICA**

Verificación de esbeltez local: Caso 6 Tabla B.5-1 (\*)

$$ (b/t) = \dfrac{5{,}715}{0{,}635} = 9 < \lambda_{r} = \dfrac{200}{\sqrt{F_{y}}} = \dfrac{200}{\sqrt{235}} = 13 \;\Rightarrow\; \text{ala no esbelta } \mathbf{Q = 1} $$

**Verificación de las barras de celosía**

- Determinación de la Resistencia Requerida

Aplicando la sección A-E.4.2.1(b), se verifican las diagonales con una fuerza V_{eu} igual a:

V_{eu} = β. P_u (A-E.4-4)

$$ \text{con: } \beta = \dfrac{\pi}{400} \cdot \left[\dfrac{1}{1 - \dfrac{P_{u}}{P_{c.m}}}\right] = \dfrac{\pi}{400} \cdot \left[\dfrac{1}{1 - \dfrac{430}{1492}}\right] = 0{,}011 $$

Por lo tanto: V_{eu} = 0,011. 430 = 4,73 kN

$$ \textbf{Resistencia requerida} \;\Rightarrow\; D_{u} = \dfrac{V_{eu}}{2 \cdot \cos(\alpha)} = \dfrac{4{,}73}{2 \cdot \cos(42{,}5)} = 3{,}2 \text{ kN} $$

- Determinación de la Resistencia de Diseño

La longitud de la diagonal es L_d = 23,10 cm.

Aplicando la Sección C.2.3., Figura C.2-4, Caso 3 y suponiendo λ_c > 0,8 ⇒ k=1

La esbeltez es igual a

$$ \lambda_{d} = \dfrac{k \cdot L}{r_{min}} = \dfrac{1 \cdot 23{,}1}{0{,}314} = 74 < 200 \qquad \text{Verifica Sección B-7} $$

Se determina el factor de esbeltez adimensional (λ_c) de acuerdo a la siguiente ecuación

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r} \cdot \sqrt{\dfrac{F_{y}}{E}} \tag{E.2-4} $$

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot 74 \cdot \sqrt{\dfrac{235}{200\,000}} = 0{,}803 > 0{,}8 \text{, por lo tanto } k = 1 \text{ (ver Sección C.2.3.(4))} $$

$$ \lambda_{c} < 1{,}5 \;\Rightarrow\; F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} = \left(0{,}658^{0{,}803^{2}}\right) \cdot 235 = 179{,}45 \text{ MPa} $$

Resistencia de diseño ⇒ R_d = φ. F_{cr}. A_d. 10^{-1}

R_d = 0,85. 179,45. 0,91. 10^{-1}  
R_d = 13,88 kN > D_u = 3,2 kN ⇒ VERIFICA

Verificación de esbeltez local: Caso 6 Tabla B.5-1 (\*)

$$ (b/t) = \dfrac{1{,}59}{0{,}32} = 5 < \lambda_{r} = \dfrac{200}{\sqrt{F_{y}}} = \dfrac{200}{\sqrt{235}} = 13 \;\Rightarrow\; \text{ala no esbelta } \mathbf{Q = 1} $$

**Dimensionamiento de las presillas extremas**

- Dimensionamiento por rigidez necesaria

De acuerdo a Sección A-E.4.3.1, en los extremos de la barra armada se dispondrán presillas que satisfagan la siguiente condición:

$$ \dfrac{n \cdot I_{p}}{h} \ge \dfrac{10 \cdot I_{1}}{a} \tag{A-E.4-12} $$

siendo: n = planos de presillas = 2  
I_p = momento de inercia de una presilla en su plano.  
I_1 = momento de inercia del cordón con respecto al eje paralelo al eje libre analizado = 21,23 cm^4.  
a = 35 cm  
h = 15,64 cm

Por lo tanto despejando el término I_p se obtiene:

$$ I_{p} \ge \dfrac{10 \cdot I_{1} \cdot h}{n \cdot a} = \dfrac{10 \cdot (21{,}23 \cdot 2) \cdot 15{,}64}{2 \cdot 35} = 94{,}87\text{ cm}^{4} $$

$$ h = \sqrt[3]{\dfrac{I_{p} \cdot 12}{t}} = \sqrt[3]{\dfrac{94{,}87 \cdot 12}{0{,}476}} = 13{,}37 \text{ cm} $$

Fijando un espesor de la presilla t = 0,476 cm, se adopta presillas de 140 x 4,76 mm

- Verificación de la presilla bajo la acción de la carga concentrada de la viga Actuando la presilla como una viga bajo la acción de una carga concentrada

P_u = 429,22 kN

El Momento flexor y el esfuerzo de corte requeridos son:

$$ M_{u} = \dfrac{429{,}22}{2} \cdot \dfrac{0{,}15}{4} = 8{,}05\text{ kNm} $$

$$ V_{u} = \dfrac{429{,}22}{4} = 107{,}31\text{ kN} $$

(a) Verificación a corte:  
La resistencia a corte requerida en la presilla es:

$$ f_{v} = \dfrac{107{,}31 \cdot 1{,}5}{15 \cdot 0{,}476} \cdot 10 = 225{,}44\text{ MPa} $$

La resistencia de Diseño a corte es:  
R_d = 0,9. (0,6. F_y)= 0,9. 0,6 235 = 126,9 MPa > [sic: <] f_v = 225,44 MPa ⇒ Redimensionamos

**Adoptamos presillas 200x0,635 mm**

$$ f_{v} = \dfrac{107{,}31 \cdot 1{,}5}{20 \cdot 0{,}635} \cdot 10 = 126{,}8\text{ MPa} < 126{,}9 \text{ MPa} \qquad \textbf{VERIFICA} $$

(b) Verificación a flexión:

M_n = M_p = Z. F_y = (1/4)(20^2.0,635).235.10^{-3} = 14,92 kNm  
M_d =φ_b.M_n = 0,9.14,92 = 13,43 kNm > M_u = 8,05 kNm VERIFICA
