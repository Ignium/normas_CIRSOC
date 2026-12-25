=== p081R2
$$ \frac{L_n}{b_c} \le 25 \tag{2.3-1} $$

$$ \frac{L_n h_c}{b_c^{\,2}} \le 100 \tag{2.3-2} $$

=== p082R1
$$ \frac{L_n}{b_c} \le 15 \tag{2.3-3} $$

$$ \frac{L_n h_c}{b_c^{\,2}} \le 60 \tag{2.3-4} $$

=== p082R2
$$ b_c \ge 200\ \text{mm} \tag{2.3-5} $$

=== p082R3
$$ d_c \ge 200\ \text{mm} \tag{2.3-6} $$

=== p083R1
**Tabla 2.2. Momento de inercia efectivo de la sección de columnas**

| Nivel de esfuerzo axial | Momentos de Inercia efectivos de la sección (I_e) |
|---|---|
| (a) P_u / (f'_c A_g) ≥ 0,50 | 0,80 I_g |
| (b) P_u / (f'_c A_g) = 0,20 | 0,60 I_g |
| (c) P_u / (f'_c A_g) ≤ -0,05 | 0,40 I_g |

=== p083R2
$$ \phi_o^b = \frac{\sum M_o^b}{\sum M_E^b} = \frac{\lambda_o \sum M_n^b}{\sum M_E^b} \tag{2.3-7} $$

=== p084C1
$$ \phi_o^b = 1{,}40\,/\,0{,}90 = 1{,}56 $$

=== p085R1
$$ M_u = \phi_o^b\,\omega\,M_E^c - 0{,}30\,h_b V_u \tag{2.3-8} $$

=== p085R2
$$ 1{,}30 \le \omega = 0{,}60\,T + 0{,}85 \le 1{,}80 \tag{2.3-9} $$

=== p085R3
$$ 1{,}50 \le \omega = 0{,}50\,T + 1{,}10 \le 1{,}90 \tag{2.3-10} $$

=== p088R1
**Figura 2.12. Factor de amplificación dinámica ω para columnas de pórticos.**

{{IMG}}

*Descripción de la figura:* diagrama de momentos M_E^c en una columna de altura H y variación del factor ω con la altura, para pórticos planos y espaciales. Entre los valores de la tabla, ω varía linealmente.

| Nivel | ω, Pórtico Plano | ω, Pórtico Espacial |
|---|---|---|
| Techo | 1,00 | 1,10 |
| n (el inmediato inferior al techo) | 1,30 | 1,50 |
| Desde n-1 hasta el primer nivel por encima de 0,30 H | expresión [2.3-9] | expresión [2.3-10] |
| 2 | 1,30 | 1,50 |
| 1 (base) | 1,00 | 1,10 |

=== p088R9
**Figura 2.13. Momentos requeridos en columnas en los pisos inferiores de un pórtico.**

{{IMG}}

*Descripción de la figura:* para los niveles 1 a 7 se muestran, de izquierda a derecha, el diagrama de M_E^c, los factores de amplificación dinámica, los factores de sobrerresistencia y los momentos requeridos. Los factores ω crecen linealmente desde el nivel 2 hasta el primer nivel por encima de 0,30 H (el 6 en el ejemplo), desde el cual valen lo que indica la expresión. A 0,5 h_b del eje de la viga se marca el momento M_u de la expresión [2.3-8].

| Nivel | ω, pórticos planos | ω, pórticos espaciales | Factor de sobrerresistencia | Momento requerido (primer término de la expresión [2.3-8]) |
|---|---|---|---|---|
| 7 | ω_7, expresión [2.3-9] | ω_7, expresión [2.3-10] | φ_o^{b7} | ω_7 φ_o^{b7} M_E^{c7} |
| 6 | ω_6, expresión [2.3-9] | ω_6, expresión [2.3-10] | φ_o^{b6} | ω_6 φ_o^{b6} M_E^{c6} |
| 5 | ω_5 | ω_5 | φ_o^{b5} | ω_5 φ_o^{b5} M_E^{c5} |
| 4 | ω_4 | ω_4 | φ_o^{b4} | ω_4 φ_o^{b4} M_E^{c4} |
| 3 | ω_3 | ω_3 | φ_o^{b3} | ω_3 φ_o^{b3} M_E^{c3} |
| 2 | 1,30 | 1,50 | φ_o^{b2} | ω_2 φ_o^{b2} M_E^{c2} |
| 1 | 1,00 | 1,10 | (sin factor; artículo 2.3.4.1.1.) | ω_1 M_u^{c1} |

=== p089R1
$$ \phi_o^c = \frac{M_o^c}{M_E^c} \tag{2.3-11} $$

=== p090R1
**Figura 2.14. Amplificación de momentos de columnas con acción de voladizo, en los pisos inferiores de un pórtico.**

{{IMG}}

*Descripción de la figura:* igual que la Figura 2.13, para columnas cuyo diagrama de momentos en los pisos inferiores no cambia de signo. En la base, φ_o^c M_E^{c1} = λ_o M_n^{c1}. En los niveles 2 a 5 el factor de sobrerresistencia es φ_o^c, determinado en la base de la columna, y desde el nivel 6 es φ_o^b.

| Nivel | ω, pórticos planos | ω, pórticos espaciales | Factor de sobrerresistencia | Momento requerido (primer término de la expresión [2.3-8]) |
|---|---|---|---|---|
| 7 | ω_7, expresión [2.3-9] | ω_7, expresión [2.3-10] | φ_o^{b7} | ω_7 φ_o^{b7} M_E^{c7} |
| 6 | ω_6, expresión [2.3-9] | ω_6, expresión [2.3-10] | φ_o^{b6} | ω_6 φ_o^{b6} M_E^{c6} |
| 5 | ω_5 | ω_5 | φ_o^c | ω_5 φ_o^c M_E^{c5} |
| 4 | ω_4 | ω_4 | φ_o^c | ω_4 φ_o^c M_E^{c4} |
| 3 | ω_3 | ω_3 | φ_o^c | ω_3 φ_o^c M_E^{c3} |
| 2 | 1,30 | 1,50 | φ_o^c | ω_2 φ_o^c M_E^{c2} |
| 1 | 1,00 | 1,10 | (sin factor; artículo 2.3.4.1.1.) | ω_1 M_u^{c1} |

=== p090R2
$$ M_{u\,red} = R_m \left( \phi_o^b\,\omega\,M_E^c - 0{,}30\,h_b V_u \right) \tag{2.3-12} $$

=== p091R1
**Tabla 2.3. Factor de reducción de momento R_m**

En las columnas, P_u / (f'_c A_g): valores negativos, TRACCIÓN; valores positivos, COMPRESIÓN.

| ω ⁽¹⁾ | -0,150 | -0,125 | -0,100 | -0,075 | -0,050 | -0,025 | 0,00 | 0,025 | 0,050 | 0,075 | 0,100 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 |
| 1,10 | 0,85 | 0,86 | 0,88 | 0,89 | 0,91 | 0,92 | 0,94 | 0,95 | 0,97 | 0,98 | 1,00 |
| 1,20 | 0,72 | 0,75 | 0,78 | 0,81 | 0,83 | 0,86 | 0,89 | 0,92 | 0,94 | 0,97 | 1,00 |
| 1,30 | 0,62 | 0,65 | 0,69 | 0,73 | 0,77 | 0,81 | 0,85 | 0,88 | 0,92 | 0,96 | 1,00 |
| 1,40 | 0,52 | 0,57 | 0,62 | 0,67 | 0,71 | 0,76 | 0,81 | 0,86 | 0,90 | 0,95 | 1,00 |
| 1,50 | 0,44 | 0,50 | 0,56 | 0,61 | 0,67 | 0,72 | 0,76 | 0,83 | 0,89 | 0,94 | 1,00 |
| 1,60 | 0,37 | 0,44 | 0,50 | 0,56 | 0,62 | 0,69 | 0,75 | 0,81 | 0,88 | 0,94 | 1,00 |
| 1,70 | 0,31 | 0,38 | 0,45 | 0,52 | 0,59 | 0,66 | 0,73 | 0,79 | 0,86 | 0,93 | 1,00 |
| 1,80 | 0,30 | 0,33 | 0,41 | 0,48 | 0,56 | 0,63 | 0,70 | 0,78 | 0,85 | 0,93 | 1,00 |
| 1,90 | 0,30 | 0,30 | 0,37 | 0,45 | 0,53 | 0,61 | 0,68 | 0,76 | 0,84 | 0,92 | 1,00 |

=== p091R2
$$ P_{oE} = R_v \sum V_{oE}^b \tag{2.3-13} $$

=== p092R1
**Tabla 2.4. Factor de reducción de la carga axial inducida por la acción sísmica R_v**

En las columnas, el factor de amplificación dinámica ω.

| N° de pisos por encima del nivel considerado | ω: 1,30 o menor | ω: 1,50 | ω: 1,60 | ω: 1,70 | ω: 1,80 | ω: 1,90 |
|---|---|---|---|---|---|---|
| 2 | 0,97 | 0,97 | 0,96 | 0,96 | 0,96 | 0,95 |
| 4 | 0,94 | 0,94 | 0,93 | 0,92 | 0,91 | 0,91 |
| 6 | 0,91 | 0,90 | 0,89 | 0,88 | 0,87 | 0,86 |
| 8 | 0,88 | 0,87 | 0,86 | 0,84 | 0,83 | 0,81 |
| 10 | 0,85 | 0,84 | 0,82 | 0,80 | 0,79 | 0,77 |
| 12 | 0,82 | 0,81 | 0,78 | 0,76 | 0,74 | 0,72 |
| 14 | 0,79 | 0,77 | 0,75 | 0,72 | 0,70 | 0,67 |
| 16 | 0,76 | 0,74 | 0,71 | 0,68 | 0,66 | 0,63 |
| 18 | 0,73 | 0,71 | 0,68 | 0,64 | 0,61 | 0,58 |
| 20 o más | 0,70 | 0,68 | 0,64 | 0,61 | 0,57 | 0,54 |

=== p092R2
$$ P_u = P_G \pm P_{oE} \tag{2.3-14} $$

=== p093R1
$$ P_u \le 0{,}70\,\phi P_n \tag{2.3-15} $$

=== p093R2
donde

$$ P_n = \alpha_1 f'_c \left( A_g - A_{st} \right) + f_y A_{st} \tag{2.3-16} $$

=== p093R3
$$ \text{Si } f'_c \le 55\ \text{MPa} \qquad \alpha_1 = 0{,}85 \tag{2.3-17a} $$

=== p093R4
$$ \text{Si } f'_c > 55\ \text{MPa} \qquad 0{,}75 \le \alpha_1 = 0{,}85 - 0{,}004\,(f'_c - 55) \le 0{,}85 \tag{2.3-17b} $$

=== p094R9
**Figura 2.15. Determinación de la longitud de la zona de formación potencial de rótula plástica (l_p) en columnas que presentan un punto de inflexión dentro del piso.**

{{IMG}}

La longitud de la zona de formación de rótula plástica (l_p) será el mayor valor entre: γb_c, γh_c, γd_c o ηH_c, con:

| Esfuerzo axial P_u | γ | η |
|---|---|---|
| P_u ≤ 0,25 φ f'_c A_g | 1,0 | 0,20 |
| 0,25 φ f'_c A_g < P_u ≤ 0,50 φ f'_c A_g | 2,0 | 0,30 |
| 0,50 φ f'_c A_g < P_u ≤ 0,70 φ f'_c A_g | 3,0 | 0,40 |

*Descripción de la figura:* columna de altura de piso H_c entre ejes de vigas, con una zona l_p en cada extremo, medida desde la cara de la viga, y su diagrama de momentos, que cambia de signo en un punto de inflexión dentro del piso. La sección es circular, de diámetro d_c, o rectangular, de lados b_c y h_c.

=== p095R9
**Figura 2.16. Determinación de la longitud de la zona de formación potencial de rótula plástica (l_p) en columnas que no presentan un punto de inflexión dentro del piso.**

{{IMG}}

La longitud de la zona de formación de rótula plástica (l_p) será el mayor valor entre: γb_c, γh_c, γd_c o distancia donde el momento cae a un valor η M_o^c, con:

| Esfuerzo axial P_u | γ | η |
|---|---|---|
| P_u ≤ 0,25 φ f'_c A_g | 1,0 | 0,80 |
| 0,25 φ f'_c A_g < P_u ≤ 0,50 φ f'_c A_g | 2,0 | 0,70 |
| 0,50 φ f'_c A_g < P_u ≤ 0,70 φ f'_c A_g | 3,0 | 0,60 |

*Descripción de la figura:* columna de altura de piso H_c entre ejes de vigas, con una zona l_p en cada extremo, y su diagrama de momentos, cuyo punto de inflexión queda por encima del piso. El diagrama a utilizar parte del mismo momento M_o^c en la base que el diagrama original, pero con una pendiente de 0,80 α, siendo α la del original; l_p llega hasta la sección donde el momento vale η M_o^c.

=== p098C1
**Figura C2.9. Identificación del tipo de columna y el requerimiento de confinamiento.**

{{IMG}}

*Descripción de la figura:* pórtico de cinco pisos con rótulas plásticas en los extremos de las vigas, en la base de las columnas y en su extremo superior del último piso. Los dos extremos de la columna con rótulas se diseñan por resistencia (DR), y el resto, por capacidad (DC).

| Piso | Columna plástica (CP) o elástica (CE) | Zona crítica (ZC) | Zona normal (ZN) | Zona crítica (ZC) |
|---|---|---|---|---|
| Último | CP | 100% | 70% | 100% |
| Cuarto | CE | 70% | 50% | 70% |
| Tercero | CE | 70% | 50% | 70% |
| Segundo | CE | 70% | 50% | 70% |
| Primero | CP | 100% | 70% | 100% |

Los porcentajes son de armadura de confinamiento.

=== p098R2
$$ A_{sh} = \frac{(1{,}30 - \rho_t m)\,s\,h''}{3{,}30}\,\frac{A_g}{A_c}\,\frac{f'_c}{f_{yt}}\,\frac{P_u}{\phi f'_c A_g} - 0{,}006\,s\,h'' \tag{2.3-18} $$

=== p099R1
$$ A_{te} = \frac{\sum A_b}{96}\,\frac{f_y}{f_{yt}}\,\frac{s}{d_b} \tag{2.3-19} $$

=== p100R1
**Figura 2.17. Detalles de armadura transversal de columnas rectangulares en zona de rótula plástica.**

{{IMG}}

*Descripción de la figura:* dos secciones de columna de lado b_c con estribos cerrados superpuestos. Las barras longitudinales sin sujetar quedan entre barras sujetas separadas ≤ Y_1. En la segunda sección, un estribo en rombo sujeta la barra central porque la distancia entre las barras sujetas por los estribos rectangulares es > Y_1; el ángulo interior del estribo es ≤ 135°. Y_1 es la mayor longitud entre 200 mm y b_c/4.

=== p101R1
$$ \rho_s = \frac{(1{,}30 - \rho_t m)}{2{,}40}\,\frac{A_g}{A_c}\,\frac{f'_c}{f_{yt}}\,\frac{P_u}{\phi f'_c A_g} - 0{,}0084 \tag{2.3-20} $$

=== p101R2
$$ \rho_s = \frac{A_{st}}{110\,d''}\,\frac{f_y}{f_{yt}}\,\frac{1}{d_b} \tag{2.3-21} $$

=== p102C1
$$ \rho_s = \frac{4 A_{sp}}{d''\,s} = \pi\,\frac{d_{te}^2}{d''\,s} $$

=== p104C9
**Figura C2.10. Ejemplos de disposición de armadura transversal en zona de rótula plástica en una columna cuadrada, considerando que f_y = f_{yt}, y una separación s = 6d_b.**

{{IMG}}

*Descripción de la figura:* casos A y B, columnas cuadradas de lado b, con el núcleo de dimensiones h''_x y h''_y. Y_1 es la mayor longitud entre 200 mm y b/4; los estribos interiores hacen falta porque la distancia entre barras sujetas es > Y_1.

| | CASO A | CASO B |
|---|---|---|
| Estribos | A_1 cuadrado exterior; dos A_2 rectangulares y un A_3 de una rama en X; A_4 rectangular y A_5 de una rama en Y | A_1 cuadrado exterior; un A_2 rectangular y un A_3 de una rama en X (estribo suplementario con gancho por fuera del estribo exterior); A_4 rectangular y A_5 de una rama en Y |
| Confinamiento X | A_{shx} = 2A_1 + 4A_2 + A_3 | A_{shx} = 2A_1 + 2A_2 + A_3 |
| Confinamiento Y | A_{shx} [sic] = 2A_1 + 2A_4 + A_5 | A_{shx} [sic] = 2A_1 + 2A_4 + A_5 |
| Restricción al pandeo | A_{te} = A_b/16 | A_{te1} = A_b/16; A_{te2} = 1,5 A_b/16; A_{te3} = 2 A_b/16; A_{te4} = A_b/16; A_{te5} = A_b/16 |

*Nota de transcripción: el original escribe A_{shx} también en el confinamiento Y, en los cuatro casos de la figura.*

=== p105C9
**Figura C2.10. (continuación) Ejemplos de disposición de armadura transversal en zona de rótula plástica en una columna cuadrada, considerando que f_y = f_{yt}, y una separación s = 6d_b.**

{{IMG}}

*Descripción de la figura:* casos C y D, con la misma notación.

| | CASO C | CASO D |
|---|---|---|
| Estribos | A_1 cuadrado exterior; A_2 octogonal, con lados a 45°; A_3 de una rama en X; A_4 de una rama en Y | A_1 cuadrado exterior; dos A_2 rectangulares en X; A_3 en rombo; A_4 rectangular en Y |
| Confinamiento X | A_{shx} = 2A_1 + 2(0,707A_2) + A_3 | A_{shx} = 2A_1 + 4A_2 + + [sic] 2(0,707A_3) |
| Confinamiento Y | A_{shx} [sic] = 2A_1 + 2(0,707A_2) + A_4 | A_{shx} [sic] = 2A_1 + 2A_4 + + [sic] 2(0,707A_3) |
| Restricción al pandeo | A_{te1} = A_b/16; A_{te2} = A_b/(16x0,707); A_{te3} = A_b/16; A_{te4} = A_b/16 | A_{te1} = A_b/16; A_{te2} = A_b/16; A_{te3} = A_b/(16x2x0,707); A_{te4} = A_b/16 |

=== p107R1
$$ V_d = \phi V_n \ge V_u \tag{2.3-22} $$

=== p107R2
$$ V_u = \frac{M_o^{c\,base} + M_o^{c\,capitel}}{L_n} \tag{2.3-23} $$

=== p107R3
$$ V_u = \frac{M_u + M_o^c}{L_n} \tag{2.3-24} $$

=== p108R1
$$ M_o^c = \left[ \lambda_o + 2 \left( \frac{P_u}{f'_c A_g} - 0{,}10 \right)^2 \right] M_n^c \tag{2.3-25} $$

=== p108R2
$$ V_u = 1{,}30\,\phi_o^b\,V_E^c \tag{2.3-26} $$

=== p108R3
$$ V_u = 1{,}60\,\phi_o^b\,V_E^c \tag{2.3-27} $$

=== p109R1
$$ V_u \le 0{,}16\,f'_c\,A_{cv} \tag{2.3-28.a} $$

=== p109R2
$$ V_u \le 0{,}85\sqrt{f'_c}\,A_{cv} \tag{2.3-28.b} $$

=== p110R1
$$ V_n = V_c + V_s \tag{2.3-29} $$

=== p110R2
$$ V_c = v_c\,A_{cv} \tag{2.3-30} $$

=== p110R3
$$ v_c = 3\,k_a\,v_b \left[ \frac{P_u}{f'_c A_g} - 0{,}10 \right] \ge 0 \tag{2.3-31.a} $$

=== p110R4
$$ v_c = k_a\,v_b \left[ 1 + \frac{3\,P_u}{f'_c A_g} \right] \tag{2.3-31.b} $$

=== p110R5
$$ v_c = k_a\,v_b \left[ 1 + \frac{12\,P_u}{f'_c A_g} \right] \ge 0 \tag{2.3-31.c} $$

=== p111R1
$$ v_b = (0{,}07 + 10\,\rho_{ef})\sqrt{f'_c} \le 0{,}20\sqrt{f'_c} \tag{2.3-32} $$

=== p111C7
$$ \rho_{ef} = \frac{A_{se}}{A_g} $$

=== p112C1
**Figura C2.11. Ejemplos para la determinación del área efectiva de corte en columnas.**

{{IMG}}

*Descripción de la figura:* el área efectiva de corte A_{cv} se muestra rayada en cuatro casos:

| Sección | Dirección del corte | A_{cv} |
|---|---|---|
| Circular | V_x o V_y | Círculo de diámetro d''_c |
| Rectangular | V_y | Rectángulo de ancho b_y y altura útil d_y |
| T | V_y (paralelo al alma) | Rectángulo de ancho b_{wy} y altura útil d_y |
| T | V_x (paralelo al ala) | Rectángulo de ancho b_{wx} y altura útil d_x |

**Figura C2.12. Área efectiva de la armadura longitudinal traccionada en columnas.**

*Descripción de la figura:* se computa como efectiva (A_{se}) la armadura ubicada en el tercio de la altura útil (d/3) del lado del borde traccionado. En la columna circular del ejemplo, A_{st} = 16A_b y A_{se} = 7A_b; en la rectangular, A_{st} = 20A_b y A_{se} = 9A_b.

=== p112R2
$$ V_s = \frac{A_v f_{yt} d}{s} \tag{2.3-33} $$

=== p113C1
**Figura C2.13 Ejemplos para la determinación de la armadura de corte total en columnas cuadradas.**

{{IMG}}

*Descripción de la figura:* tres columnas cuadradas con un estribo exterior A_1 y distintos estribos interiores.

| Ejemplo | Estribos interiores | Armadura de corte en X | Armadura de corte en Y |
|---|---|---|---|
| A | A_2 rectangular, con sus lados mayores en Y; A_3 rectangular, con sus lados mayores en X | A_{vx} = 2A_1 + 2(1/3)A_2 + 2A_3 | A_{vy} = 2A_1 + 2A_2 + 2(1/3)A_3 |
| B | A_2 octogonal | A_{vx} = 2A_1 + 2(1/3)A_2 + 4(1/3)0,707A_2 | A_{vy} = 2A_1 + 2(1/3)A_2 + 4(1/3)0,707A_2 |
| C | Dos A_2 de una rama en Y; dos A_3 de una rama en X | A_{vx} = 2A_1 + 2A_3 | A_{vy} = 2A_1 + 2A_2 |

=== p113R2
$$ V_s = \frac{\pi}{2}\,\frac{A_{v1} f_{yt}\,d''}{s} \tag{2.3-34} $$

=== p114C1
**Figura C2.14. Ejemplos para la determinación de la resistencia nominal a corte proporcionada por estribos en columnas circulares.**

{{IMG}}

*Descripción de la figura:* tres columnas circulares con un estribo circular exterior A_1, de diámetro d''_c, y distintos estribos interiores.

| Ejemplo | Estribos interiores | Resistencia nominal a corte proporcionada por los estribos |
|---|---|---|
| A | Ninguno | V_{sx} = V_{sy} = (π/2) A_v f_y (d''_c/s) con A_v = A_1 |
| B | A_2 cuadrado, de lado d'_1 | circular: V_{sx} = V_{sy} = (π/2) A_v f_y (d''_c/s) con A_v = A_1; rectangular: V_{sx} = V_{sy} = A_v f_y (d'_1/s) con A_v = 2A_2 |
| C | Dos A_2 de una rama, uno en X y otro en Y, de longitud d'_1 | circular: V_{sx} = V_{sy} = (π/2) A_v f_y (d''_c/s) con A_v = A_1; de una rama: V_{sx} = V_{sy} = A_v f_y (d'_1/s) con A_v = A_2 |

=== p120R1
**Figura 2.18. Confinamiento en empalmes por yuxtaposición en columnas circulares.**

{{IMG}}

*Descripción de la figura:* dos sectores de una columna circular con barras empalmadas y el estribo circular A_{tr}(d_b), traccionado con una fuerza A_{tr} f_{yt} en cada extremo. (a) Barras empalmadas una junto a otra a lo largo del perímetro: la superficie potencial de separación sale en forma radial hacia el recubrimiento en cada empalme. (b) Barras empalmadas en dirección radial: la superficie potencial de separación recorre el perímetro entre las dos capas de barras; la fuerza sobre cada empalme es N = A_{tr} f_{yt} 6/n, con n > 6.
