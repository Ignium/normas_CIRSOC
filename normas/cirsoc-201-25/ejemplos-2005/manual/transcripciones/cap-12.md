=== p203U1
{{IMG}}

*Descripción de la figura:* planta del entrepiso sin vigas. Tres tramos de 5,45 m en la dirección de la faja y tramos de 4,25 m en la otra. La «Faja de cálculo» (rayada) es la correspondiente a una línea interior de columnas, con medio tramo de 4,25 m a cada lado. El lado izquierdo de la planta continúa.

=== p204U1
{{IMG}}

*Descripción de la figura:* la misma planta (tramos de 5,45 m y 4,25 m) con las secciones críticas «VA» para la verificación al corte como viga ancha: líneas paralelas a los tramos de 4,25 m, a ambos lados de cada línea interior de columnas y del lado interno de las líneas de borde.

=== p205U1
{{IMG}}

*Descripción de la figura:* las cuatro situaciones de columna y sus áreas tributarias.

- A: columna de borde, sobre el borde normal a la luz de 5,45 m.
- B: columna de esquina.
- C: columna interior.
- D: columna de borde, sobre el borde normal a la luz de 4,25 m.

Se acotan 5,45 m, (5,45 / 2) m, 4,25 m y (4,25 / 2) m.

=== p205U2
| CASO | Área tributaria [m²] (1) | b_o = Perímetro crítico [m] (2) | Área en planta encerrada por el perímetro crítico [m²] (3) | V_u = [(1) – (3)] · q_u [kN] (4) | V_u / m = (4) / (2) |
|---|---|---|---|---|---|
| A | 4,25 · (5,45 / 2 + 0,2) = 12,43 m² | (0,40 + 2 · 0,138 / 2) + 2 · (0,40 + 0,138 / 2) = 1,476 m | (0,40 + 2 · 0,138 / 2) · (0,40 + 0,138 / 2) = 0,252 m² | 9,50 · (12,43 – 0,252) = 115,70 kN | 78,39 kN/m |
| B | (4,25 / 2 + 0,2) · (5,45 / 2 + 0,2) = 6,80 m² | (0,40 + 0,138 / 2) + (0,40 + 0,138 / 2) = 0,938 m | (0,40 + 0,138 / 2) · (0,40 + 0,138 / 2) = 0,220 m² | 9,50 · (6,80 – 0,220) = 62,52 kN | 66,65 kN/m |
| C | 4,25 · 5,45 = 23,16 m² | 4 · (0,40 + 2 · 0,138 / 2) = 2,152 m | (0,40 + 2 · 0,138 / 2)² = 0,289 m² | 9,50 · (23,16 – 0,289) = 217,29 kN | 100,97 kN/m |
| D | (4,25 / 2 + 0,2) · 5,45 = 12,67 m² | 2 · (0,40 + 0,138 / 2) + (0,40 + 2 · 0,138 / 2) = 1,476 m | (0,40 + 0,138 / 2) · (0,40 + 2 · 0,138 / 2) = 0,252 m² | 9,50 · (12,67 – 0,252) = 117,98 kN | 79,93 kN/m |

=== p205U3
$$ V_c \leq \begin{cases} V_c = \left( 1 + \dfrac{2}{\beta} \right) \cdot \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{6} \\[2ex] V_c = \left( \dfrac{\alpha_s \cdot d}{b_o} + 2 \right) \cdot \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{12} \\[2ex] V_c = \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{3} \end{cases} $$

=== p206U51
$$ \alpha_s : \begin{cases} 40 \text{ para columnas interiores} \\ 30 \text{ para columnas de borde} \\ 20 \text{ para columnas de esquina} \end{cases} $$

b_o: Perímetro de la sección crítica

