=== p093U1
{{IMG}}

*Descripción de la figura:* planta de un entrepiso de 1200 cm × 2000 cm (500 + 1000 + 500 cm) con un vacío central de 1000 cm. Las vigas V1, de 500 cm, están cada 200 cm y apoyan en V2; las V2, de 1200 cm, limitan el vacío y apoyan en las V3, longitudinales, de 2000 cm. Muros con contrafuertes en los extremos. Acero F 24, $F_y$ = 235 MPa. Dimensiones en cm.

=== p093U2
{{IMG}}

*Descripción de la figura:* viga V1 simplemente apoyada de 500 cm con carga uniforme $q_u$ = 12 kN/m; diagramas de momento M y de corte V.

=== p094U1
Las solicitaciones requeridas de Momento y Corte son:

Momento Requerido **M_u = 37,5 kNm**  
Corte Requerido **V_{ux} = 30 kN**

Se dimensionará por flexión y se verificará a corte. Aplicamos Capítulo F y Capítulo G.

**FLEXIÓN**

Estados Límites Últimos a verificar en general:

- (1) Plastificación
- (2) Pandeo Local del Ala (F.L.B.)
- (3) Pandeo Local del Alma (W.L.B.)
- (4) Pandeo Lateral Torsional (L.T.B.)

Se plantean dos casos:

**Caso I – A:** El entrepiso es rígido en su plano y provee arriostramiento lateral contínuo; por lo tanto el Estado Límite de Pandeo Lateral torsional no es aplicable.

Se elije para la viga un perfil laminado doble te normal (IPN). Se supone sección compacta por lo que se aplican Sección F.1(1) y Sección F.2.

**I-A-1) Estado Límite de Plastificación (Sección F.2.1)**

M_n = M_p = Z_x. F_y. (10^{-3}) ≤ 1,5 M_y = 1,5 S_x. F_y. (10^{-3}) Ec. (F.2-1)

Para dimensionar se plantea M_{diseño} = M_d = M_u

Resistencia de Diseño ⇒ M_d = φ M_n = φ. Z_x. F_y. (10^{-3}) = M_u de donde

$$ Z_{x\,nec} = \dfrac{M_{u}}{\phi \cdot F_{y} \cdot 10^{-3}} = \dfrac{37{,}5 \times 10^{3}}{0{,}9 \times 235} = 177{,}3 \text{ cm}^{3} $$

Según IRAM-IAS U 500-511 de tabla de perfiles se elige IPN180, Z_x = 187 cm^3 > Z_{nec}

Se verifica Z_x = 187 < 241,5 = 1,5x161 = 1,5 S_x

**I-A-2) FLB – Pandeo local del ala**

Aplicando Tabla B-4.1b (\*) - caso 11. El espesor del ala es el espesor a la mitad de la distancia entre el borde libre y la cara correspondiente del alma (Sección B.4.1(a), último párrafo)

$$ \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} = \dfrac{82/2}{10{,}4} = 3{,}94 \qquad \lambda_{p} = 170\sqrt{\dfrac{1}{F_{y}}} = 170\sqrt{\dfrac{1}{235}} = 11{,}09 $$

λ_f < λ_p ⇒ ala compacta ⇒ M_n = M_p

=== p095U2
**I-A-3) WLB – Pandeo local del alma. (Sección A-F.1)**

Aplicando Tabla B-4.1(b) (\*) - caso 16

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{142}{6{,}9} = 20{,}6 \qquad \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}} = \dfrac{1680}{\sqrt{235}} = 109{,}6 $$

λ_w < λ_p ⇒ alma compacta ⇒ M_n = M_p

Por I-A-2 y I-A-3 vale el dimensionado realizado con I-A-1  
De Tabla IRAM-IAS U 500-511, para el IPN180:

A_g = 27,9 cm^2; Z_x = 187 cm^3  
I_x = 1450 cm^4; S_x = 161 cm^3  
I_y = 81,3 cm^4; S_y = 19,8 cm^3  
J = 7,89 cm^4; r_x = 7,2 cm  
C_w = 5924 cm^4; r_y = 1,71 cm

