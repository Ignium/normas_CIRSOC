=== p062U1
{{IMG}}

*Descripción de la figura:* planta de la vivienda con la numeración de las superficies y las direcciones del viento. Voladizo de 0,60 m (típico) en todo el perímetro.

- Paredes: 1, lado izquierdo; 2, lado superior; 3, lado derecho; 4, lado inferior del cuerpo derecho; 5, lado izquierdo del cuerpo saliente, junto al porche; 6, lado inferior retirado, detrás del porche.
- Cubierta: 7, faldón triangular de la izquierda; 8, faldón superior; 9, faldón inferior; 10, faldón derecho; 11, faldón que da al porche; 12, cubierta del porche.
- Viento: A desde la izquierda, B desde arriba, C desde la derecha y D desde abajo.

=== p063U1
{{IMG}}

*Descripción de la figura:* frente D. A la izquierda, el sector con porche, de 14,40 m; a la derecha, el cuerpo saliente, de 9,60 m.

=== p063U3
{{IMG}}

*Descripción de la figura:* frente A. Altura de pared de 3 m; ancho de la vivienda, 9,60 m, y del porche, 2,40 m.

=== p063U4
{{IMG}}

*Descripción de la figura:* frente C. Altura de pared de 3 m y ancho de 12 m.

=== p064U1
$$ \text{Altura media de cubierta:} \quad 3{,}0 + \frac{4{,}80 \; tg \, 15º}{2} = 3{,}64 \text{ m} $$

=== p068U2
{{IMG}}

*Descripción de la figura:* perfil de la colina, de 45 m de altura. La vivienda está a 75 m de la cresta, en horizontal. El punto a media altura (22,5 m) está a 180 m de la cresta.

=== p068U4
Velocidad básica del viento V = 41 m/s  
Categoría II: I = 1,0  
Exposición B, K_z = K_h = 0,59 para Caso 2 (SPRFV)  
K_h = 0,72 para Caso 1 (C&R)  
Factor de direccionalidad: K_d = 0,85  
Clasificación: Cerrada

=== p069U1
$$ K_2 = \left( 1 - \frac{75}{(1{,}5)(180)} \right) = 0{,}72 $$

=== p069U3
$$ K_3 = e^{-\frac{4(5)}{180}} = 0{,}89 \quad \text{(se adopta } z = 5 \text{ m para ser consistente con } K_z \text{)} $$

=== p070U1
{{IMG}}

*Descripción de la figura:* edificio con cubierta a dos aguas de pendiente 1:3, de 60 m (30 m + 30 m) × 75 m en planta y 6 m de altura de alero. Pórticos cada 7,5 m, con correas de cubierta, correas de pared y arriostramientos. La cumbrera es paralela al lado de 75 m.

=== p071U1
| Altura (m) | K_z | q_z (N/m^2) |
|---|---|---|
| 0-5 | 0,87 | 725 |
| Alero h_t = 6 | 0,90 | 750 |
| 9 | 0,98 | 817 |
| h = 11 | 1,02 | 850* |
| 12 | 1,04 | 867 |
| 15 | 1,09 | 909 |
| Cumbrera h_t = 16 | 1,10 | 917 |

**Nota:** q_h = 850 N/m^2

=== p072U1
q_i = q_h para paredes a barlovento, paredes laterales, paredes a sotavento y cubiertas de edificios cerrados y para la evaluación de la presión interna negativa en edificios parcialmente cerrados.  
q_i = q_z para la evaluación de la presión interna positiva en edificios parcialmente cerrados, donde la altura z está definida como el nivel de la abertura más elevada del edificio que puede afectar la presión interna positiva. Para la evaluación de la presión interna positiva, q_i se puede calcular conservativamente a la altura h (q_i = q_h).  
G = 0,85, factor de efecto de ráfaga según el artículo 5.8.1.  
C_p valores obtenidos de la Figura 3.  
(GC_{pi}) valores obtenidos de la Tabla 7.

=== p072U2
| Superficie | Dirección del viento | Relación L/B | C_p |
|---|---|---|---|
| Pared a barlovento | Todas | Todas | 0,80 |
| Pared a sotavento | ⊥ a la cumbrera | 0,80 | -0,50 |
| Pared a sotavento | ∥ a la cumbrera | 1,25 | -0,45 (interpolación) |
| Paredes laterales | Todas | Todas | -0,70 |

=== p073U1
| Superficie | 15º | 18º 26' | 20º |
|---|---|---|---|
| Cubierta a barlovento | -0,5 | -0,36 (interpolación) | -0,3 |
| Cubierta a barlovento | 0,0 | 0,14 (interpolación) | 0,2 |
| Cubierta a sotavento | -0,5 | -0,57 (interpolación) | -0,6 |

