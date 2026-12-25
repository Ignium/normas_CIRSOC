=== p139U1
| Dirección | Nivel | Tabique | Espesor [mm] | Longitud [mm] | Armadura dispuesta (total) |
|---|---|---|---|---|---|
| X - X | 1 | TX11 a TX61 | 400 | 7000 | 106 φ25 |
| X - X | 4 | TX14 a TX64 | 300 | 7000 | 84 φ25 |
| X - X | 8 | TX18 a TX68 | 200 | 7000 | 56 φ16 |
| Y - Y | 1 | TY11 a TY81 | 400 | 8000 | 88 φ20 |
| Y - Y | 4 | TY14 a TY84 | 300 | 8000 | 58 φ20 |
| Y - Y | 8 | TY18 a TY88 | 200 | 8000 | 40 φ16 |

=== p140U1
{{IMG}}

*Descripción de la figura:* pantalla de ETABS con la elevación, la planta y el cuadro «General Reinforcing Pier Section – Flexural Check (UBC97)». Story ID: STORY1; Pier ID: PX11; X Loc: 8; Y Loc: 0; unidades KN-m; RLLF = 0,500.

Verificación a flexión (Flexural Check for P-M2-M3):

| Station Location | D/C Ratio | Flexural Combo | Pu | M2u | M3u |
|---|---|---|---|---|---|
| Top | 0,704 | COMB4 | 2162,208 | 0,000 | 37655,502 |
| Bottom | 1,004 | COMB4 | 2518,459 | 0,000 | 53703,047 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 17,226 | COMB10 | 1531,930 | 37649,159 | 3567,285 | 1172,886 | 3567,285 |
| Bot Leg 1 | 19,463 | COMB10 | 1799,119 | 53701,942 | 3567,285 | 862,011 | 3567,285 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | 1,050 | COMB10 | 1531,930 | 37649,159 | 3567,285 | 0,0190 |
| Bot Leg 1 | 1,050 | COMB10 | 1799,119 | 53701,942 | 3567,285 | 0,0223 |

Mensaje del programa: «Design Inadequacy Message: Pier is overstressed in flexure !!»

=== p140U2
{{IMG}}

*Descripción de la figura:* pantalla de ETABS con el cuadro «General Reinforcing Pier Section – Flexural Check (UBC97)». Story ID: STORY4; Pier ID: PX1; X Loc: 8; Y Loc: 0; unidades KN-m; RLLF = 1,000.

Verificación a flexión (Flexural Check for P-M2-M3):

| Station Location | D/C Ratio | Flexural Combo | Pu | M2u | M3u |
|---|---|---|---|---|---|
| Top | 0,485 | COMB4 | 1365,945 | 0,000 | 21116,584 |
| Bottom | 0,706 | COMB4 | 1555,946 | 0,000 | 30800,516 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 11,413 | COMB10 | 959,587 | 21110,831 | 3029,159 | 1046,237 | 3029,159 |
| Bot Leg 1 | 15,237 | COMB10 | 1102,088 | 30804,140 | 3029,159 | 911,210 | 3029,159 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB4 | 1365,945 | 21116,584 | 3026,229 | 0,0216 |
| Bot Leg 1 | 1,050 | COMB10 | 1102,088 | 30804,140 | 3029,159 | 0,0175 |

=== p141U1
{{IMG}}

*Descripción de la figura:* pantalla de ETABS con el cuadro «General Reinforcing Pier Section – Flexural Design (UBC97)». Story ID: STORY8; Pier ID: PX1; X Loc: 8; Y Loc: 0; unidades KN-m; RLLF = 1,000.

Diseño a flexión (Flexural Design for P-M2-M3):

| Station Location | Required Reinf Ratio | Current Reinf Ratio | Flexural Combo | Pu | M2u | M3u | Pier Ag |
|---|---|---|---|---|---|---|---|
| Top | 0,0025 | 0,0106 | COMB10 | 318,674 | 0,000 | 3352,333 | 1,400 |
| Bottom | 0,0046 | 0,0106 | COMB10 | 410,706 | 0,000 | 8165,776 | 1,400 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 5,000 | COMB10 | 318,674 | 3352,333 | 1552,723 | 697,491 | 1392,482 |
| Bot Leg 1 | 5,000 | COMB10 | 410,706 | 8165,776 | 1552,723 | 697,491 | 1392,482 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB4 | 462,010 | 3358,226 | 1549,806 | 0,0113 |
| Bot Leg 1 | Not Needed | COMB4 | 584,719 | 8162,624 | 1549,806 | 0,0144 |

