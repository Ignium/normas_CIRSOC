=== p014U1
| Cargas consideradas | Resistencia requerida | Ecuación original |
|---|---|---|
| Cargas permanentes (D) y Sobrecargas (L y L_r) | 1,4 · D | (9-1) |
| Cargas permanentes (D) y Sobrecargas (L y L_r) | 1,2 · D + 1,6 · L | (9-2) |
| Cargas permanentes (D), Sobrecargas (L y L_r) y Viento (W) | 1,2 · D + 1,6 · L + 0,8 · W | (9-3) |
| Cargas permanentes (D), Sobrecargas (L y L_r) y Viento (W) | 1,2 · D + 1,0 · L + 1,6 · W | (9-4) |
| Cargas permanentes (D), Sobrecargas (L y L_r) y Viento (W) | 0,9 · D + 1,6 · W | (9-6) |

=== p017U1
{{IMG}}

*Descripción de la figura:* tanque elevado visto de frente. Cuba en la parte superior, con fondo en forma de tronco de cono; fuste vertical de sección constante y base de fundación ensanchada. No tiene cotas.

=== p017U2
| Combinación | Ecuación | Axial [kN] | Momento [kNm] | Corte [kN] |
|---|---|---|---|---|
| U = 1,4 · (D + F) | (9-1) | 6020,00 | 0,00 | 0,00 |
| U = 1,2 · (D + F) + 0,5 · L_r | (9-2) | 5170,00 | 0,00 | 0,00 |
| U = 1,2 · D + 1,6 · L_r + 0,8 · W | (9-3) | 3032,00 | 558,72 | 39,36 |
| U = 1,2 · D + 1,6 · W + 0,5 · L_r | (9-4) | 3010,00 | 1117,44 | 78,72 |
| U = 0,9 · D + 1,6 · W | (9-6) | 2250,00 | 1117,44 | 78,72 |

=== p018U1
{{IMG}}

*Descripción de la figura:* planta de una losa cuadrada con vigas en los cuatro bordes y una columna en cada esquina. No tiene cotas.

=== p018U2
| Carga | Caso 1 | Caso 2 | Caso 3 |
|---|---|---|---|
| D [kN/m^2] | 4,30 | 4,30 | 4,30 |
| L [kN/m^2] | 2,00 | 5,20 | 0,00 |
| L_r [kN/m^2] | 0,00 | 0,00 | 1,00 |

=== p018U3
Valores de q_u [kN/m^2]. En negrita, los que el original recuadra (el mayor de cada caso):

| Combinación | Ecuación | Caso 1 (f_1 = 0,5) | Caso 2 (f_1 = 1) | Caso 3 (f_1 = 0,5) |
|---|---|---|---|---|
| U = 1,4 · D | (9-1) | 6,02 | 6,02 | 6,02 |
| U = 1,2 · D + 1,6 · L + 0,5 · L_r | (9-2) | **8,36** | **13,48** | 5,66 |
| U = 1,2 · D + 1,6 · L_r + f_1 · L | (9-3) | 6,16 | 10,36 | **6,76** |
| U = 1,2 · D + f_1 · L + 0,5 · L_r | (9-4) | Decide siempre (9-2) | Decide siempre (9-2) | Decide siempre (9-2) |
| U = 0,9 · D | (9-6) | Decide siempre (9-1) | Decide siempre (9-1) | Decide siempre (9-1) |
