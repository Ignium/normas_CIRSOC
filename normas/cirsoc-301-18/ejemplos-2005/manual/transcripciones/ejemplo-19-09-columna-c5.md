=== p259U1
Se plantea una columna armada formada por 4 perfiles ángulos ∟ 2¼”x1/4” (57,1x57,1x6,35)

=== p259U2
unidos por celosías planas soldadas con diagonales simples de perfiles ángulos ∟ 5/8”x1/8”

=== p259U3
{{IMG}}

*Descripción de la figura:* columna armada de sección cuadrada de 190 × 190, con cuatro ángulos en las esquinas (156,4 entre centros de gravedad) y ejes x-x e y-y; celosía simple en las caras con paso de 35 cm y presillas extremas de 20 cm. Longitudes de pandeo de 450 cm con $k_x$ = 1 y $k_y$ = 1. Sección en mm.

**Figura Ej.19-21** [sic: número repetido, ya usado en la viga VT3]

=== p259U4
Los datos del perfil ángulo ∟ 5/8 “ x 1/8” (diagonal) son:

=== p260U1
$$ r_{x} = \sqrt{\dfrac{1760{,}5}{27{,}4}} = 8{,}01\text{ cm} $$

=== p260U2
$$ \lambda_{m} = \sqrt{\left(\dfrac{k \cdot L}{r}\right)_{0}^{2} + \lambda_{1}} $$

=== p260U3
$$ \lambda_{1} = \pi \cdot \sqrt{\dfrac{2 \cdot A_{g} \cdot d^{3}}{n_{o} \cdot A_{d} \cdot a \cdot h^{2}}} $$

=== p260U4
$$ \lambda_{1} = \pi \cdot \sqrt{\dfrac{2 \cdot 27{,}4 \cdot 23{,}15^{3}}{2 \cdot 0{,}91 \cdot 35 \cdot 15^{2}}} = 21{,}64 $$

=== p260U5
$$ \lambda_{m} = \sqrt{\left(\dfrac{450}{8{,}01}\right)^{2} + (21{,}64)^{2}} \cong 60{,}2 $$

=== p260U6
$$ P_{u1} = \dfrac{P_{u}}{n} + \dfrac{M_{s}}{n_{1} \cdot h} \tag{A-E.4-1} $$

=== p261U1
$$ e_{o} = \dfrac{k \cdot L}{500} = \dfrac{450}{500} = 0{,}9 \text{ cm} \qquad \text{(deformación inicial)} $$

=== p261U2
$$ M_{s} = \dfrac{P_{u} \cdot e_{o}}{1 - \dfrac{P_{u}}{P_{c.m}}} \cdot (10^{-2}) \tag{A-E.4-2} $$

=== p261U3
$$ P_{c.m.} = \dfrac{\pi^{2} \cdot E \cdot A_{g}}{\lambda_{m}^{2}} \cdot (10^{-1}) = \dfrac{\pi^{2} \cdot 200\,000 \cdot 27{,}4}{60{,}2^{2}} \cdot (10^{-1}) \cong 1492 \text{ kN} \tag{A-E.4-3} $$

=== p261U4
$$ M_{s} = \dfrac{430 \cdot 0{,}9}{1-\dfrac{430}{1492}} \cdot (10^{-2}) = 5{,}44 \text{ kN.m.} $$

=== p261U5
$$ \textbf{Resistencia requerida} \;\Rightarrow\; P_{u1} = \dfrac{430}{4} + \dfrac{5{,}44 \cdot 100}{15{,}64 \cdot 2} = 124{,}9\text{ kN} \cong 125 \text{ kN} $$

=== p261U6
$$ \lambda_{c1} = \left(\dfrac{L_{1}}{r_{1}}\right) \cdot \dfrac{1}{\pi} \cdot \sqrt{\dfrac{F_{y}}{E}} $$

=== p261U7
$$ \lambda_{c1} = \left(\dfrac{35}{1{,}12}\right) \cdot \dfrac{1}{\pi} \cdot \sqrt{\dfrac{235}{200\,000}} = 0{,}341 \le 1{,}5 $$

