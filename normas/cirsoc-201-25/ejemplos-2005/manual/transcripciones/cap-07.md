=== p125U1
**Figura 7.1.1**

{{IMG}}

*Descripción de la figura:* corte y planta de cuatro bases tronco-piramidales con su notación:

- L_x, L_y: lados de la base; c_x, c_y: lados de la columna; b_x, b_y: lados de la cara superior de la base (tope del tronco de pirámide); h: altura total; k_x, k_y: voladizos medidos desde la cara de la columna hasta el borde de la base.
- Base Centrada: columna en el centro, con voladizos k_x y k_y hacia ambos lados.
- Base Medianera (a): columna sobre el borde en la dirección x; un solo voladizo k_x y dos voladizos k_y.
- Base Medianera (b): columna sobre el borde en la dirección y; dos voladizos k_x y un solo voladizo k_y.
- Base Esquina: columna en una esquina; un voladizo k_x y un voladizo k_y.

=== p126U1
**Figura 7.2.2.1.1**

{{IMG}}

*Descripción de la figura:* secciones críticas para flexión en (a) Base Centrada, (b) Base Medianera y (c) Base Esquina. Las secciones 1-1 y 2-2, en línea de puntos, son planos verticales que pasan por las caras de la columna. Las áreas rayadas, desde cada sección crítica hasta el borde de la base, son las superficies de acción de las reacciones del suelo.

=== p126U51
$$ \phi = \text{Coeficiente de reducción de resistencia} \begin{cases} \text{Flexión} = 0{,}90 \\ \text{Punzonamiento} = 0{,}75 \\ \text{Corte} = 0{,}75 \end{cases} \qquad \text{(CIRSOC 201-2005, artículo 9.3.2)} $$

=== p127U1
**Figura 7.2.2.1.2**

{{IMG}}

*Descripción de la figura:* zona comprimida de profundidad «a» en una base de altura útil «d». «Teórico»: la zona comprimida es un trapecio que se ensancha siguiendo las caras inclinadas de la base. «Adoptado»: la zona comprimida es un rectángulo de ancho constante, igual al menor ancho de la sección.

=== p127U2
**Figura 7.2.2.2.1**

{{IMG}}

*Descripción de la figura:* secciones críticas para corte en (a) Base Centrada, (b) Base Medianera y (c) Base Esquina. Las secciones 1-1 y 2-2 se ubican a una distancia «d» de las caras de la columna. Las áreas rayadas van desde cada sección crítica hasta el borde de la base.

=== p128U1
**Figura 7.2.2.2.2**

{{IMG}}

*Descripción de la figura:* corte de la base con el ancho promedio «b», medido entre los puntos medios de las caras inclinadas. El área rayada es la parte de la sección considerada como resistente al corte.

=== p129U1
**Figura 7.2.2.3.1**

{{IMG}}

*Descripción de la figura:* perímetros críticos para punzonamiento, a una distancia d/2 de las caras de la columna, en (a) Base Centrada, (b) Base Medianera y (c) Base Esquina. Lados del perímetro crítico:

| Base | Lado paralelo a c_1 | Lado paralelo a c_2 |
|---|---|---|
| (a) Centrada | c_1 + d | c_2 + d |
| (b) Medianera | c_1 + d/2 | c_2 + d |
| (c) Esquina | c_1 + d/2 | c_2 + d/2 |

=== p129U51
$$ V_c \leq \begin{cases} V_c = \left( 1 + \dfrac{2}{\beta} \right) \cdot \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{6} \\[2ex] V_c = \left( \dfrac{\alpha_s \cdot d}{b_o} + 2 \right) \cdot \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{12} \\[2ex] V_c = \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{3} \end{cases} $$

La primera de estas expresiones es de aplicación cuando β > 2 mientras que la última es válida cuando β ≤ 2

=== p129U52
$$ \alpha_s : \begin{cases} 40 \text{ para bases centradas} \\ 30 \text{ para bases medianeras} \\ 20 \text{ para bases de esquina} \end{cases} $$

b_o: Perímetro de la sección crítica, en [mm]

