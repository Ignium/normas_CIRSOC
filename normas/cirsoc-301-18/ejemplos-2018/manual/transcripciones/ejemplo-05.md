=== p029U1
{{IMG}}

*Descripción de la figura:* viga AB simplemente apoyada de 16 m con carga uniforme $q_u$ y el empalme E a 4 m de A y 12 m de B. Diagramas de corte V (lineal) y de momento M (parabólico) y sección del empalme con cubrejuntas de ala y de alma.

=== p030U1
{{IMG}}

*Descripción de la figura:* perfil IPE 500: $d$ = 500 mm, $b_f$ = 200 mm, $t_f$ = 16 mm, $t_w$ = 10,2 mm.

=== p030U2
$$ I_{f} = 2 \cdot \left[b \cdot t_{f} . \left(\dfrac{d}{2} - \dfrac{t_{f}}{2}\right)^{2} + \dfrac{b \cdot t_{f}^{3}}{12}\right] = 2 \times \left[20 \times 1{,}6 \times \left(\dfrac{50}{2} - \dfrac{1{,}6}{2}\right)^{2} + \dfrac{20 \times 1{,}6^{3}}{12}\right] = 37495 \text{ cm}^{4} $$

=== p030U3
$$ M_{f} = 249{,}6 \times \dfrac{37495}{48200} = 194{,}17 \text{ kN.m} $$

=== p030U4
$$ M_{w} = 249{,}6 \times \dfrac{10705}{48200} = 55{,}43 \text{ kN.m} $$

=== p031U1
{{IMG}}

*Descripción de la figura:* sección del empalme: cubrejuntas de ala de ancho $b^c_f$ y espesor $t^c_f$, y dos cubrejuntas de alma de altura $h^c_w$ y espesor $t^c_w$.

=== p031U2
$$ N_{f} = \dfrac{M_{f}}{d} $$

=== p031U3
$$ N_{f} = \dfrac{194{,}17}{0{,}50} = 388{,}3 \text{ kN} $$

=== p031U4
$$ A_{g} = \dfrac{N_{f} \cdot 10}{\phi_{t} \cdot F_{y}} \qquad \text{de Ec. (D.2-1)} $$

=== p031U5
$$ A_{g} = \dfrac{388{,}3 \times 10}{0{,}9 \times 235} = 18{,}36 \text{ cm}^{2} $$

=== p031U6
$$ A_{e} = \dfrac{N_{f} \cdot 10}{\phi_{t} \cdot F_{u}} \qquad \text{de Ec. (D.2-2)} $$

=== p031U7
$$ A_{e} = \dfrac{388{,}3 \times 10}{0{,}75 \times 370} = 13{,}99 \text{ cm}^{2} \tag{Ej. 5-1} $$

=== p032U1
$$ \phi \cdot R_{n} = \phi [(0{,}6F_{u}A_{nv} + U_{bs}F_{u}A_{nt})(10^{-1}) \le (0{,}6F_{y}A_{gv} + U_{bs}F_{u}A_{nt})(10^{-1})] \qquad \text{Ec. (J.4-5)} $$

=== p032U2
$$ \left[(0{,}6 \times 370 \times 30{,}48 + 1{,}0 \times 370 \times 5{,}08)(10^{-1}) = 864{,}6 \text{ kN}\right] $$

$$ \left[(0{,}6 \times 235 \times 48{,}26 + 1{,}0 \times 370 \times 5{,}08)(10^{-1}) = 868{,}4 \text{ kN} > 864{,}6 \text{ kN}\right] $$

=== p032U3
$$ \text{Luego } \phi R_{n} = 0{,}75 \times 864{,}6 \text{ kN} = 648{,}5 \text{ kN } > N_{f} = 388{,}3 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

=== p032U4
{{IMG}}

*Descripción de la figura:* cubrejunta de ala de ancho $b^c_f$ = 160 mm sobre el ala de $b_f$ = 200 mm, con dos filas de cuatro bulones a cada lado del eje del empalme: 40, 50, 50, 50 y 40 mm en la dirección de la fuerza (230 mm en total) y 30 mm del borde del cubrejunta a cada fila, con 50 mm de cada fila al eje.

=== p033U1
$$ R_{d} = 2 \cdot R_{d1} + 6 \cdot R_{d2} = 2 \times 49{,}8 + 6 \times 49{,}8 = 398{,}4 \text{ kN } > N_{f} = 388{,}3 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

