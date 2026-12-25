=== p024U1
| Zona Sísmica | Grupo A_o | Grupo A | Grupo B |
|---|---|---|---|
| 4 y 3 | 12 m | 30 m | 40 m |
| 2 y 1 | 16 m | 40 m | 55 m |

=== p025U1
{{IMG}}

*Descripción de la figura:* esquema en elevación del edificio con las cargas W1 a W10 concentradas en los niveles 1 a 10. Alturas de piso desde la base: 4,5 m; 3,2 m; 3,2 m; 3,2 m; 3,1 m; 3,1 m; 3,1 m; 3,1 m; 3 m y 3 m. Cotas rotuladas (mm): 4500, 7700, 10900, 14100, 17200, 20300, 23400, 27500 [sic], 30500 [sic] y 32500.

*Nota de transcripción:* según las alturas de piso y la planilla, las cotas de los niveles 8 y 9 son 26,5 m y 29,5 m; la figura del original dice 27500 y 30500.

=== p025U2
| Nivel | W_k [KN] | H_k [m] |
|---|---|---|
| 10 | 6370 | 32,5 |
| 9 | 6750 | 29,5 |
| 8 | 6750 | 26,5 |
| 7 | 7100 | 23,4 |
| 6 | 7100 | 20,3 |
| 5 | 7150 | 17,2 |
| 4 | 7150 | 14,1 |
| 3 | 7600 | 10,9 |
| 2 | 7600 | 7,7 |
| 1 | 8200 | 4,5 |
| W total | 71770 |  |

=== p026U1
$$ T = 2\pi \sqrt{\dfrac{\sum_{i=1}^{n} W_i\, u_i^2}{g \sum_{i=1}^{n} \bar{F}_i\, u_i}} \qquad \text{(I)} $$

=== p026U2
u_i: Desplazamiento estático del nivel (i) provocado por el sistema de fuerzas horizontales normalizadas F̄_i actuando>>

=== p026U3
$$ \bar{F}_i = \dfrac{W_i h_i}{\sum_{i=1}^{n} W_i h_i} $$

=== p026U4
$$ T_0 = 2\pi \sqrt{\dfrac{W_n u_n}{g \bar{F}_n}} \qquad \text{(II)} $$

=== p027U1
$$ T_{oe} = \dfrac{h_n}{100} \sqrt{\dfrac{30}{l} + \dfrac{2}{1 + 30d}} \qquad \text{(III)} $$

=== p027U2
**Dirección X**

| Nivel | W_i [KN] | h_i [m] | F̄_i [KN] | Dirección X-X: u_i [m] | Dirección X-X: W_i u_i^2 [KNm^2] | Dirección X-X: F̄_i u_i [KNm] | T_o [seg] |
|---|---|---|---|---|---|---|---|
| 10 | 6370 | 32,5 | 0,159575 | 0,0000047 | 1,40713E-07 | 7,50004E-07 | 0,82 |
| 9 | 6750 | 29,5 | 0,153486 | 0,0000041 | 1,13468E-07 | 6,29292E-07 | 0,82 |
| 8 | 6750 | 26,5 | 0,137877 | 0,0000034 | 7,803E-08 | 4,68783E-07 | 0,82 |
| 7 | 7100 | 23,4 | 0,128061 | 0,0000028 | 5,5664E-08 | 3,58571E-07 | 0,82 |
| 6 | 7100 | 20,3 | 0,111096 | 0,0000022 | 3,4364E-08 | 2,44411E-07 | 0,82 |
| 5 | 7150 | 17,2 | 0,094793 | 0,0000017 | 2,06635E-08 | 1,61148E-07 | 0,82 |
| 4 | 7150 | 14,1 | 0,077708 | 0,0000012 | 1,0296E-08 | 9,32501E-08 | 0,82 |
| 3 | 7600 | 10,9 | 0,063853 | 0,0000007 | 3,724E-09 | 4,46973E-08 | 0,82 |
| 2 | 7600 | 7,7 | 0,045107 | 0,0000004 | 1,216E-09 | 1,80429E-08 | 0,82 |
| 1 | 8200 | 4,5 | 0,028443 | 0,0000001 | 8,2E-11 | 2,84426E-09 | 0,82 |
| ΣW_i h_i | 1297350 |  |  |  | 4,5822E-07 | 2,77104E-06 | 0,82 |

=== p028U1
**Dirección Y**