=== p142U1
{{IMG}}

*Descripción de la figura:* pantalla de ETABS con el cuadro «General Reinforcing Pier Section – Flexural Check (UBC97)». Story ID: STORY1; Pier ID: PY5; X Loc: 15,5; Y Loc: 8,5; unidades KN-m; RLLF = 1,000.

Verificación a flexión (Flexural Check for P-M2-M3):

| Station Location | D/C Ratio | Flexural Combo | Pu | M2u | M3u |
|---|---|---|---|---|---|
| Top | 0,697 | COMB8 | 3144,194 | 0,000 | 28131,472 |
| Bottom | 1,028 | COMB8 | 3449,553 | 0,000 | 39559,221 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 10,000 | COMB5 | 4779,450 | 28023,344 | 2559,091 | 1594,266 | 3182,816 |
| Bot Leg 1 | 10,000 | COMB5 | 5186,595 | 39539,254 | 2559,091 | 1287,419 | 2875,970 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB6 | 4779,450 | 25426,904 | 2342,400 | 0,0608 |
| Bot Leg 1 | Not Needed | COMB6 | 5186,595 | 35967,706 | 2342,400 | 0,0659 |

Mensaje del programa: «Design Inadequacy Message: Pier is overstressed in flexure !!»

=== p142U2
{{IMG}}

*Descripción de la figura:* pantalla de ETABS con el cuadro «General Reinforcing Pier Section – Flexural Check (UBC97)». Story ID: STORY4; Pier ID: PY5; X Loc: 15,5; Y Loc: 8,5; unidades KN-m; RLLF = 0,600.

Verificación a flexión (Flexural Check for P-M2-M3):

| Station Location | D/C Ratio | Flexural Combo | Pu | M2u | M3u |
|---|---|---|---|---|---|
| Top | 0,458 | COMB8 | 2108,798 | 0,000 | 15571,755 |
| Bottom | 0,717 | COMB8 | 2271,656 | 0,000 | 22679,567 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 7,500 | COMB5 | 3231,696 | 15478,309 | 2268,919 | 1195,699 | 2387,112 |
| Bot Leg 1 | 7,500 | COMB5 | 3448,840 | 22738,850 | 2268,919 | 1195,699 | 2387,112 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB6 | 3231,696 | 14030,637 | 2074,635 | 0,0541 |
| Bot Leg 1 | 1,200 | COMB7 | 2271,656 | −1167,428 | −44,727 | 0,0380 |

=== p143U1
{{IMG}}

*Descripción de la figura:* pantalla de ETABS con el cuadro «Uniform Reinforcing Pier Section – Flexural Design (UBC97)». Story ID: STORY8; Pier ID: PY55; X Loc: 15,5; Y Loc: 8,5; unidades KN-m; RLLF = 0,600.

Diseño a flexión (Flexural Design for P-M2-M3):

| Station Location | Required Reinf Ratio | Current Reinf Ratio | Flexural Combo | Pu | M2u | M3u | Pier Ag |
|---|---|---|---|---|---|---|---|
| Top | 0,0025 | 0,0029 | COMB10 | 830,481 | 0,000 | −21,475 | 1,600 |
| Bottom | 0,0025 | 0,0029 | COMB10 | 935,660 | 0,000 | 410,141 | 1,600 |

Diseño al corte (Shear Design):

| Station Location | Rebar cm^2/m | Shear Combo | Pu | Mu | Vu | Capacity phi Vc | Capacity phi Vn |
|---|---|---|---|---|---|---|---|
| Top Leg 1 | 5,000 | COMB5 | 1283,522 | 2239,487 | 1228,941 | 797,133 | 1591,408 |
| Bot Leg 1 | 5,000 | COMB5 | 1423,761 | 6049,203 | 1228,941 | 797,133 | 1591,408 |

Verificación de elementos de borde (Boundary Element Check):

| Station Location | B-Zone Length | B-Zone Combo | Pu | Mu | Vu | Pu/Po |
|---|---|---|---|---|---|---|
| Top Leg 1 | Not Needed | COMB6 | 1283,522 | 2002,820 | 1129,031 | 0,0361 |
| Bot Leg 1 | Not Needed | COMB6 | 1423,761 | 5502,817 | 1129,031 | 0,0400 |
