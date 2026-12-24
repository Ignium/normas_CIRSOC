=== p069U1
{{IMG}}

*Descripción de la figura:* columna armada de 6000 mm de altura con dos UPN 160 separados 400 mm entre caras externas, unidos por celosías planas soldadas en dos planos: módulo de 685 mm, diagonales a 49,4° del cordón y presillas extremas de 175 mm. Vínculos globales: $k_x$ = 1,0 (biarticulada) y $k_y$ = 2,0 (empotrada-libre). UPN 160: altura 160 mm, ancho de ala 65 mm, alma 7,5 mm, ala 10,5 mm. Dimensiones en mm.

=== p070U1
$$ \lambda_{x} = \dfrac{k_{x} \cdot L_{x}}{r_{x}} = \dfrac{1 \times 600}{6{,}21} = 96{,}62 < 200 \qquad \text{VERIFICA Sección E.2} $$

=== p070U2
$$ \text{Esbeltez de ala : para el Caso 1} \qquad \lambda_{f} = \dfrac{b}{t} = \dfrac{b_{f}}{t_{f}} = \dfrac{65}{10{,}5} = 6{,}19 $$

=== p070U3
$$ \lambda_{r} = \dfrac{250}{\sqrt{F_{y}}} = \dfrac{250}{\sqrt{235}} = 16{,}31 > 6{,}19 \qquad \text{Luego al ser } \lambda_{f} < \lambda_{r} \text{, el ala no es esbelta} \tag{Ej. 11-1} $$

=== p070U4
$$ \text{Esbeltez del alma: para el Caso 5} \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{115}{7{,}5} = 15{,}33 $$

=== p070U5
$$ \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}38 > 15{,}33 \text{ Luego al ser } \lambda_{w} < \lambda_{r} \text{, el alma no es esbelta} \tag{Ej. 11-2} $$

=== p070U6
$$ \lambda_{c} = \dfrac{1}{\pi}\dfrac{kL}{r}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.3-4)} $$

=== p070U7
$$ \lambda_{c} = \dfrac{1}{\pi} \times 96{,}62 \times \sqrt{\dfrac{235}{200.000}} = 1{,}054 < 1{,}5 $$

=== p070U8
$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \qquad \text{Ec. (E.3-2)} $$

=== p070U9
$$ F_{cr} = \left(0{,}658^{1{,}054^{2}}\right) \times 235 = 147{,}6\text{ MPa} $$

=== p071U1
$$ \lambda_{m} = \sqrt{\left(\dfrac{k \cdot L}{r}\right)_{0}^{2} + \lambda_{1}^{2}} \qquad \text{Ec. (E.6-7)} $$

=== p071U2
$$ \lambda_{1} = \pi \sqrt{\dfrac{2A_{g} \cdot d^{3}}{n_{o} \cdot A_{d} \cdot a \cdot h^{2}}} $$

=== p071U3
$$ \lambda_{1} = \pi \sqrt{\dfrac{2 \times 48 \times 49{,}90^{3}}{2 \times 1{,}51 \times 68{,}5 \times 36{,}32^{2}}} = 20{,}8 $$

=== p071U4
$$ \lambda_{m} = \sqrt{\left(\dfrac{2 \times 600}{18{,}257}\right)^{2} + 20{,}8^{2}} \cong 69 $$

=== p071U5
$$ P_{u1} = \dfrac{P_{u}}{n} + \dfrac{M_{s}}{n_{1} \cdot h} \cdot (10)^{2} \qquad \text{Ec. (E.6-3)} $$

=== p071U6
$$ M_{s} = \dfrac{P_{u} \cdot e_{o}}{1 - \dfrac{P_{u}}{P_{c.m}}}(10^{-2}) \text{ (kN.m)} \qquad \text{Ec. (E.6-4)} $$

=== p072U1
$$ e_{0} = \dfrac{k \cdot L}{500} = \dfrac{2 \times 600}{500} = 2{,}4 \text{ cm (deformación inicial)} \qquad \text{Ec. (E.6-5)} $$