**CORTE**

V_d = φ_v V_n (Sección G.1) Ec. (G.1-1)

$$ (h/t_{w}) = (14{,}2/0{,}69) = 20{,}6 < 71{,}8 = 492\sqrt{5/235} = 492\sqrt{k_{v}/F_{yw}} \;\Rightarrow\; C_{v} = 1{,}0 \qquad \text{Ec. (G.2-3)*} $$

A_w = Area de alma (Sección G.2.1) = d. t_w

Luego ⇒ V_n = 0,6. F_{yw}. A_w (10^{-1}) = 0,6x235x18x0,69x(10^{-1}) = 175,1 kN Ec. (G.2-1)

La Resistencia de Diseño es

V_d = φ_v V_n = 0,9 x 175,1 kN = 157,6 kN > 30 kN = V_u VERIFICA

**FUERZAS CONCENTRADAS (Sección J.10)**

=== p095U4
{{IMG}}

*Descripción de la figura:* apoyo de la viga V1 en el alma de la viga armada V2, por medio de una unión al alma de V1 y con el ala superior de V1 a nivel con la de V2.

=== p096U1
$$ L_{p} = 709r_{y} \cdot \sqrt{\dfrac{1}{F_{yf}}} = 709 \times 1{,}71 \times \sqrt{\dfrac{1}{235}} = 79{,}1\text{ cm} \qquad \text{Ec. (F.2-5b)*} $$

=== p096U2
$$ X_{1} = \dfrac{\pi}{S_{x}}\sqrt{\dfrac{E \cdot G \cdot J \cdot A}{2}} = \dfrac{\pi}{161}\sqrt{\dfrac{200000 \times 77200 \times 7{,}89 \times 27{,}9}{2}} = 25.437 \text{ MPa} \qquad \text{Ec. (F.2-4c)} $$

=== p096U3
$$ L_{r} = \dfrac{1{,}28 \cdot r_{y} \cdot X_{1}}{F_{L}} = \dfrac{1{,}28 \times 1{,}71 \times 25.437}{166} = 335 \text{ cm } < L_{b} = 500 \text{ cm} \qquad \text{Ec. (F.2-6b)} $$

=== p096U4
$$ M_{cr} = \dfrac{(10^{-3}) \cdot 1{,}28 \cdot C_{b} \cdot S_{x} \cdot X_{1}}{L_{b}/r_{y}} \qquad \text{Ec. (F.2-4b)} $$

=== p096U6
$$ C_{b} = \dfrac{12{,}5 \cdot M_{max}}{2{,}5M_{max} + 3M_{A} + 4M_{B} + 3M_{C}} = \dfrac{12{,}5 \times 1}{2{,}5 \times 1 + 3 \times 0{,}75 + 4 \times 1 + 3 \times 0{,}75} = 1{,}14 \qquad \text{Ec. (F.1-1)} $$

=== p096U7
{{IMG}}

*Descripción de la figura:* diagrama de momentos parabólico: $M_A$ = 0,75, $M_{máx}$ = 1,0 y $M_C$ = 0,75.

=== p096U8
$$ M_{cr} = \dfrac{(10^{-3}) \times 1{,}28 \times 1{,}14 \times 161 \times 25.437}{500/1{,}71} = 20{,}43 \text{ kNm} < M_{p} $$