=== p073U2
| Superficie | z (m) | q (N/m^2) | C_p | Presión neta en N/m^2 con (+GC_{pi}) | Presión neta en N/m^2 con (-GC_{pi}) |
|---|---|---|---|---|---|
| Pared a barlovento | 0-5 | 725 | 0,8 | 340 | 646 |
| Pared a barlovento | 6 | 750 | 0,8 | 357 | 663 |
| Pared a sotavento | Todas | 850 | -0,5 | -514 | -208 |
| Paredes laterales | Todas | 850 | -0,7 | -659 | -353 |
| Cubierta a barlovento* | - | 850 | -0,36 | -413 | -107 |
| Cubierta a barlovento* | - | 850 | 0,14 | -52 | 254 |
| Cubierta a sotavento | - | 850 | -0,57 | -565 | -259 |

**Notas:** q_h = 850 N/m^2; G = 0,85; GC_{pi} = ± 0,18

(*) Dos casos de carga sobre la cubierta a barlovento y dos presiones internas dan un total de cuatro casos de carga (ver las Figuras 3.6. y 3.7 [sic: son las Figuras 3.15 y 3.16])

=== p074U1
| Superficie | h/L | Distancia desde el borde a barlovento | C_p |
|---|---|---|---|
| Cubierta | ≤ 0,5 | 0 a h | -0,9 |
| Cubierta | ≤ 0,5 | h a 2h | -0,5 |
| Cubierta | ≤ 0,5 | > 2h | -0,3 |

=== p074U2
{{IMG}}

**Figura 3.15. Presiones de diseño netas para el SPRFV para viento normal a la cumbrera con coeficiente negativo de presión externa a barlovento en cubierta.**

> **Nota de transcripción:** en la página impresa la imagen tapa este epígrafe; se tomó del texto del PDF.

*Descripción de la figura:* dos cortes por el lado de 60 m, con el viento desde la izquierda. En la pared a barlovento, el cambio de presión está a 5 m de altura.

| Superficie | Presión interna de + 153 N/m^2 | Presión interna de - 153 N/m^2 |
|---|---|---|
| Pared a barlovento, 0 a 5 m | 340 | 646 |
| Pared a barlovento, desde 5 m hasta el alero | 357 | 663 |
| Cubierta a barlovento | -413 | -107 |
| Cubierta a sotavento | -565 | -259 |
| Pared a sotavento | -514 | -208 |

=== p075U1
{{IMG}}

*Descripción de la figura:* dos cortes por el lado de 60 m, con el viento desde la izquierda. En la pared a barlovento, el cambio de presión está a 5 m de altura.

| Superficie | Presión interna de + 153 N/m^2 | Presión interna de - 153 N/m^2 |
|---|---|---|
| Pared a barlovento, 0 a 5 m | 340 | 646 |
| Pared a barlovento, desde 5 m hasta el alero | 357 | 663 |
| Cubierta a barlovento | -52 | 254 |
| Cubierta a sotavento | -565 | -259 |
| Pared a sotavento | -514 | -208 |

=== p076U1
| Superficie | z (m) | q (N/m^2) | C_p | Presiones netas (N/m^2) con +GC_{pi} | Presiones netas (N/m^2) con -GC_{pi} |
|---|---|---|---|---|---|
| Pared a barlovento | 0-5 | 725 | 0,8 | 340 | 646 |
| Pared a barlovento | 6 | 750 | 0,8 | 357 | 663 |
| Pared a barlovento | 9 | 817 | 0,8 | 403 | 709 |
| Pared a barlovento | 12 | 867 | 0,8 | 437 | 743 |
| Pared a barlovento | 16 | 917 | 0,8 | 471 | 777 |
| Pared a sotavento | Todas | 850 | -0,45 | -478 | -172 |
| Paredes laterales | Todas | 850 | -0,7 | -659 | -353 |
| Cubierta | 0 a h* | 850 | -0,9 | -803 | -497 |
| Cubierta | h a 2h* | 850 | -0,5 | -514 | -208 |
| Cubierta | > 2h* | 850 | -0,3 | -370 | -64 |

**Notas:** q_h = 850 N/m^2; G = 0,85; GC_{pi} = ± 0,18; h = 11 m

(*) Distancia desde el borde a barlovento

=== p076U2
{{IMG}}

*Descripción de la figura:* corte longitudinal (75 m de largo y 16 m de altura) y corte transversal, con presión interna de + 153 N/m^2 y el viento desde la izquierda en el corte longitudinal.