=== p072U2
$$ P_{c.m} = \dfrac{\pi^{2} \cdot E \cdot A_{g}}{\left(\dfrac{k \cdot L}{r}\right)_{m}^{2}} \cdot (10^{-1}) \qquad \text{Ec. (E.6-6)} $$

=== p072U3
$$ P_{c.m} = \dfrac{\pi^{2} \times 200000 \times 48}{69^{2}} \cdot (10^{-1}) = 1990\text{ kN} $$

=== p072U4
$$ M_{s} = \dfrac{600 \times 2{,}4}{1 - \dfrac{600}{1990}}(10^{-2}) = 20{,}62\text{ kNm} $$

=== p072U5
$$ P_{u1} = \dfrac{600}{2} + \dfrac{20{,}62}{1 \times 36{,}32} \times 100 = 356{,}77\text{ kN} $$

=== p072U6
$$ \lambda_{c1} = \left(\dfrac{L_{1}}{r_{1}}\right)\dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.6-9)} $$

=== p072U7
$$ \lambda_{c1} = \left(\dfrac{68{,}5}{1{,}89}\right)\dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 0{,}4 < 1{,}5 $$

=== p072U8
$$ F_{cr} = (0{,}658^{0{,}40^{2}}) \times 235 = 219{,}8\text{ MPa} $$

=== p072U9
$$ \text{con:} \quad \beta = \dfrac{\pi}{400}\left[\dfrac{1}{1 - \dfrac{P_{u}}{P_{c.m}}}\right] = \dfrac{\pi}{400}\left[\dfrac{1}{1 - \dfrac{600}{1990}}\right] = 0{,}0112 \qquad \text{Ec. (E.6-11)} $$

=== p073U1
$$ D_{u} = \dfrac{V_{eu}}{2 \times \operatorname{sen}\alpha} = \dfrac{6{,}74}{2 \times \operatorname{sen}(46{,}88)} = 4{,}62\text{ kN} $$

=== p073U2
$$ \left(\dfrac{k \cdot d}{r}\right)_{m} = 60 + 0{,}8 (d/r_{x}) = 60 + 0{,}8 \times 66{,}6 = 113{,}3 < 200 \qquad \text{VERIFICA Sección E.2} $$

=== p073U3
$$ \lambda_{c1} = \left(\dfrac{kd}{r}\right)_{m}\dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.6-9)} $$

=== p073U4
$$ \lambda_{c1} = 113{,}3\dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 1{,}24 < 1{,}5 $$

=== p073U5
$$ F_{cr} = (0{,}658^{1{,}24^{2}}) \times 235 = 124\text{ MPa} $$

=== p073U6
$$ \dfrac{n_{p}I_{p}}{h} \ge \dfrac{10 \cdot I_{1}}{a} \qquad \text{Ec. (E.6-19)} $$

=== p073U7
$$ I_{p} = \dfrac{10 \cdot I_{1} \cdot h}{n \cdot a} = \dfrac{10 \times 85{,}3 \times 36{,}32}{2 \times 68{,}5} = 226{,}2\text{ cm}^{4} $$

=== p074U1
$$ h = \sqrt[3]{\dfrac{I_{p} \cdot 12}{t_{p}}} = \sqrt[3]{\dfrac{226{,}2 \times 12}{0{,}64}} = 16{,}19 \text{ cm (altura de las presillas extremas)} $$

=== p074U2
$$ \lambda_{m} = \sqrt{\left(\dfrac{k \cdot L}{r}\right)_{0}^{2} + \lambda_{1}^{2}} \qquad \text{Ec. (E.6-7)} $$

=== p074U3
$$ \lambda_{1} = \pi \sqrt{\dfrac{2A_{g} \cdot d^{3}}{n_{o} \cdot A_{d} \cdot a \cdot h^{2}}} $$

=== p075U1
$$ \lambda_{1} = \pi \sqrt{\dfrac{2 \times 48 \times 49{,}90^{3}}{2 \times 1{,}51 \times 68{,}5 \times 36{,}32^{2}}} = 20{,}8 $$

