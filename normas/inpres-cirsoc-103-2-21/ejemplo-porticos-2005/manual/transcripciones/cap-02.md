=== p033U1
| Zona sísmica | Construcción según destino y funciones: Grupo A_o | Construcción según destino y funciones: Grupo A | Construcción según destino y funciones: Grupo B |
|---|---|---|---|
| 4 y 3 | 12 m | 30 m | 40 m |
| 2 y 1 | 16 m | 40 m | 55 m |

=== p034U1
$$ W_k = G_k + \eta L_k $$

=== p034U2
{{IMG}}

*Descripción de la figura:* esquema en elevación del edificio de 10 niveles con la carga W_k de cada nivel. La franja que corresponde a cada nivel llega hasta la mitad de los pisos contiguos. A la derecha, las cotas de los niveles en mm: 4500, 7700, 10900, 14100, 17200, 20300, 23400, 26500, 29500 y 32500.

=== p034U3
| Nivel | W_k [kN] | h_k [m] |
|---|---|---|
| 10 | 5900 | 32,50 |
| 9 | 6600 | 29,50 |
| 8 | 6600 | 26,50 |
| 7 | 6650 | 23,40 |
| 6 | 6700 | 20,30 |
| 5 | 6700 | 17,20 |
| 4 | 6750 | 14,10 |
| 3 | 6800 | 10,90 |
| 2 | 6800 | 7,70 |
| 1 | 7200 | 4,50 |

=== p035U1
$$ T = 2\pi \sqrt{ \dfrac{\sum_{i=1}^{n} W_i\, u_i^2}{g \sum_{i=1}^{n} \bar{F}_i\, u_i} } \qquad \text{(I)} $$

=== p035U2
$$ \bar{F}_i = \dfrac{W_i h_i}{\sum_{i=1}^{n} W_i h_i} $$

=== p036U1
$$ T_o = 2\pi \sqrt{ \dfrac{W_n u_n}{g \bar{F}_n} } \qquad \text{(II)} $$

=== p036U2
$$ T_{oe} = \dfrac{h_n}{100} \sqrt{ \dfrac{30}{l} + \dfrac{2}{1 + 30d} } \qquad \text{(III)} $$

=== p036U3
**Dirección Y**

| Nivel | W_i [KN] | h_i [m] | F̄_i [KN] | u_i [m] | W_i u_i^2 [KNm^2] | F̄_i u_i [KNm] |
|---|---|---|---|---|---|---|
| 10 | 5900 | 32,50 | 0,157 | 8,0000E-06 | 3,7760E-07 | 1,2550E-06 |
| 9 | 6600 | 29,50 | 0,159 | 7,0000E-06 | 3,2340E-07 | 1,1151E-06 |
| 8 | 6600 | 26,50 | 0,143 | 7,0000E-06 | 3,2340E-07 | 1,0017E-06 |
| 7 | 6650 | 23,40 | 0,127 | 6,0000E-06 | 2,3940E-07 | 7,6388E-07 |
| 6 | 6700 | 20,30 | 0,111 | 5,0000E-06 | 1,6750E-07 | 5,5639E-07 |
| 5 | 6700 | 17,20 | 0,094 | 4,0000E-06 | 1,0720E-07 | 3,7714E-07 |
| 4 | 6750 | 14,10 | 0,078 | 3,0000E-06 | 6,0750E-08 | 2,3360E-07 |
| 3 | 6800 | 10,90 | 0,061 | 3,0000E-06 | 6,1200E-08 | 1,8192E-07 |
| 2 | 6800 | 7,70 | 0,043 | 2,0000E-06 | 2,7200E-08 | 8,5677E-08 |
| 1 | 7200 | 4,50 | 0,027 | 0,0000E+00 | 0,0000E+00 | 0,0000E+00 |
| Suma | – | ∑ W_i h_i = 1222265 | – | – | 1,6877E-06 | 5,5704E-06 |

T_0 = 1,10 seg

=== p037U1
**Dirección X**

