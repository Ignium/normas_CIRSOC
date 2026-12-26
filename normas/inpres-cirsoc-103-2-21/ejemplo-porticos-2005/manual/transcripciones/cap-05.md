=== p101U1
{{IMG}}

**DETALLE GENERAL DE VIGAS. Valores adoptados:**

- Materiales: hormigón **H 25 (f'_c = 25 MPa)**; acero **ADN 420 (f_y = f_{yt} = 420 MPa)**.
- Recubrimientos: armaduras superior e inferior, **40 mm**; armaduras laterales, **20 mm**.
- Distancia d': **d' = (30 + 10 + 20/2) mm = 50 mm**.

**Nota:** para la determinación de la distancia d' se ha asumido que el diámetro de las barras longitudinales es d_b = 20 mm y el diámetro de la barra del estribo exterior, d_s = 10 mm.

*Descripción de la figura:* sección de viga b_w × h_b con cuatro barras arriba (A'_s) y cuatro abajo (A_s) de diámetro d_b, barras laterales constructivas d_{b(const)}, estribo exterior d_{s(ext)} y estribo interior d_{s(int)} ≤ d_{s(ext)}. Medidas en mm: 30 de recubrimiento, 10 de estribo y 20 de barra arriba y abajo; 20 a los costados.

=== p102U1
$$ d = 800 - 40 - \dfrac{20}{2} = 750\ mm $$

=== p102U2
$$ d' = 40 + \dfrac{20}{2} = 50\ mm $$

=== p102U3
$$ \phi M_n = \phi A_s f_y (d - d') $$

=== p103U3
$$ A_s = \dfrac{371{,}3\ kNm}{0{,}9 \times 420\ MPa \times (750 - 50) mm} \times 100^3 $$

=== p103U4
$$ A_s = 1403\ mm^2 $$

=== p103U5
$$ \text{Integración: } (4 d_b 20 + 1 d_b 16) \Rightarrow A_{s\,real} = 1458\ mm^2 $$

=== p103U6
$$ \phi M_n^{(+)} = \dfrac{0{,}9 \times 1458\ mm^2 \times 420\ MPa \times (750 - 50) mm}{100^3} $$

=== p103U7
$$ \phi M_n^{(+)} = 385{,}7\ kNm $$

=== p103U8
$$ A'_s = \dfrac{371{,}3\ kNm}{0{,}9 \times 420\ MPa \times (750 - 50) mm} \times 100^3 $$

=== p103U9
$$ A'_s = 1403\ mm^2 $$

=== p103U10
$$ \text{Integración: } (4 d_b 20 + 1 d_b 16) \Rightarrow A_{s\,real} = 1458\ mm^2 $$

=== p103U11
$$ \phi M_n^{(-)} = \dfrac{0{,}9 \times 1458\ mm^2 \times 420\ MPa \times (750 - 50) mm}{100^3} $$

=== p103U12
$$ \phi M_n^{(-)} = 385{,}7\ kNm $$

=== p104U1
**Planilla C1.1: CAPACIDAD FLEXIONAL REAL DE VIGAS (M_n^{(−)}; M_n^{(+)}) A CARAS DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V + E_H**

| Viga | M_c^{(+)} redistribuido [kNm] | M_c^{(−)} redistribuido [kNm] | d [mm] | d' [mm] | d − d' [mm] | φ | f_y [MPa] | A_s necesaria, arriba [mm^2] | A'_s necesaria, abajo [mm^2] | Armadura arriba (n.º d_b) | Armadura abajo (n.º d_b) | A_s real, arriba [mm^2] | A'_s real, abajo [mm^2] | φ M_n^{(+)} de diseño [kNm] | φ M_n^{(−)} de diseño [kNm] | M_n^{(+)} real [kNm] | M_n^{(−)} real [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 149 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 150 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 151 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 152 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 153 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |

=== p105U1
$$ M_n^{(+)} = \dfrac{385{,}7\ kNm}{0{,}9} = 428{,}6\ kNm $$

=== p105U2
$$ M_n^{(-)} = \dfrac{385{,}7\ kNm}{0{,}9} = 428{,}6\ kNm $$

=== p106U1
$$ (1{,}2 D + 0{,}5 L + E_V) $$

=== p106U2
$$ (0{,}9 D - E_V) $$

=== p106U6
$$ \text{Sismo izquierda: } (1{,}2 D + 0{,}5 L + E_V + \overrightarrow{E}_H);\; (0{,}9 D - E_V + \overrightarrow{E}_H) $$

=== p106U7
$$ \text{Sismo derecha: } (1{,}2 D + 0{,}5 L + E_V - \overleftarrow{E}_H);\; (0{,}9 D - E_V - \overleftarrow{E}_H) $$

=== p107U1
**Fig. C: Momentos de flexión a caras de columnas [kNm]**

{{IMG}}

| Estado de carga | V148 izq. | V148 der. | V149 izq. | V149 der. | V150 izq. | V150 der. | V151 izq. | V151 der. | V152 izq. | V152 der. | V153 izq. | V153 der. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,2 D + 0,5 L + E_V (permanentes; sobrecargas; sismo vertical) | 18,3 | 20,5 | 20,5 | 22,7 | 40,1 | 40,1 | 40,1 | 40,1 | 22,7 | 20,5 | 20,5 | 18,3 |
| 0,9 D − E_V (permanentes; sismo vertical) | 7,6 | 8,5 | 8,5 | 9,3 | 16,1 | 16,1 | 16,1 | 16,1 | 9,3 | 8,5 | 8,5 | 7,6 |

*Descripción de la figura:* diagramas de momentos de las vigas V148 a V153 como simplemente apoyadas, para los dos estados de carga. Están dibujados del lado superior, para usarlos como líneas de referencia en las figuras D y E. El «Detalle 1» amplía el encuentro de V149 y V150 con la columna C14.

=== p108U1
**Fig. D: Diagrama envolvente de momentos de flexión nominales «M_n» [kNm] (Sismo izquierda – E⃗_H)**

{{IMG}}

*Descripción de la figura:* dos diagramas de las vigas V148 a V153. (1) Momentos de flexión a caras de columnas, con líneas de referencia 1,2 D + 0,5 L + E_V y 0,9 D − E_V. (2) Momentos de flexión a caras de columnas, con el eje longitudinal de las vigas como línea de referencia. En todas las vigas M_n = 428,6 kNm: positivo en la cara izquierda y negativo en la derecha.

=== p109U1
**Fig. E: Diagrama envolvente de momentos de flexión nominales «M_n» [kNm] (Sismo derecha – E⃖_H)**

{{IMG}}

*Descripción de la figura:* igual que la Fig. D, con el sismo desde la derecha. En todas las vigas M_n = 428,6 kNm: negativo en la cara izquierda y positivo en la derecha.

=== p110U1
**Fig. F: Diagrama envolvente de momentos de flexión nominales «M_n» [kNm]**

**Estados de cargas: (1,2 D + 0,5 L + E_V + E⃗_H); (0,9 D − E_V + E⃗_H) [Sismo izquierda]. (1,2 D + 0,5 L + E_V − E⃖_H); (0,9 D − E_V − E⃖_H) [Sismo derecha]**

{{IMG}}

*Descripción de la figura:* superposición de los diagramas (2) de las figuras D y E para las vigas V148 a V153. En las dos caras de todas las columnas M_n = 428,6 kNm, positivo y negativo.

=== p111U4
$$ \rho_{mín} = \dfrac{\sqrt{f'_c}}{4 f_y} $$

=== p111U5
$$ f'_c = 25\ MPa $$

=== p111U6
$$ f_y = 420\ MPa $$

=== p111U7
$$ \rho_{mín} = \dfrac{\sqrt{25\ MPa}}{4 \times 420\ MPa} $$

=== p111U8
$$ \rho_{mín} = 0{,}0030 $$

=== p112U1
$$ \rho_{máx} = \dfrac{f'_c + 10}{6 f_y} $$

=== p112U2
$$ \rho_{máx} = \dfrac{25\ MPa + 10}{6 \times 420\ MPa} $$

=== p112U3
$$ \rho_{máx} = 0{,}0139 $$

=== p112U4
$$ \rho = \dfrac{A_s}{b_w\, d} $$

=== p112U5
$$ \rho = \dfrac{1458\ mm^2}{(400 \times 750) mm} $$

=== p112U6
$$ \rho_{mín} = 0{,}0030 < \rho = 0{,}00486 < \rho_{máx} = 0{,}0139 $$

=== p113U1
$$ \phi_b^o = \dfrac{\sum M_e^o}{\sum M_E} = \dfrac{\sum \lambda_o M_n}{\sum M_E} $$

=== p114U1
$$ \phi_b^o = \dfrac{1{,}4}{0{,}9} = 1{,}56 $$

=== p114U2
$$ \phi_b^o \geq \dfrac{\lambda_o}{\phi} = \dfrac{1{,}4}{0{,}9} = 1{,}56 $$

=== p115U1
$$ A_{sl} = \dfrac{b}{sep.}\, A_b $$

=== p115U2
$$ A_b (d_b\, 8) = 50\ mm^2 $$

=== p115U3
$$ A_{sl} = \dfrac{1130\ mm}{150\ mm} \times 50\ mm^2 $$

=== p115U4
$$ A_{sl} = 377{,}0\ mm^2 $$

=== p115U5
$$ M_{nl}^{(-)} = A_{sl} f_y (d - d') $$

=== p115U6
$$ M_{nl}^{(-)} = \dfrac{377{,}0\ mm^2 \times 420\ MPa \times (750 - 50) mm}{100^3} $$

=== p115U7
$$ M_{nl}^{(-)} = 110{,}7\ kNm $$

=== p115U8
$$ A_{sl} = \dfrac{1630\ mm}{150\ mm} \times 50\ mm^2 $$

=== p115U9
$$ A_{sl} = 543{,}3\ mm^2 $$

=== p116U1
**Planilla S1.1: SOBRERRESISTENCIA FLEXIONAL DE VIGAS (M_e^{(−)o}; M_e^{(+)o}) A EJES DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V + E_H**

| Viga | M_n^{(+)} real a caras [kNm] | M_n^{(−)} real a caras [kNm] | A_{sl} losa [mm^2] | M_{nl}^{(−)} losa [kNm] | M_c^{(+)o} a caras, sin carga gravitatoria [kNm] | M_c^{(−)o} a caras, sin carga gravitatoria [kNm] | L_n [m] | L_{p1} [m] | M^{(+)o} a ejes, sin carga gravitatoria [kNm] | M^{(−)o} a ejes, sin carga gravitatoria [kNm] | q_v [kN/m] | ΔM(c_v) columna izquierda [kNm] | ΔM(c_v) columna derecha [kNm] | M_e^{(+)o} a ejes, con carga gravitatoria [kNm] | M_e^{(−)o} a ejes, con carga gravitatoria [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,70 | 2,06 | 737,3 | 910,7 | 23,72 | 16,5 | 18,7 | **720,9** | **929,3** |
| 149 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,60 | 2,01 | 760,0 | 933,8 | 23,72 | 18,1 | 20,3 | **741,8** | **954,1** |
| 150 | 428,6 | 428,6 | 543 | 159,7 | 600,0 | 823,6 | 5,55 | 3,21 | 721,8 | 945,5 | 28,00 | 36,9 | 36,9 | **684,9** | **982,4** |
| 151 | 428,6 | 428,6 | 543 | 159,7 | 600,0 | 823,6 | 5,55 | 3,21 | 721,8 | 945,5 | 28,00 | 36,9 | 36,9 | **684,9** | **982,4** |
| 152 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,60 | 2,01 | 778,8 | 915,0 | 23,72 | 20,3 | 18,1 | **758,5** | **933,1** |
| 153 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,70 | 2,06 | 755,6 | 892,4 | 23,72 | 18,7 | 16,5 | **737,0** | **908,8** |

=== p117U1
$$ M_{nl}^{(-)} = A_{sl} f_y (d - d') $$

=== p117U2
$$ M_{nl}^{(-)} = \dfrac{543{,}3\ mm^2 \times 420\ MPa \times (750 - 50) mm}{100^3} $$

=== p117U3
$$ M_{nl}^{(-)} = 159{,}7\ kNm $$

=== p117U5
$$ M_c^{(-)o} = \lambda_o \left( M_n^{(-)} + M_{nl}^{(-)} \right) $$

=== p117U7
$$ M_c^{(+)o} = \lambda_o M_n^{(+)} $$

=== p117U9
$$ M_c^{(-)o} = 1{,}4 (428{,}6 + 110{,}7) kNm $$

=== p117U10
$$ M_c^{(-)o} = 755{,}0\ kNm $$

=== p117U11
$$ M_c^{(+)o} = 1{,}4 \times 428{,}6\ kNm $$

=== p117U12
$$ M_c^{(+)o} = 600{,}0\ kNm $$

=== p118U6
$$ L_{p1} = L_n\, \dfrac{M_c^{(-)o}}{(M_c^{(-)o} + M_c^{(+)o})} $$

=== p118U7
$$ L_{p1} = 3{,}70\ m\, \dfrac{755{,}0\ kNm}{(755{,}0 + 600{,}0) kNm} $$

=== p118U8
$$ L_{p1} = 2{,}06\ m $$

=== p118U10
$$ M^{(-)o} = M_c^{(-)o} \times \dfrac{L_{p1} + \dfrac{h_{c8}}{2}}{L_{p1}} $$

=== p118U11
$$ M^{(-)o} = 755{,}0\ kNm \times \dfrac{2{,}06\ m + \dfrac{0{,}85\ m}{2}}{2{,}06\ m} $$

=== p118U12
$$ M^{(-)o} = 910{,}7\ kNm $$

=== p118U13
$$ \Delta M_{(C_v)} = V_w (\text{cara col.}) \dfrac{h_{C8}}{2} $$

=== p118U14
$$ V_w = q\, \dfrac{L_n}{2} $$

=== p119U1
{{IMG}}

*Descripción de la figura:* momentos de sobrerresistencia de la viga V148 entre las columnas 3 y 8, para 1,2 D + 0,5 L + E_V + E⃗_H. Luz entre ejes l_e = 4,50 m; luz libre L_n = 3,70 m; h_c/2 = 375 mm en la columna 3 y 425 mm en la 8. La recta de trazos une los momentos a caras de columnas, M_c^{(+)o} = 600,0 kNm y M_c^{(−)o} = 755,0 kNm, y corta el eje de la viga a L_{p1} = 2,06 m de la cara de la columna 8; prolongada hasta los ejes da M^{(+)o} = 737,3 kNm y M^{(−)o} = 910,7 kNm. La curva llena suma la carga gravitatoria: ΔM(c_v) = 16,5 kNm en la columna 3 y 18,7 kNm en la 8, por lo que M_e^{(+)o} = 720,9 kNm y M_e^{(−)o} = 929,3 kNm. Momento máximo del tramo M^T_{máx} = 40,6 kNm.

=== p120U1
$$ \Delta M_{(C_v)} = 23{,}7\ kNm \times \dfrac{3{,}70\ m}{2} \times \dfrac{0{,}85\ m}{2} \quad \text{[sic: 23{,}7\ kN/m]} $$

=== p120U2
$$ \Delta M_{(C_v)} = 18{,}7\ kNm $$

=== p120U3
$$ M_e^{(-)o} = M^{(-)o} + \Delta M_{(C_v)} $$

=== p120U4
$$ M_e^{(-)o} = 910{,}7\ kNm + 18{,}7\ kNm $$

=== p120U5
$$ M_e^{(-)o} = 929{,}3\ kNm $$

=== p120U6
$$ M_e^{(+)o} = M^{(+)o} - \Delta M_{(C_v)} $$

=== p120U7
$$ M^{(+)o} = M_c^{(+)o} \times \dfrac{L_n - L_{p1} + \dfrac{h_{c3}}{2}}{L_n - L_{p1}} $$

=== p120U8
$$ M^{(+)o} = 600{,}0\ kNm \times \dfrac{3{,}70\ m - 2{,}06\ m + \dfrac{0{,}75\ m}{2}}{3{,}70\ m - 2{,}06\ m} $$

=== p120U9
$$ M^{(+)o} = 737{,}3\ kNm $$

=== p120U10
$$ \Delta M_{(C_v)} = V_w (\text{cara col.}) \dfrac{h_{C3}}{2} $$

=== p120U11
$$ V_w = q\, \dfrac{L_n}{2} $$

=== p121U1
$$ \Delta M_{(C_v)} = 23{,}7\ kNm \times \dfrac{3{,}70\ m}{2} \times \dfrac{0{,}75\ m}{2} \quad \text{[sic: 23{,}7\ kN/m]} $$

=== p121U2
$$ \Delta M_{(C_v)} = 16{,}5\ kNm $$

=== p121U4
$$ M_e^{(+)o} = 737{,}3\ kNm - 16{,}5\ kNm $$

=== p121U5
$$ M_e^{(+)o} = 720{,}9\ kNm $$

=== p121U7
$$ \phi^o_{b(C_i)} = \dfrac{\sum M_e^{(+)o}}{\sum M_E^{(+)}} $$

=== p122U1
$$ \phi^o_{b(C_3)} = \dfrac{720{,}9\ kNm}{467{,}8\ kNm} $$

=== p122U2
$$ \phi^o_{b(C_3)} = 1{,}54 $$

=== p122U3
$$ \phi^o_{b(C_8)} = \dfrac{741{,}8\ kNm + 929{,}3\ kNm}{498{,}8\ kNm + 470{,}5\ kNm} $$

=== p122U4
$$ \phi^o_{b(C_8)} = 1{,}72 $$

=== p122U5
$$ \phi^o_{b(C_{14})} = \dfrac{684{,}9\ kNm + 954{,}1\ kNm}{375{,}1\ kNm + 510{,}7\ kNm} $$

=== p122U6
$$ \phi^o_{b(C_{14})} = 1{,}85 $$

=== p122U7
$$ \phi^o_{b(C_{20})} = \dfrac{684{,}9\ kNm + 982{,}4\ kNm}{376{,}8\ kNm + 376{,}9\ kNm} $$

=== p122U8
$$ \phi^o_{b(C_{20})} = 2{,}21 $$

=== p123U1
**Planilla F1.1: FACTORES DE SOBRERRESISTENCIA φ^o (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V + E_H** (sismo izquierda)

| Viga | M_E^{(+)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_E^{(−)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_e^{(+)o} a ejes de columnas [kNm] | M_e^{(−)o} a ejes de columnas [kNm] |
|---|---|---|---|---|
| 148 | 467,8 | 470,5 | 720,9 | 929,3 |
| 149 | 498,8 | 510,7 | 741,8 | 954,1 |
| 150 | 375,1 | 376,9 | 684,9 | 982,4 |
| 151 | 376,8 | 375,1 | 684,9 | 982,4 |
| 152 | 510,6 | 498,7 | 758,5 | 933,1 |
| 153 | 470,4 | 467,7 | 737,0 | 908,8 |

| Columna | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Factor de sobrerresistencia φ^o | 1,54 | 1,72 | 1,85 | 2,21 | 1,97 | 1,72 | 1,94 |

Factor de sobrerresistencia del sistema de vigas (Nivel 1 – Pórtico Y4): φ^o_s = **1,86**.

=== p124U1
**CÁLCULOS AUXILIARES (Vigas Nivel 1 – Pórtico Y4)**

**(Estado de carga: 0,9 D − E_V + E_H; sismo izquierda)**

**[Determinación de «q» (kN/m)]**

| Viga | M_a (kNm) | M_b (kNm) | M_{l/2} (kNm) | h_{C1} (m) | h_{C2} (m) | l_e (m) | l_c (m) | M^T_{máx} (kNm) | q (kN/m) |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 17,3 | 13,7 | 9,2 | 0,75 | 0,85 | 4,5 | 3,70 | **24,7** | **9,8** |
| 149 | 15,3 | 17,2 | 8,5 | 0,85 | 0,95 | 4,5 | 3,60 | **24,8** | **9,8** |
| 150 | 39,0 | 37,6 | 21,0 | 0,95 | 0,95 | 6,5 | 5,55 | **59,3** | **11,2** |
| 151 | 37,6 | 39,0 | 21,0 | 0,95 | 0,95 | 6,5 | 5,55 | **59,3** | **11,2** |
| 152 | 17,2 | 15,3 | 8,5 | 0,95 | 0,85 | 4,5 | 3,60 | **24,8** | **9,8** |
| 153 | 13,7 | 17,3 | 9,2 | 0,85 | 0,75 | 4,5 | 3,70 | **24,7** | **9,8** |

**[Determinación de «Momentos a las caras de columnas»]**

| Viga | M_{EHA} (kNm) | M_{EHB} (kNm) | M_A (kNm) | M_B (kNm) | (∑M_A)/6 | (∑M_B)/6 | V_{BC} (kN) | M^c_{AC} (kNm) | M^c_{BC} (kNm) | V_{SS} (kN) | M^c_{AS} (kNm) | M^c_{BS} (kNm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 467,8 | −470,5 | 450,4 | 484,2 | 426,6 | 473,3 | 199,96 | 351,56 | 388,30 | 21,96 | 7,5 | 8,4 |
| 149 | 498,8 | −510,7 | 483,5 | 527,9 | 426,6 | 473,3 | 199,96 | 341,57 | 378,30 | 22,00 | 8,5 | 9,3 |
| 150 | 375,1 | −376,9 | 336,1 | 414,5 | 426,6 | 473,3 | 138,44 | 360,79 | 407,53 | 36,49 | 16,1 | 16,1 |
| 151 | 376,8 | −375,1 | 339,2 | 414,1 | 426,6 | 473,3 | 138,44 | 360,79 | 407,53 | 36,49 | 16,1 | 16,1 |
| 152 | 510,6 | −498,7 | 493,4 | 514,0 | 426,6 | 473,3 | 199,96 | 331,57 | 388,30 | 22,00 | 9,3 | 8,5 |
| 153 | 470,4 | −467,7 | 456,7 | 485,0 | 426,6 | 473,3 | 199,96 | 341,57 | 398,30 | 21,96 | 8,4 | 7,5 |

**[Determinación de «Momentos a caras de columnas y esfuerzos de corte a caras y ejes de columnas»]**

| Viga | d [mm] | d' [mm] | φ | f_y | M^c_A (kNm) | M^c_B (kNm) | V^e_A (kN) | V^e_B (kN) | V^c_A (kN) | V^c_B (kN) |
|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 750 | 50 | 0,9 | 420 | 359,1 | 379,8 | 178,01 | 221,92 | 181,7 | 217,8 |
| 149 | 750 | 50 | 0,9 | 420 | 350,0 | 369,0 | 177,96 | 221,96 | 182,1 | 217,3 |
| 150 | 750 | 50 | 0,9 | 420 | 376,9 | 391,5 | 101,94 | 174,93 | 107,3 | 169,6 |
| 151 | 750 | 50 | 0,9 | 420 | 376,9 | 391,5 | 101,94 | 174,93 | 107,3 | 169,6 |
| 152 | 750 | 50 | 0,9 | 420 | 340,9 | 379,8 | 177,96 | 221,96 | 182,6 | 217,8 |
| 153 | 750 | 50 | 0,9 | 420 | 350,0 | 390,8 | 178,01 | 221,92 | 182,2 | 218,3 |

Sección de la armadura de la losa: 377; 543.

| Columnas | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Ancho de la columna | 0,75 | 0,85 | 0,95 | 0,95 | 0,95 | 0,85 | 0,75 |

=== p125U1
**Planilla R 1.2: REDISTRIBUCIÓN DE MOMENTOS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V + E_H**

| Línea | Ítem | Nota | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B | (∑M)/6 | ∑M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0,9 D − E_V | a | −17,3 | −13,7 | −15,3 | −17,2 | −39 | −37,6 | −37,6 | −39 | −17,2 | −15,3 | −13,7 | −17,3 |  |  |
| 2 | E_H → | b | 467,8 | −470,5 | 498,8 | −510,7 | 375,1 | −376,9 | 376,8 | −375,1 | 510,6 | −498,7 | 470,4 | −467,7 |  | 5399,1 |
| 3 | 0,9 D − E_V + E_H | c | 450,4 | 484,2 | 483,5 | 527,9 | 336,1 | 414,5 | 339,2 | 414,1 | 493,4 | 514,0 | 456,7 | 485,0 |  | 5399,0 |
| 4 | Máxima redistribución | d | 145,3 | 145,3 | 158,4 | 158,4 | 124,4 | 124,4 | 124,2 | 124,2 | 154,2 | 154,2 | 145,5 | 145,5 |  |  |
| 5 | Igualdad de M(−) y M(+) a ejes de columnas | e | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 |  | 5399,0 |
| 6 | Momentos a caras de columnas | f | 359,1 | 379,8 | 350,0 | 369,0 | 376,9 | 391,5 | 376,9 | 391,5 | 340,9 | 379,8 | 350,0 | 390,8 |  |  |
| 7 | Igualdad de M(−) y M(+) a caras de columnas, por viga | g | 369,5 | 369,5 | 359,5 | 359,5 | 384,2 | 384,2 | 384,2 | 384,2 | 360,4 | 360,4 | 370,4 | 370,4 | **371,3** |  |
| 8 | Igualdad de M(−) y M(+) a caras de columnas para todas las vigas | h | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 | 371,3 |  |  |
| 9 | Momentos resultantes a ejes de columnas | i | 438,8 | 464,8 | 447,9 | 470,9 | 432,1 | 453,2 | 432,1 | 453,2 | 457,0 | 464,8 | 447,9 | 453,9 |  | 5399,0 |
| 10 | Reducción de momentos a ejes de columnas | j | 19,4 | 19,4 | 57,0 | 57,0 | −38,7 | −38,7 | −39,1 | −39,1 | 49,2 | 49,2 | 31,1 | 31,1 |  |  |

Las líneas 4 y 10 tienen un solo valor por viga. Ancho de las columnas [m]: 3: 0,75; 8: 0,85; 14: 0,95; 20: 0,95; 26: 0,95; 32: 0,85; 37: 0,75.

*Nota de transcripción:* en la línea 9 hay valores que no cumplen el paso (i) (línea 5 + 371,3 − línea 6): V149 B debería ser 475,6 en lugar de 470,9; V150 A y V151 A, 421,0 en lugar de 432,1. Con esos valores la suma da los 5399,0 indicados; con los impresos, 5416,6.

=== p126U1
**Planilla C1.2: CAPACIDAD FLEXIONAL REAL DE VIGAS (M_n^{(−)}; M_n^{(+)}) A CARAS DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V + E_H**

| Viga | M_c^{(+)} redistribuido [kNm] | M_c^{(−)} redistribuido [kNm] | d [mm] | d' [mm] | d − d' [mm] | φ | f_y [MPa] | A_s necesaria, arriba [mm^2] | A'_s necesaria, abajo [mm^2] | Armadura arriba (n.º d_b) | Armadura abajo (n.º d_b) | A_s real, arriba [mm^2] | A'_s real, abajo [mm^2] | φ M_n^{(+)} de diseño [kNm] | φ M_n^{(−)} de diseño [kNm] | M_n^{(+)} real [kNm] | M_n^{(−)} real [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 149 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 150 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 151 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 152 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 153 | 371,3 | 371,3 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |

=== p127U1
**Planilla S1.2: SOBRERRESISTENCIA FLEXIONAL DE VIGAS (M_e^{(−)o}; M_e^{(+)o}) A EJES DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V + E_H**

| Viga | M_n^{(+)} real a caras [kNm] | M_n^{(−)} real a caras [kNm] | A_{sl} losa [mm^2] | M_{nl}^{(−)} losa [kNm] | M_c^{(+)o} a caras, sin carga gravitatoria [kNm] | M_c^{(−)o} a caras, sin carga gravitatoria [kNm] | L_n [m] | L_{p1} [m] | M^{(+)o} a ejes, sin carga gravitatoria [kNm] | M^{(−)o} a ejes, sin carga gravitatoria [kNm] | q_v [kN/m] | ΔM(c_v) columna izquierda [kNm] | ΔM(c_v) columna derecha [kNm] | M_e^{(+)o} a ejes, con carga gravitatoria [kNm] | M_e^{(−)o} a ejes, con carga gravitatoria [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,70 | 2,06 | 737,3 | 910,7 | 9,76 | 6,8 | 7,7 | **730,6** | **918,3** |
| 149 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,60 | 2,01 | 760,0 | 933,8 | 9,78 | 7,5 | 8,4 | **752,5** | **942,2** |
| 150 | 428,6 | 428,6 | 543 | 159,7 | 600,0 | 823,6 | 5,55 | 3,21 | 721,8 | 945,5 | 11,23 | 14,8 | 14,8 | **707,0** | **960,3** |
| 151 | 428,6 | 428,6 | 543 | 159,7 | 600,0 | 823,6 | 5,55 | 3,21 | 721,8 | 945,5 | 11,23 | 14,8 | 14,8 | **707,0** | **960,3** |
| 152 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,60 | 2,01 | 778,8 | 915,0 | 9,78 | 8,4 | 7,5 | **770,4** | **922,5** |
| 153 | 428,6 | 428,6 | 377 | 110,7 | 600,0 | 755,0 | 3,70 | 2,06 | 755,6 | 892,4 | 9,76 | 7,7 | 6,8 | **748,0** | **899,1** |

=== p128U1
**Planilla F1.2: FACTORES DE SOBRERRESISTENCIA φ^o (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V + E_H** (sismo izquierda)

| Viga | M_E^{(+)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_E^{(−)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_e^{(+)o} a ejes de columnas [kNm] | M_e^{(−)o} a ejes de columnas [kNm] |
|---|---|---|---|---|
| 148 | 467,8 | 470,5 | 730,6 | 918,3 |
| 149 | 498,8 | 510,7 | 752,5 | 942,2 |
| 150 | 375,1 | 376,9 | 707,0 | 960,3 |
| 151 | 376,8 | 375,1 | 707,0 | 960,3 |
| 152 | 510,6 | 498,7 | 770,4 | 922,5 |
| 153 | 470,4 | 467,7 | 748,0 | 899,1 |

| Columna | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Factor de sobrerresistencia φ^o | 1,56 | 1,72 | 1,86 | 2,21 | 1,95 | 1,72 | 1,92 |

Factor de sobrerresistencia del sistema de vigas (Nivel 1 – Pórtico Y4): φ^o_s = **1,86**.

=== p129U1
**CÁLCULOS AUXILIARES (Vigas Nivel 1 – Pórtico Y4)**

**(Estado de carga: 1,2 D + 0,5 L + E_V − E_H; sismo derecha)**

**[Determinación de «q» (kN/m)]**

| Viga | M_a (kNm) | M_b (kNm) | M_{l/2} (kNm) | h_{C1} (m) | h_{C2} (m) | l_e (m) | l_c (m) | M^T_{máx} (kNm) | q (kN/m) |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 41,5 | 33,4 | 22,6 | 0,75 | 0,85 | 4,50 | 3,70 | **60,1** | **23,7** |
| 149 | 37,0 | 41,5 | 20,8 | 0,85 | 0,95 | 4,50 | 3,60 | **60,1** | **23,7** |
| 150 | 96,6 | 93,6 | 52,8 | 0,95 | 0,95 | 6,50 | 5,55 | **147,9** | **28,0** |
| 151 | 93,6 | 96,6 | 52,8 | 0,95 | 0,95 | 6,50 | 5,55 | **147,9** | **28,0** |
| 152 | 41,5 | 37,0 | 20,8 | 0,95 | 0,85 | 4,50 | 3,60 | **60,1** | **23,7** |
| 153 | 33,4 | 41,5 | 22,6 | 0,85 | 0,75 | 4,50 | 3,70 | **60,1** | **23,7** |

**[Determinación de «Momentos a las caras de columnas»]**

| Viga | M_{EHA} (kNm) | M_{EHB} (kNm) | M_A (kNm) | M_B (kNm) | (∑M_A)/6 | (∑M_B)/6 | V_{BC} (kN) | M^c_{AC} (kNm) | M^c_{BC} (kNm) | V_{SS} (kN) | M^c_{AS} (kNm) | M^c_{BS} (kNm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | −467,8 | 470,5 | 509,3 | 437,1 | 507,2 | 392,7 | 199,97 | 432,23 | 307,68 | 53,38 | 18,3 | 20,5 |
| 149 | −498,8 | 510,7 | 535,8 | 469,3 | 507,2 | 392,7 | 199,97 | 422,23 | 297,68 | 53,38 | 20,5 | 22,7 |
| 150 | −375,1 | 376,9 | 471,8 | 283,2 | 507,2 | 392,7 | 138,44 | 441,46 | 326,91 | 91,02 | 40,1 | 40,1 |
| 151 | −376,8 | 375,1 | 470,5 | 278,5 | 507,2 | 392,7 | 138,44 | 441,46 | 326,91 | 91,02 | 40,1 | 40,1 |
| 152 | −510,6 | 498,7 | 552,1 | 461,7 | 507,2 | 392,7 | 199,97 | 412,23 | 307,68 | 53,38 | 22,7 | 20,5 |
| 153 | −470,4 | 467,7 | 503,8 | 426,2 | 507,2 | 392,7 | 199,97 | 422,23 | 317,68 | 53,38 | 20,5 | 18,3 |

**[Determinación de «Momentos a caras de columnas y esfuerzos de corte a caras y ejes de columnas»]**

| Viga | d [mm] | d' [mm] | φ | f_y | M^c_A (kNm) | M^c_B (kNm) | V^e_A (kN) | V^e_B (kN) | V^c_A (kN) | V^c_B (kN) |
|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 750 | 50 | 0,9 | 420 | 413,9 | 328,2 | 253,35 | 146,60 | 244,5 | 156,7 |
| 149 | 750 | 50 | 0,9 | 420 | 401,7 | 320,4 | 253,35 | 146,60 | 243,3 | 157,9 |
| 150 | 750 | 50 | 0,9 | 420 | 401,4 | 367,0 | 229,46 | 47,43 | 216,2 | 60,7 |
| 151 | 750 | 50 | 0,9 | 420 | 401,4 | 367,0 | 229,46 | 47,43 | 216,2 | 60,7 |
| 152 | 750 | 50 | 0,9 | 420 | 389,6 | 328,2 | 253,35 | 146,60 | 242,1 | 156,7 |
| 153 | 750 | 50 | 0,9 | 420 | 401,7 | 336,0 | 253,35 | 146,60 | 243,3 | 155,5 |

Sección de la armadura de la losa: 377; 543.

| Columnas | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Ancho de la columna | 0,75 | 0,85 | 0,95 | 0,95 | 0,95 | 0,85 | 0,75 |

=== p130U1
**Planilla R 1.3: REDISTRIBUCIÓN DE MOMENTOS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V − E_H**

| Línea | Ítem | Nota | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B | (∑M)/12 | ∑M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,2 D + 0,5 L + E_V | a | −41,5 | −33,4 | −37,0 | −41,5 | −96,6 | −93,6 | −93,6 | −96,6 | −41,5 | −37,0 | −33,4 | −41,5 |  |  |
| 2 | E_H ← | b | −467,8 | 470,5 | −498,8 | 510,7 | −375,1 | 376,9 | −376,8 | 375,1 | −510,6 | 498,7 | −470,4 | 467,7 |  | 5399,1 |
| 3 | 1,2 D + 0,5 L + E_V − E_H | c | 509,3 | 437,1 | 535,8 | 469,3 | 471,8 | 283,2 | 470,5 | 278,5 | 552,1 | 461,7 | 503,8 | 426,2 |  | 5399,3 |
| 4 | Máxima redistribución | d | 140,3 | 140,3 | 149,6 | 149,6 | 112,5 | 112,5 | 113,0 | 113,0 | 153,2 | 153,2 | 141,1 | 141,1 |  |  |
| 5 | Igualdad de M(−) y M(+) a ejes de columnas | e | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 | 507,2 | 392,7 |  | 5399,3 |
| 6 | Momentos a caras de columnas | f | 413,9 | 328,2 | 401,7 | 320,4 | 401,4 | 367,0 | 401,4 | 367,0 | 389,6 | 328,2 | 401,7 | 336,0 | **371,4** |  |
| 7 | Igualdad de M(−) y M(+) a caras de columnas, por viga | g | 371,0 | 371,0 | 361,0 | 361,0 | 384,2 | 384,2 | 384,2 | 384,2 | 358,9 | 358,9 | 368,9 | 368,9 |  |  |
| 8 | Igualdad de M(−) y M(+) a caras de columnas para todas las vigas | h | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 |  |  |
| 9 | Momentos resultantes a ejes de columnas | i | 464,7 | 435,8 | 476,9 | 443,7 | 477,2 | 397,0 | 477,2 | 397,0 | 489,0 | 435,8 | 476,9 | 428,0 |  | 5399,3 |
| 10 | Reducción de momentos a ejes de columnas | j | 44,6 | 44,6 | 58,9 | 58,9 | −5,4 | −5,4 | −6,7 | −6,7 | 63,1 | 63,1 | 26,9 | 26,9 |  |  |

Las líneas 4 y 10 tienen un solo valor por viga. Ancho de las columnas [m]: 3: 0,75; 8: 0,85; 14: 0,95; 20: 0,95; 26: 0,95; 32: 0,85; 37: 0,75.

*Nota de transcripción:* la línea 4 contiene el 30 % de los momentos A de la línea 2 (solo E_H), no del máximo de la línea 3, como indica el paso (d) y como se hizo en las planillas R 1.1 y R 1.2; con la línea 3 serían 152,8; 160,7; 141,5; 141,2; 165,6 y 151,1.

=== p131U1
**Planilla C1.3: CAPACIDAD FLEXIONAL REAL DE VIGAS (M_n^{(−)}; M_n^{(+)}) A CARAS DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V − E_H**

| Viga | M_c^{(−)} redistribuido [kNm] | M_c^{(+)} redistribuido [kNm] | d [mm] | d' [mm] | d − d' [mm] | φ | f_y [MPa] | A_s necesaria, arriba [mm^2] | A'_s necesaria, abajo [mm^2] | Armadura arriba (n.º d_b) | Armadura abajo (n.º d_b) | A_s real, arriba [mm^2] | A'_s real, abajo [mm^2] | φ M_n^{(+)} de diseño [kNm] | φ M_n^{(−)} de diseño [kNm] | M_n^{(−)} real [kNm] | M_n^{(+)} real [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 149 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 150 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 151 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 152 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 153 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1403 | 1403 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |

=== p132U1
**Planilla S1.3: SOBRERRESISTENCIA FLEXIONAL DE VIGAS (M_e^{(−)o}; M_e^{(+)o}) A EJES DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V − E_H**

| Viga | M_n^{(−)} real a caras [kNm] | M_n^{(+)} real a caras [kNm] | A_{sl} losa [mm^2] | M_{nl}^{(−)} losa [kNm] | M_c^{(−)o} a caras, sin carga gravitatoria [kNm] | M_c^{(+)o} a caras, sin carga gravitatoria [kNm] | L_n [m] | L_{p1} [m] | M^{(−)o} a ejes, sin carga gravitatoria [kNm] | M^{(+)o} a ejes, sin carga gravitatoria [kNm] | q_v [kN/m] | ΔM(c_v) columna izquierda [kNm] | ΔM(c_v) columna derecha [kNm] | M_e^{(−)o} a ejes, con carga gravitatoria [kNm] | M_e^{(+)o} a ejes, con carga gravitatoria [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,7 | 2,06 | 892,4 | 755,6 | 23,72 | 16,5 | 18,7 | **908,8** | **737,0** |
| 149 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,6 | 2,01 | 915,0 | 778,8 | 23,72 | 18,1 | 20,3 | **933,1** | **758,5** |
| 150 | 428,6 | 428,6 | 543 | 159,7 | 823,6 | 600,0 | 5,55 | 3,21 | 945,5 | 721,8 | 28,00 | 36,9 | 36,9 | **982,4** | **684,9** |
| 151 | 428,6 | 428,6 | 543 | 159,7 | 823,6 | 600,0 | 5,55 | 3,21 | 945,5 | 721,8 | 28,00 | 36,9 | 36,9 | **982,4** | **684,9** |
| 152 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,6 | 2,01 | 933,8 | 760,0 | 23,72 | 20,3 | 18,1 | **954,1** | **741,8** |
| 153 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,7 | 2,06 | 910,7 | 737,3 | 23,72 | 18,7 | 16,5 | **929,3** | **720,9** |

=== p133U1
**Planilla F1.3: FACTORES DE SOBRERRESISTENCIA φ^o (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 1,2 D + 0,5 L + E_V − E_H** (sismo derecha)

| Viga | M_E^{(−)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_E^{(+)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_e^{(−)o} a ejes de columnas [kNm] | M_e^{(+)o} a ejes de columnas [kNm] |
|---|---|---|---|---|
| 148 | 467,8 | 470,5 | 908,8 | 737,0 |
| 149 | 498,8 | 510,7 | 933,1 | 758,5 |
| 150 | 375,1 | 376,9 | 982,4 | 684,9 |
| 151 | 376,8 | 375,1 | 982,4 | 684,9 |
| 152 | 510,6 | 498,7 | 954,1 | 741,8 |
| 153 | 470,4 | 467,7 | 929,3 | 720,9 |

| Columna | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Factor de sobrerresistencia φ^o | 1,94 | 1,72 | 1,97 | 2,21 | 1,85 | 1,72 | 1,54 |

Factor de sobrerresistencia del sistema de vigas (Nivel 1 – Pórtico Y4): φ^o_s = **1,86**.

=== p134U1
**CÁLCULOS AUXILIARES (Vigas Nivel 1 – Pórtico Y4)**

**(Estado de carga: 0,9 D − E_V − E_H; sismo derecha)**

**[Determinación de «q» (kN/m)]**

| Viga | M_a (kNm) | M_b (kNm) | M_{l/2} (kNm) | h_{C1} (m) | h_{C2} (m) | l_e (m) | l_c (m) | M^T_{máx} (kNm) | q (kN/m) |
|---|---|---|---|---|---|---|---|---|---|
| 148 | 17,3 | 13,7 | 9,2 | 0,75 | 0,85 | 4,50 | 3,70 | **24,7** | **9,8** |
| 149 | 15,3 | 17,2 | 8,5 | 0,85 | 0,95 | 4,50 | 3,60 | **24,8** | **9,8** |
| 150 | 39,0 | 37,6 | 21 | 0,95 | 0,95 | 6,50 | 5,55 | **59,3** | **11,2** |
| 151 | 37,6 | 39,0 | 21 | 0,95 | 0,95 | 6,50 | 5,55 | **59,3** | **11,2** |
| 152 | 17,2 | 15,3 | 8,5 | 0,95 | 0,85 | 4,50 | 3,60 | **24,8** | **9,8** |
| 153 | 13,7 | 17,3 | 9,2 | 0,85 | 0,75 | 4,50 | 3,70 | **24,7** | **9,8** |

**[Determinación de «Momentos a las caras de columnas»]**

| Viga | M_{EHA} (kNm) | M_{EHB} (kNm) | M_A (kNm) | M_B (kNm) | (∑M_A)/6 | (∑M_B)/6 | V_{BC} (kN) | M^c_{AC} (kNm) | M^c_{BC} (kNm) | V_{SS} (kN) | M^c_{AS} (kNm) | M^c_{BS} (kNm) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | −467,8 | 470,5 | 485,1 | 456,8 | 473,3 | 426,6 | 199,98 | 398,33 | 341,59 | 21,96 | 7,5 | 8,4 |
| 149 | −498,8 | 510,7 | 514,1 | 493,5 | 473,3 | 426,6 | 199,98 | 388,33 | 331,59 | 22,00 | 8,5 | 9,3 |
| 150 | −375,1 | 376,9 | 414,2 | 339,3 | 473,3 | 426,6 | 138,45 | 407,55 | 360,82 | 36,49 | 16,1 | 16,1 |
| 151 | −376,8 | 375,1 | 414,5 | 336,1 | 473,3 | 426,6 | 138,45 | 407,55 | 360,82 | 36,49 | 16,1 | 16,1 |
| 152 | −510,6 | 498,7 | 527,8 | 483,4 | 473,3 | 426,6 | 199,98 | 378,33 | 341,59 | 22,00 | 9,3 | 8,5 |
| 153 | −470,4 | 467,7 | 484,2 | 450,4 | 473,3 | 426,6 | 199,98 | 388,33 | 351,59 | 21,96 | 8,4 | 7,5 |

**[Determinación de «Momentos a caras de columnas y esfuerzos de corte a caras y ejes de columnas»]**

| Viga | d [mm] | d' [mm] | φ | f_y | M^c_A (kNm) | M^c_B (kNm) | V^e_A (kN) | V^e_B (kN) | V^c_A (kN) | V^c_B (kN) |
|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 750 | 50 | 0,9 | 420 | 390,8 | 350,0 | 221,93 | 178,02 | 218,3 | 182,2 |
| 149 | 750 | 50 | 0,9 | 420 | 379,9 | 340,9 | 221,98 | 177,98 | 217,8 | 182,6 |
| 150 | 750 | 50 | 0,9 | 420 | 391,5 | 376,9 | 174,94 | 101,95 | 169,6 | 107,3 |
| 151 | 750 | 50 | 0,9 | 420 | 391,5 | 376,9 | 174,94 | 101,95 | 169,6 | 107,3 |
| 152 | 750 | 50 | 0,9 | 420 | 369,0 | 350,1 | 221,98 | 177,98 | 217,3 | 182,1 |
| 153 | 750 | 50 | 0,9 | 420 | 379,9 | 359,1 | 221,93 | 178,02 | 217,8 | 181,7 |

Sección de la armadura de la losa: 377; 543.

| Columnas | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Ancho de la columna | 0,75 | 0,85 | 0,95 | 0,95 | 0,95 | 0,85 | 0,75 |

=== p135U1
**Planilla R 1.4: REDISTRIBUCIÓN DE MOMENTOS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V − E_H**

| Línea | Ítem | Nota | V148 A | V148 B | V149 A | V149 B | V150 A | V150 B | V151 A | V151 B | V152 A | V152 B | V153 A | V153 B | (∑M)/6 | ∑M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0,9 D − E_V | a | −17,3 | −13,7 | −15,3 | −17,2 | −39,0 | −37,6 | −37,6 | −39,0 | −17,2 | −15,3 | −13,7 | −17,3 |  |  |
| 2 | E_H ← | b | −467,8 | 470,5 | −498,8 | 510,7 | −375,1 | 376,9 | −376,8 | 375,1 | −510,6 | 498,7 | −470,4 | 467,7 |  | 5399,1 |
| 3 | 0,9 D − E_V − E_H | c | 485,1 | 456,8 | 514,1 | 493,5 | 414,2 | 339,3 | 414,5 | 336,1 | 527,8 | 483,4 | 484,2 | 450,4 |  | 5399,4 |
| 4 | Máxima redistribución | d | 140,3 | 140,3 | 149,6 | 149,6 | 112,5 | 112,5 | 113,0 | 113,0 | 153,2 | 153,2 | 141,1 | 141,1 |  |  |
| 5 | Igualdad de M(−) y M(+) a ejes de columnas | e | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 | 473,3 | 426,6 |  | 5399,4 |
| 6 | Momentos a caras de columnas | f | 390,8 | 350,0 | 379,9 | 340,9 | 391,5 | 376,9 | 391,5 | 376,9 | 369,0 | 350,1 | 379,9 | 359,1 | **371,4** |  |
| 7 | Igualdad de M(−) y M(+) a caras de columnas, por viga | g | 370,4 | 370,4 | 360,4 | 360,4 | 384,2 | 384,2 | 384,2 | 384,2 | 359,5 | 359,5 | 369,5 | 369,5 |  |  |
| 8 | Igualdad de M(−) y M(+) a caras de columnas para todas las vigas | h | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 | 371,4 |  |  |
| 9 | Momentos resultantes a ejes de columnas | i | 453,9 | 447,9 | 464,8 | 457,0 | 453,2 | 432,1 | 453,2 | 432,1 | 470,9 | 447,9 | 464,8 | 438,8 |  | 5399,4 |
| 10 | Reducción de momentos a ejes de columnas | j | 31,2 | 31,2 | 49,3 | 49,3 | −39,0 | −39,0 | −38,7 | −38,7 | 56,9 | 56,9 | 19,4 | 19,4 |  |  |

Las líneas 4 y 10 tienen un solo valor por viga. Ancho de las columnas [m]: 3: 0,75; 8: 0,85; 14: 0,95; 20: 0,95; 26: 0,95; 32: 0,85; 37: 0,75.

*Nota de transcripción:* la línea 4 contiene el 30 % de los momentos A de la línea 2 (solo E_H), no del máximo de la línea 3, como indica el paso (d); con la línea 3 serían 145,5; 154,2; 124,3; 124,4; 158,3 y 145,3. En la línea 9 hay valores que no cumplen el paso (i) (línea 5 + 371,4 − línea 6): V150 B y V151 B deberían ser 421,1 en lugar de 432,1, y V152 A, 475,7 en lugar de 470,9.

=== p136U1
**Planilla C1.4: CAPACIDAD FLEXIONAL REAL DE VIGAS (M_n^{(−)}; M_n^{(+)}) A CARAS DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V − E_H**

| Viga | M_c^{(−)} redistribuido [kNm] | M_c^{(+)} redistribuido [kNm] | d [mm] | d' [mm] | d − d' [mm] | φ | f_y [MPa] | A_s necesaria, arriba [mm^2] | A'_s necesaria, abajo [mm^2] | Armadura arriba (n.º d_b) | Armadura abajo (n.º d_b) | A_s real, arriba [mm^2] | A'_s real, abajo [mm^2] | φ M_n^{(+)} de diseño [kNm] | φ M_n^{(−)} de diseño [kNm] | M_n^{(−)} real [kNm] | M_n^{(+)} real [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 149 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 150 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 151 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 152 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |
| 153 | 371,4 | 371,4 | 750 | 50 | 700 | 0,9 | 420 | 1404 | 1404 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1458 | 1458 | **385,7** | **385,7** | **428,6** | **428,6** |

=== p137U1
**Planilla S1.4: SOBRERRESISTENCIA FLEXIONAL DE VIGAS (M_e^{(−)o}; M_e^{(+)o}) A EJES DE COLUMNAS (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V − E_H**

| Viga | M_n^{(−)} real a caras [kNm] | M_n^{(+)} real a caras [kNm] | A_{sl} losa [mm^2] | M_{nl}^{(−)} losa [kNm] | M_c^{(−)o} a caras, sin carga gravitatoria [kNm] | M_c^{(+)o} a caras, sin carga gravitatoria [kNm] | L_n [m] | L_{p1} [m] | M^{(−)o} a ejes, sin carga gravitatoria [kNm] | M^{(+)o} a ejes, sin carga gravitatoria [kNm] | q_v [kN/m] | ΔM(c_v) columna izquierda [kNm] | ΔM(c_v) columna derecha [kNm] | M_e^{(−)o} a ejes, con carga gravitatoria [kNm] | M_e^{(+)o} a ejes, con carga gravitatoria [kNm] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,7 | 2,06 | 892,4 | 755,6 | 9,76 | 6,8 | 7,7 | **899,1** | **748,0** |
| 149 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,6 | 2,01 | 915,0 | 778,8 | 9,78 | 7,5 | 8,4 | **922,5** | **770,4** |
| 150 | 428,6 | 428,6 | 543 | 159,7 | 823,6 | 600,0 | 5,55 | 3,21 | 945,5 | 721,8 | 11,23 | 14,8 | 14,8 | **960,3** | **707,0** |
| 151 | 428,6 | 428,6 | 543 | 159,7 | 823,6 | 600,0 | 5,55 | 3,21 | 945,5 | 721,8 | 11,23 | 14,8 | 14,8 | **960,3** | **707,0** |
| 152 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,6 | 2,01 | 933,8 | 760,0 | 9,78 | 8,4 | 7,5 | **942,2** | **752,5** |
| 153 | 428,6 | 428,6 | 377 | 110,7 | 755,0 | 600,0 | 3,7 | 2,06 | 910,7 | 737,3 | 9,76 | 7,7 | 6,8 | **918,3** | **730,6** |

=== p138U1
**Planilla F1.4: FACTORES DE SOBRERRESISTENCIA φ^o (Vigas Nivel 1 – Pórtico Y4)**

**Estado de carga: 0,9 D − E_V − E_H** (sismo derecha)

| Viga | M_E^{(−)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_E^{(+)} a ejes de columnas, solo por la acción sísmica horizontal [kNm] | M_e^{(−)o} a ejes de columnas [kNm] | M_e^{(+)o} a ejes de columnas [kNm] |
|---|---|---|---|---|
| 148 | 467,8 | 470,5 | 899,1 | 748,0 |
| 149 | 498,8 | 510,7 | 922,5 | 770,4 |
| 150 | 375,1 | 376,9 | 960,3 | 707,0 |
| 151 | 376,8 | 375,1 | 960,3 | 707,0 |
| 152 | 510,6 | 498,7 | 942,2 | 752,5 |
| 153 | 470,4 | 467,7 | 918,3 | 730,6 |

| Columna | 3 | 8 | 14 | 20 | 26 | 32 | 37 |
|---|---|---|---|---|---|---|---|
| Factor de sobrerresistencia φ^o | 1,92 | 1,72 | 1,95 | 2,21 | 1,86 | 1,72 | 1,56 |

Factor de sobrerresistencia del sistema de vigas (Nivel 1 – Pórtico Y4): φ^o_s = **1,86**.
