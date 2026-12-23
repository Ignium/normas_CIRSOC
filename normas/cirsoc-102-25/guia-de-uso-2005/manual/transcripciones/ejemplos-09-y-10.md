=== p090U1
generados por el viento.  
Los paneles de cubierta son de 0,60 m de ancho y 6 m de largo.

{{IMG}}

*Descripción de la figura:* planta de 24 m × 12 m, más un voladizo de 2,1 m a lo largo de uno de los lados de 24 m. En el corte, cubierta de una pendiente con paredes de 4,5 m y 7,5 m, separadas 12 m; el voladizo de 2,1 m está del lado de la pared baja.

=== p091U1
| Altura h (m) | K_z, Exposición B, Caso 1 ⁽*⁾ | K_z, Exposición B, Caso 2 ⁽*⁾ | q_z, q_h, Exposición B, Caso 1 ⁽*⁾ | q_z, q_h, Exposición B, Caso 2 ⁽*⁾ |
|---|---|---|---|---|
| 0-5 | 0,72 | 0,59 | 938 | 769 |
| 6 | 0,72 | 0,62 | 938 | 808 |
| 7,5 | 0,72 | 0,66 | 938 | 860 |

**Nota:** ⁽*⁾ Ver Notas de Tabla 5. Caso 1 C&R, Caso 2 SPRFV

=== p092U1
$$ R_i = 0{,}5 \left[ 1 + \frac{1}{\sqrt{1 + \dfrac{V_i}{6954 \, A_{og}}}} \right] \leq 1 $$

=== p092U4
$$ R_i = 0{,}5 \left[ 1 + \frac{1}{\sqrt{1 + \dfrac{24 \times 12 \times 6}{6954 \, (50\% \times 4{,}5 \times 24)}}} \right] = 0{,}9987 \cong 1 $$

> **Nota de transcripción:** la cuenta da 0,9989; no cambia el resultado adoptado.

=== p092U5
| Superficie | Dirección del viento | L/B | C_p |
|---|---|---|---|
| Pared a sotavento | ∥ a la pendiente de cubierta | 0,5 | -0,5 |
| Pared a sotavento | ⊥ a la pendiente de cubierta | 2,0 | -0,3 |
| Pared a barlovento | - | - | 0,8 |
| Paredes laterales | - | - | -0,7 |

=== p093U1
| Dirección del viento | h/L | θº | C_p |
|---|---|---|---|
| ∥ a la pendiente de cubierta | 0,5 | 14 | -0,74 como pendiente a barlovento |
| ∥ a la pendiente de cubierta | 0,5 | 14 | -0,50 como pendiente a sotavento |
| ⊥ a la pendiente de cubierta | 0,25 | 0 | -0,90 (0-6 m) ⁽*⁾ |
| ⊥ a la pendiente de cubierta | 0,25 | 0 | -0,50 (6-12 m) |
| ⊥ a la pendiente de cubierta | 0,25 | 0 | -0,30 (12-24 m) |

**Nota:** ⁽*⁾ Distancia desde el borde a barlovento de la cubierta.

