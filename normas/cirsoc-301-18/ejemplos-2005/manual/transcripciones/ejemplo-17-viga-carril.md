=== p132U1
M_{ux} = 1,2. 11,6 + 1,6. 1,25. 388,93 = 791,8 kN m  
V_{ux} = 1,2. 6,65 + 1,6. 1,25. 282,8 = 573,58 kN

=== p133U1
{{IMG}}

*Descripción de la figura:* viga carril simplemente apoyada de 7 m con carga permanente de 1,9 kN/m y dos ruedas de 180 kN separadas 3 m, una a 0,75 m a la izquierda del centro y la otra a 2,25 m a la derecha. Diagrama de momento M, con $M_{máx}$ bajo la rueda más próxima al centro, y diagrama de corte V, con $V_{máx}$ en el apoyo derecho. Sección con riel: 180 kN vertical y 18 kN horizontal en la cabeza del riel.

=== p133U2
M_{uy} = 0,1. 1,6. 388,93 = 62,3 kN m

Se verificará a flexión disimétrica con la Sección H.1.2. Ecuación H.1-1b para P_u = 0.  
La flexión alrededor de “y“ se considerará resistida sólo por el ala superior del perfil.

$$ \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}} \le 1 $$

=== p134U1
$$ \dfrac{h_{w}}{L} = \dfrac{1}{10} \;\Rightarrow\; h_{w} = \dfrac{700}{10} = 70\text{ cm} $$

=== p134U2
{{IMG}}

*Descripción de la figura:* sección doble te de simple simetría: ala superior $b_{f1}$ = 40 y $t_{f1}$ = 3,175; alma $h_w$ = 70 y $t_w$ = 1,27; ala inferior $b_{f2}$ = 20 y $t_{f2}$ = 1,27; altura total h = 74,445. $y_G$ se mide desde el borde superior hasta el eje x-x; $y_{cc}$, hasta el centro de corte. Dimensiones en cm.

=== p134U3
$$ A_{w} = 88{,}9 \text{ cm}^{2} \qquad h_{s} = h_{w} + (t_{f1} + t_{f2}) \cdot 0{,}5 = 70 + \left(\dfrac{3{,}175 + 1{,}27}{2}\right) = 72{,}2225 \text{ cm} $$

=== p134U4
$$ y_{G} = \dfrac{A_{f1} \cdot \dfrac{t_{f1}}{2} + A_{w} \cdot \left(t_{f1} + \dfrac{h_{w}}{2}\right) + A_{f2} \cdot \left(t_{f1} + h_{w} + \dfrac{t_{fi}}{2}\right)}{A_{tot}} = 22{,}67 \text{ cm} $$

=== p135U1
$$ y_{cc} = \dfrac{A_{f2} \cdot h_{s}}{A_{f1} + A_{f2}} + \dfrac{t_{f1}}{2} = \dfrac{25{,}40 \times 72{,}2225}{25{,}40 + 127} + \dfrac{3{,}175}{2} = 13{,}625 \text{ cm} $$

=== p135U2
$$ I_{x} = \dfrac{b_{f1} \cdot t_{f1}^{3}}{12} + A_{f1} \cdot \left(y_{G} - \dfrac{t_{f1}}{2}\right)^{2} + \dfrac{t_{w} \cdot h_{w}^{3}}{12} + A_{w} \cdot \left(\dfrac{h_{w}}{2} + t_{f1} - y_{G}\right)^{2} + \dfrac{b_{f2} \cdot t_{f2}^{3}}{12} + A_{f2} \cdot \left(t_{f1} + h_{w} + \dfrac{t_{f2}}{2} - y_{G}\right)^{2} $$

=== p135U3
$$ I_{y} = \dfrac{b_{f1}^{3} \cdot t_{f1}}{12} + \dfrac{t_{w}^{3} \cdot h_{w}}{12} + \dfrac{b_{f2}^{3} \cdot t_{f2}}{12} = 17\,791{,}95 \text{ cm}^{4} $$

=== p135U4
$$ S_{xc} = \dfrac{I_{x}}{y_{G}} = 7\,969{,}1 \text{ cm}^{3} \qquad S_{xt} = \dfrac{I_{x}}{t_{f1} + h_{w} + t_{f2} - y_{G}} = 3\,489{,}32\text{ cm}^{3} $$