| Nivel | W_i [KN] | h_i [m] | F̄_i [KN] | u_i [m] | W_i u_i^2 [KNm^2] | F̄_i u_i [KNm] |
|---|---|---|---|---|---|---|
| 10 | 5900 | 32,50 | 0,157 | 8,0000E-06 | 3,7760E-07 | 1,2550E-06 |
| 9 | 6600 | 29,50 | 0,159 | 8,0000E-06 | 4,2240E-07 | 1,2744E-06 |
| 8 | 6600 | 26,50 | 0,143 | 7,0000E-06 | 3,2340E-07 | 1,0017E-06 |
| 7 | 6650 | 23,40 | 0,127 | 6,0000E-06 | 2,3940E-07 | 7,6388E-07 |
| 6 | 6700 | 20,30 | 0,111 | 5,0000E-06 | 1,6750E-07 | 5,5639E-07 |
| 5 | 6700 | 17,20 | 0,094 | 5,0000E-06 | 1,6750E-07 | 4,7142E-07 |
| 4 | 6750 | 14,10 | 0,078 | 4,0000E-06 | 1,0800E-07 | 3,1147E-07 |
| 3 | 6800 | 10,90 | 0,061 | 3,0000E-06 | 6,1200E-08 | 1,8192E-07 |
| 2 | 6800 | 7,70 | 0,043 | 2,0000E-06 | 2,7200E-08 | 8,5677E-08 |
| 1 | 7200 | 4,50 | 0,027 | 1,0000E-06 | 7,2000E-09 | 2,6508E-08 |
| Suma | – | ∑ W_i h_i = 1222265 | – | – | 1,9014E-06 | 5,9283E-06 |

T_0 = 1,14 seg

=== p037U2
$$ T_{oex} = 0{,}58\ seg \Rightarrow 1{,}25\, T_{oex} = 0{,}73\ seg $$

=== p037U3
$$ T_{oey} = 0{,}56\ seg \Rightarrow 1{,}25\, T_{oey} = 0{,}70\ seg $$

=== p039U1
$$ C = \dfrac{S_a\, \gamma_d}{R} $$

=== p039U2
| Valor | Dirección X – X | Dirección Y – Y |
|---|---|---|
| T_o [seg] | 0,73 | 0,70 |
| T_1 [seg] | 0,3 | 0,3 |
| T_2 [seg] | 0,6 | 0,6 |
| γ | 1 | 1 |
| μ | 6 | 6 |
| b | 1,05 | 1,05 |
| S_a | 0,92 | 0,95 |
| R | 6 | 6 |
| **C** | **0,15** | **0,16** |

T_{oex} = 0,58 seg; T_{ox} = 1,25 T_{oex}; T_{oey} = 0,56 seg; T_{oy} = 1,25 T_{oey}

=== p040U1
$$ V_o = C\, W $$

=== p040U51
$$ W = \sum_{i=1}^{n} W_i $$

=== p040U2
$$ V_{ox} = C_x\, W = 0{,}15333 \times 66700\ kN = 10227\ kN $$

=== p040U3
$$ V_{oy} = C_y\, W = 0{,}15833 \times 66700\ kN = 10561\ kN $$

=== p041U1
$$ F_k = \dfrac{W_k h_k}{\sum_{i=1}^{n} W_i h_i}\, V_o $$

=== p041U51
$$ V_k = \sum_{i=k}^{n} F_i $$

=== p041U2
{{IMG}}

**MODELACIÓN DEL EDIFICIO**

*Descripción de la figura:* a la izquierda, «Fuerzas sísmicas»: elevación del edificio con las fuerzas horizontales F_1 a F_{10}, crecientes hacia arriba, y las cargas W_1 a W_{10} de cada nivel. A la derecha, «Diagrama de esfuerzos de corte»: escalonado, desde V_{10} en el piso superior hasta V_1 = V_0 en la base.

=== p042U1
**Cargas gravitatorias – Fuerzas sísmicas – Esfuerzos de corte sísmicos**

