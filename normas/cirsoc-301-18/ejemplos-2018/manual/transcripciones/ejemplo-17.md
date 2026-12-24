=== p135U1
{{IMG}}

*Descripción de la figura:* sección cajón soldada: alas de $b_f$ = 20 y $t_f$ = 0,635, almas de $t_w$ = 0,476, altura total $d$ = 47,5, con las alas sobresaliendo 1 a cada lado.

=== p136U1
$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{e2}}} \qquad \text{Ec. (A-8-9)} $$

=== p136U2
$$ \sum P_{e2} = \sum \dfrac{\pi^{2}EI_{i}}{(k_{2}L_{i})^{2}}(10)^{-1} \text{ (kN)} \qquad \text{Ec. (A-8-10)} $$

=== p136U3
$$ \sum P_{e2} = P_{e2} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1{,}64 \times 600)^{2}}(10)^{-1} = 4.441{,}5\text{ kN } \quad \text{(para } k_{C1} = 1{,}64 \text{ ver Ej. Nº 9, pag. 11)} $$

=== p136U4
$$ B_{2} = \dfrac{1}{1 - \dfrac{11{,}08}{4.441{,}5}} = 1{,}003 < 1{,}5 \qquad \text{VERIFICA} $$

=== p136U5
$$ B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \qquad \text{Ec. (A-8-3)} $$

=== p136U6
$$ P_{e1} = \dfrac{\pi^{2}EI_{i}}{(k_{1}L_{i})^{2}}(10)^{-1} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1 \times 600)^{2}}(10)^{-1} = 11.946 \text{ kN} \quad \text{(kN)} \qquad \text{Ec. (A-8-5)} $$

=== p136U7
$$ B_{1} = \dfrac{1{,}00}{\left[1 - \dfrac{11{,}08}{11.946}\right]} = 1{,}0 \;\Rightarrow\; \text{No hay efectos } P\text{-}\delta $$

=== p137U1
$$ L_{p} = \dfrac{26\,r_{y}}{M_{px}} \cdot \sqrt{J \cdot A_{g}} = \dfrac{26 \times 7{,}81}{259{,}4} \cdot \sqrt{10.702 \times 69{,}41} = 674{,}7 \text{ cm} > 600 \text{ cm} = L_{b} \qquad \text{Ec. (F.7-6)*} $$

=== p137U2
$$ \lambda_{p} = 500\sqrt{\dfrac{1}{F_{y}}} = 500\sqrt{\dfrac{1}{235}} = 32{,}62 > 27{,}6 \text{ ala compacta} \qquad \quad \text{(Tabla B.4-1b*, caso 19)} $$

=== p137U3
$$ \lambda_{p} = 1.680\sqrt{\dfrac{1}{F_{y}}} = 1.680\sqrt{\dfrac{1}{235}} = 109{,}6 > 98{,}5 \text{ alma compacta} \qquad \quad \text{(Tabla B.4-1b*, caso 21)} $$

=== p137U4
$$ \lambda_{f} = b/t_{f} = (18-0{,}476)/0{,}635 = 27{,}6 < \lambda_{r} = 665\sqrt{\dfrac{1}{F_{y}}} = 665\sqrt{\dfrac{1}{235}} = 43{,}4 \quad \text{(Tabla B.4-1a*, caso 8)} $$