=== p129U5
$\sqrt{f'_c}$ : f'_c en [MPa], el resultado de la raíz en [MPa]

=== p133U1
**Tabla 1. Parámetros según el tipo de base**

| | Centrada | Medianera (a) | Medianera (b) | Esquina |
|---|---|---|---|---|
| α_s | 40 | 30 | 30 | 20 |
| Y | 1 | 0,75 | 0,75 | 0,50 |
| b_x [m] | c_x + 0,05 m (\*) | c_x + 0,025 m (\*) | c_x + 0,05 m (\*) | c_x + 0,025 m (\*) |
| b_y [m] | c_y + 0,05 m (\*) | c_y + 0,05 m (\*) | c_y + 0,025 m (\*) | c_y + 0,025 m (\*) |
| b_{wx} [m] | (5 · b_x + 3 · L_x) / 8 | (5 · b_x + 3 · L_x) / 8 | (5 · b_x + 3 · L_x) / 8 | (5 · b_x + 3 · L_x) / 8 |
| b_{wy} [m] | (5 · b_y + 3 · L_y) / 8 | (5 · b_y + 3 · L_y) / 8 | (5 · b_y + 3 · L_y) / 8 | (5 · b_y + 3 · L_y) / 8 |
| k_x [m] | (L_x – c_x) / 2 | L_x – c_x | (L_x – c_x) / 2 | L_x – c_x |
| k_y [m] | (L_y – c_y) / 2 | (L_y – c_y) / 2 | L_y – c_y | L_y – c_y |
| b_o [m] | 2 · (c_x + c_y) + 4 · d | 2 · c_x + c_y + 2 · d | c_x + 2 · c_y + 2 · d | c_x + c_y + d |
| A_o [m²] | (c_x + d) · (c_y + d) | (c_x + d/2) · (c_y + d) | (c_x + d) · (c_y + d/2) | (c_x + d/2) · (c_y + d/2) |

=== p133U2
**Tabla 2. Dimensionamiento de las armaduras de flexión**

| Paso | Dirección x | Dirección y |
|---|---|---|
| Cuantía mínima voladizos | k_{a mín} = 2,8 MPa / (0,85 · f'_c) | k_{a mín} = 2,8 MPa / (0,85 · f'_c) |
| Momento solicitante | M_{ux} = q_u · L_y · k_x² / 2 | M_{uy} = q_u · L_x · k_y² / 2 |
| Momento nominal necesario | M_{nx} = M_{ux} / 0,90 | M_{ny} = M_{uy} / 0,90 |
| Momento reducido | m_{nx} = κ · M_{nx} / (0,85 · b_y · d² · f'_c); κ = (0,001 MN/kN) | m_{ny} = κ · M_{ny} / (0,85 · b_x · d² · f'_c); κ = (0,001 MN/kN) |
| Calculo de armaduras totales de flexión | z_x = d_x · [1 + (1 – 2 · m_{nx})^{1/2}] / 2; A_{sx} = ξ · M_{nx} / (z_x · f_y); ξ = 1000 mm² MN / (m² kN); A'_s = 0 | z_y = d_y · [1 + (1 – 2 · m_{ny})^{1/2}] / 2; A_{sy} = ξ · M_{ny} / (z_y · f_y); ξ = 1000 mm² MN / (m² kN); A'_s = 0 |

- Si en cualquier caso m_n ≤ m_{n mín} = k_{a mín} · (1 – k_{a mín} / 2) adoptar: A_{s mín} = 2,8 MPa · b · d · (10^6 mm²/m²) / f_y y A'_s = 0
- Si en cualquier caso m_n > 0,268 correspondería adoptar doble armadura, situación que no se contempla en esta secuencia de cálculo recomendándose aumentar la altura por resultar una solución más racional
- Adoptar la altura del talón de la base para respetar recubrimientos reglamentarios (≈ 0,23 a 0,25 m) y pendiente del hormigón fresco (≈ h – voladizo mínimo) adoptando el mayor valor entre ambos

Distribución de las armaduras de flexión

L = lado mayor base; B = lado menor base; β = L / B

- Armadura paralela al lado mayor: Se distribuye en forma uniforme
- Armadura paralela al lado menor: Se divide en tres fajas
  - Faja Central de ancho B centrada con la Columna: Se distribuye en forma uniforme una armadura igual a 2 / (β + 1) de la armadura total
  - Fajas Laterales de ancho (L – B) / 2: se distribuye en forma uniforme el resto de la armadura
- La separación entre armaduras debe ser menor que el menor entre:
  - 2,5 veces el espesor total de la base; 25 veces el diámetro menor de la armadura; 0,30 m