$$ F_{cr} = \left(0{,}658^{0{,}341^{2}}\right) \cdot 235 = 223{,}84 \text{ MPa} \tag{E.2-2} $$

=== p261U8
$$ (b/t) = \dfrac{5{,}715}{0{,}635} = 9 < \lambda_{r} = \dfrac{200}{\sqrt{F_{y}}} = \dfrac{200}{\sqrt{235}} = 13 \;\Rightarrow\; \text{ala no esbelta } \mathbf{Q = 1} $$

=== p262U1
$$ \text{con: } \beta = \dfrac{\pi}{400} \cdot \left[\dfrac{1}{1 - \dfrac{P_{u}}{P_{c.m}}}\right] = \dfrac{\pi}{400} \cdot \left[\dfrac{1}{1 - \dfrac{430}{1492}}\right] = 0{,}011 $$

=== p262U2
$$ \textbf{Resistencia requerida} \;\Rightarrow\; D_{u} = \dfrac{V_{eu}}{2 \cdot \cos(\alpha)} = \dfrac{4{,}73}{2 \cdot \cos(42{,}5)} = 3{,}2 \text{ kN} $$

=== p262U3
$$ \lambda_{d} = \dfrac{k \cdot L}{r_{min}} = \dfrac{1 \cdot 23{,}1}{0{,}314} = 74 < 200 \qquad \text{Verifica Sección B-7} $$

=== p262U4
$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r} \cdot \sqrt{\dfrac{F_{y}}{E}} \tag{E.2-4} $$

=== p262U5
$$ \lambda_{c} = \dfrac{1}{\pi} \cdot 74 \cdot \sqrt{\dfrac{235}{200\,000}} = 0{,}803 > 0{,}8 \text{, por lo tanto } k = 1 \text{ (ver Sección C.2.3.(4))} $$

$$ \lambda_{c} < 1{,}5 \;\Rightarrow\; F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} = \left(0{,}658^{0{,}803^{2}}\right) \cdot 235 = 179{,}45 \text{ MPa} $$

=== p262U6
$$ (b/t) = \dfrac{1{,}59}{0{,}32} = 5 < \lambda_{r} = \dfrac{200}{\sqrt{F_{y}}} = \dfrac{200}{\sqrt{235}} = 13 \;\Rightarrow\; \text{ala no esbelta } \mathbf{Q = 1} $$

=== p263U1
$$ \dfrac{n \cdot I_{p}}{h} \ge \dfrac{10 \cdot I_{1}}{a} \tag{A-E.4-12} $$

=== p263U2
$$ I_{p} \ge \dfrac{10 \cdot I_{1} \cdot h}{n \cdot a} = \dfrac{10 \cdot (21{,}23 \cdot 2) \cdot 15{,}64}{2 \cdot 35} = 94{,}87\text{ cm}^{4} $$

=== p263U3
$$ h = \sqrt[3]{\dfrac{I_{p} \cdot 12}{t}} = \sqrt[3]{\dfrac{94{,}87 \cdot 12}{0{,}476}} = 13{,}37 \text{ cm} $$

=== p263U4
$$ M_{u} = \dfrac{429{,}22}{2} \cdot \dfrac{0{,}15}{4} = 8{,}05\text{ kNm} $$

=== p263U5
$$ V_{u} = \dfrac{429{,}22}{4} = 107{,}31\text{ kN} $$

=== p263U6
$$ f_{v} = \dfrac{107{,}31 \cdot 1{,}5}{15 \cdot 0{,}476} \cdot 10 = 225{,}44\text{ MPa} $$

=== p263U7
$$ f_{v} = \dfrac{107{,}31 \cdot 1{,}5}{20 \cdot 0{,}635} \cdot 10 = 126{,}8\text{ MPa} < 126{,}9 \text{ MPa} \qquad \textbf{VERIFICA} $$