| Nivel | W_i [KN] | h_i [m] | F̄_i [KN] | Dirección Y-Y: u_i [m] | Dirección Y-Y: W_i u_i^2 [KNm^2] | Dirección Y-Y: F̄_i u_i [KNm] | T_o [seg] |
|---|---|---|---|---|---|---|---|
| 10 | 6370 | 32,5 | 0,159575 | 0,0000025 | 3,98125E-08 | 3,98938E-07 | 0,59 |
| 9 | 6750 | 29,5 | 0,153486 | 0,0000021 | 2,97675E-08 | 3,2232E-07 | 0,59 |
| 8 | 6750 | 26,5 | 0,137877 | 0,0000018 | 2,187E-08 | 2,48179E-07 | 0,59 |
| 7 | 7100 | 23,4 | 0,128061 | 0,0000015 | 1,5975E-08 | 1,92092E-07 | 0,59 |
| 6 | 7100 | 20,3 | 0,111096 | 0,0000012 | 1,0224E-08 | 1,33315E-07 | 0,59 |
| 5 | 7150 | 17,2 | 0,094793 | 0,0000009 | 5,7915E-09 | 8,53139E-08 | 0,59 |
| 4 | 7150 | 14,1 | 0,077708 | 0,0000006 | 2,574E-09 | 4,6625E-08 | 0,59 |
| 3 | 7600 | 10,9 | 0,063853 | 0,0000004 | 1,216E-09 | 2,55413E-08 | 0,59 |
| 2 | 7600 | 7,7 | 0,045107 | 0,0000002 | 3,04E-10 | 9,02147E-09 | 0,59 |
| 1 | 8200 | 4,5 | 0,028443 | 0,0000001 | 8,2E-11 | 2,84426E-09 | 0,59 |
| ΣW_i h_i | 1297350 |  |  |  | 1,27617E-07 | 1,46419E-06 | 0,59 |

=== p028U2
Utilizando el programa **ETABS 8.1.3** no lineal, se obtuvieron los desplazamientos u_i aplicando las fuerzas normalizadas F̄_i en cada una>>

=== p028U3
| Modo | Dirección | Periodo (seg) |
|---|---|---|
| 1 | X | 0,816 |
| 2 | Y | 0,595 |
| 3 | comb. | 0,531 |

=== p030U1
$$ C_s = \dfrac{S_a\, \gamma_d}{R} $$

=== p031U1
| Parámetro | Dirección X-X | Dirección Y-Y |
|---|---|---|
| T_o [seg] | 0,63 | 0,57 |
| T_1 [seg] | 0,30 | 0,30 |
| T_2 [seg] | 0,60 | 0,60 |
| γ_d | 1,00 | 1,00 |
| μ | 4,00 | 4,00 |
| b | 1,05 | 1,05 |
| S_a | 1,02 | 1,05 |
| R | 4,00 | 4,00 |
| C | 0,25 | 0,26 |

=== p031U2
$$ W = \sum_{i=1}^{n} W_i $$

=== p032U1
$$ F_k = \dfrac{W_k h_k}{\sum_{i=1}^{n} W_i h_i}\, V_o $$

=== p032U2
$$ V_k = \sum_{i=k}^{n} F_i $$

=== p033U1
**Cargas gravitatorias – Fuerzas sísmicas – Esfuerzos de corte sísmicos**

| Nivel | W_k [KN] | h_k [KN] [sic] | X-X: V_{ox} [KN] | X-X: F_{kx} [KN] | X-X: V_{kx} [KN] | Y-Y: V_{oy} [KN] | Y-Y: F_{ky} [KN] | Y-Y: V_{ky} [KN] |
|---|---|---|---|---|---|---|---|---|
| 10 | 6370 | 32,5 | 17943 | 2863 | 2863 | 18660 | 2978 | 2978 |
| 9 | 6750 | 29,5 | 17943 | 2754 | 5617 | 18660 | 2864 | 5842 |
| 8 | 6750 | 26,5 | 17943 | 2474 | 8091 | 18660 | 2573 | 8415 |
| 7 | 7100 | 23,4 | 17943 | 2298 | 10389 | 18660 | 2390 | 10804 |
| 6 | 7100 | 20,3 | 17943 | 1993 | 12382 | 18660 | 2073 | 12877 |
| 5 | 7150 | 17,2 | 17943 | 1701 | 14083 | 18660 | 1769 | 14646 |
| 4 | 7150 | 14,1 | 17943 | 1394 | 15478 | 18660 | 1450 | 16096 |
| 3 | 7600 | 10,9 | 17943 | 1146 | 16623 | 18660 | 1192 | 17288 |
| 2 | 7600 | 7,7 | 17943 | 809 | 17433 | 18660 | 842 | 18129 |
| 1 | 8200 | 4,5 | 17943 | 510 | 17943 | 18660 | 531 | 18660 |

Total W_k × h_k = 1297350

*Nota de transcripción:* el encabezado de h_k dice «[KN]» en el original; los valores son alturas en metros.

=== p033U2
{{IMG}}

