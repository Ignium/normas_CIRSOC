=== p237U1
{{IMG}}

*Descripción de la figura:* a la izquierda, carga unitaria: 10 kN horizontales en la cabeza de C7. A la derecha, diagrama de momentos (kN.m): C7, 17,26 y 8,08 en el nivel de entrepiso (tramo superior e inferior) y 14,51 en la base; C9, 17,74 y 7,95 en el entrepiso y 14,45 en la base; viga, 25,34 en C7, 0,05 en C8 y 25,69 en C9.

CARGA UNITARIA – DIAGRAMA DE MOMENTOS

(los diagramas de columnas se representan en sentido contrario para facilitar la visualización)

**Figura Ej.19-25**

=== p238U1
$$ \dfrac{M_{F}}{M_{N}} = 0{,}002 $$

=== p238U2
{{IMG}}

*Descripción de la figura:* nudo B de la columna C7 con el entrepiso: tramo inferior A-B de 450 cm e inercia I, empotrado en A; tramo superior de 350 cm e inercia I; viga de inercia 5 I hasta la columna C8.

=== p238U3
$$ G_{B} = \dfrac{\sum \left(\dfrac{I_{c}}{L_{c}}\right)}{\sum \left(\dfrac{I_{g}}{L_{g}}\right)} = \dfrac{\left(\dfrac{I}{4{,}50} + \dfrac{I}{3{,}50}\right)}{\left(\dfrac{5 \cdot I}{16{,}78}\right)} = 1{,}705 $$

=== p238U4
$$ k' = \sqrt{\dfrac{P_{e}}{P_{u}} \cdot \dfrac{(\sum P_{u})}{(\sum P_{e2})}} \tag{C-C.2-6} $$

=== p238U5
$$ \text{Siendo } P_{e} = \dfrac{\pi^{2} \cdot E \cdot I}{L^{2}}, \text{ para la columna que aporta rigidez lateral analizada} $$

=== p239U1
$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \cdot \dfrac{1{,}42 \cdot 450}{11{,}05} \cdot \sqrt{\dfrac{248}{200\,000}} \cong 0{,}65 $$

=== p239U2
$$ \sum P_{e2} = \left[\dfrac{\pi^{2} \cdot 200\,000 \cdot I}{(1{,}42 \cdot 450)^{2}}\right] \cdot 2 \cdot 10^{-1} = 0{,}9668\, I $$

=== p239U3
$$ P_{e} = \dfrac{\pi^{2} \cdot 200\,000 \cdot I}{450^{2}} \cdot (10^{-1}) = 0{,}9748 \cdot I $$

=== p239U4
$$ k'_{C7} = \sqrt{\dfrac{0{,}9748 \cdot I}{111{,}44} \cdot \left[\dfrac{433{,}88}{0{,}9668 \cdot I}\right]} \cong 1{,}98 $$

=== p239U5
$$ k'_{C7} = \sqrt{\dfrac{0{,}9748 \cdot I}{96{,}37} \cdot \left[\dfrac{254{,}8}{0{,}9668 \cdot I}\right]} \cong 1{,}63 $$

=== p239U6
$$ k'_{C9} = \sqrt{\dfrac{0{,}9748 \cdot I}{16{,}67} \cdot \left[\dfrac{254{,}8}{0{,}9668 \cdot I}\right]} \cong 3{,}93 $$

=== p240U1
{{IMG}}

*Descripción de la figura:* momentos de servicio en el tramo inferior de la columna C7 (C9), en kN.m, como suma de dos diagramas. Por el orden del texto, el primero corresponde a $M_{nt}$ y el segundo a $M_{lt}$ (la figura no los rotula). «der.» e «izq.» indican el lado del eje en que está dibujado.

