=== p113U1
Momento Requerido **M_u = 3410 kNm**  
Corte Requerido **V_u = 808 kN**

=== p113U2
{{IMG}}

*Descripción de la figura:* viga simplemente apoyada de 1400 cm con carga uniforme $q_u$ y dos cargas concentradas $P_u$ a 500 cm de cada apoyo (400 cm entre sí). Momentos: 3290 kNm bajo las cargas y 3410 kNm en el centro. Corte: 808 kN en el apoyo, 508 kN a la izquierda de la carga y 120 kN a la derecha. Dimensiones en cm.

=== p114U1
{{IMG}}

*Descripción de la figura:* sección doble Te armada: alas de $b_f$ = 40 y $t_f$ = 1,905, alma de $h_w$ = 180 y $t_w$ = 0,794. Dimensiones en cm.

=== p114U2
$$ \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} = \dfrac{40/2}{1{,}905} = 10{,}5 < 11{,}09 = \lambda_{p} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} \;\Rightarrow\; \text{ala compacta} $$

=== p114U3
$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 > 166{,}34 = \lambda_{r} = \dfrac{2550}{\sqrt{F_{y}}} = \dfrac{2550}{\sqrt{235}} \;\Rightarrow\; \text{alma esbelta} $$

=== p114U4
$$ \text{Para } a/h \le 1{,}5 \qquad \dfrac{h}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 < 342{,}5 = 5250 \times \sqrt{\dfrac{1}{235}} = 5.250 \cdot \sqrt{\dfrac{1}{F_{yf}}} \qquad \text{VERIFICA} $$

=== p114U5
$$ \text{Para } a/h > 1{,}5 \qquad \dfrac{h}{t_{w}} = 226{,}7 < 335 = \dfrac{96.000}{\sqrt{235(235 + 114)}} = \dfrac{96.000}{\sqrt{F_{yf}(F_{yf} + 114)}} \qquad \text{VERIFICA} $$

=== p114U6
Como se emplearán rigidizadores transversales no corresponde $h/t_{w} \le 260$.

=== p115U1
$$ R_{pg} = 1 - \dfrac{a_{w}}{1200 + 300a_{w}}\left(\dfrac{h_{c}}{t_{w}} - 2.550\sqrt{\dfrac{1}{F_{crf}}}\right) \le 1{,}0 \qquad \text{Ec. (F.5-6)*} $$

=== p115U2
$$ a_{w} = \dfrac{h_{c}t_{w}}{b_{fc}t_{fc}} = \dfrac{180 \times 0{,}794}{40 \times 1{,}905} = 1{,}876 < 10 $$

=== p115U3
$$ r_{t} = \dfrac{b_{fc}}{\sqrt{12\left(\dfrac{h_{o}}{d} + \dfrac{a_{w}}{6}\dfrac{h^{2}}{h_{o}d}\right)}} = \dfrac{40}{\sqrt{12\left(\dfrac{181{,}905}{183{,}81} + \dfrac{1{,}876}{6} \times \dfrac{180^{2}}{181{,}905 \times 183{,}81}\right)}} = 10{,}154 \text{ cm} \qquad \text{Ec. (F.4-10)} $$

=== p115U4
$$ L_{p} = 492\,r_{t} \cdot \sqrt{\dfrac{1}{F_{yf}}} = 492 \times 10{,}154 \times \sqrt{\dfrac{1}{235}} = 325{,}9 \text{ cm} \qquad \text{Ec. (F.5-5a)} $$

=== p115U5
$$ L_{r} = 1.405\,r_{t} \cdot \sqrt{\dfrac{1}{F_{yf} - F_{r}}} = 1.405 \times 10{,}154 \times \sqrt{\dfrac{1}{235 - 114}} = 1.297{,}1 \text{ cm} \qquad \text{Ec. (F.5-5a)*} $$

=== p115U6
$$ C_{b} = \dfrac{12{,}5M_{max}}{2{,}5M_{max} + 3M_{A} + 4M_{b} + 3M_{C}} $$

=== p115U7
{{IMG}}

*Descripción de la figura:* diagrama de momentos del tramo extremo: 963,1, 1832,5 y 2608,1 en los cuartos y 3290 en el extremo (kNm).

=== p115U8
$$ C_{b} = \dfrac{12{,}5 \times 3290}{2{,}5 \times 3290 + 3 \times 963{,}1 + 4 \times 1832{,}5 + 3 \times 2608{,}1} = 1{,}57 $$