=== p135U5
$$ J = \dfrac{1}{3} \cdot (A_{f1} \cdot t_{f1}^{2} + A_{w} \cdot t_{w}^{2} + A_{f2} \cdot t_{f2}^{2}) = 488{,}20\text{ cm}^{4} \qquad C_{W} = 4208900 \text{ cm}^{6} $$

=== p135U6
$$ I_{yc} = I_{f1} = \dfrac{b_{f1}^{3} \cdot t_{f1}}{12} = 16\,933{,}33 \text{ cm}^{4} \qquad I_{yt} = I_{f2} = \dfrac{b_{f2}^{3} \cdot t_{f2}}{12} = 846{,}67 \text{ cm}^{4} $$

=== p135U7
$$ r_{y} = \sqrt{\dfrac{I_{y}}{A_{tot}}} = 8{,}59\text{ cm} $$

=== p135U8
$$ y_{p} = \dfrac{A_{tot}}{2b_{f1}} = \dfrac{241{,}3}{2 \cdot 40} = 3{,}01625\text{ cm} $$

=== p135U9
$$ Z_{x} = b_{f1}\dfrac{y_{p}^{2}}{2} + b_{f1}\dfrac{(t_{f1} - y_{p})^{2}}{2} + A_{w}\left(\dfrac{h_{w}}{2} - y_{p} + t_{f1}\right) + A_{f2}\left(h_{w} - y_{p} + t_{f1} + \dfrac{t_{f2}}{2}\right) = 5\,106{,}23\text{ cm}^{3} $$

=== p135U10
{{IMG}}

*Descripción de la figura:* posición del eje neutro plástico, dentro del ala superior, a la distancia $y_p$ del borde superior.

=== p135U51
$$ Z_{y} = \dfrac{b_{f1}^{2} \cdot t_{f1}}{4} = 1270\text{ cm}^{3} $$

=== p136U1
$$ \lambda_{f} = \dfrac{b_{f1}}{2 \cdot t_{f1}} = \dfrac{40}{2 \cdot 3{,}175} = 6{,}30 $$

=== p136U2
$$ \lambda_{p} = \dfrac{170}{\sqrt{F_{yf}}} = \dfrac{170}{\sqrt{235}} = 11{,}08 \qquad \text{Tabla (B.5-1)(*) – Caso 2} $$

=== p136U3
$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{70}{1{,}27} = 55{,}12 $$

=== p136U4
$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{yf}}} = \dfrac{1680}{\sqrt{235}} = 109{,}6 \qquad \text{Tabla (B.5-1)(*) – Caso 9} $$

=== p136U5
{{IMG}}

*Descripción de la figura:* sección con el riel, de 7,5 cm de altura, sobre el ala superior; $y_g$ es la distancia desde la cabeza del riel hasta el centro de corte (c.c.).

=== p136U6
$$ L_{b} = 700 \text{ cm} \qquad \lambda_{b} = \dfrac{L_{b}}{r_{y}} = \dfrac{700}{8{,}59} = 81{,}50 $$

=== p136U7
$$ \lambda_{p} = \dfrac{788}{\sqrt{F_{yf}}} = \dfrac{788}{\sqrt{235}} = 51{,}4 \qquad L_{p} = r_{y} \cdot \lambda_{p} = 8{,}59 \cdot 51{,}4 = 441{,}6 \text{ cm} $$

=== p137U1
Para determinar $\lambda_{r} = \dfrac{L_{r}}{r_{y}}$ hay que determinar la Longitud L_r que es la longitud para la cual el

=== p137U2
$$ M_{cr} = \dfrac{400 \cdot C_{b}}{L_{b}} \cdot \sqrt{I_{y} \cdot J} \cdot \left[B_{1} + \sqrt{1 + B_{2} + B_{1}^{2}}\right] $$

=== p137U3
$$ \dfrac{I_{yc}}{I_{y}} = \dfrac{16933{,}33}{17791{,}95} = 0{,}95 \qquad \text{según observación e) Tabla A-F.1-1} \;\Rightarrow\; C_{b} = 1 $$