| Nivel | W_k [KN] | h_k [m] | Dirección X–X: F_{kx} [KN] | Dirección X–X: V_{kx} [KN] | Dirección Y–Y: F_{ky} [KN] | Dirección Y–Y: V_{ky} [KN] |
|---|---|---|---|---|---|---|
| 10 | 5900 | 32,50 | 1604 | 1604 | 1657 | 1657 |
| 9 | 6600 | 29,50 | 1629 | 3234 | 1682 | 3339 |
| 8 | 6600 | 26,50 | 1463 | 4697 | 1511 | 4850 |
| 7 | 6650 | 23,40 | 1302 | 5999 | 1345 | 6195 |
| 6 | 6700 | 20,30 | 1138 | 7137 | 1175 | 7370 |
| 5 | 6700 | 17,20 | 964 | 8102 | 996 | 8366 |
| 4 | 6750 | 14,10 | 796 | 8898 | 822 | 9188 |
| 3 | 6800 | 10,90 | 620 | 9518 | 640 | 9828 |
| 2 | 6800 | 7,70 | 438 | 9956 | 452 | 10281 |
| 1 | 7200 | 4,50 | 271 | 10227 | 280 | 10561 |

∑ W_k × h_k = 1222265; V_{ox} = 10227 KN; V_{oy} = 10561 KN

=== p043U1
$$ \theta_{sk} = \dfrac{\delta_k - \delta_{k-1}}{h_{sk}} = \dfrac{\Delta_{sk}}{h_{sk}} $$

=== p044U1
| Condición de | Grupo de la construcción: A_o | Grupo de la construcción: A | Grupo de la construcción: B |
|---|---|---|---|
| Dañabilidad (D) | 0,010 | 0,011 | 0,014 |
| No Dañabilidad (ND) | 0,010 | 0,015 | 0,019 |

=== p044U2
{{IMG}}

*Descripción de la figura:* a la derecha de cada planilla, «Esquema Edificio»: elevación de los 10 niveles y, al lado, el diagrama de «Deformaciones» con los desplazamientos δ_1 a δ_{10}, crecientes hacia arriba.

**Dirección Y**

| Nivel | h_{sk} [cm] | δ_k [cm] | Δ_{sk} = δ_k − δ_{k−1} [cm] | μ | θ_{sk} |
|---|---|---|---|---|---|
| 10 | 300 | 8,60 | 0,40 | 6 | 0,0080 |
| 9 | 300 | 8,20 | 0,70 | 6 | 0,0140 |
| 8 | 300 | 7,50 | 0,80 | 6 | 0,0160 |
| 7 | 310 | 6,70 | 0,80 | 6 | 0,0155 |
| 6 | 310 | 5,90 | 0,90 | 6 | 0,0174 |
| 5 | 310 | 5,00 | 0,90 | 6 | 0,0174 |
| 4 | 320 | 4,10 | 1,00 | 6 | 0,0188 |
| 3 | 320 | 3,10 | 0,90 | 6 | 0,0169 |
| 2 | 320 | 2,20 | 1,00 | 6 | 0,0188 |
| 1 | 450 | 1,20 | 1,20 | 6 | 0,0160 |

**Dirección X**

| Nivel | h_{sk} [cm] | δ_k [cm] | Δ_{sk} = δ_k − δ_{k−1} [cm] | μ | θ_{sk} |
|---|---|---|---|---|---|
| 10 | 300 | 8,80 | 0,40 | 6 | 0,0080 |
| 9 | 300 | 8,40 | 0,60 | 6 | 0,0120 |
| 8 | 300 | 7,80 | 0,90 | 6 | 0,0180 |
| 7 | 310 | 6,90 | 0,80 | 6 | 0,0155 |
| 6 | 310 | 6,10 | 1,00 | 6 | 0,0194 |
| 5 | 310 | 5,10 | 0,90 | 6 | 0,0174 |
| 4 | 320 | 4,20 | 1,00 | 6 | 0,0188 |
| 3 | 320 | 3,20 | 1,00 | 6 | 0,0188 |
| 2 | 320 | 2,20 | 0,90 | 6 | 0,0169 |
| 1 | 450 | 1,30 | 1,30 | 6 | 0,0173 |

*Nota de transcripción:* θ_{sk} = μ Δ_{sk}/h_{sk}: los desplazamientos δ_k de estas planillas todavía no están multiplicados por la ductilidad. En la dirección X, el nivel 6 da 0,0194, apenas por encima del límite de 0,019.

*Descripción de la figura:* junto a cada planilla, un esquema del edificio con los desplazamientos δ_1 a δ_{10} de los niveles.