=== p034U1
$$ \dfrac{I_{w}}{I_{f}} = \dfrac{I_{w}^{c}}{I_{f}^{c}} $$

=== p034U2
$$ I_{w}^{c} = \dfrac{I_{w}}{I_{f}} \cdot I_{f}^{c} = \dfrac{10705}{37495} \times 26706{,}7 \cong 7625 \text{ cm}^{4} $$

=== p034U3
$$ h_{w}^{c} = \sqrt[3]{\dfrac{I_{w}^{c} \cdot 12}{2 \cdot t_{w}^{c}}} = \sqrt[3]{\dfrac{7625 \times 12}{2 \times 0{,}795}} \cong 38{,}61 \text{ cm} $$

=== p034U4
{{IMG}}

*Descripción de la figura:* cubrejunta de alma de 390 mm de alto con cuatro bulones a cada lado del eje del empalme, en dos filas y dos columnas: 50 mm al borde superior, 290 mm entre filas (145 + 145 respecto del centro de gravedad CG) y 50 mm al borde inferior; 40, 180 y 40 mm en horizontal (260 mm), con las columnas a 90 mm del CG.

=== p034U5
$$ P_{Vi} = \dfrac{V_{Eu}}{n_{b}} = \dfrac{41{,}6}{4} = 10{,}4 \text{ kN} $$

=== p035U1
$$ e_{i} = e_{imax} = \sqrt{9^{2} + 14{,}5^{2}} \cong 17{,}07 $$

=== p035U2
$$ P_{Mi} = \dfrac{M_{w} \cdot e_{imax}}{\sum e_{i}^{2}} = \dfrac{60{,}84 \times 17{,}07 \times 100}{4 \times 17{,}07^{2}} = 89{,}6 \text{ kN} $$

=== p035U3
$$ P_{R} = \sqrt{P_{Vi}^{2} + P_{Mi} \text{ [sic]} + 2 \cdot P_{Vi} \cdot P_{Mi} \cdot \cos(\alpha)} = \sqrt{10{,}4^{2} + 89{,}6^{2} + 2 \times 10{,}4 \times 89{,}6 \times \cos(58{,}17)} = 95{,}5 \text{ kN} $$

*Nota de transcripción:* en la primera raíz el original omite el cuadrado de $P_{Mi}$; la cuenta lo tiene.

=== p036U1
{{IMG}}

*Descripción de la figura:* cubrejuntas de alma con ocho bulones: columnas a 18 cm entre sí y 8 cm entre los grupos de cada lado del empalme. La sección crítica pasa por la columna de bulones más cercana al empalme. Corte: 39 cm de altura; 4 cm al borde, agujero de 2 cm, 27 cm, agujero de 2 cm y 4 cm.

=== p036U2
$$ \dfrac{0{,}08E}{F_{y}} = \dfrac{16000}{235} = 68{,}08 < \dfrac{L_{b}d}{t^{2}} = \dfrac{8 \times 39}{0{,}795^{2}} = 493{,}7 < 1617 = \dfrac{380000}{235} = \dfrac{1{,}9E}{F_{y}} $$

=== p036U3
$$ M_{n} = C_{b}\left[1{,}52 - 0{,}274 \cdot \left(\dfrac{L_{b}d}{t^{2}}\right)\dfrac{F_{y}}{E}\right]M_{y} \le M_{p} \le 1{,}5\,M_{y} \qquad \text{(F.11-2)*} $$

=== p036U4
$$ M_{n} = 1 \times \left[1{,}52 - 0{,}274 \times \left(\dfrac{8 \times 39}{t^{2}}\right)\dfrac{F_{y}}{E}\right] \times 39{,}3 = 53{,}5 \text{ kNm} < M_{p} = 58{,}96 \text{ kNm} = 1{,}5\,M_{y} = 58{,}96 \text{ kNm} $$

=== p036U5
La máxima tensión de corte es para cada cubrejunta

$$ f_{uv} = 1{,}5 \cdot \dfrac{V_{u1} \cdot 10}{h_{w}^{c} \cdot t_{w}^{c}} = 1{,}5 \cdot \dfrac{(41{,}60/2) \times 10}{39 \times 0{,}795} = 10{,}06 \text{ MPa} $$