=== p137U4
$$ T_{1} = 400 \cdot \sqrt{I_{y} \cdot J} = 400 \cdot \sqrt{17\,791{,}95 \cdot 488{,}2} = 1178882{,}9 $$

=== p137U5
$$ T_{2} = B_{1} \cdot L_{r} = 2{,}25 \cdot h \cdot \left(2\dfrac{I_{yc}}{I_{y}} - 1\right)\sqrt{\dfrac{I_{y}}{J}} = 2{,}25 \cdot 70 \cdot \left(2 \cdot \dfrac{16933{,}33}{17991{,}95} - 1\right)\sqrt{\dfrac{17991{,}95}{488{,}20}} = 843{,}62\text{ cm} $$

=== p137U6
$$ T_{3} = B_{2} \cdot L_{r}^{2} = 25 \cdot h^{2} \cdot \left(1 - \dfrac{I_{yc}}{I_{y}}\right)\left(\dfrac{I_{yc}}{J}\right) = 25 \cdot 70^{2} \cdot \left(1 - \dfrac{16933{,}33}{17991{,}95}\right)\left(\dfrac{16933{,}33}{488{,}20}\right) = 250\,001{,}5\text{ cm}^{2} $$

*Nota de transcripción:* en $T_2$ y $T_3$ el original escribe 17 991,95 [sic]; el valor calculado antes es $I_y$ = 17 791,95 cm⁴.

=== p137U7
$$ L_{r} = \sqrt{\dfrac{\left(2 \cdot M_{r} \cdot T_{2}/T_{1}\right) + 1 + \sqrt{\left(2 \cdot M_{r} \cdot T_{2}/T_{1} + 1\right)^{2} + 4\left(M_{r}^{2} \cdot T_{3}/T_{1}^{2}\right)}}{2 \cdot M_{r}^{2}/T_{1}^{2}}} $$

=== p137U8
$$ M_{cr} = \dfrac{c_{1} \cdot \pi^{2} \cdot E \cdot I_{y}}{(L_{b})^{2}} \cdot \left\{\left[\dfrac{C_{W}}{I_{y}} + \dfrac{L_{b}^{2} \cdot G \cdot J}{\pi^{2} \cdot E \cdot I_{y}} + (c_{2} \cdot y_{g} - c_{3} \cdot y_{j})^{2}\right]^{\frac{1}{2}} - (c_{2} \cdot y_{g} - c_{3} \cdot y_{j})\right\} $$

=== p138U1
$$ \beta_{f} = \dfrac{I_{yc}}{I_{yc} + I_{yt}} $$

=== p138U2
| Diagrama de carga y apoyo (viga simplemente apoyada) | $C_1$ | $C_2$ | $C_3$ |
|---|---|---|---|
| Una carga concentrada en el centro | 1,365 | 0,553 | 1,73 |
| Dos cargas concentradas en los cuartos de la luz | 1,046 | 0,430 | 1,12 |
| Carga uniforme en toda la luz | 1,132 | 0,459 | 0,525 |

=== p138U3
$$ \beta_{f} = \dfrac{16\,933{,}33}{16\,933{,}33 + 846{,}67} = 0{,}9524 > 0{,}50 $$

=== p138U4
$$ M_{cr} = \dfrac{1{,}046 \cdot \pi^{2} \cdot 2\,000\,000 \cdot 17791{,}95}{700^{2}} \cdot \left\{\left(\dfrac{4\,208\,900}{17\,791{,}95} + \dfrac{700^{2} \cdot 772\,000 \cdot 488{,}20}{\pi^{2} \cdot 2\,000\,000 \cdot 17\,791{,}95} + (0{,}43 \cdot 21{,}125 - 1{,}12 \cdot 26{,}14)^{2}\right)^{0{,}50} - (0{,}43 \cdot 21{,}125 - 1{,}12 \cdot 26{,}14)\right\} = 40\,784\,375 \text{ Kg.cm} $$