=== p137U5
$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot \dfrac{k_{x} \cdot L_{x}}{r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{1{,}0 \times 600}{17{,}72} \times \sqrt{\dfrac{235}{200000}} = 0{,}37 < 1{,}5 \qquad \text{Ec. (E.3-4)} $$

=== p137U6
$$ \lambda_{cy} = \dfrac{1}{\pi} \cdot \dfrac{k_{y} \cdot L_{y}}{r_{y}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{1{,}0 \times 600}{7{,}81} \times \sqrt{\dfrac{235}{200000}} = 0{,}84 < 1{,}5 \qquad \text{Ec. (E.3-4)} $$

=== p138U1
$$ \text{En alma: cuando} \quad \left(\dfrac{b}{t}\right) \ge 665\sqrt{\dfrac{1}{f}} \qquad b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

=== p138U2
$$ F_{cr} = \left(0{,}658^{\lambda_{cy}^{2}}\right)F_{y} = \left(0{,}658^{0{,}84^{2}}\right) \times 235 = 175{,}1\text{ MPa} \qquad \text{Ec. (E.3-2)} $$

=== p138U3
$$ b_{e} = 855 \times 0{,}476 \times \sqrt{\dfrac{1}{175{,}1}} \times \left[1 - \dfrac{150}{98{,}5} \times \sqrt{\dfrac{1}{175{,}1}}\right] = 27{,}2\text{ cm } < 46{,}23 = h_{w} $$

=== p138U4
$$ F_{cr} = Q\left(0{,}658^{Q\lambda_{cy}^{2}}\right)F_{y} = 0{,}74 \times \left(0{,}658^{0{,}74 \times 0{,}84^{2}}\right) \times 235 = 139{,}8\text{ MPa} \qquad \text{Ec. (E.7-2)} $$

=== p138U5
$$ P_{n} = F_{cr} \cdot A_{g} \cdot (10^{-1}) = 139{,}8 \times 69{,}41 \times (10^{-1}) = 970{,}3 \text{ kN} \qquad \text{Ec. (E.7-1)} $$

=== p138U6
$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{11{,}21}{0{,}85 \times 970{,}3} \cong 0{,}014 < 0{,}2 $$

=== p138U7
$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} = \dfrac{11{,}21}{2 \times 0{,}85 \times 970{,}3} + \dfrac{200{,}54}{0{,}9 \times 259{,}4} \cong 0{,}87 < 1{,}0 \qquad \text{VERIFICA} $$

=== p139U1
$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{e2}}} \qquad \text{Ec. (A-8-9)} $$

=== p139U2
$$ \sum P_{e2} = \sum \dfrac{\pi^{2}EI_{i}}{(k_{2}L_{i})^{2}}(10)^{-1} \text{ (kN)} \qquad \text{Ec. (A-8-10)} $$

=== p139U3
$$ \sum P_{e2} = P_{e2} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1{,}60 \times 600)^{2}}(10)^{-1} = 4.666\text{ kN } \quad \text{(para } k_{C1} = 1{,}60 \text{ ver Ej. Nº 9, pag. 13)} $$

=== p139U4
$$ B_{2} = \dfrac{1}{1 - \dfrac{11{,}08}{4.666}} = 1{,}002 < 1{,}5 \qquad \text{se VERIFICA aplicabilidad} $$

=== p139U5
$$ B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \qquad \text{Ec. (A-8-3)} $$

=== p139U6
$$ P_{e1} = \dfrac{\pi^{2}EI_{i}}{(k_{1}L_{i})^{2}}(10)^{-1} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1 \times 600)^{2}}(10)^{-1} = 11.946\text{ kN} \qquad \text{Ec. (A-8-5)} $$

=== p139U7
$$ B_{1} = \dfrac{1{,}00}{\left[1 - \dfrac{11{,}08}{11.946}\right]} = 1{,}0 \;\Rightarrow\; \text{No hay efectos } P\text{-}\delta $$

=== p140U1
$$ \lambda_{f} = b/t_{f} = (18-0{,}476)/0{,}635 = 27{,}6 < \lambda_{r} = 665\sqrt{\dfrac{1}{F_{y}}} = 665\sqrt{\dfrac{1}{235}} = 43{,}4 \quad \text{(Tabla B.4-1a*, caso 8)} $$