=== p097U1
$$ M_{n} = C_{b}\left[M_{p} - (M_{p} - M_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] = \dfrac{M_{U}}{\phi_{b}} = \dfrac{37{,}5}{0{,}9} = 41{,}67\text{ kNm} \qquad \text{Ec. (F.2-2)} $$

=== p097U2
{{IMG}}

*Descripción de la figura:* medio diagrama de momentos parabólico, desde el apoyo hasta la riostra del centro: 0,4375, 0,75 y 0,9375 en los cuartos del segmento y 1,0 en el extremo.

=== p097U3
$$ C_{b} = \dfrac{12{,}5 \times 1{,}00}{2{,}5 \times 1{,}00 + 3 \times 0{,}4375 + 4 \times 0{,}75 + 3 \times 0{,}9375} = 1{,}298 $$

=== p097U4
$$ M_{n} = 1{,}298\left[43{,}95 - (43{,}95 - 26{,}73)\left(\dfrac{250 - 79{,}1}{335 - 79{,}1}\right)\right] = 42{,}12\text{ kNm } > \dfrac{37{,}5}{0{,}9} = 41{,}67\text{ kNm} $$

=== p098U1
{{IMG}}

*Descripción de la figura:* viga V2 de 1200 cm simplemente apoyada con cinco cargas concentradas $P_u$ = 30 kN cada 200 cm y carga uniforme $g_u$ = 0,60 kN/m.

=== p098U2
$$ h = \sqrt[3]{\dfrac{3 \cdot M_{u} \cdot \lambda_{w}}{2 \cdot F_{y}}} = \sqrt[3]{\dfrac{3 \times 280{,}8 \times (10^{3}) \times 140}{2 \times 235}} = 63\text{ cm} $$

=== p098U3
$$ \text{Se adopta} \quad h_{w} = 62 \text{ cm} \;\Rightarrow\; t_{w} = \dfrac{h_{w}}{\lambda_{w}} = \dfrac{62 \text{ cm}}{140} = 0{,}44 \text{ cm} $$

=== p099U1
$$ \lambda_{pf} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} = 11{,}09 $$

=== p099U2
$$ \lambda_{rf} = 425\sqrt{\dfrac{k_{c}}{F_{L}}} = 425\sqrt{\dfrac{0{,}35}{235 - 114}} = 22{,}9 $$

=== p099U3
$$ k_{c} = \dfrac{4}{\sqrt{h/t_{w}}} = \dfrac{4}{\sqrt{65/0{,}47}} = 0{,}34 \;\Rightarrow\; 0{,}35 < k_{c} < 0{,}763 \;\Rightarrow\; \text{adoptamos } k_{c} = 0{,}35 $$