=== p138U5
$$ 964{,}26\text{ kN.m} = (10)^{-4}\,\dfrac{c_{1} \cdot \pi^{2} \cdot E \cdot I_{y}}{(L_{r})^{2}} \cdot \left\{\left[\dfrac{C_{W}}{I_{y}} + \dfrac{L_{r}^{2} \cdot G \cdot J}{\pi^{2} \cdot E \cdot I_{y}} + (c_{2} \cdot y_{g} - c_{3} \cdot y_{j})^{2}\right]^{\frac{1}{2}} - (c_{2} \cdot y_{g} - c_{3} \cdot y_{j})\right\} $$

=== p138U6
III).-

=== p138U7
{{IMG}}

*Descripción de la figura:* curvas de momento nominal en función de la longitud sin arriostrar, para la carga en el centro de corte (c.c. corte) y en el ala superior (c. sup.). Las dos parten de $M_p$; la segunda llega a $M_p$ y a $M_r$ con longitudes menores: $L_{p2}$ < $L_{p1}$ y $L_{r2}$ < $L_{r1}$.

=== p139U1
$$ \lambda_{r} = \dfrac{L_{r}}{r_{y}} = \dfrac{1\,789}{8{,}59} = 208{,}2 $$

=== p139U2
$$ \lambda_{p} = \dfrac{L_{p}}{r_{y}} = \dfrac{417{,}75}{8{,}59} = 48{,}63 $$

=== p139U3
$$ M_{nx} = M_{p} - (M_{p} - M_{r})\left(\dfrac{\lambda_{b} - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right) \tag{A-F.1-1} $$

=== p139U4
Siendo:

$$ M_{p} = Z_{x} \cdot F_{y} \cdot (10^{-3}) = 5106{,}23 \cdot 235 \cdot (10^{-3}) = 1200\text{ kNm} $$

=== p139U5
$$ M_{nx} = 1200 - (1200 - 964{,}26)\left(\dfrac{81{,}50 - 48{,}63}{208{,}2 - 48{,}63}\right) = 1153{,}3 \text{ kN m} < M_{p} \tag{Ej.17-3} $$

*Nota de transcripción:* la cuenta da 1151,4 kN m; en la verificación a flexión disimétrica el original usa 1151,3.

=== p139U6
**M_{nx} = 1153,3 kN m**

- **A Flexión según “y”**

Aplicando la Tabla A-F.1-1 ⇒ Estado límite: Pandeo Local de Ala

λ_{f1} = 6,30 < λ_p = 11,09 ⇒ M_{ny} = M_{py}

$$ M_{py} = Z_{y} \cdot F_{y} \cdot (10^{-3}) = 1270 \cdot 235 \cdot (10^{-3}) = 298{,}45\text{ kNm} $$

**M_{ny} = 298,45 kN m**

=== p140U1
$$ \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}} = \dfrac{791{,}8}{0{,}9 \cdot 1151{,}3} + \dfrac{62{,}3}{0{,}9 \cdot 298{,}45} = 0{,}996 < 1 $$

=== p140U2
$$ \dfrac{h}{t_{w}} = \dfrac{70}{1{,}27} = 55{,}12 < \dfrac{1100}{\sqrt{F_{yf}}} = \dfrac{1100}{\sqrt{235}} = 71{,}76 $$

=== p140U3
$$ V_{n} = 0{,}6 \cdot F_{yw} \cdot A_{w} \cdot (10^{-1}) = 0{,}6 \cdot 235 \cdot 70 \cdot 1{,}27 \cdot (10^{-1}) = 1253{,}5 \text{ kN} \qquad \text{(F.2-1)*} $$

=== p141U1
{{IMG}}

*Descripción de la figura:* la viga de 7 m con las dos ruedas de 180 kN a 0,75 m y 2,25 m del centro, y el diagrama de momento M con $M_{máx}$ bajo la rueda más próxima al centro.

=== p141U2
$$ \Delta M = M_{máx} - M_{min} $$

=== p141U3
$$ \Delta F_{ala} = \dfrac{\Delta M}{S_{xt}} = \dfrac{388{,}93}{3489{,}32} \cdot (10^{3}) = 111{,}5 \text{ MPa} $$