=== p094U1
| Dirección del viento | Superficie | z (m) | q_z, q_h (N/m^2) | C_p externa ⁽*⁾ | Presión de diseño (N/m^2) (+GC_{pi}) | Presión de diseño (N/m^2) (-GC_{pi}) |
|---|---|---|---|---|---|---|
| Pared a barlovento 4,5 m | Pared a barlovento | 0-5 | 769 | 0,80 | 79 | 967 |
| Pared a barlovento 4,5 m | Pared a sotavento | 0-7,5 | 808 | -0,50 | -788 | 101 |
| Pared a barlovento 4,5 m | Pared lateral | Todas | 808 | -0,70 | -925 | -36 |
| Pared a barlovento 4,5 m | Cubierta | -- | 808 | -0,74 | -953 | -64 |
| Pared a barlovento 4,5 m | Volado (superior) | -- | 808 | -0,74 | -508 ⁽**⁾ | -508 ⁽**⁾ |
| Pared a barlovento 4,5 m | Volado (inferior) | -- | 769 | 0,80 | 523 ⁽**⁾ | 523 ⁽**⁾ |
| Pared a barlovento 7,5 m | Pared a barlovento | 0-5 | 769 | 0,80 | 79 | 967 |
| Pared a barlovento 7,5 m | Pared a barlovento | 5-6 | 808 | 0,80 | 105 | 994 |
| Pared a barlovento 7,5 m | Pared a barlovento | 6-7,5 | 860 | 0,80 | 140 | 1029 |
| Pared a barlovento 7,5 m | Pared a sotavento | Todas | 808 | -0,50 | -788 | 101 |
| Pared a barlovento 7,5 m | Pared lateral | Todas | 808 | -0,70 | -925 | -36 |
| Pared a barlovento 7,5 m | Cubierta | -- | 808 | -0,50 | -788 | 101 |
| Pared a barlovento 7,5 m | Volado (superior) | -- | 808 | -0,50 | 343 ⁽**⁾ [sic: -343] | -343 ⁽**⁾ |
| Pared a barlovento 7,5 m | Volado (inferior) | -- | -- | -- | 0 ⁽**⁾ | 0 ⁽**⁾ |

**Notas:** ⁽*⁾ El cálculo de las presiones externas incluye G = 0,85

⁽**⁾ Las presiones sobre el voladizo no están afectadas por las presiones internas. Conservativamente se toma q_i = q_h

=== p094U2
| Superficie | z ó Distancia ⁽***⁾ (m) | q_z, q_h (N/m^2) ⁽*⁾ | C_p | Presión de diseño (N/m^2) (+GC_{pi}) ⁽**⁾ | Presión de diseño (N/m^2) (-GC_{pi}) ⁽**⁾ |
|---|---|---|---|---|---|
| Pared a barlovento | 0-5 | 769 | 0,8 | 79 | 967 |
| Pared a barlovento | 5-6 | 808 | 0,8 | 105 | 994 |
| Pared a barlovento | 6-7,5 | 860 | 0,8 | 140 | 1029 |
| Pared a sotavento | todas | 808 | -0,3 | -650 | 238 |
| Pared lateral | todas | 808 | -0,7 | -925 | -36 |
| Cubierta ⁽****⁾ | 0-6 | 808 | -0,9 | -1063 | -174 |
| Cubierta ⁽****⁾ | 6-12 | 808 | -0,5 | -788 | 101 |
| Cubierta ⁽****⁾ | 12-24 | 808 | -0,3 | -650 | 238 |

**Notas:**

⁽*⁾ El cálculo de las presiones externas incluye G = 0,85

⁽**⁾ La presión interna está asociada con conservativamente q_h = 808 N/m^2.

⁽***⁾ La distancia a lo largo de la cubierta se mide desde el borde a barlovento dominante.

⁽****⁾ Sobre el voladizo actúa solamente la presión externa.

=== p095U1
{{IMG}}

*Descripción de la figura:* dos cortes por el lado de 12 m, con el viento desde la izquierda y la pared baja, con el voladizo, a barlovento. Presiones, en N/m^2:

| Superficie | Presión interna positiva (+GC_{pi}) | Presión interna negativa (-GC_{pi}) |
|---|---|---|
| Pared a barlovento | 79 hacia adentro | 967 hacia adentro |
| Voladizo, cara superior | 508 hacia arriba | 508 hacia arriba |
| Voladizo, cara inferior | 523 hacia arriba | 523 hacia arriba |
| Cubierta | 953 hacia arriba | 64 hacia arriba |
| Pared a sotavento | 788 hacia afuera | 101 hacia adentro |

=== p096U1
{{IMG}}

*Descripción de la figura:* dos cortes por el lado de 12 m, con el viento desde la izquierda y la pared alta a barlovento; el voladizo queda a sotavento. Presiones, en N/m^2:

