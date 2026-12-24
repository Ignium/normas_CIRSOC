=== p151U1
{{IMG}}

*Descripción de la figura:* pórtico de un piso de 610 cm de altura y cuatro tramos de 915 cm (3660 cm en total), con $q_D$ = 5,84 kN/m y $q_L$ = 17,51 kN/m en toda la cubierta. Solo el segundo tramo es rígido: columnas C1 y C2 (IW12x65) con la viga V (IW18x40); las demás columnas y vigas son biarticuladas. C1 y C2 están articuladas en la base.

=== p152U1
{{IMG}}

*Descripción de la figura:* modelo de cálculo: pórtico rígido C1-V-C2 de 915 cm de luz y 610 cm de altura con $q_u$ = 35,02 kN/m, 160,2 kN sobre cada columna y una fuerza horizontal de 2,564 kN en el nudo superior de C1; a 300 cm de C2, columna biarticulada equivalente con 640,8 kN, unida por una viga biarticulada (2V).

=== p153U1
{{IMG}}

*Descripción de la figura:* el mismo modelo con las columnas C1 y C2 divididas en cuatro elementos iguales por tres nudos intermedios.

=== p153U2
{{IMG}}

*Descripción de la figura:* diagramas de segundo orden del pórtico rígido.

| Elemento | M (kNm) | V (kN) | N (kN) | Δ (cm) |
|---|---|---|---|---|
| Columna C1 | 147,6 arriba; 0 en la base | 24,2 | −318 | 0,758 arriba |
| Columna C2 | 172,7 arriba; 0 en la base | 28,3 | −322,4 | 0,74 arriba |
| Viga V | 147,6; tramo 206,2; 172,7 | 157,4; 163 | −27,1 | — |

=== p154U1
{{IMG}}

*Descripción de la figura:* el mismo modelo de la Figura Ej. 19-2: pórtico rígido C1-V-C2 de 915 cm × 610 cm con $q_u$ = 35,02 kN/m, 160,2 kN sobre cada columna y 2,564 kN horizontal; columna biarticulada equivalente a 300 cm con 640,8 kN.

=== p155U1
{{IMG}}

*Descripción de la figura:* diagramas de primer orden del pórtico rígido.

| Elemento | M (kNm) | V (kN) | N (kN) | Δ (cm) |
|---|---|---|---|---|
| Columna C1 | 152,9 arriba; 0 en la base | 25,1 | −318,6 | 0,376 arriba |
| Columna C2 | 168,5 arriba; 0 en la base | 27,7 | −322,2 | 0,36 arriba |
| Viga V | 152,9; tramo 205,4; 168,5 | 158,5; 161,9 | −27,62 | — |

=== p155U2
$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{P_{eT}}} \ge 1 \qquad \text{Ec. (A-8-6)} $$

=== p155U3
$$ P_{eT} = R_{M}\dfrac{L\sum H}{\Delta_{oH}} \qquad \text{Ec. (A-8-7)} $$

=== p155U4
$$ R_{M} = 1 - 0{,}15(\sum P_{mf}/\sum P_{u}) \qquad \text{Ec. (A-8-8)} $$

=== p155U5
$$ B_{2} = \dfrac{1}{1 - \dfrac{1.281{,}6}{4.019}} = 1{,}468 \ge 1 \qquad \text{Resulta } B_{2} = 1{,}468 < 1{,}5 \;\Rightarrow\; \text{es aplicable el MLE} $$

=== p156U1
$$ B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \qquad \text{Ec. (A-8-3)} $$

=== p156U2
$$ P_{e1} = \dfrac{\pi^{2}EI^{*}}{(k_{1}L)^{2}}(10)^{-1} = \dfrac{\pi^{2} \times 200.000 \times 22.185}{(1 \times 610)^{2}}(10)^{-1} = 11.769\text{ kN} \qquad \text{Ec. (A-8-5)} $$