- Pared a barlovento, hacia adentro: 340 N/m^2 (0 a 5 m), 357 (5 a 6 m), 403 (6 a 9 m), 437 (9 a 12 m) y 471 (12 a 16 m).
- Pared a sotavento: -478 N/m^2. Paredes laterales: -659 N/m^2.
- Cubierta, desde el borde a barlovento: -803 N/m^2 (primeros 11 m), -514 (11 m siguientes) y -370 (resto), iguales en los dos faldones.

=== p077U1
{{IMG}}

*Descripción de la figura:* corte longitudinal (75 m de largo y 16 m de altura) y corte transversal, con presión interna negativa y el viento desde la izquierda en el corte longitudinal.

- Pared a barlovento, hacia adentro: 646 N/m^2 (0 a 5 m), 663 (5 a 6 m), 709 (6 a 9 m), 743 (9 a 12 m) y 777 (12 a 16 m).
- Pared a sotavento: -172 N/m^2. Paredes laterales: -353 N/m^2.
- Cubierta, desde el borde a barlovento: -497 N/m^2 (primeros 11 m), -208 (11 m siguientes) y -64 (resto), iguales en los dos faldones.

=== p078U1
ó 7,5 (7,5/3) = 18,75 m^2 (valor a adoptar)

=== p078U2
| C & R | A (m^2) | (GC_p) externos, Zonas 4 y 5 | (GC_p) externos, Zona 4 | (GC_p) externos, Zona 5 |
|---|---|---|---|---|
| Correa de pared | 18,75 | 0,77 | -0,87 | -0,95 |
| Panel | 1,33 | 0,98 | -1,08 | -1,36 |
| Fijador | 0,6 | 1,00 | -1,10 | -1,40 |
| Otros ⁽*⁾ | ≤ 1,0 | 1,00 | -1,10 | -1,40 |
| Otros ⁽*⁾ | ≥ 50,0 | 0,70 | -0,80 | -0,80 |

**Nota:** ⁽*⁾ Otros C & R pueden ser puertas, ventanas, etc.

=== p078U3
| Componente | Presión de diseño que controla, Zona 4, positiva | Zona 4, negativa | Zona 5, positiva | Zona 5, negativa |
|---|---|---|---|---|
| Correa de pared | 808 | -893 | 808 | -961 |
| Panel | 986 | -1071 | 986 | -1309 |
| Fijador | 1003 | -1088 | 1003 | -1343 |
| A ≤ 1,0 m^2 | 1003 | -1088 | 1003 | -1343 |
| A ≥ 50,0 m^2 | 748 | -833 | 748 | -833 |

=== p079U1
| Componente | A (m^2) | (GC_p) externos, Zonas 1, 2 y 3 | (GC_p) externos, Zona 1 | (GC_p) externos, Zonas 2 y 3 |
|---|---|---|---|---|
| Correa | 18,75 | 0,3 | -0,8 | -1,4 |
| Panel | 0,90 | 0,5 | -0,9 | -2,1 |
| Fijador | 0,45 | 0,5 | -0,9 | -2,1 |
| Otros ⁽*⁾ | ≤ 1,0 | 0,5 | -0,9 | -2,1 |
| Otros ⁽*⁾ | ≥ 10,0 | 0,3 | -0,8 | -1,4 |

**Nota:** ⁽*⁾ Otros C & R pueden ser lucernas, etc.

=== p079U2
| Componente | Presiones de diseño que se adoptan: positiva, Zonas 1, 2 y 3 | Negativa, Zona 1 | Negativa, Zonas 2 y 3 |
|---|---|---|---|
| Correa | 500* | -833 | -1343 |
| Panel | 578 | -918 | -1938 |
| Fijador | 578 | -918 | -1938 |
| A ≤ 1,0 m^2 | 578 | -918 | -1938 |
| A ≥ 10,0 m^2 | 500 | -833 | -1343 |

**Nota:** (*) El artículo 1.4. establece un mínimo de 500 N/m^2

=== p080U1
$$ = \frac{4{,}40(-961) + (7{,}50 - 4{,}40)(-893)}{7{,}50} = -933 \text{ N/m}^2 $$

=== p080U2
$$ = \frac{4{,}40(-1343) + (7{,}50 - 4{,}40)(-833)}{7{,}50} = -1132 \text{ N/m}^2 $$

=== p080U3
{{IMG}}

*Descripción de la figura:* la correa-puntal con una carga uniforme de 1132 N/m^2 hacia arriba y una fuerza axial de compresión en cada extremo. Rótulo de la fuerza: «Reacción sobre la pared extrema en el plano de la cubierta (de la Figura 3.17. a)».
