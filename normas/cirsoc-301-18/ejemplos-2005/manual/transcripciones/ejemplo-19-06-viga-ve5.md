=== p231U1
{{IMG}}

*Descripción de la figura:* viga VE5 de dos tramos de 840 cm entre columnas, con las cargas de las vigas secundarias cada 140 cm.

=== p231U2
$$ h = \sqrt[3]{\dfrac{3 \cdot M_{u} \cdot \lambda_{w}}{2 \cdot F_{y}}} = \sqrt[3]{\dfrac{3 \cdot 302{,}55 \cdot (10^{3}) \cdot 145}{2 \cdot 235}} \cong 66\text{ cm} $$

=== p231U3
$$ \text{Adoptamos } h_{w} = 66 \text{ cm} \;\Rightarrow\; t_{w} = \dfrac{h_{w}}{\lambda_{w}} = \dfrac{66\text{ cm}}{145} = 0{,}460 \text{ cm} \qquad \mathbf{t_{w} = 0{,}476 \text{ cm } (3/16\,″)} $$

=== p231U4
$$ \lambda_{p} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} = 11{,}08 $$

=== p231U5
$$ k_{c} = \dfrac{4}{\sqrt{\dfrac{h}{t_{w}}}} = \dfrac{4}{\sqrt{\dfrac{66}{0{,}476}}} = 0{,}34 \qquad \text{se adopta } \mathbf{0{,}35} $$

=== p232U1
$$ \lambda_{r} = \dfrac{425}{\sqrt{\dfrac{F_{L}}{k_{c}}}} = \dfrac{425}{\sqrt{\dfrac{235 - 114}{0{,}35}}} = 22{,}9 $$

=== p232U3
$$ \text{Se adopta } \lambda_{f} = 11 \;\Rightarrow\; \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} \;\Rightarrow\; t_{f} = \dfrac{19/2}{11} = 0{,}87 \text{ cm} \;\Rightarrow\; \text{Se adopta } t_{f} = 0{,}952 \text{ mm } (3/8″) $$

*Nota de transcripción:* «0,952 mm» es del original [sic]; son 0,952 cm.

=== p232U5
$$ \text{La esbeltez del ala resulta entonces } \lambda_{f} = \dfrac{19/2}{0{,}952} \cong 10 \text{ (Esbeltez del ala)} $$

=== p232U6
{{IMG}}

*Descripción de la figura:* sección armada doble te soldada: alma $h_w$ = 66 y $t_w$ = 0,476; alas $b_f$ = 19 y $t_f$ = 0,952. Dimensiones en cm.

=== p232U7
$$ \dfrac{P_{u}}{\phi_{b} \cdot P_{y}} = \dfrac{4{,}143\text{ kN}}{0{,}9 \cdot 0{,}1 \cdot 235 \cdot 67{,}60} \cong 0{,}003 \le 0{,}125 $$

=== p232U8
$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}}\left(1 - 2{,}75 \cdot \dfrac{P_{u}}{\phi_{b} \cdot P_{y}}\right) = \dfrac{1680}{\sqrt{235}}(1 - 2{,}75 \cdot 0{,}003) = 108{,}7 $$

=== p233U1
$$ \lambda_{r} = \dfrac{2550}{\sqrt{F_{y}}}\left(1 - 0{,}74 \cdot \dfrac{P_{u}}{\phi_{b} \cdot P_{y}}\right) = \dfrac{2550}{\sqrt{235}}(1 - 0{,}74 \cdot 0{,}003) = 165{,}97 $$

=== p233U2
$$ \lambda_{w} = \dfrac{66}{0{,}475} \cong 138{,}7 $$