=== p116U1
$$ F_{cr} = C_{b}\left[F_{yf} - (F_{yf} - F_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \le F_{yf} \qquad \text{Ec. (F.5-3)} $$

=== p116U2
$$ F_{cr} = 1{,}57 \times \left[235 - (235 - 114)\left(\dfrac{500 - 325{,}9}{1297{,}1 - 325{,}9}\right)\right] = 334{,}9\text{ MPa } > 235\text{ MPa} $$

=== p116U3
Luego resulta la tensión crítica del ala para Pandeo Lateral-torsional $F_{crf}$ = 235 MPa = $F_{yf}$

=== p116U4
$$ R_{pg} = 1 - \dfrac{1{,}876}{1200 + 300 \times 1{,}876}\left(\dfrac{180}{0{,}794} - 2.550\sqrt{\dfrac{1}{235}}\right) = 0{,}936 < 1{,}0 \;\Rightarrow\; R_{pg} = 0{,}936 \qquad \text{Ec. (F.5-6)*} $$

=== p116U5
$$ F_{cr} = C_{b}\left[F_{yf} - (F_{yf} - F_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \le F_{yf} \qquad \text{Ec. (F.5-3)} $$

=== p116U6
$$ F_{cr} = 1 \times \left[235 - (235 - 114)\left(\dfrac{400 - 325{,}9}{1297{,}1 - 325{,}9}\right)\right] = 225{,}8\text{ MPa } < 235\text{ MPa} $$

=== p116U7
Luego resulta la tensión crítica del ala para Pandeo Lateral-torsional $F_{crf}$ = 225,8 MPa < $F_{yf}$

=== p116U8
$$ R_{pg} = 1 - \dfrac{1{,}876}{1200 + 300 \times 1{,}876}\left(\dfrac{180}{0{,}794} - 2.550\sqrt{\dfrac{1}{225{,}8}}\right) = 0{,}94 < 1{,}0 \;\Rightarrow\; R_{pg} = 0{,}94 \qquad \text{Ec. (F.5-6)*} $$

=== p117U1
$$ \text{Se verifica} \quad (a/h_{w}) = 0{,}56 < 3 \quad \text{o} \quad \dfrac{a}{h_{w}} = \dfrac{100}{180} = 0{,}56 < \left[\dfrac{260}{(h_{w}/t_{w})}\right]^{2} = \left[\dfrac{260}{(180/0{,}794)}\right]^{2} = 1{,}31 $$

=== p117U2
$$ \text{Se calcula} \quad k_{v} = 5 + \dfrac{5}{(a/h_{w})^{2}} = 5 + \dfrac{5}{(100/180)^{2}} = 21{,}2 \qquad \text{Ec. (G.2-6)} $$

=== p117U3
$$ \dfrac{h_{w}}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 > 184{,}12 = 613\sqrt{k_{v}/F_{yw}} = 613\sqrt{21{,}2/235} $$

=== p117U4
$$ \text{resulta} \quad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} = \dfrac{302.000 \times 21{,}2}{(180/0{,}794)^{2} \times 235} = 0{,}53 \qquad \text{Ec. (G.2-5)*} $$

=== p117U5
$$ \text{Se verifica} \quad (a/h_{w}) = 1{,}11 < 3 \quad \text{o} \quad \dfrac{a}{h_{w}} = \dfrac{200}{180} = 1{,}111 < \left[\dfrac{260}{(h_{w}/t_{w})}\right]^{2} = \left[\dfrac{260}{(180/0{,}794)}\right]^{2} = 1{,}31 $$

=== p118U1
$$ \text{Se calcula} \quad k_{v} = 5 + \dfrac{5}{(a/h_{w})^{2}} = 5 + \dfrac{5}{(200/180)^{2}} = 9{,}05 \qquad \text{Ec. (G.2-6)} $$

=== p118U2
$$ \dfrac{h_{w}}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 > 120{,}3 = 613\sqrt{k_{v}/F_{yw}} = 613\sqrt{9{,}05/235} $$

=== p118U3
$$ \text{resulta} \quad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} = \dfrac{302.000 \times 9{,}05}{(180/0{,}794)^{2} \times 235} = 0{,}226 \qquad \text{Ec. (G.2-5)*} $$

=== p118U4
$$ \text{Para } \dfrac{h}{t_{w}} > 492\sqrt{\dfrac{k_{v}}{F_{yw}}} \qquad \dfrac{180}{0{,}794} = 226{,}7 > 96{,}55 = 492\sqrt{\dfrac{k_{v}}{F_{yw}}} = 492\sqrt{\dfrac{9{,}05}{235}} $$

=== p118U5
$$ V_{n} = 0{,}6 \cdot A_{w} \cdot F_{yw} \cdot \left(C_{v} + \dfrac{1 - C_{v}}{1{,}15\sqrt{1 + (a/h)^{2}}}\right) \cdot (10^{-1}) \qquad \text{Ec. (G.3-2)*} $$

=== p118U6
$$ V_{n} = 0{,}6 \times 180 \times 0{,}794 \times 235 \cdot \left(0{,}226 + \dfrac{1 - 0{,}226}{1{,}15\sqrt{1 + (200/180)^{2}}}\right) \cdot (10^{-1}) = 1362{,}7\text{ kN} $$

=== p118U7
$$ \text{Se verifica} \quad (a/h_{w}) = 2{,}222 < 3 \quad \text{o} \quad \dfrac{a}{h_{w}} = \dfrac{400}{180} = 2{,}222 > \left[\dfrac{260}{(h_{w}/t_{w})}\right]^{2} = \left[\dfrac{260}{(180/0{,}794)}\right]^{2} = 1{,}31 $$

=== p118U8
Se determinan los valores límites de la relación $h/t_{w}$ para calcular el Coeficiente $C_{v}$:

=== p118U9
$$ \dfrac{h_{w}}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 > 89{,}4 = 613\sqrt{k_{v}/F_{yw}} = 613\sqrt{5/235} $$

=== p119U1
$$ \text{resulta} \quad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} = \dfrac{302.000 \times 5}{(180/0{,}794)^{2} \times 235} = 0{,}125 \qquad \text{Ec. (G.2-5)*} $$

=== p119U2
$$ V_{n} = 0{,}6 \cdot A_{w} \cdot F_{yw} \cdot C_{v} \cdot (10^{-1}) \qquad \text{Ec. (G.2-1)} $$

=== p119U3
{{IMG}}

*Descripción de la figura:* distribución de rigidizadores entre el apoyo y la carga $P_u$ (500 cm): rigidizador de apoyo R1 y rigidizadores interiores R2 a 100 cm, 300 cm y 500 cm del apoyo; panel 1 de 100 cm y paneles 2 y 3 de 200 cm. Dimensiones en cm.

=== p120U1
{{IMG}}

*Descripción de la figura:* rigidizadores de apoyo a ambos lados del alma, de 15,24 cm de ancho y 1,59 cm de espesor; el ancho colaborante de alma es 12 $t_w$ = 9,528 cm.

=== p120U2
$$ h_{st} + t_{w}/2 = 15{,}24 + 0{,}794/2 = 15{,}64 \text{ cm} > (b_{f}/3) = (40/3) = 13{,}33 $$

=== p120U3
$$ \dfrac{15{,}24}{1{,}59} = 9{,}6 < 0{,}56\sqrt{\dfrac{E}{F_{y}}} = \dfrac{250}{\sqrt{235}} = 16{,}3 $$

=== p120U4
$$ I_{stx} = \dfrac{1{,}59 \times (15{,}24 \times 2 + 0{,}794)^{3}}{12} = 4052{,}9\text{ cm}^{4} $$

=== p121U1
$$ r_{st} = \sqrt{\dfrac{I_{stx}}{A_{st}}} = \sqrt{\dfrac{4052{,}9}{56{,}03}} = 8{,}50\text{ cm} $$

=== p121U2
$$ \lambda_{c} = \dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}}\left(\dfrac{k \cdot h}{r}\right) = \dfrac{1}{\pi}\sqrt{\dfrac{235}{200000}}\left(\dfrac{0{,}75 \times 180}{8{,}50}\right) = 0{,}173 < 1{,}5 $$