=== p099U5
$$ \text{Resulta} \quad \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} \;\Rightarrow\; t_{f} = \dfrac{20/2}{13} = 0{,}77 \text{ cm} \;\Rightarrow\; \text{Se adopta } t_{f} = 7{,}94 \text{ mm (5/16")} $$

=== p099U6
$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{65}{0{,}47} = 138 $$

=== p099U7
$$ \lambda_{pw} = \dfrac{1680}{\sqrt{F_{y}}} = \dfrac{1680}{\sqrt{235}} = 109{,}6 $$

=== p099U8
$$ \lambda_{rw} = \dfrac{2550}{\sqrt{F_{y}}} = \dfrac{2550}{\sqrt{235}} = 166{,}34 $$

=== p099U9
{{IMG}}

*Descripción de la figura:* sección doble Te armada de V2: alas de $b_f$ = 20 y $t_f$ = 0,794, alma de $h_w$ = 65 y $t_w$ = 0,47. Dimensiones en cm.

=== p100U2
$$ \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} = \dfrac{20/2}{0{,}794} = 12{,}60 \;\Rightarrow\; \lambda_{p} < \lambda_{f} < \lambda_{r} \quad \text{ala no compacta} $$

=== p100U3
$$ M_{n} = \left[R_{pc}M_{xc} - (R_{pc}M_{xc} - F_{L}S_{x}10^{-3})\left(\dfrac{\lambda - \lambda_{pf}}{\lambda_{rf} - \lambda_{pf}}\right)\right] \qquad \text{Ec. (F.4-12)} $$

=== p100U4
$$ F_{L} = F_{y} - F_{r} = 235 - 114 = 121\text{ MPa} $$

=== p100U5
$$ R_{pc} = \left[\dfrac{M_{p}}{M_{xc}} - \left(\dfrac{M_{p}}{M_{xc}} - 1\right)\left(\dfrac{\lambda - \lambda_{pw}}{\lambda_{rw} - \lambda_{pw}}\right)\right] \le \dfrac{M_{p}}{M_{xc}} \qquad \text{Ec. (F.4-9b)} $$

=== p100U6
$$ R_{pc} = \left[\dfrac{362{,}2}{318{,}5} - \left(\dfrac{362{,}2}{318{,}5} - 1\right)\left(\dfrac{138 - 109{,}6}{166{,}34 - 109{,}6}\right)\right] = 1{,}069 < 1{,}137 = \dfrac{M_{p}}{M_{xc}} \qquad \text{Ec. (F.4-9b)} $$

=== p100U7
$$ M_{n} = \left[1{,}069 \times 318{,}5 - (1{,}069 \times 318{,}5 - 121 \times 1355{,}5 \times 10^{-3})\left(\dfrac{12{,}60 - 11{,}09}{22{,}9 - 11{,}09}\right)\right] = 317{,}9\text{ kNm} $$

=== p100U8
$$ L_{p} = 492 \cdot r_{t} \cdot \sqrt{\dfrac{1}{F_{yf}}} \qquad \text{Ec. (F.4-7)*} $$

=== p100U9
$$ r_{t} = \dfrac{b_{fc}}{\sqrt{12\left(\dfrac{h_{o}}{d} + \dfrac{a_{w}}{6}\dfrac{h^{2}}{h_{o}d}\right)}} \qquad \text{Ec. (F.4-10)} $$

=== p101U1
$$ r_{t} = \dfrac{20}{\sqrt{12\left(\dfrac{65{,}794}{66{,}588} + \dfrac{1{,}924}{6} \times \dfrac{65^{2}}{65{,}794 \times 66{,}588}\right)}} = 5{,}06 $$

=== p101U2
$$ L_{p} = 492 \times 5{,}06 \times \sqrt{\dfrac{1}{235}} = 162{,}4\text{ cm} $$

=== p101U3
$$ L_{r} = 390.000\,r_{t}\dfrac{1}{F_{L}}\sqrt{\left(\dfrac{c\,J}{S_{xc}h_{o}}\right) + \sqrt{\left(\dfrac{c\,J}{S_{xc}h_{o}}\right)^{2} + 6{,}76\left(\dfrac{F_{L}}{E}\right)^{2}}} \qquad \text{Ec. (F.4-8)*} $$

=== p101U4
$$ L_{r} = 390000 \times 5{,}06 \times \dfrac{1}{121}\sqrt{\left(\dfrac{1 \times 26{,}77}{1355{,}5 \times 65{,}794}\right) + \sqrt{\left(\dfrac{1 \times 26{,}77}{1355{,}5 \times 65{,}794}\right)^{2} + 6{,}76\left(\dfrac{121}{200000}\right)^{2}}} = $$

=== p101U5
$$ M_{n} = C_{b} \cdot \left[R_{pc}M_{xc} - (R_{pc}M_{xc} - F_{L}S_{x}10^{-3})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \qquad \text{Ec. (F.4-2)} $$

=== p101U6
$$ M_{n} = 1{,}0 \times \left[1{,}069 \times 318{,}5 - (1{,}069 \times 318{,}5 - 121 \times 1355{,}5 \times 10^{-3})\left(\dfrac{200 - 162{,}4}{711{,}2 - 162{,}4}\right)\right] = 328{,}4\text{ kNm} $$

=== p102U1
**CORTE**

Según Sección G.1: V_d = φ_v V_n Ec. (G.1-1)

Según Sección G.2.1: V_n = 0,6. F_{yw}. A_w. C_v. (10)^{-1} Ec. (G.2-1)

$$ \text{Cuando} \quad (h/t_{w}) > 613\sqrt{k_{v}/F_{yw}} \qquad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} \qquad \text{Ec. (G.2-5)*} $$

$$ (65/0{,}47) = 138{,}3 > 613\sqrt{5/235} = 89{,}41 \qquad C_{v} = \dfrac{302.000 \times 5}{(138{,}3)^{2} \times 235} = 0{,}336 $$

V_n = 0,6x235x65x0,47x0,336x0,1 = 144,7 kN

La Resistencia de Diseño V_d = φ_v V_n = 0,9x144,7 kN = 130,3 kN > V_u = 78,6 kN VERIFICA

**CARGAS CONCENTRADAS (Sección J-10)**

No se verifica a cargas concentradas debido a la forma de apoyo de la viga V_2 en V_3.  
(Igual que V_1 en V_2) (Figura Ej.14-3)

**VERIFICACIÓN ESTADOS LÍMITES DE SERVICIO**

=== p102U4
{{IMG}}

*Descripción de la figura:* viga V2 de 1200 cm con las cargas de servicio: cinco cargas concentradas $P_n$ = 20 kN cada 200 cm y carga uniforme $g_n$ = 0,50 kN/m.

=== p103U1
$$ f_{máx} = \dfrac{M_{máxP} \cdot L^{2}}{9{,}81 \cdot E \cdot I_{x}} + \dfrac{5}{384} \cdot \dfrac{q \cdot L^{4}}{E \cdot I_{x}} = \dfrac{180 \times (1200)^{2} \times (10^{3})}{9{,}81 \times 200000 \times 45129} + \dfrac{5}{384} \cdot \dfrac{0{,}50 \times (10^{-1}) \times (1200)^{4}}{200.000 \times 45129} $$

=== p103U2
$$ f_{máx} = 3{,}08 \text{ cm} \approx \dfrac{L}{390} < \dfrac{L}{250} \text{ (de Tabla L.3-1)} \;\Rightarrow\; \text{VERIFICA} $$

=== p103U3
{{IMG}}

*Descripción de la figura:* viga V3 simplemente apoyada de 2000 cm. Arriba, cargas nominales: $g_1$ en toda la luz; $g_2$ y $L_1$ en los 500 cm de cada extremo; $P_2$ a 250 cm y $P_1$ a 500 cm de cada apoyo. Al medio, cargas mayoradas $q_{u1}$ (500 cm de cada extremo), $q_{u2}$ (tramo central), $P_{u1}$ y $P_{u2}$. Abajo, los diagramas, simétricos. Dimensiones en cm.

| Sección (desde el apoyo) | M (kNm) | V (kN) |
|---|---|---|
| Apoyo | 0 | 203 |
| 250 cm (carga $P_{u2}$) | 484,25 | 184,4 a la izquierda; 104,4 a la derecha |
| 500 cm (carga $P_{u1}$) | 722 | 85,8 a la izquierda; 7,2 a la derecha |
| 1000 cm (centro) | 740 | 0 |

=== p104U1
$$ \text{Seleccionamos } \lambda_{w} > \lambda_{rw} \text{ (alma esbelta) con } \lambda_{rw} = \dfrac{2550}{\sqrt{F_{y}}} = \dfrac{2550}{\sqrt{235}} = 166{,}34 $$

=== p104U2
$$ \text{Seleccionamos } \lambda_{w} = 180 \qquad h = \sqrt[3]{\dfrac{3 \cdot M_{u} \cdot \lambda_{w}}{2 \cdot F_{y}}} = \sqrt[3]{\dfrac{3 \times 740 \times (10^{3}) \times 180}{2 \times 235}} = 94{,}8 \text{ cm} $$

=== p104U3
$$ \text{Se adopta} \quad h_{w} = 95 \text{ cm} \;\Rightarrow\; t_{w} = \dfrac{h_{w}}{\lambda_{w}} = \dfrac{95 \text{ cm}}{180} = 0{,}53 \text{ cm} $$

=== p104U4
$$ \lambda_{pf} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} = 11{,}08 \;\Rightarrow\; t_{f\,min} = \dfrac{\dfrac{35}{2}}{11{,}08} = 1{,}579 $$

