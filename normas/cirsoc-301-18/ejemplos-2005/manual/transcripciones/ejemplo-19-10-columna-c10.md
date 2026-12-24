=== p264U1
{{IMG}}

*Descripción de la figura:* columna C10 de 800 cm, articulada en los extremos, con la viga VT4 de 150 cm de altura en el apoyo. Fuerzas verticales $N_D$ y $N_{Lr}$ hacia abajo y $N_W$ hacia arriba; viento $W_{E-O}$ uniforme en toda la altura.

=== p264U2
$$ N_{w} = [(0{,}90 \cdot 075 + 0{,}6 \cdot 0{,}25) \cdot 0{,}65 \cdot 8{,}4 \cdot 5] = 22{,}52 \text{ kN} $$

*Nota de transcripción:* «075» es del original [sic]; la cuenta corresponde a 0,75.

=== p264U3
{{IMG}}

*Descripción de la figura:* columna como viga biarticulada de 800 cm con carga uniforme q y reacciones $R_A$ y $R_B$; corte Q lineal, $Q_a$ y $Q_b$ en los apoyos; momento M parabólico con el máximo en el centro.

=== p264U4
$$ M_{1} = \dfrac{q \cdot L^{2}}{8} = \dfrac{3{,}58 \cdot 8^{2}}{8} = 28{,}64\text{ kNm} $$

=== p265U1
{{IMG}}

*Descripción de la figura:* sección armada de chapa, rectangular: dos platabandas de 14,00 × 0,32 y dos almas de 34,00 × 0,32, a 1,00 de los bordes de las platabandas y con 11,36 libres entre ellas. Ejes x-x e y-y. Dimensiones en cm.

=== p265U2
$$ I_{x} = \left[14 \cdot 0{,}32 \cdot 17{,}16^{2} + \dfrac{34^{3} \cdot 0{,}32}{12}\right] \cdot 2 = 4\,735 \text{ cm}^{4} $$

=== p265U3
$$ I_{y} = \left[34 \cdot 0{,}32 \cdot 5{,}68^{2} + \dfrac{14^{3} \cdot 0{,}32}{12}\right] \cdot 2 = 848{,}4 \text{ cm}^{4} $$

=== p265U4
$$ \lambda_{x} = \dfrac{k_{x} \cdot L}{r_{x}} = \dfrac{1 \cdot 800}{12{,}41} \cong 64{,}5 < 200 \qquad \text{(\textbf{VERIFICA} Sección B.7)} $$

=== p265U5
$$ \lambda_{y} = \dfrac{k_{y} \cdot L}{r_{y}} = \dfrac{1 \cdot 450}{5{,}26} \cong 86 < 200 \qquad \text{(\textbf{VERIFICA} Sección B.7)} $$

=== p266U1
$$ \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

=== p266U2
$$ \text{Esbeltez del alma: } \lambda_{w} = \dfrac{34}{0{,}32} = 106{,}3 > 43{,}4 \;\to\; \lambda_{w} > \lambda_{r} \;\Rightarrow\; \text{alma esbelta} $$

=== p266U3
$$ \text{Esbeltez del ala: } \lambda_{f} = \dfrac{13}{0{,}32} = 40{,}7 < 43{,}4 \;\to\; \lambda_{f} < \lambda_{r} \;\Rightarrow\; \text{ala no esbelta} $$

=== p266U4
$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \cdot 86 \cdot \sqrt{\dfrac{235}{200\,000}} \cong 0{,}94 $$

=== p266U5
$$ \text{Para } \lambda_{c} \cdot \sqrt{Q} = 0{,}94 \cdot \sqrt{0{,}85} = 0{,}867 < 1{,}5 $$

$$ F_{cr} = Q \cdot \left(0{,}658^{Q \cdot \lambda_{c}^{2}}\right) \cdot F_{y} = 0{,}85 \cdot \left(0{,}658^{0{,}85 \cdot 0{,}94^{2}}\right) \cdot 235 = 145{,}87 \text{ MPa} \tag{A-B.5-15} $$

=== p266U6
$$ b_{e} = \dfrac{855 \cdot t}{\sqrt{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right) \cdot \sqrt{f}}\right] = \dfrac{855 \cdot 0{,}32}{\sqrt{123{,}99}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{34}{0{,}32}\right) \cdot \sqrt{123{,}99}}\right] = 21{,}46 \text{ cm} $$