=== p121U3
$$ F_{cr} = (0{,}658^{\lambda_{c}^{2}}) \cdot F_{y} = (0{,}658)^{0{,}173^{2}} \times 235 = 232{,}1\text{ MPa} $$

=== p121U4
{{IMG}}

*Descripción de la figura:* rigidizador interior de 12,7 cm de ancho y 1,27 cm de espesor, de un solo lado del alma.

=== p121U5
$$ I_{st} \ge a \cdot t_{w}^{3} \cdot j \qquad \text{Ec. (G.2-7)} $$

=== p121U6
$$ j = \dfrac{2{,}5}{\left(a/h\right)^{2}} - 2 = \dfrac{2{,}5}{\left(100/180\right)^{2}} - 2 = 6{,}1 > 0{,}5 \;\Rightarrow\; j = 6{,}1 \qquad \text{Ec. (G.2-8)} $$

=== p121U7
$$ I_{st} \ge 100 \times (0{,}794)^{3} \times 6{,}1 = 305{,}35\text{ cm}^{4} \qquad I_{st} = (h_{st}^{3} \cdot t_{st})/3 $$

=== p121U8
$$ \text{fijando } t_{st} = 1{,}27 \text{ cm} \;\Rightarrow\; h_{st} = \sqrt[3]{\dfrac{3 \cdot I_{st}}{t_{st}}} = \sqrt[3]{\dfrac{3 \times 305{,}35}{1{,}27}} = 9 \text{ cm} $$

