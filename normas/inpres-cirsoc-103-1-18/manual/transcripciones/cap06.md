=== p067R2
$$ W = \Sigma_{i=1}^{n}\, W_i \tag{6.2} $$

=== p067R3
$$ C = 2{,}5\,C_a\,\gamma_r / R \qquad \text{para } T \le T_2 \tag{6.3} $$

$$ C = S_a\,\gamma_r / R \qquad \text{para } T \ge T_2 \tag{6.4} $$

=== p067R4
$$ C \ge 0{,}8\,a_s\,N_v / R \qquad \text{para zonas sísmicas 3 y 4} \tag{6.5} $$

=== p067R5
$$ C \ge 0{,}11\,C_a\,\gamma_r \qquad \text{para zonas sísmicas 0, 1 y 2} \tag{6.6} $$

=== p068R1
$$ T \le C_u\,T_a \tag{6.7} $$

=== p068R2
**Tabla 6.1. Coeficiente para el límite superior del periodo de cálculo**

| a_s | C_u |
|---|---|
| ≥ 0,35 | 1,40 |
| 0,25 | 1,45 |
| 0,15 | 1,60 |
| ≤ 0,08 | 1,70 |

Pueden interpolarse valores intermedios.

=== p068R3
$$ T_a = C_r\,(H)^x \tag{6.8} $$

=== p068R4
$$ T_a = \frac{0{,}0062}{\sqrt{C_w}}\,H \tag{6.9} $$

dónde:

$$ C_w = \frac{100}{A_B} \sum_{i=1}^{n} \left(\frac{H}{h_{wi}}\right)^{2} \frac{A_{wi}}{\left[1 + 0{,}83\left(\dfrac{h_{wi}}{L_{wi}}\right)^{2}\right]} \tag{6.10} $$

=== p069R1
**Tabla 6.2. Valores de C_r y x para la determinación del periodo fundamental aproximado**

| Tipo estructural | C_r | x |
|---|---|---|
| Sistemas tipo pórtico de acero que resisten el 100% del corte basal requerido sin incorporación de componentes que restrinjan deformaciones (p. ej. mampostería, diagonales). | 0,0724 | 0,80 |
| Sistemas tipo pórtico de hormigón armado que resisten el 100% del corte basal sin incorporación de componentes que restrinjan deformaciones (p. ej. mampostería, diagonales). | 0,0466 | 0,90 |
| Sistemas tipo pórticos de acero con diagonales excéntricas o diagonales de pandeo restringido. | 0,0731 | 0,75 |
| Otros sistemas estructurales | 0,0488 | 0,75 |

=== p069R2
$$ F_k = \frac{W_k\,h_k\,V_o}{\sum_{i=1}^{n} W_i\,h_i} \tag{6.11} $$

=== p069R3
$$ F_k = \frac{0{,}9\,W_k\,h_k\,V_o}{\sum_{i=1}^{n} W_i\,h_i} \tag{6.12} $$

=== p069R4
$$ F_n = \frac{0{,}9\,W_n\,h_n\,V_o}{\sum_{i=1}^{n} W_i\,h_i} + 0{,}1\,V_o \tag{6.13} $$

=== p070R1
$$ M_{tak} = F_k\,e_{ak} \tag{6.14} $$

**Tabla 6.3. Excentricidad Accidental**

| Irregularidad torsional (Ver Tabla 2.3.) | Excentricidad accidental e_{ak} |
|---|---|
| Estructura torsionalmente regular o con irregularidad torsional baja | 0 (cero) |
| Estructura con irregularidad torsional media | +/– 5% de la longitud de la planta en el nivel k, perpendicular a la dirección de aplicación de las fuerzas. |
| Estructura con irregularidad torsional extrema | +/– 10% de la longitud de la planta en el nivel k perpendicular a la dirección de aplicación de las fuerzas. Ver 8.3.1.1. |

=== p070R2
$$ F_v = C_a\,\gamma_r\,W_i \tag{6.15} $$

=== p070R3
$$ F_{vup} = -\,C_a\,W_i \tag{6.16} $$

=== p071R1
$$ d_u = C_d\,d_e / \gamma_r \tag{6.17} $$

=== p071R2
$$ \theta_{sk} = (d_{ubk} - d_{ubk-1})/h_{sk} = \Delta_{sk}/h_{sk} \tag{6.18} $$

=== p071R3
**Tabla 6.4. Valores límite de la distorsión horizontal de piso θ_{sk}**

| Condición | Grupo A_o o A | Grupo B |
|---|---|---|
| D | 0,01 | 0,015 |
| ND | 0,015 | 0,025 |

=== p072R1
$$ \Sigma_{i=1}^{n}\, I_{mi}\,\theta_i^2 > 0{,}1\, \Sigma_{i=1}^{n}\, W_i\,\delta_{si}^2 / g \tag{6.19} $$

=== p072R2
$$ M_{ci} = 1{,}5\,F_i\,r_i^2\,\theta_i / \delta_{si} \tag{6.20} $$

=== p153C1
$$ T = 2\pi \sqrt{\frac{\sum_{i=1}^{n} W_i\,u_i^2}{g \sum_{i=1}^{n} F_i\,u_i}} \tag{C 6.1} $$

$$ F_i = \frac{W_i\,h_i}{\sum_{i=1}^{n} W_i\,h_i} \tag{C 6.2} $$

=== p153C2
$$ T = 2\pi \sqrt{\frac{W_n\,h_n}{g\,F_n}} \tag{C 6.3} $$

=== p154C1
$$ R_{ei} = \frac{1}{d_{ei}} \tag{C 6.4} $$

=== p067R1
$$ V_o = C \cdot W \tag{6.1} $$