| Superficie | Presión interna positiva (+GC_{pi}) | Presión interna negativa (-GC_{pi}) |
|---|---|---|
| Pared a barlovento, 0 a 5 m | 79 hacia adentro | 967 hacia adentro |
| Pared a barlovento, 5 a 6 m | 105 hacia adentro | 994 hacia adentro |
| Pared a barlovento, desde 6 m hasta arriba | 140 hacia adentro | 1029 hacia adentro |
| Cubierta | 788 hacia arriba | 101 hacia abajo |
| Voladizo | 343 hacia arriba | 343 hacia arriba |
| Pared a sotavento | 788 hacia afuera | 101 hacia adentro |

=== p097U1
{{IMG}}

*Descripción de la figura:* dos cortes por el lado de 24 m, con el viento desde la izquierda. Presiones, en N/m^2:

| Superficie | Presión interna positiva (+GC_{pi}) | Presión interna negativa (-GC_{pi}) |
|---|---|---|
| Pared a barlovento, 0 a 5 m | 79 hacia adentro | 967 hacia adentro |
| Pared a barlovento, 5 a 6 m | 105 hacia adentro | 994 hacia adentro |
| Pared a barlovento, 6 a 7,5 m | 140 hacia adentro | 1029 hacia adentro |
| Cubierta, primeros 6 m | 1063 hacia arriba | 174 hacia arriba |
| Cubierta, 6 m siguientes | 788 hacia arriba | 101 hacia abajo |
| Cubierta, resto | 650 hacia arriba | 238 hacia abajo |
| Pared a sotavento | 650 hacia afuera | 238 hacia adentro |

=== p098U1
| Area (m^2) | Coeficientes de presión, Zonas 4 y 5 (GC_p) | Zona 4 (-GC_p) | Zona 5 (-GC_p) |
|---|---|---|---|
| 6,75 | 0,85 | -0,95 | -1,11 |
| 12 | 0,81 | -0,91 | -1,02 |
| 18,75 | 0,77 | -0,87 | -0,95 |

=== p098U2
| Altura de pared (m) | Presiones de diseño, N/m^2, Zonas 4 y 5, Positiva | Zona 4, negativa | Zona 5, Negativa |
|---|---|---|---|
| 4,5 | 1313 | -1407 | -1557 |
| 6,0 | 1276 | -1369 | -1473 |
| 7,5 | 1238 | -1332 | -1407 |

Notas: q_h = 938 N/m^2. Las presiones corresponden al caso 1 para terrenos en exposición B de la Tabla 5.

=== p099U1
| Coeficientes de presión de | Componente | Area (m^2) | Zonas 1, 2 y 3 (GC_p) | Zona 1 (-GC_p) | Zona 2 (-GC_p) | Zona 3 (-GC_p) |
|---|---|---|---|---|---|---|
| Figura 7ª [sic: 7 A] | Viga | 70,28 | 0,3 | -1,1 | -1,2 | -2,0 |
| Figura 7ª [sic: 7 A] | Panel | 0,90 | 0,4 | -1,3 | -1,6 | -2,9 |
| Figura 5B | Viga | 70,28 | 0,3 | -0,8 | -2,2 | -2,5 |
| Figura 5B | Panel | 0,90 | 0,5 | -0,9 | -2,2 | -3,7 |

=== p100U1
| Componente | Presiones de diseño, N/m^2, Zonas 1, 2 y 3 ⁽*⁾ positiva | Zona 1 negativa | Zona 2 negativa | Zona 3 negativa |
|---|---|---|---|---|
| Viga | 797 | -1548 | -1642 | -2392 |
| Viga en voladizo | 500 ⁽**⁾ | -750 | -2064 | -2345 |
| Panel | 891 | -1735 | -2017 | -3236 |
| Panel en voladizo | 500 | -844 | -2064 | -3471 |