=== p266U7
$$ \text{El factor de reducción } Q_{a} = \dfrac{A_{ef}}{A_{g}} = \dfrac{22{,}69}{30{,}72} = 0{,}74 < Q_{a} \text{ supuesto.} $$

=== p266U8
$$ \text{Para } \lambda_{c} \cdot \sqrt{Q} = 0{,}94 \cdot \sqrt{0{,}75} = 0{,}814 < 1{,}5 $$

$$ F_{cr} = Q \cdot \left(0{,}658^{Q \cdot \lambda_{c}^{2}}\right) \cdot F_{y} = 0{,}75 \cdot \left(0{,}658^{0{,}75 \cdot 0{,}94^{2}}\right) \cdot 235 = 133{,}56 \text{ MPa} \tag{A-B.5-15} $$

=== p266U9
$$ b_{e} = \dfrac{855 \cdot 0{,}32}{\sqrt{113{,}53}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{34}{0{,}32}\right) \cdot \sqrt{113{,}53}}\right] = 22{,}28 \text{ cm} $$

=== p267U1
$$ \text{El factor de reducción } Q_{a} = \dfrac{A_{ef}}{A_{g}} = \dfrac{23{,}22}{30{,}72} = 0{,}756 \approx Q_{a} \text{ supuesto.} $$

=== p267U2
$$ \lambda = \dfrac{b}{t} = \dfrac{13}{0{,}32} = 40{,}7 $$

=== p267U3
$$ \lambda_{p} = \dfrac{500}{\sqrt{F_{y}}} = \dfrac{500}{\sqrt{235}} = 32{,}61 \qquad \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

=== p268U1
$$ M_{n} = M_{p} - (M_{p} - M_{r})\left(\dfrac{\lambda - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right) \le M_{p} \tag{A-F.1-3} $$

=== p268U2
$$ M_{n} = 79{,}59 - (79{,}59 - 64{,}25)\left(\dfrac{40{,}7 - 32{,}61}{43{,}4 - 32{,}61}\right) = 68{,}09 \text{ kNm } \le M_{p} $$

=== p268U3
$$ \dfrac{A_{f}}{A_{w}} = \dfrac{14 \cdot 0{,}32 \cdot 2}{29 \cdot 0{,}20 \cdot 2} = 0{,}77 < 2 \qquad \textbf{VERIFICA} $$

*Nota de transcripción:* «29 · 0,20» es del original [sic]; el alma adoptada es de 34 × 0,32, con la que la relación da 0,41 y también verifica.

=== p268U4
$$ \dfrac{h}{t_{w}} = \dfrac{34}{0{,}32} = 106{,}3 $$

=== p268U5
$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}} = 109{,}59 $$

=== p268U6
$$ M_{n} = M_{p} $$

=== p269U1
$$ \lambda_{p} = \dfrac{L_{p}}{r_{y}} \;\Rightarrow\; L_{p} = \lambda_{p} \cdot r_{y} \qquad \lambda_{p} \text{ de Tabla A-F.1-1} $$

=== p269U2
$$ L_{p} = \dfrac{26 \cdot r_{y}}{M_{p}} \cdot \sqrt{J \cdot A} = \dfrac{26 \cdot 5{,}26}{79{,}59} \cdot \sqrt{2700{,}6 \cdot 30{,}72} = 495\text{ cm} \qquad \text{(F.1-5)*} $$

=== p269U3
$$ \text{dónde: } J = \dfrac{2 \cdot (b \cdot h)^{2}}{(b/t_{1}) + (h/t_{2})} = 2700{,}6 \text{ cm}^{3} $$

*Nota de transcripción:* «cm³» es del original [sic]; J se mide en cm⁴.

=== p269U4
$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{12{,}73\text{ kN}}{649{,}73} = 0{,}02 < 0{,}2 \qquad \text{se aplica la Ecuación H.1-1b} $$

=== p269U5
$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \left(\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}}\right) \le 1{,}0 $$

=== p269U6
$$ \dfrac{0{,}02}{2} + \dfrac{37{,}23}{0{,}9 \cdot 68{,}09} = 0{,}63 < 1{,}0 \;\Rightarrow\; \textbf{VERIFICA} $$