| Acción | Primer diagrama, arriba | Primer diagrama, abajo | Segundo diagrama, arriba | Segundo diagrama, abajo | Total, arriba | Total, abajo |
|---|---|---|---|---|---|---|
| D | 2,48 der. | 0,80 izq. | 0,35 der. | 0,62 izq. | 2,83 der. | 1,42 izq. |
| L | 18,33 der. | 9,20 izq. | 0,06 izq. | 0,09 der. | 18,27 der. | 9,11 izq. |
| Lr | 0,68 izq. | 0,69 der. | 0,28 der. | 0,50 izq. | 0,40 izq. | 0,19 der. |
| W N-S | 2,73 izq. | 5,47 izq. | 0,33 izq. | 0,60 der. | 3,06 izq. | 4,87 izq. |
| W E-O | 16,94 der. | 26,20 izq. | 60,80 der. | 110,9 izq. | 77,74 der. | 136,9 izq. |

En W N-S el primer diagrama tiene además 2,07 (der.) en el tramo.

=== p241U1
{{IMG}}

*Descripción de la figura:* momentos requeridos en la columna para las dos combinaciones (kN.m), como suma de dos diagramas, el primero y el segundo de la Figura Ej.19-26 mayorados. En los tres, el extremo superior está dibujado a la derecha del eje y el inferior a la izquierda.

| Combinación | Primer diagrama, arriba | Primer diagrama, abajo | Segundo diagrama, arriba | Segundo diagrama, abajo | Total, arriba | Total, abajo |
|---|---|---|---|---|---|---|
| (2) | 31,96 | 15,35 | 0,47 | 0,84 | 32,43 | 16,19 |
| (4b) | 42,98 | 43,88 | 79,54 | 144,81 | 122,52 | 188,69 |

=== p241U2
{{IMG}}

*Descripción de la figura:* orientación de los ejes X e Y del perfil y vínculos de la columna: empotrada en la base en el plano del pórtico y arriostrada en cruz en el plano perpendicular.

=== p241U3
{{IMG}}

*Descripción de la figura:* sección W10x49: altura 253,5, altura libre del alma 193,6, espesor de alma 8,6, espesor de ala 14,3 y ancho de ala 254. Dimensiones en mm.

=== p241U4
$$ S_{y} = 306{,}4 \text{ cm}^{3} \qquad X_{2} = 22{,}96 \cdot (10^{-6})\left(\dfrac{1}{\text{MPa}}\right)^{2} $$

=== p242U1
$$ \lambda_{b} = \dfrac{L_{b}}{r_{y}} = \dfrac{450}{6{,}45} = 69{,}8 $$

=== p242U2
$$ \lambda_{p} = \dfrac{788}{\sqrt{F_{yf}}} = \dfrac{788}{\sqrt{248}} = 50{,}04 \qquad \text{(F.1-4)*} $$

=== p242U3
$$ \lambda_{r} = \dfrac{X_{1}}{F_{L}} \cdot \sqrt{1 + \sqrt{1 + X_{2} \cdot F_{L}^{2}}} $$

=== p242U4
$$ X_{1} = 22\,616 \text{ MPa} \qquad \text{(de tabla de perfiles)} $$

$$ X_{2} = 22{,}96 \cdot 10^{-6} \text{ (MPa}^{-2}\text{)} \qquad \text{(de tabla de perfiles)} $$

=== p242U5
$$ \lambda_{r} = \dfrac{22\,616}{179} \cdot \sqrt{1 + \sqrt{1 + 22{,}96 \cdot 10^{-6} \cdot 179^{2}}} = 192{,}34 $$