=== p140U2
$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L_{x}}{r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{1{,}6 \times 600}{17{,}72} \times \sqrt{\dfrac{235}{200000}} = 0{,}59 < 1{,}5 \qquad \text{Ec. (E.3-4)} $$

=== p140U3
$$ \lambda_{cy} = \dfrac{1}{\pi} \cdot \dfrac{k_{y} \cdot L_{y}}{r_{y}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{1{,}0 \times 600}{7{,}81} \times \sqrt{\dfrac{235}{200000}} = 0{,}84 < 1{,}5 \qquad \text{Ec. (E.3-4)} $$

=== p140U4
$$ \text{En alma: cuando} \quad \left(\dfrac{b}{t}\right) \ge 665\sqrt{\dfrac{1}{f}} \qquad b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

=== p140U5
$$ F_{cr} = \left(0{,}658^{\lambda_{cy}^{2}}\right)F_{y} = \left(0{,}658^{0{,}84^{2}}\right) \times 235 = 175{,}1\text{ MPa} \qquad \text{Ec. (E.3-2)} $$

=== p140U6
$$ b_{e} = 855 \times 0{,}476 \times \sqrt{\dfrac{1}{175{,}1}} \times \left[1 - \dfrac{150}{98{,}5} \times \sqrt{\dfrac{1}{175{,}1}}\right] = 27{,}2\text{ cm } < 46{,}23 = h_{w} $$

=== p140U7
$$ F_{cr} = Q\left(0{,}658^{Q\lambda_{cy}^{2}}\right)F_{y} = 0{,}74 \times \left(0{,}658^{0{,}74 \times 0{,}84^{2}}\right) \times 235 = 139{,}8\text{ MPa} \qquad \text{Ec. (E.7-2)} $$

=== p140U8
$$ P_{n} = F_{cr} \cdot A_{g} \cdot (10^{-1}) = 139{,}8 \times 69{,}41 \times (10^{-1}) = 970{,}3 \text{ kN} \qquad \text{Ec. (E.7-1)} $$

=== p141U1
$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{11{,}21}{0{,}85 \times 970{,}3} \cong 0{,}014 < 0{,}2 $$

=== p141U2
$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} = \dfrac{11{,}21}{2 \times 0{,}85 \times 970{,}3} + \dfrac{198{,}23}{0{,}9 \times 259{,}4} \cong 0{,}856 < 1{,}0 \qquad \text{VERIFICA} $$

=== p141U3
{{IMG}}

*Descripción de la figura:* momentos de la columna C1, en kNm, como suma de los diagramas sin y con traslación lateral.

| Extremo | $M_{nt}$ | $M_{lt}$ | $M_u$ |
|---|---|---|---|
| Superior | 57,64 | 16,16 (signo contrario) | 41,48 |
| Inferior | 28,65 | 38,78 (signo contrario) | 10,13 |

=== p142U1
$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{e2}}} \qquad \text{Ec. (A-8-9)} $$

=== p142U2
$$ \sum P_{e2} = \sum \dfrac{\pi^{2}EI_{i}}{(k_{2}L_{i})^{2}}(10)^{-1} \text{ (kN)} \qquad \text{Ec. (A-8-10)} $$

=== p142U3
$$ P_{e21} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1{,}64 \times 600)^{2}}(10)^{-1} = 4.441{,}5\text{ kN } \quad \text{(para } k_{C1} = 1{,}64 \text{ ver Ej. Nº 9, pag. 11)} $$

=== p142U4
$$ P_{e23} = \dfrac{\pi^{2} \times 200000 \times 14.525}{(2{,}18 \times 800)^{2}}(10)^{-1} = 942{,}7\text{ kN } \quad \text{(para } k_{C3} = 2{,}18 \text{ ver Ej. Nº 9, pag. 11)} $$

=== p142U5
$$ B_{2} = \dfrac{1}{1 - \dfrac{230{,}38}{(4.441{,}5 + 942{,}7)}} = 1{,}045 < 1{,}5 \qquad \text{se VERIFICA aplicabilidad} $$

=== p142U6
$$ \text{Columna } C_{1} \qquad B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \qquad \text{Ec. (A-8-3)} $$

=== p142U8
$$ P_{e1} = \dfrac{\pi^{2}EI_{i}}{(k_{1}L_{i})^{2}}(10)^{-1} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1 \times 600)^{2}}(10)^{-1} = 11.946 \text{ kN} \qquad \text{Ec. (A-8-5)} $$

=== p142U9
$$ B_{1} = \dfrac{0{,}70}{\left[1 - \dfrac{50{,}85}{11.946}\right]} = 0{,}71 < 1{,}0 \;\Rightarrow\; B_{1} = 1{,}00 \qquad \text{No hay efectos } P\text{-}\delta $$