=== p075U2
$$ \lambda_{m} = \sqrt{\left(\dfrac{2 \times 600}{18{,}257}\right)^{2} + 20{,}8^{2}} \cong 69 $$

=== p075U3
$$ P_{u1} = \dfrac{P_{u}}{n} + \dfrac{M_{s}}{n_{1} \cdot h} \cdot (10)^{2} \qquad \text{Ec. (E.6-3)} $$

=== p075U4
$$ M_{s} = \dfrac{\left[P_{u} \cdot e_{o}(10)^{-2} + M_{u}\right]}{1 - \dfrac{P_{u}}{P_{c.m}}} \text{ (kN.m)} \qquad \text{Ec. (H.5-1)} $$

=== p075U5
$$ e_{0} = \dfrac{k \cdot L}{500} = \dfrac{2 \times 600}{500} = 2{,}4 \text{ cm (deformación inicial)} \qquad \text{Ec. (E.6-5)} $$

=== p075U6
$$ P_{c.m} = \dfrac{\pi^{2} \cdot E \cdot A_{g}}{\left(\dfrac{k \cdot L}{r}\right)_{m}^{2}} \cdot (10^{-1}) \qquad \text{Ec. (E.6-6)} $$

=== p075U7
$$ P_{c.m} = \dfrac{\pi^{2} \times 200000 \times 48}{69^{2}} \cdot (10^{-1}) = 1990\text{ kN} $$

=== p075U8
$$ M_{s} = \dfrac{\left[250 \times 2{,}4(10)^{-2} + 50\right]}{1 - \dfrac{250}{1990}} = 64{,}05 \text{ kNm} \qquad \text{Ec. (H.5-1)} $$

=== p075U9
$$ P_{u1} = \dfrac{250}{2} + \dfrac{64{,}05}{1 \times 36{,}32} \times 100 = 301{,}3\text{ kN} $$

=== p076U1
$$ \lambda_{c1} = \left(\dfrac{L_{1}}{r_{1}}\right)\dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.6-9)} $$

=== p076U2
$$ \lambda_{c1} = \left(\dfrac{68{,}5}{1{,}89}\right)\dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 0{,}4 < 1{,}5 $$

=== p076U3
$$ \lambda_{cx} = 96{,}62 \times \dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 1{,}054 < 1{,}5 $$

=== p076U4
$$ \text{La tensión crítica es } F_{cr} = (0{,}658^{1{,}054^{2}}) \times 235 = 147{,}62\text{ MPa} $$

=== p076U5
$$ \text{con:} \quad \beta = \dfrac{\pi}{400}\left[\dfrac{1}{1 - \dfrac{P_{u}}{P_{c.m}}}\right] = \dfrac{\pi}{400}\left[\dfrac{1}{1 - \dfrac{250}{1990}}\right] = 0{,}009 \qquad \text{Ec. (E.6-11)} $$

=== p076U7
$$ D_{u} = \dfrac{V_{eu}}{2 \times \operatorname{sen}\alpha} = \dfrac{12{,}25}{2 \times \operatorname{sen}(46{,}88)} = 8{,}40\text{ kN} $$

=== p077U1
$$ \left(\dfrac{k \cdot d}{r}\right)_{m} = 60 + 0{,}8 (d/r_{x}) = 60 + 0{,}8 \times 66{,}6 = 113{,}3 < 200 \qquad \text{VERIFICA Sección E.2} $$

=== p077U2
$$ \lambda_{c1} = \left(\dfrac{kd}{r}\right)_{m}\dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.6-9)} $$

=== p077U3
$$ \lambda_{c1} = 113{,}3\dfrac{1}{\pi}\sqrt{\dfrac{235}{200.000}} = 1{,}24 < 1{,}5 $$

=== p077U4
$$ F_{cr} = (0{,}658^{1{,}24^{2}}) \times 235 = 124\text{ MPa} $$