=== p206U2
$\sqrt{f'_c}$ : f'_c en MPa, el resultado de la raíz en MPa

=== p207U1
| Tramo | Momento | Momento Total [kNm] | Momento Faja Columna [kNm] | Momento Total para las dos media Fajas Intermedias [kNm] |
|---|---|---|---|---|
| Tramo Extremo | Negativo Exterior | 0,26 · M_o = 33,46 kNm | 1,00 · 0,26 · M_o = 33,46 kNm | 0,00 · 0,26 · M_o = 0,00 kNm |
| Tramo Extremo | Positivo | 0,52 · M_o = 66,93 kNm | 0,60 · 0,52 · M_o = 40,16 kNm | 0,40 · 0,52 · M_o = 26,77 kNm |
| Tramo Extremo | Negativo Interior | 0,70 · M_o = 90,10 kNm | 0,75 · 0,70 · M_o = 67,57 kNm | 0,25 · 0,70 · M_o = 22,52 kNm |
| Tramo Interior | Positivo | 0,35 · M_o = 45,05 kNm | 0,60 · 0,35 · M_o = 27,03 kNm | 0,40 · 0,35 · M_o = 18,02 kNm |
| Tramo Interior | Negativo | 0,65 · M_o = 83,66 kNm | 0,75 · 0,65 · M_o = 62,75 kNm | 0,25 · 0,65 · M_o = 20,92 kNm |

=== p208U1
| Tramo | Momento | M_u Col [kNm] | M_u Int [kNm] | M_n Col [kNm] | M_n Int [kNm] | m_n Col | m_n Int | k_a Col | k_a Int | A_s Col [mm²] | A_s Int [mm²] | a_s = A_s / b_w Col [mm²/m] | a_s = A_s / b_w Int [mm²/m] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extr. | Neg. Exterior | 33,46 | 0,00 | 37,18 | 0,00 | ----- | ----- | ----- | ----- | ----- | ----- | 480 | 480 |
| Extr. | Positivo | 40,16 | 26,77 | 44,62 | 29,75 | ----- | ----- | ----- | ----- | ----- | ----- | 480 | 480 |
| Extr. | Neg. Interior | 67,57 | 22,52 | 75,08 | 25,03 | 0,067 | ----- | 0,069 | ----- | 1286 | ----- | 605 | 480 |
| Int | Positivo | 27,03 | 18,02 | 30,03 | 20,02 | ----- | ----- | ----- | ----- | ----- | ----- | 480 | 480 |
| Int | Negativo | 62,75 | 20,92 | 69,72 | 23,24 | 0,062 | ----- | 0,064 | ----- | 1191 | ----- | 560 | 480 |

Col: Faja de columna. Int: Faja intermedia.

=== p209U1
$$ \gamma_f = \frac{1}{1 + \dfrac{2}{3} \cdot \sqrt{\dfrac{b_1}{b_2}}} $$

=== p209U2
| | Columna interior | Columna exterior |
|---|---|---|
| b_1 [m] | 0,40 + 2 · 0,138 / 2 = 0,538 m | 0,40 + 0,138 / 2 = 0,469 m |
| b_2 [m] | 0,40 + 2 · 0,138 / 2 = 0,538 m | 0,40 + 2 · 0,138 / 2 = 0,538 m |
| γ_f | 0,60 | 0,61635 ≈ 0,62 ó 1 (\*) |
| M_u no balanceado | 12,14 kNm | 33,46 kNm |
| M_{uf} | 0,60 · 12,14 = 7,28 kNm | 20,75 kNm ó 33,46 kNm (\*) |
| M_{uf} por metro | 7,28 / 0,91 = 8,00 kNm/m | 22,80 kNm/m ó 36,77 kNm/m (\*) |

(\*) Si se verifica el punzonamiento sin tener en cuenta en forma precisa el efecto del momento no balanceado, debe considerarse que el 100% del mismo es transferido por flexión.

=== p211U51
[^1]: γ_f = 1 / [1 + 2 · (b_1 / b_2)^{1/2} / 3] = 0,616

    b_1 = dimensión del perímetro crítico en la dirección de ℓ_1 = 0,469 m

    b_2 = dimensión del perímetro crítico en la dirección de ℓ_2 = 0,538 m

    A_c = b_o · d; J / c = [2 · b_1^2 · d · (b_1 + 2 · b_2) + d^3 · (2 · b_1 + b_2)] / (6 · b_1)

    A su vez, debe recordarse que, al utilizar el Método Directo, el momento a transferir por excentricidad de corte debe ser: γ_v · 0,30 · M_o = γ_v · 0,30 · 128,71 kNm = γ_v · 38,61 kNm

=== p212U1
{{IMG}}

*Descripción de la figura:* trazado de armaduras de losas sin vigas, tomado de la figura 13.3.8 del CIRSOC 201-2005. Longitudes mínimas de las barras, medidas desde la cara de los apoyos (ℓ_n: luz libre, distancia entre las caras de los apoyos; ℓ: longitud entre centros de apoyos; c_1: dimensión del apoyo).

| Faja | Ubicación | Porcentaje mínimo de A_s en la sección | Losas sin ábacos | Losas con ábacos |
|---|---|---|---|---|
| Faja de columna | Arriba | 50 % | 0,30 ℓ_n | 0,33 ℓ_n |
| Faja de columna | Arriba | Restante | 0,20 ℓ_n | 0,20 ℓ_n |
| Faja de columna | Abajo | 100 % | Barras o alambres continuos | Barras o alambres continuos |
| Faja central | Arriba | 100 % | 0,22 ℓ_n | 0,22 ℓ_n |
| Faja central | Abajo | 50 % | Barras hasta los apoyos, con empalme de 150 mm sobre el apoyo interior | Barras hasta los apoyos, con empalme de 150 mm sobre el apoyo interior |
| Faja central | Abajo | Restante | Se interrumpen a una distancia máx. 0,15 ℓ_n del apoyo interior | Se interrumpen a una distancia máx. 0,15 ℓ_n del apoyo interior |

- En el apoyo exterior (losa sin continuidad), las barras de abajo penetran 150 mm desde la cara del apoyo, y las de arriba terminan en gancho.
- Faja de columna, abajo: como mínimo, se deben colocar dos barras o alambres de acuerdo con el artículo 13.3.8.5.
- Faja de columna, abajo: los empalmes están permitidos en la zona del apoyo interior, dentro de la longitud de las barras superiores del 50 % (0,30 ℓ_n y 0,33 ℓ_n a cada lado).

=== p213U1
{{IMG}}

*Descripción de la figura:* la misma planta del Ejemplo 12.I: tres tramos de 5,45 m en la dirección de la faja y tramos de 4,25 m en la otra, con la «Faja de cálculo» rayada sobre una línea interior de columnas.

=== p214U1
{{IMG}}

*Descripción de la figura:* pórtico equivalente de un piso: tres tramos de 5,45 m y columnas de 2,70 m arriba y abajo del dintel, empotradas en sus extremos.

=== p214U2
{{IMG}}

*Descripción de la figura:* diagrama de rigideces de la columna de un entrepiso sin vigas, de altura ℓ_c entre ejes de losas. En la zona libre la rigidez es E_{cc} I_c; dentro del espesor de las losas, I_c = ∞.

=== p214U3
{{IMG}}

*Descripción de la figura:* diagrama de rigideces de la losa-viga de un entrepiso sin vigas, de luz ℓ_1 entre ejes de columnas de lado c_1.

- Sección A-A (zona libre): losa de ancho ℓ_2 y espesor h, con momento de inercia I_1.
- Sección B-B (dentro de la columna): momento de inercia I_1 / (1 – c_2 / ℓ_2)^2.
- Diagrama: rigidez E_{cs} I_1 en la luz libre ℓ_n y E_{cs} I_1 / (1 – c_2 / ℓ_2)^2 en una longitud c_1 / 2 junto a cada extremo.

=== p215U1
{{IMG}}

*Descripción de la figura:* modelo espacial de cálculo. Los dinteles se unen a cada una de las cuatro columnas por medio de un elemento torsional de longitud ℓ_2 / 2, normal al plano del pórtico. Las columnas están empotradas en sus extremos superior e inferior.

=== p216U1
{{IMG}}

*Descripción de la figura:* diagrama de momentos del pórtico, simétrico, en kNm:

| Sección | En el eje de la columna | En el filo de la columna |
|---|---|---|
| Columna exterior | 63,00 | 41,80 |
| Columna interior, lado del tramo extremo | 115,23 | 94,03 |
| Columna interior, lado del tramo interior | 104,69 | 83,49 |

Momentos positivos: 60,79 kNm en los tramos extremos y 45,22 kNm en el tramo interior.

=== p216U2
| Tramo | Momento | Momento Total [kNm] | Momento Faja Columna [kNm] | Momento Total para las dos media Fajas Intermedias [kNm] |
|---|---|---|---|---|
| Tramo Extremo | Negativo Exterior | 41,80 (33,46) kNm (\*) | 1,00 · 41,80 kNm = 41,80 kNm | 0,00 · 41,80 kNm = 00,00 kNm |
| Tramo Extremo | Positivo | 60,79 (66,93) kNm (\*) | 0,60 · 60,79 kNm = 36,47 kNm | 0,40 · 60,79 kNm = 24,32 kNm |
| Tramo Extremo | Negativo Interior | 94,03 (90,10) kNm (\*) | 0,75 · 94,03 kNm = 70,52 kNm | 0,25 · 94,03 kNm = 23,51 kNm |
| Tramo Interior | Positivo | 45,22 (45,05) kNm (\*) | 0,60 · 45,22 kNm = 27,13 kNm | 0,40 · 45,22 kNm = 18,09 kNm |
| Tramo Interior | Negativo | 83,49 (83,66) kNm (\*) | 0,75 · 83,49 kNm = 62,62 kNm | 0,25 · 83,49 kNm = 20,87 kNm |

(\*) Los valores entre paréntesis son los obtenidos utilizando el Método Directo