=== p141U4
$$ \Delta F_{sol} = \dfrac{\Delta M}{I_{x}} \cdot y_{sol} = \dfrac{388{,}93}{180.659{,}5} \cdot 50{,}505 \cdot (10^{3}) = 108{,}8 \text{ MPa} $$

=== p141U5
{{IMG}}

*Descripción de la figura:* sección de la viga y diagrama lineal de tensiones: 22,67 cm desde el borde superior hasta el eje neutro y 51,775 cm hasta el borde inferior, donde la tensión es $F_{f\,máx}$; la soldadura inferior ala-alma está a 50,505 cm del eje neutro, con tensión $F_{sol}$.

=== p142U1
$$ F_{SR} = \left\{\dfrac{327 \cdot C_{f}}{N}\right\}^{0{,}333} \ge F_{TH} \tag{A-K.3-1} $$

=== p142U2
$$ F_{SR} = \left\{\dfrac{327 \cdot 12000000000}{91250}\right\}^{0{,}333} = 348 \text{ MPa} \ge F_{TH} = 110 \text{ MPa} $$

=== p143U1
{{IMG}}

*Descripción de la figura:* rueda del puente grúa sobre el riel de altura h; la carga $P_u$ = 360 kN, aplicada en una longitud $N_1$, se reparte en N en la cara superior del ala y en N + 2,5 k a la profundidad k, en el alma. La altura de la viga es d.

**Figura Ej.17-6**

=== p143U2
$$ R_{n} = (N + 2{,}5 \cdot k) \cdot t_{w} \cdot F_{yw} \cdot (10^{-1}) = (17{,}5 + 2{,}5 \cdot 3{,}175) \cdot 1{,}27 \cdot 235 \cdot (10^{-1}) = 759{,}1 \text{ kN} \tag{K.1-2} $$

=== p143U3
$$ P_{u} = 360 \text{ kN} \qquad N/d = 17{,}5/74{,}445 = 0{,}235 $$

=== p143U4
$$ R_{n} = 17{,}9 \cdot t_{w}^{2} \cdot \left[1 + 4 \cdot \left(\dfrac{N}{d} - 0{,}2\right) \cdot \left(\dfrac{t_{w}}{t_{f}}\right)^{1{,}5}\right] \cdot \sqrt{\dfrac{F_{yw} \cdot t_{f}}{t_{w}}} \qquad \text{(K.1-5b)*} $$

=== p143U5
$$ R_{n} = 17{,}9 \cdot (1{,}27)^{2} \cdot \left[1 + 4 \cdot \left(\dfrac{17{,}5}{74{,}445} - 0{,}2\right) \cdot \left(\dfrac{1{,}27}{3{,}175}\right)^{1{,}5}\right] \cdot \sqrt{\dfrac{235 \cdot 3{,}175}{1{,}27}} = 830{,}84\text{ kN} $$

*Nota de transcripción:* la cuenta da 724,6 kN, que también verifica (0,75 · 724,6 = 543 kN > 360 kN).

=== p144U1
$$ \left(\dfrac{h}{t_{w}}\right) \Big/ \left(\dfrac{L}{b_{f}}\right) = \left(\dfrac{70}{1{,}27}\right) \Big/ \left(\dfrac{700}{20}\right) = 1{,}575 < 1{,}7 $$

=== p144U2
$$ R_{n} = \dfrac{C_{r} \cdot t_{w}^{3} \cdot t_{f}}{h^{2}} \cdot \left[0{,}4 \cdot \left(\dfrac{h/t_{w}}{L/b_{f}}\right)^{3}\right] \cdot (10^{-1}) \tag{K.1-7} $$

=== p144U3
$$ M_{y_{x}} = S_{xt} \cdot F_{y}\,(10^{-3}) = 3489{,}32 \cdot 235 \cdot (10^{-3}) = 820\text{ kN} > M_{u_{x}} = 791{,}8 \text{ kNm} $$

=== p144U4
$$ R_{n} = \dfrac{6{,}62 \cdot 10^{6} \cdot 1{,}27^{3} \cdot 1{,}27}{70^{2}} \cdot \left[0{,}4 \cdot \left(\dfrac{70/1{,}27}{700/20}\right)^{3}\right] \cdot (10^{-1}) = 549 \text{ kN} $$