=== p104U5
$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{95}{0{,}476} = 199 < 260 \text{ (Sección F.13.2)} $$

=== p105U1
{{IMG}}

*Descripción de la figura:* sección doble Te armada de V3: alas de $b_f$ = 35 y $t_f$ = 1,588, alma de $h_w$ = 95 y $t_w$ = 0,476. Dimensiones en cm.

=== p105U2
$$ R_{pg} = 1 - \dfrac{a_{w}}{1200 + 300a_{w}}\left(\dfrac{h_{c}}{t_{w}} - 2.550\sqrt{\dfrac{1}{F_{crf}}}\right) \le 1{,}0 \qquad \text{Ec. (F.5-6)*} $$

=== p105U3
$$ a_{w} = \dfrac{h_{c}t_{w}}{b_{fc}t_{fc}} = \dfrac{95 \times 0{,}476}{35 \times 1{,}588} = 0{,}814 < 10 $$

=== p105U4
$$ r_{t} = \dfrac{b_{fc}}{\sqrt{12\left(\dfrac{h_{o}}{d} + \dfrac{a_{w}}{6}\dfrac{h^{2}}{h_{o}d}\right)}} = \dfrac{35}{\sqrt{12\left(\dfrac{96{,}588}{98{,}176} + \dfrac{0{,}814}{6} \times \dfrac{95^{2}}{96{,}588 \times 98{,}176}\right)}} = 9{,}58 \text{ cm} \qquad \text{Ec. (F.4-10)} $$