=== p242U6
$$ \lambda_{p} < \lambda_{b} < \lambda_{r} \;\Rightarrow\; M_{n} = C_{b} \cdot \left[M_{p} - (M_{p} - M_{r})\left(\dfrac{\lambda - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right)\right] \tag{A.F.1-2} $$

=== p242U7
$$ M_{n} = 1 \cdot \left[245{,}47 - (245{,}47 - 160{,}15)\left(\dfrac{69{,}8 - 50{,}04}{192{,}34 - 50{,}04}\right)\right] = \mathbf{233{,}62 \text{ kN.m} < M_{p}} $$

=== p242U8
$$ \lambda_{f} = \dfrac{b_{f}}{2 \cdot t_{f}} = \dfrac{254}{2 \cdot 14{,}3} = 8{,}9 $$

=== p242U9
$$ \lambda_{p} = \dfrac{170}{\sqrt{F_{yf}}} = \dfrac{170}{\sqrt{248}} = 10{,}80 $$

=== p242U10
$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{193{,}6}{8{,}6} = 22{,}6 $$

=== p243U1
$$ \dfrac{P_{u}}{\phi_{b} \cdot P_{y}} = \dfrac{111{,}44}{0{,}9 \cdot 248 \cdot 92{,}90 \cdot 10^{-1}} \cong 0{,}054 < 0{,}125 $$

=== p243U2
$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}}\left(1 - 2{,}75\dfrac{P_{u}}{\phi \cdot P_{y}}\right) = \dfrac{1680}{\sqrt{248}}(1 - 2{,}75 \cdot 0{,}054) = 90{,}9 $$

=== p243U3
$$ \dfrac{P_{u}}{\phi_{b} \cdot P_{y}} = \dfrac{96{,}37}{0{,}9 \cdot 248 \cdot 92{,}90 \cdot 10^{-1}} \cong 0{,}047 $$

=== p243U4
$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}}\left(1 - 2{,}75\dfrac{P_{u}}{\phi \cdot P_{y}}\right) = \dfrac{1680}{\sqrt{248}}(1 - 2{,}75 \cdot 0{,}047) = 92{,}90 $$

=== p243U5
$$ \lambda_{f} = \dfrac{b_{f}}{2 \cdot t_{f}} = 8{,}9 $$

=== p243U6
$$ \lambda_{r} = \dfrac{250}{\sqrt{F_{yf}}} = \dfrac{250}{\sqrt{248}} = 15{,}9 $$

=== p243U7
$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = 22{,}6 $$

=== p243U8
$$ \lambda_{r} = \dfrac{665}{\sqrt{F_{yf}}} = \dfrac{665}{\sqrt{248}} = 42{,}23 $$

=== p244U1
$$ \lambda_{x} = \dfrac{k_{x}L_{x}}{r_{x}} = \dfrac{1{,}98 \cdot 450}{11{,}05} = 80{,}7 \qquad \text{(comb. 2)} $$

=== p244U2
$$ \lambda_{x} = \dfrac{1{,}63 \cdot 450}{11{,}05} = 66{,}38 \qquad \text{(comb. 4b)} $$

=== p244U3
$$ \lambda_{y} = \dfrac{1 \cdot 450}{6{,}45} = 69{,}8 $$

=== p244U4
λ_x > λ_y ⇒ Manda pandeo alrededor de “x” (comb.2) y alrededor de “y” (comb.4b) : Q=1

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r} \cdot \sqrt{\dfrac{F_{y}}{E}} \tag{E.2-4} $$

=== p244U5
$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot 80{,}7 \cdot \sqrt{\dfrac{248}{200\,000}} = 0{,}905 < 1{,}5 $$

=== p244U6
$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot 69{,}8 \cdot \sqrt{\dfrac{248}{200\,000}} = 0{,}782 < 1{,}5 $$

=== p244U7
$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \tag{E.2-2} $$

=== p244U8
Para combinación 2

$$ F_{cr} = \left(0{,}658^{0{,}905^{2}}\right) \cdot 248 = 176{,}03 \text{ MPa} $$

=== p244U9
Para combinación 4b

$$ F_{cr} = \left(0{,}658^{0{,}782^{2}}\right) \cdot 248 = 192 \text{ MPa} $$

=== p244U10
La resistencia nominal a compresión:

$$ P_{n} = F_{cr} \cdot A_{g} \cdot (10^{-1}) \tag{E.2-1} $$

=== p244U11
para combinación 2

$$ P_{n} = 176{,}03 \cdot 92{,}90 \cdot (10^{-1}) \cong \mathbf{1635 \text{ kN}} $$

=== p244U12
para combinación 4b

$$ P_{n} = 192 \cdot 92{,}90 \cdot (10^{-1}) \cong \mathbf{1784 \text{ kN}} $$

=== p245U1
$$ B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \tag{C.1-2} $$