**Notas:** q_h = 938 N/m^2. Las presiones de diseño corresponden al caso 1 para exposición B de la Tabla 5.

⁽*⁾ Zonas en voladizo según la Figura 5B.

⁽**⁾ El artículo 1.4. especifica un mínimo de 500 N/m^2.

=== p100U2
{{IMG}}

*Descripción de la figura:* arriba, planta de la cubierta de 24 m, dividida en franjas de 2,4 m (borde alto), 9,6 m (centro) y 2,1 m (voladizo).

- Cubierta: Zona 3 en las dos esquinas del borde alto, de 4,8 m × 2,4 m; Zona 2 en el resto de esa franja y en una franja de 1,2 m de ancho en cada borde lateral; Zona 1 en el interior (sin rótulo).
- Alero: Zona 3 en las esquinas, de 1,2 × 1,2 m; Zona 2, de 1,2 m de ancho, en el borde y sobre los lados; Zona 1, de 0,9 m de ancho, junto a la pared.
- La Viga 1 está en el borde lateral y la Viga 2 en el interior. Las flechas «Viento para carga 1» y «2» llegan desde la izquierda y en diagonal, la 3 desde el borde alto y la 4 desde el borde del alero.

Abajo, cargas sobre las vigas, todas hacia arriba, en N/m^2. Los tramos se miden desde el apoyo alto:

| Viga | Carga | Tramo de 2,4 m | Tramo de 9,6 m | Voladizo de 2,1 m |
|---|---|---|---|---|
| Viga 1 | Carga 1 | 2392 | 1642 | 2064 |
| Viga 1 | Carga 2 | 1642 (uniforme en los 12 m) | 1642 (uniforme en los 12 m) | 2345 |
| Viga 2 | Carga 3 | 1642 | 1548 | 750 |
| Viga 2 | Carga 4 | 1548 (uniforme en los 12 m) | 1548 (uniforme en los 12 m) | 2064 |

=== p102U1
{{IMG}}

**Figura 3.32. Dimensiones de un cartel de señalización en una ruta interprovincial.**

*Descripción de la figura:* cartel de 6 m de altura y 15 m de ancho sobre dos columnas de 18 m de altura, separadas 9 m entre sí y a 3 m de cada borde lateral.

=== p103U1
| Altura (m) | K_z | q_z (N/m^2) |
|---|---|---|
| 9,0 | 0,98 | 711 |
| 18,0 | 1,13 | 820 |
| 24,0 | 1,21 | 878 |

=== p104U1
$$ D \sqrt{q_z} = 0{,}40 \sqrt{711} = 10{,}67 > 5{,}3 \quad \text{y} \quad \frac{h}{D} = \frac{18}{0{,}40} = 45 $$

=== p104U2
$$ G_f = 0{,}925 \left( \frac{1 + 1{,}7 \, I_{\bar z} \sqrt{g_Q^2 \, Q^2 + g_R^2 \, R^2}}{1 + 1{,}7 \, g_v \, I_{\bar z}} \right) $$

=== p104U7
$$ I_{\bar z} = c \left( \frac{10}{\bar z} \right)^{1/6} = 0{,}2 \left( \frac{10}{21} \right)^{1/6} = 0{,}176 \tag{3} $$

=== p104U8
$$ L_{\bar z} = \ell \left( \frac{\bar z}{10} \right)^{\bar\varepsilon} = 152 \left( \frac{21}{10} \right)^{1/5} = 176 \text{ m} \tag{5} $$

=== p104U9
$$ g_R = \sqrt{2 \ln(3600 \, n_1)} + \frac{0{,}577}{\sqrt{2 \ln(3600 \, n_1)}} $$

=== p104U10
$$ = \sqrt{2 \ln(3600 \times 0{,}7)} + \frac{0{,}577}{\sqrt{2 \ln(3600 \times 0{,}7)}} = 4{,}1035 \tag{7} $$