=== p106U1
$$ L_{p} = 492\,r_{t} \cdot \sqrt{\dfrac{1}{F_{yf}}} = 492 \times 9{,}58 \times \sqrt{\dfrac{1}{235}} = 307{,}4 \text{ cm} \qquad \text{Ec. (F.5-5a)} $$

=== p106U2
$$ L_{r} = 1.405\,r_{t} \cdot \sqrt{\dfrac{1}{F_{yf} - F_{r}}} = 1.405 \times 9{,}58 \times \sqrt{\dfrac{1}{235 - 114}} = 1.223{,}6 \text{ cm} \qquad \text{Ec. (F.5-5a)*} $$

=== p106U3
$$ F_{cr} = C_{b}\left[F_{yf} - (F_{yf} - F_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \le F_{yf} \qquad \text{Ec. (F.5-3)} $$

=== p106U4
$$ F_{cr} = 1 \times \left[235 - (235 - 114)\left(\dfrac{1000 - 307{,}4}{1223{,}6 - 307{,}4}\right)\right] = 143{,}5\text{ MPa } < 235\text{ MPa} $$

=== p106U5
Luego resulta la tensión crítica del ala para Pandeo Lateral-torsional $F_{crf}$ = 143,5 MPa < $F_{yf}$

=== p106U6
$$ R_{pg} = 1 - \dfrac{0{,}814}{1200 + 300 \times 0{,}814}\left(\dfrac{95}{0{,}476} - 2.550\sqrt{\dfrac{1}{143{,}5}}\right) = 1{,}007 > 1{,}0 \;\Rightarrow\; R_{pg} = 1{,}0 \qquad \text{Ec. (F.5-6)*} $$

=== p107U1
$$ \text{Cuando} \quad (h/t_{w}) > 613\sqrt{k_{v}/F_{yw}} \qquad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} \qquad \text{Ec. (G.2-5)*} $$

=== p107U2
$$ (95/0{,}476) = 199{,}5 > 613\sqrt{5/235} = 89{,}41 \qquad C_{v} = \dfrac{302.000 \times 5}{(199{,}5)^{2} \times 235} = 0{,}161 $$

=== p107U3
$$ V_{nec} = \dfrac{V_{u}}{\phi_{v}} = \dfrac{203}{0{,}9} = 225{,}6 \text{ kN} \qquad \text{Se hace } V_{n} = 225{,}6 \text{ kN} = 0{,}6 \cdot F_{yw} \cdot A_{w} \cdot C_{v} \cdot (10)^{-1} \tag{Ej. 14-3} $$

=== p107U4
$$ k_{v} = \dfrac{\left(h/t_{w}\right)^{2} \cdot V_{n}}{18120 \cdot A_{w}} = \dfrac{\left(95/0{,}476\right)^{2} \times 225{,}6}{18120 \times 95 \times 0{,}476} = 10{,}96 $$

=== p107U5
$$ k_{v} = 5 + \dfrac{5}{\left(a/h\right)^{2}} \quad \qquad \text{Ec. (G.2-6)} \;\Rightarrow\; 10{,}96 = 5 + \dfrac{5}{\left(a/95\right)^{2}} \;\Rightarrow\; a_{min} = 87 \text{ cm} $$

=== p108U1
$$ \text{Para Corte} \;\Rightarrow\; I_{st} \ge a \cdot t_{w}^{3} \cdot j \qquad \text{Ec. (G.2-7)} $$

=== p108U2
$$ j = \dfrac{2{,}5}{\left(a/h\right)^{2}} - 2 = \dfrac{2{,}5}{\left(83{,}33/95\right)^{2}} - 2 = 1{,}25 > 0{,}5 \;\Rightarrow\; j = 1{,}25 \qquad \text{Ec. (G.2-8)} $$

=== p108U3
$$ I_{st} \ge 83{,}33 \times (0{,}476)^{3} \times 1{,}25 = 11{,}24 \text{ cm}^{4} \qquad I_{st} = (h_{st}^{3} \cdot t_{st})/3 $$

=== p108U4
$$ \text{fijando } t_{st} = 0{,}476 \text{ cm} \;\Rightarrow\; h_{st} = \sqrt[3]{\dfrac{3 \cdot I_{st}}{t_{st}}} = \sqrt[3]{\dfrac{3 \times 11{,}24}{0{,}476}} = 4{,}14 \text{ cm} $$

=== p108U5
{{IMG}}

*Descripción de la figura:* rigidizador transversal de 5 cm de ancho y 0,476 cm de espesor soldado de un solo lado del alma.

=== p108U6
$P_u$ = 203 kN (reacción)

$$ R_{n} = (2{,}5k + N) \cdot F_{yw} \cdot t_{w} \cdot (10^{-1}) \qquad \text{Ec. (J.10-3)} $$

=== p108U7
$$ \left.\begin{array}{l} N = 20 \text{ cm} \\ k = t_{f} + 0{,}5 \end{array}\right\} \quad R_{n} = (2{,}5 \times 2{,}08 + 20) \times 235 \times 0{,}476 \times (10^{-1}) = 282{,}1 \text{ kN} $$