=== p156U3
$$ B_{1} = \dfrac{0{,}6}{\left[1 - \dfrac{322{,}2}{11.769}\right]} = 0{,}62 < 1{,}0 \qquad \text{Luego } B_{1} = 1{,}00 $$

=== p156U4
{{IMG}}

*Descripción de la figura:* modelos de primer orden. Para $M_{nt}$: el modelo de la Figura Ej. 19-5 con todas las cargas y un tope que impide el desplazamiento lateral en el extremo de la viga 2V. Para $M_{lt}$: el mismo pórtico sin cargas gravitatorias, con la reacción del tope cambiada de signo ($-R_{tope}$).

=== p156U5
{{IMG}}

*Descripción de la figura:* diagramas de $M_{nt}$ y de $M_{lt}$ en el pórtico rígido, con $-R_{tope}$ = 2,50 kN. Reacciones en C2: $P_{nt}$ = 320,3 kN y $P_{lt}$ = 1,67 kN.

| Elemento | $M_{nt}$ (kNm) | $M_{lt}$ |
|---|---|---|
| Columna C1, extremo superior | 160,5 | 7,62 |
| Viga V, tramo | 205,4 | — |
| Columna C2, extremo superior | 160,9 | 7,62 |

*Nota de transcripción:* el original rotula el diagrama de $M_{lt}$ con «(kN)»; son momentos, en kNm.

=== p157U1
$$ k_{2} = \sqrt{\dfrac{\sum P_{u}}{(0{,}85 + 0{,}15R_{L})P_{u}}\left(\dfrac{\pi^{2}EI}{10L^{2}}\right)\left(\dfrac{\Delta_{oH}}{L \cdot \sum H}\right)} \ge \sqrt{\dfrac{\pi^{2}EI}{10L^{2}}\left(\dfrac{\Delta_{oH}}{1{,}7HL}\right)} \qquad \text{Ec. (C-A-7-5)} $$

=== p157U2
$$ k_{2} = \sqrt{\dfrac{1261{,}8 \text{ [sic]}}{(0{,}85 + 0{,}15 \times 0{,}5) \times 322{,}8}\left(\dfrac{\pi^{2} \times 200000 \times 22185}{10 \times 610^{2}}\right)\left(\dfrac{0{,}36}{610 \times 2{,}564}\right)} = 3{,}38 > 0{,}38 $$

$$ \sqrt{\dfrac{\pi^{2}EI}{10L^{2}}\left(\dfrac{\Delta_{oH}}{1{,}7HL}\right)} = \sqrt{\dfrac{\pi^{2} \times 200000 \times 22185}{10 \times 610^{2}}\left(\dfrac{0{,}36}{1{,}7 \times 28{,}2 \times 610}\right)} = 0{,}38 $$

*Nota de transcripción:* $\sum P_u$ es 1281,6 kN en el resto del ejemplo; con ese valor $k_2$ da 3,41.

=== p158U1
$$ k_{2} = \sqrt{\dfrac{\dfrac{\pi^{2}EI}{10L^{2}}}{P_{u}}\left(\dfrac{\sum P_{u}}{\sum \dfrac{\pi^{2}EI}{10(k_{n2}L)^{2}}}\right)} = \sqrt{\dfrac{\dfrac{\pi^{2} \times 200000 \times 22185}{10 \times 610^{2}}}{322{,}8}\left(\dfrac{1281{,}6}{2 \times \dfrac{\pi^{2} \times 200000 \times 22185}{10 \times (2 \times 610)^{2}}}\right)} = 2{,}82 $$

=== p158U2
$$ P_{e2} = \dfrac{\pi^{2} \times 200000 \times 22185}{(2 \times 610)^{2}}(10)^{-1} = 2943\text{ kN} $$

=== p158U3
$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{e2}}} = \dfrac{1}{1 - \dfrac{1281{,}6}{2 \times 2943}} = 1{,}28 $$