*Descripción de la figura:* esquema en elevación del edificio con las cargas W1 a W10 y las fuerzas sísmicas horizontales F1 a F10 aplicadas en los niveles 1 a 10, crecientes hacia arriba. Tiene las mismas alturas de piso y cotas que la figura del punto 1.1.1. c.1, con las mismas diferencias en los niveles 8 (27500) y 9 (30500).

=== p033U3
{{IMG}}

*Descripción de la figura:* diagrama escalonado de esfuerzos de corte por piso, desde V10 en el último nivel hasta V1 = V0 en la base.

=== p034U1
| Nivel | Carga | V_X [KN] | V_Y [KN] |
|---|---|---|---|
| 10 | FX | -2961,18 | 0 |
| 10 | FY | 0 | -3079,62 |
| 9 | FX | -5658 | 0 |
| 9 | FY | 0 | -5884,16 |
| 8 | FX | -8090,69 | 0 |
| 8 | FY | 0 | -8414,47 |
| 7 | FX | -10395,35 | 0 |
| 7 | FY | 0 | -10811,33 |
| 6 | FX | -12524,1 | 0 |
| 6 | FY | 0 | -13025,22 |
| 5 | FX | -14327,76 | 0 |
| 5 | FY | 0 | -14901,03 |
| 4 | FX | -15814,71 | 0 |
| 4 | FY | 0 | -16447,46 |
| 3 | FX | -17045,09 | 0 |
| 3 | FY | 0 | -17727,05 |
| 2 | FX | -17967,43 | 0 |
| 2 | FY | 0 | -18686,28 |
| 1 | FX | -18553,77 | 0 |
| 1 | FY | 0 | -19296,06 |

=== p035U1
| Nivel | Dirección X: cantidad de tabiques | Dirección X: V_{kx} [KN] | Dirección Y: cantidad de tabiques | Dirección Y: V_{ky} [KN] |
|---|---|---|---|---|
| 10 | 6 | 477,2 | 8 | 372,2 |
| 9 | 6 | 936,2 | 8 | 730,2 |
| 8 | 6 | 1348,5 | 8 | 1051,8 |
| 7 | 6 | 1731,5 | 8 | 1350,5 |
| 6 | 6 | 2063,7 | 8 | 1609,6 |
| 5 | 6 | 2347,2 | 8 | 1830,8 |
| 4 | 6 | 2579,6 | 8 | 2012,0 |
| 3 | 6 | 2770,5 | 8 | 2160,9 |
| 2 | 6 | 2905,4 | 8 | 2266,2 |
| 1 | 6 | 2990,5 | 8 | 2332,5 |

=== p036U1
$$ Q_{tor\,i} = M_{tor\,i}\, \dfrac{K_i\, d_i}{\sum K_i\, d_i^2} $$

=== p037U1
| Corte tr, V_{kx} [KN] | Corte tr, V_{ky} [KN] | Excent, x [m] | Excent, y [m] | Mtkx por piso (+-) [KNm] | Mtky por piso (+-) [KNm] | Corte rotacional por tabique: Tab, s/x (T1,T2,T5,T6) | Corte rotacional por tabique: Tab, s/y (T1,T2,T7,T8) | Corte rotacional por tabique: Tab, s/y (T3,T4,T5,T6) |
|---|---|---|---|---|---|---|---|---|
| 2863 | 2978 | 3,10 | 2,45 | 8876 | 7295 | 143 | 144 | 26 |
| 5617 | 5842 | 3,10 | 2,45 | 17413 | 14312 | 281 | 283 | 52 |
| 8091 | 8415 | 3,10 | 2,45 | 25083 | 20616 | 405 | 407 | 75 |
| 10389 | 10804 | 3,10 | 2,45 | 32206 | 26470 | 519 | 523 | 96 |
| 12382 | 12877 | 3,10 | 2,45 | 38385 | 31549 | 619 | 623 | 114 |
| 14083 | 14646 | 3,10 | 2,45 | 43658 | 35883 | 704 | 708 | 130 |
| 15478 | 16096 | 3,10 | 2,45 | 47980 | 39435 | 774 | 779 | 143 |
| 16623 | 17288 | 3,10 | 2,45 | 51532 | 42355 | 831 | 836 | 154 |
| 17433 | 18129 | 3,10 | 2,45 | 54041 | 44417 | 872 | 877 | 161 |
| 17943 | 18660 | 3,10 | 2,45 | 55623 | 45717 | 897 | 903 | 166 |

Las filas van del nivel 10 (primera) al nivel 1 (última), como en las demás planillas; el original no las numera.