=== p109U1
$$ \dfrac{N}{d} = \dfrac{20}{98{,}176} = 0{,}204 > 0{,}2 $$

=== p109U2
$$ R_{n} = 17{,}9\,t_{w}^{2} \cdot \left[1 + \left(\dfrac{4 \cdot N}{d} - 0{,}2\right) \cdot \left(\dfrac{t_{w}}{t_{f}}\right)^{1{,}5}\right] \cdot \sqrt{\dfrac{F_{yw} \cdot t_{f}}{t_{w}}} \qquad \text{Ec. (J.10-5b)*} $$

=== p109U3
$$ R_{n} = 17{,}9 \times (0{,}476)^{2} \times \left[1 + \left(\dfrac{4 \times 20}{98{,}176} - 0{,}2\right)\left(\dfrac{0{,}476}{1{,}588}\right)^{1{,}5}\right] \times \sqrt{\dfrac{235 \times 1{,}588}{0{,}476}} = 125{,}02 \text{ kN} $$

=== p109U4
$$ \text{(1)} \quad h_{st} + \dfrac{t_{w}}{2} \ge \dfrac{1}{3} \cdot b_{f} \;\Rightarrow\; h_{st\,min} = \dfrac{1}{3} \cdot b_{f} - \dfrac{t_{w}}{2} = \dfrac{1}{3} \times 35 - \dfrac{0{,}476}{2} = 11{,}43 \text{ cm} $$