=== p104U51
$I_{\bar z}$ se obtiene de la expresión (3).  
g_Q y g_v se toman igual a 3,4 según el artículo 5.8.2.  
g_R se obtiene de la expresión (7).  
Q se determina con la expresión (4).  
R se determina con la expresión (8).  
$\bar z$ es la altura equivalente de la estructura, que se usa para determinar el valor nominal de $I_{\bar z}$; para edificios el valor recomendado es 0,6 h, pero para el cartel se debe tomar a la mitad del área del mismo o sea 21 m.  
c, ℓ, α, $\bar\alpha$, $\bar\varepsilon$, etc., se obtienen de la Tabla 4.

=== p105U1
$$ Q^2 = \frac{1}{1 + 0{,}63 \left( \dfrac{B + h}{L_{\bar z}} \right)^{0{,}63}} = \frac{1}{1 + 0{,}63 \left( \dfrac{15 + 6}{176} \right)^{0{,}63}} = 0{,}858 \tag{4} $$

=== p105U2
$$ \overline V_{\bar z} = \bar b \left( \frac{\bar z}{10} \right)^{\bar\alpha} V = 0{,}65 \left( \frac{21}{10} \right)^{1/6{,}5} 40 = 29{,}14 \text{ m/s} \tag{12} $$

=== p105U3
$$ N_1 = \frac{n_1 \, L_{\bar z}}{\overline V_{\bar z}} = \frac{0{,}7 \times 176}{29{,}14} = 4{,}23 \tag{10} $$

=== p105U4
$$ R_n = \frac{7{,}47 \, N_1}{(1 + 10{,}3 \, N_1)^{5/3}} = 0{,}056 \tag{9} $$

=== p105U5
$$ \text{Para } R_h: \quad \eta = \frac{4{,}6 \, n_1 \, h}{\overline V_{\bar z}} = \frac{4{,}6 \times 0{,}7 \times 24}{29{,}14} = 2{,}652 \tag{11} $$

=== p105U6
$$ R_h = \frac{1}{\eta} - \frac{1}{2 \, \eta^2} \left( 1 - e^{-2\eta} \right) = 0{,}3063 \tag{11a} $$

=== p105U7
$$ \text{Para } R_B: \quad \eta = \frac{4{,}6 \times 0{,}7 \times 15}{29{,}14} = 1{,}657 \quad \text{(siendo } B = 15 \text{ m)} $$

=== p105U8
$$ \text{Para } R_L: \quad \eta = \frac{15{,}4 \times 0{,}7 \times 0{,}60}{29{,}14} = 0{,}222 \quad \text{(suponiendo la profundidad } L = 0{,}60 \text{ m)} $$

=== p105U9
$$ R^2 = \frac{1}{\beta} \, R_n \, R_h \, R_B \, (0{,}53 + 0{,}47 \, R_L) = \frac{1}{0{,}01} \times 0{,}056 \times 0{,}3063 \times 0{,}4280 \times (0{,}53 + 0{,}47 \times 0{,}8671) = 0{,}688 \tag{8} $$

=== p105U11
$$ G_f = 0{,}925 \left[ \frac{1 + 1{,}7 \times 0{,}176 \sqrt{3{,}4^2 \times 0{,}858 + 4{,}104^2 \times 0{,}688}}{1 + 1{,}7 \times 3{,}4 \times 0{,}176} \right] = 1{,}095 \tag{6} $$

=== p107U1
{{IMG}}

*Descripción de la figura:* a la izquierda, fuerzas por metro de altura: 436 N/m entre 0 y 9 m ⁽*⁾, 503 N/m entre 9 y 18 m y 17305 N/m entre 18 y 24 m. A la derecha, los dos casos de posición de la línea de fuerza sobre el cartel: Caso 1, en el centro, a 7,5 m de cada borde; Caso 2, a 4,5 m de un borde y 10,5 m del otro.

⁽*⁾ Combinada para dos soportes