=== p245U2
$$ C_{m} = 0{,}6 - 0{,}4 \cdot \left(\dfrac{M_{1}}{M_{2}}\right) = 0{,}6 - 0{,}4 \cdot \left(\dfrac{16{,}19}{32{,}43}\right) = 0{,}40 $$

=== p245U3
$$ \lambda_{x} = \dfrac{1 \cdot 450}{11{,}05} = 40{,}72 \;\longrightarrow\; \lambda_{c} = 0{,}454 $$

=== p245U4
$$ P_{e1} = \dfrac{A_{g} \cdot F_{y} \cdot 10^{-1}}{\lambda_{c}^{2}} = \dfrac{92{,}9 \cdot 248 \cdot 10^{-1}}{0{,}454^{2}} = 11177\text{ kN} $$

=== p245U5
$$ B_{1} = \dfrac{0{,}40}{\left[1 - \dfrac{111{,}44}{11177}\right]} = 0{,}405 < 1 \;\to\; \mathbf{B_{1} = 1} $$

=== p245U6
$$ C_{m} = 0{,}6 - 0{,}4 \cdot \left(\dfrac{M_{nt1}}{M_{nt2}}\right) = 0{,}6 - 0{,}4 \cdot \left(\dfrac{122{,}52}{188{,}43}\right) = 0{,}34 $$

=== p245U7
$$ B_{1} = \dfrac{0{,}34}{\left[1 - \dfrac{111{,}44}{11177}\right]} = 0{,}35 $$

=== p245U8
$$ B_{1} = \dfrac{1}{\left[1 - \dfrac{96{,}37}{11177}\right]} = 1{,}009 $$

=== p246U1
$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{ei}}} \ge 1 $$

=== p246U2
$$ \sum P_{ei} = 2 \cdot P_{e2} $$

=== p246U3
$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{1{,}42 \cdot 450}{11{,}05} \cdot \sqrt{\dfrac{248}{202000}} = 0{,}65 $$

*Nota de transcripción:* «202000» es del original [sic]; en el resto del ejemplo E = 200 000 MPa.

=== p246U4
$$ P_{e2} = \dfrac{A_{g} \cdot F_{y} \cdot 10^{-1}}{\lambda_{c}^{2}} = \dfrac{92{,}9 \cdot 248 \cdot 10^{-1}}{0{,}65^{2}} = 5453 \text{ kN} $$

=== p246U5
$$ B_{2} = \dfrac{1}{1 - \dfrac{433{,}88}{10906}} = 1{,}042 $$

=== p246U6
$$ B_{2} = \dfrac{1}{1 - \dfrac{254{,}8}{10906}} = 1{,}024 $$

=== p247U1
$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{111{,}4}{0{,}85 \cdot 1635} = 0{,}08 < 0{,}2 $$

=== p247U2
$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} = \dfrac{0{,}08}{2} + \dfrac{32{,}45}{0{,}9 \cdot 233{,}62} = 0{,}20 < 1 \qquad \textbf{VERIFICA} $$

=== p247U3
$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{96{,}37}{0{,}85 \cdot 1784} = 0{,}064 < 0{,}2 $$

=== p247U4
$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} = \dfrac{0{,}064}{2} + \dfrac{191{,}90}{0{,}9 \cdot 233{,}62} \cong 0{,}95 < 1 \qquad \textbf{VERIFICA} $$

=== p247U5
$$ \dfrac{h_{w}}{t_{w}} = 22{,}6 < \dfrac{1100}{\sqrt{F_{yw}}} = \dfrac{1100}{\sqrt{248}} = 69{,}85 $$

=== p248U1
$$ \delta_{admtotal} = \dfrac{H}{150} = \dfrac{800}{150} = 5{,}33\text{ cm} > 5 \text{ cm} \qquad \textbf{VERIFICA} $$

=== p248U2
$$ \delta_{admtviento} = \dfrac{H}{160} = \dfrac{800}{160} = 5\text{ cm} \approx 5 \text{ cm} \qquad \textbf{VERIFICA} $$