=== p037U2
| Piso | Corte traslacional: V_{kx} [KN] | Corte traslacional: V_{ky} [KN] | Corte rotacional: P1X [KN] | Corte rotacional: P5Y [KN] | Corte/tab: P1X [KN] | Corte/tab: P5Y [KN] | Fuerza/tab: P1X [KN] | Fuerza/tab: P5Y [KN] |
|---|---|---|---|---|---|---|---|---|
| 10 | 477,2 | 372,2 | 143,2 | 26,5 | 620,4 | 398,7 | 620,4 | 398,7 |
| 9 | 936,2 | 730,2 | 280,9 | 51,9 | 1217,1 | 782,1 | 596,7 | 383,5 |
| 8 | 1348,5 | 1051,8 | 404,6 | 74,8 | 1753,1 | 1126,6 | 536,0 | 344,5 |
| 7 | 1731,5 | 1350,5 | 519,4 | 96,0 | 2250,9 | 1446,5 | 497,9 | 319,9 |
| 6 | 2063,7 | 1609,6 | 619,1 | 114,4 | 2682,8 | 1724,0 | 431,9 | 277,5 |
| 5 | 2347,2 | 1830,8 | 704,2 | 130,1 | 3051,4 | 1960,9 | 368,5 | 236,8 |
| 4 | 2579,6 | 2012,0 | 773,9 | 143,0 | 3353,5 | 2155,0 | 302,1 | 194,1 |
| 3 | 2770,5 | 2160,9 | 831,2 | 153,6 | 3601,7 | 2314,5 | 248,2 | 159,5 |
| 2 | 2905,4 | 2266,2 | 871,6 | 161,1 | 3777,1 | 2427,2 | 175,4 | 112,7 |
| 1 | 2990,5 | 2332,5 | 897,1 | 165,8 | 3887,6 | 2498,3 | 110,6 | 71,1 |
| Suma |  |  |  |  |  |  | 3887,6 | 2498,3 |

=== p038U1
$$ \theta_{sk} = \dfrac{\delta_k - \delta_{k-1}}{h_{sk}} = \dfrac{\Delta_{sk}}{h_{sk}} $$

=== p038U2
δ_k, δ_{k−1}: Desplazamientos horizontales totales correspondientes al>>

=== p039U1
| Condición | Grupo de la construcción: A_o | Grupo de la construcción: A | Grupo de la construcción: B |
|---|---|---|---|
| Dañabilidad (D) | 0,010 | 0,011 | 0,014 |
| No Dañabilidad (ND) | 0,010 | 0,015 | 0,019 |

=== p039U2
**Dirección X**

| Nivel | h_{sk} [cm] | δ_{sk} [cm] | μ | Δ_{sk} = δ_k − δ_{k−1} | θ_{sk} |
|---|---|---|---|---|---|
| 10 | 300 | 8,89 | 4 | 4,76 | 0,0159 |
| 9 | 300 | 7,70 | 4 | 4,72 | 0,0157 |
| 8 | 300 | 6,52 | 4 | 4,36 | 0,0145 |
| 7 | 310 | 5,43 | 4 | 4,84 | 0,0156 |
| 6 | 310 | 4,22 | 4 | 4,20 | 0,0135 |
| 5 | 310 | 3,17 | 4 | 3,80 | 0,0123 |
| 4 | 320 | 2,22 | 4 | 3,28 | 0,0103 |
| 3 | 320 | 1,40 | 4 | 2,60 | 0,0081 |
| 2 | 320 | 0,75 | 4 | 1,88 | 0,0059 |
| 1 | 450 | 0,28 | 4 | 1,12 | 0,0025 |

*Nota de transcripción:* los valores de Δ_{sk} ya incluyen la multiplicación por la ductilidad μ = 4, aunque el encabezado del original no la indique.

=== p040U1
**Dirección Y**

| Nivel | h_{sk} [cm] | δ_{sk} [cm] | μ | Δ_{sk} = δ_k − δ_{k−1} | θ_{sk} |
|---|---|---|---|---|---|
| 10 | 300 | 4,67 | 4 | 2,44 | 0,0081 |
| 9 | 300 | 4,06 | 4 | 2,48 | 0,0083 |
| 8 | 300 | 3,44 | 4 | 2,48 | 0,0083 |
| 7 | 310 | 2,82 | 4 | 2,32 | 0,0075 |
| 6 | 310 | 2,24 | 4 | 2,24 | 0,0072 |
| 5 | 310 | 1,68 | 4 | 2,00 | 0,0065 |
| 4 | 320 | 1,18 | 4 | 1,72 | 0,0054 |
| 3 | 320 | 0,75 | 4 | 1,36 | 0,0043 |
| 2 | 320 | 0,41 | 4 | 1,00 | 0,0031 |

*Nota de transcripción:* la planilla del original no incluye el nivel 1 en la dirección Y.

=== p040U2
{{IMG}}

*Descripción de la figura:* pórtico esquemático de 10 niveles y, a su derecha, la deformada lateral con los desplazamientos δ1 a δ10, crecientes con la altura.