=== p233U3
$$ \lambda_{p} < \lambda_{w} < \lambda_{r} \;\Rightarrow\; M_{n} = M_{p} - (M_{p} - M_{r})\left(\dfrac{\lambda_{w} - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right) \tag{A-F.1-3} $$

=== p233U4
$$ M_{p} = Z_{x} \cdot F_{y} \cdot (10^{-3}) = 1\,729 \cdot 235 \cdot (10^{-3}) = 406{,}3\text{ kNm} $$

=== p233U5
$$ M_{r} = R_{e} \cdot F_{yf} \cdot S_{x} \cdot (10^{-3}) = 1 \cdot 235 \cdot 1530 \cdot (10^{-3}) = 359{,}5\text{ kNm} $$

=== p233U6
$$ M_{n} = 406{,}3 - (406{,}3 - 359{,}5)\left(\dfrac{138{,}7 - 108{,}7}{165{,}97 - 108{,}7}\right) \cong 381{,}8 \text{ kNm} $$

=== p233U7
{{IMG}}

*Descripción de la figura:* viga secundaria unida al alma de la viga VE5, con una riostra inclinada desde la viga secundaria hasta el ala inferior de VE5.

=== p233U8
$$ L_{p} = \dfrac{788 \cdot r_{y}}{\sqrt{F_{y}}} = \dfrac{788 \cdot 4{,}02}{\sqrt{235}} = 207\text{ cm} < L_{b} = 420\text{ cm} \qquad \text{(F.1-4) *} $$

=== p233U9
$$ L_{r} = r_{y} \cdot \lambda_{r} = \dfrac{r_{y} \cdot X_{1}}{F_{L}}\sqrt{1 + \sqrt{1 + X_{2} \cdot F_{L}^{2}}} $$

=== p234U1
$$ X_{1} = \dfrac{\pi}{S_{x}}\sqrt{\dfrac{E \cdot G \cdot J \cdot A}{2}} $$

=== p234U2
$$ J = \dfrac{1}{3} \cdot \sum l_{1} \cdot t_{1}^{3} = \dfrac{1}{3} \cdot (2 \cdot 19 \cdot 0{,}952^{3} + 66 \cdot 0{,}476^{3}) = 13{,}29\text{ cm}^{4} $$

=== p234U3
$$ X_{1} = \dfrac{\pi}{1530}\sqrt{\dfrac{200\,000 \cdot 78\,000 \cdot 13{,}29 \cdot 67{,}60}{2}} \cong 5436 \text{ MPa} $$

=== p234U4
$$ X_{2} = 4 \cdot \dfrac{C_{w}}{I_{y}} \cdot \left(\dfrac{S_{x}}{G \cdot J}\right)^{2} = $$

=== p234U5
$$ C_{w} = \dfrac{I_{y}}{4} \cdot h_{m}^{2} = \dfrac{1\,089 \cdot (66 + 0{,}952)^{2}}{4} = 1\,220\,380\text{ cm}^{6} $$

=== p234U6
$$ X_{2} = 4 \cdot \dfrac{1\,220\,380}{1\,089} \cdot \left(\dfrac{1\,530}{78\,000 \cdot 13{,}29}\right)^{2} = 0{,}0098 \text{ (MPa)}^{-2} $$

=== p234U7
$$ L_{r} = \dfrac{4{,}02 \cdot 5\,436}{121}\sqrt{1 + \sqrt{1 + 0{,}0098 \cdot 121^{2}}} \cong 652\text{ cm} > L_{b} = 420\text{ cm} $$

=== p234U8
$$ M_{n} = C_{b} \cdot \left[M_{p} - (M_{p} - M_{r})\left(\dfrac{L - L_{p}}{L_{r} - L_{p}}\right)\right] \tag{A-F.1-3} $$

=== p234U9
$$ M_{p} = Z_{x} \cdot F_{y} \cdot (10^{-3}) = 1729 \cdot 235 \cdot (10^{-3}) = 406{,}3\text{ kNm} $$

=== p234U10
{{IMG}}

*Descripción de la figura:* diagrama de momentos en la longitud no arriostrada de 420 cm: 302,55 en el extremo izquierdo; 220, 155 y 103 en los cuartos de la longitud, y 67,64 en el extremo derecho (kN.m).

=== p234U11
$$ C_{b} = \dfrac{12{,}5 \cdot M_{max}}{2{,}5 \cdot M_{max} + 3 \cdot M_{A} + 4 \cdot M_{B} + 3 \cdot M_{C}} = \dfrac{12{,}5 \cdot 302{,}55}{2{,}5 \cdot 302{,}55 + 3 \cdot 103 + 4 \cdot 155 + 3 \cdot 220} \cong 1{,}61 $$

=== p235U1
$$ M_{n} = 1{,}61 \cdot \left[406{,}3 - (406{,}3 - 185{,}13)\left(\dfrac{420 - 207}{652 - 207}\right)\right] \cong 484\text{ Nm} > M_{p} = 406{,}3\text{ MPa} $$

*Nota de transcripción:* las unidades «Nm» y «MPa» son del original [sic], aquí y en los renglones siguientes; corresponde kN.m.

=== p235U2
$$ \dfrac{1375}{\sqrt{F_{yw}}} = \dfrac{1375}{\sqrt{235}} = 89{,}70 < \dfrac{h}{t_{w}} = \dfrac{66}{0{,}476} = 138{,}7 < 260 $$

=== p235U3
$$ V_{n} = \dfrac{90\,400 \cdot A_{w}}{\left(\dfrac{h}{t_{w}}\right)^{2}} = \dfrac{90\,400 \cdot (66 \cdot 0{,}476)}{\left(\dfrac{66}{0{,}476}\right)^{2}} \cong 147{,}7\text{ kN} \qquad \text{(F.2-3)*} $$

=== p235U4
$$ \lambda_{r} = \dfrac{286}{\sqrt{\dfrac{F_{y}}{k_{c}}}} = \dfrac{286}{\sqrt{\dfrac{235}{0{,}35}}} = 11{,}04 $$

=== p236U1
$$ \lambda_{x} = \dfrac{k_{x} \cdot L}{r_{x}} = \dfrac{1 \cdot 840}{27{,}72} = 30{,}30 $$

=== p236U2
$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot \dfrac{k_{x} \cdot L_{x}}{r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{30{,}30}{\pi} \cdot \sqrt{\dfrac{235}{200\,000}} = 0{,}33 < 1{,}5 \tag{E.2-4} $$

=== p236U3
$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \tag{E.2-2} $$

$$ F_{cr} = \left(0{,}658^{0{,}33^{2}}\right) \cdot 235 = 224{,}5 \text{ MPa} $$

=== p236U4
$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{4{,}143\text{ kN}}{1290} \cong 0{,}004 \le 0{,}2 $$

=== p236U5
$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \left(\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}}\right) \le 1{,}0 $$

=== p236U6
$$ \dfrac{4{,}143}{2 \cdot 1290} + \dfrac{302{,}55}{343{,}53} \cong 0{,}88 \le 1{,}0 \qquad \textbf{VERIFICA} $$