=== p122U1
$$ \dfrac{h_{st}}{t_{st}} = \dfrac{12{,}7}{1{,}27} = 10 < \dfrac{250}{\sqrt{235}} = 16{,}30 \qquad \text{Ec. (G.3-3)*} $$

=== p122U2
$$ I_{st} \ge I_{st1} + (I_{st2} - I_{st1})\left[\dfrac{V_{u} - V_{d1}}{V_{d2} - V_{d1}}\right] \qquad \text{Ec. (G.3-4)} $$

=== p122U3
$$ I_{st2} = \dfrac{h^{4}\rho_{st}^{1{,}3}}{40}\left(\dfrac{F_{yw}}{E}\right)^{1{,}5} = \dfrac{180^{4} \times 1^{1{,}3}}{40}\left(\dfrac{235}{200000}\right)^{1{,}5} = 1057{,}03 \text{ cm}^{4} \qquad \text{Ec. (G.3-5)} $$

=== p122U4
$$ I_{st} \ge 305{,}35 + (1057{,}03 - 305{,}35)\left[\dfrac{808 - 409{,}9}{1226{,}4 - 409{,}9}\right] = 671{,}85\text{ cm}^{4} $$

=== p122U5
$$ R_{n} = 35{,}8\,t_{w}^{2} \cdot \left[1 + 3 \cdot \left(\dfrac{N}{d}\right) \cdot \left(\dfrac{t_{w}}{t_{f}}\right)^{1{,}5}\right] \cdot \sqrt{\dfrac{F_{yw} \cdot t_{f}}{t_{w}}} \qquad \text{Ec. (J.10-4)*} $$

=== p122U6
$$ R_{n} = 35{,}8 \times 0{,}794^{2} \times \left[1 + 3 \times \left(\dfrac{12}{183{,}81}\right) \times \left(\dfrac{0{,}794}{1{,}905}\right)^{1{,}5}\right] \times \sqrt{\dfrac{235 \times 1{,}905}{0{,}794}} = 564{,}2\text{ kN} $$

=== p123U1
$$ F = \dfrac{V_{u}}{I_{x}} \cdot A_{f} \cdot \left(\dfrac{h}{2} + \dfrac{t_{f}}{2}\right) = \dfrac{808}{1.646.637} \times (40 \times 1{,}905) \times \left(90 + \dfrac{1{,}905}{2}\right) = 3{,}40 \text{ kN/cm} $$

=== p123U2
$$ \text{Espesor de la garganta} \quad e_{g} = \dfrac{d}{\sqrt{2}} \qquad d = \text{lado de la soldadura} \qquad e_{g} = \text{espesor de garganta} $$

=== p123U3
$$ f_{s} = \dfrac{F}{e_{g}} \cdot 10 = \dfrac{3{,}40}{d/\sqrt{2}} \times 10 = \dfrac{48{,}1}{d} \text{ MPa/cm} $$

=== p123U4
$$ F_{s} = \phi \cdot 0{,}6 \cdot F_{EXX} = 0{,}60 \times 0{,}6 \times 480 = 172{,}8 \text{ MPa por cada filete} $$

=== p123U5
$$ f_{s} = 2 \cdot F_{s} \;\Rightarrow\; \dfrac{48{,}1}{d} \text{ MPa/cm} = 2 \times 172{,}8 \text{ MPa} $$

=== p123U6
$$ d = 0{,}14 \text{ cm} = 1{,}4 \text{ mm} \;\Rightarrow\; \text{Se adopta } d = 4 \text{ mm} $$