=== p109U5
$$ \text{(2)} \quad t_{st} \ge \dfrac{t_{f}}{2} \;\Rightarrow\; t_{s\,min} = \dfrac{1{,}588}{2} = 0{,}794 $$

=== p109U6
$$ \dfrac{h_{st}}{t_{st}} \le 0{,}56 \cdot \sqrt{\dfrac{E}{F_{yw}}} = 0{,}56 \times \sqrt{\dfrac{200000}{235}} = 16{,}33 \;\Rightarrow\; \dfrac{11{,}43}{0{,}794} = 14{,}4 < 16{,}33 \quad \text{VERIFICA} $$

=== p109U7
{{IMG}}

*Descripción de la figura:* planta del apoyo: dos pares de rigidizadores, a ambos lados del alma, en los extremos del apoyo de 20 cm; cada rigidizador mide 11,43 cm de ancho y 0,794 cm de espesor.

=== p109U8
$$ \text{Momento de inercia} \quad I = \dfrac{(11{,}43 \times 2 + 0{,}476)^{3} \times 0{,}794}{12} = 840{,}8 \text{ cm}^{4} $$

=== p110U1
$$ \text{Radio de giro} \qquad r = \sqrt{\dfrac{I}{A_{g}}} = \sqrt{\dfrac{840{,}8}{20{,}87}} = 6{,}35 $$

=== p110U2
$$ \lambda_{c} = \dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}}\left(\dfrac{k \cdot h}{r}\right) = \dfrac{1}{\pi}\sqrt{\dfrac{235}{200000}}\left(\dfrac{71{,}25}{6{,}35}\right) = 0{,}123 < 1{,}5 $$

=== p110U3
$$ F_{cr} = (0{,}658^{\lambda_{c}^{2}}) \cdot F_{y} = (0{,}658)^{0{,}123^{2}} \times 235 = 233{,}5\text{ MPa} $$

=== p110U4
{{IMG}}

*Descripción de la figura:* esquema de rigidizadores de V3 desde el apoyo: dos en el apoyo y uno cada 83,33 cm hasta los 417 cm; la carga $P_{u2}$ actúa en el ala inferior a 250 cm del apoyo.

=== p111U1
{{IMG}}

*Descripción de la figura:* planta del entrepiso para el caso I-B: la misma de la Figura Ej. 14-1 con montantes M, tensores, tensor T1 a mitad de las V1 y cruces de San Andrés en los paños de 200 cm × 250 cm de los dos sectores de 500 cm; en el corte se indican las barras T2 en los niveles de las V2. Acero F 24, $F_y$ = 235 MPa. Dimensiones en cm.

=== p112U1
$$ \lambda_{cy} = \dfrac{1}{\pi} \times 146{,}2 \times \sqrt{\dfrac{235}{200000}} = 1{,}6 > 1{,}5 \qquad F_{cr} = \left[\dfrac{0{,}877}{\lambda_{c}^{2}}\right] \cdot F_{y} = \left[\dfrac{0{,}877}{1{,}6^{2}}\right] \times 235 = 80{,}5 \text{ MPa} $$

=== p112U2
$$ P_{u}/\phi_{c}P_{n} = 3{,}42/190{,}9 = 0{,}02 < 0{,}2 $$

$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \left[\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}}\right] \le 1{,}0 \qquad \text{Ec. (H.1-1b)} $$

$$ \dfrac{3{,}42}{2 \times 190{,}9} + \left[\dfrac{37{,}5}{37{,}91} + 0\right] = 0{,}998 < 1{,}0 \qquad \text{VERIFICA} $$

=== p112U3
{{IMG}}

*Descripción de la figura:* el tensor atraviesa la V1 (IPN 180) a media altura, unido a chapas verticales que toman las dos alas a cada lado del alma.
