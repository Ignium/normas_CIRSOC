=== p163U1
| Clase | Descripción | Valor de la tensión f_t |
|---|---|---|
| U | No Fisurados (uncracked) | $f_t \leq 0{,}7 \cdot \sqrt{f'_c}$ |
| T | Transición (transition) | $0{,}7 \cdot \sqrt{f'_c} < f_t \leq \sqrt{f'_c}$ |
| C | Fisurados (cracked) | $f_t > \sqrt{f'_c}$ |

=== p164U1
**Tabla 10.3.1. Causas de pérdidas**

| | Instantáneas | Diferidas |
|---|---|---|
| Originadas en el acero | Acuñamiento de anclajes; Fricción | Relajación |
| Originadas en el hormigón | Acortamiento elástico | Fluencia lenta; Contracción |

=== p165U1
$$ ES = K_{es} \cdot E_s \cdot \frac{f_{cir}}{E_{ci}} $$

=== p165U2
$$ f_{cir} = K_{cir} \cdot f_{cpi} - f_g $$

=== p165U3
E_{ci} = Módulo de elasticidad del hormigón en el momento del tesado = $4700 \cdot \sqrt{f'_c}$ siendo f'_c la resistencia del hormigón en el momento del tesado

=== p165U4
$$ ES = K_{es} \cdot E_s \cdot \frac{f_{cpa}}{E_{ci}} $$

=== p166U1
$$ SH = 8{,}2 \times 10^{-6} \cdot K_{sh} \cdot E_s \cdot \left( 1 - 0{,}024 \cdot \frac{V}{S} \right) \cdot (100 - RH) $$

=== p167U1
**Tabla 10.3.2.2.1. Coeficiente K_{sh} para elementos postesados**

| Tiempo en días (\*) | 1 | 3 | 5 | 7 | 10 | 20 | 30 | 60 |
|---|---|---|---|---|---|---|---|---|
| K_{sh} | 0,92 | 0,85 | 0,80 | 0,77 | 0,73 | 0,64 | 0,58 | 0,45 |

(\*) Tiempo medido desde la finalización del curado húmedo hasta la puesta en tensión

=== p167U2
**Tabla 10.3.2.2.2. Humedad relativa media**

| Ambiente | Humedad relativa media en % |
|---|---|
| En aire muy húmedo | 90 |
| En general al aire libre | 70 |
| En aire seco (p.e. en ambientes interiores secos) | 50 |

=== p167U3
$$ CR = K_{cr} \cdot \frac{E_s}{E_c} \cdot (f_{cir} - f_{cds}) $$

=== p167U4
E_c = Módulo de elasticidad del hormigón a 28 días = $4700 \cdot \sqrt{f'_c}$

=== p168U1
$$ RE = [K_{re} - J \cdot (SH + CR + ES)] \cdot C $$

=== p168U2
**Tabla 10.3.2.4.1. Coeficientes K_{re} y J**

| Tipo de elemento tensor | Relevado de tensiones | K_{re} [MPa] | J |
|---|---|---|---|
| Cordón de 3 alambres C–1950 | Térmico (Relajación Normal – RN) | 144 | 0,16 |
| Cordón de 3 alambres C–1800 | Térmico (Relajación Normal – RN) | 133 | 0,15 |
| Cordón de 3 alambres C–1750 | Térmico (Relajación Normal – RN) | 130 | 0,14 |
| Cordón de 3 alambres C–1650 | Térmico (Relajación Normal – RN) | 122 | 0,13 |
| Alambre de acero APL–1700 | Termomecánico (Baja relajación – BR) | 31 | 0,04 |
| Cordón de 7 alambres C–1900 | Termomecánico (Baja relajación – BR) | 35 | 0,04 |

=== p168U3
**Tabla 10.3.2.4.2. Coeficiente C**

| f_{pi} / f_{pu} | Acero de Relajación Normal | Acero de Baja Relajación |
|---|---|---|
| 0,60 ≤ f_{pi} / f_{pu} < 0,70 | 0,49 + 5 · (f_{pi} / f_{pu} – 0,60) | 0,33 + 4 · (f_{pi} / f_{pu} – 0,60) |
| 0,70 ≤ f_{pi} / f_{pu} ≤ 0,80 | 1,00 + 9 · (f_{pi} / f_{pu} – 0,70) | 0,75 + 5 · (f_{pi} / f_{pu} – 0,70) |

=== p170U1
**Tabla 10.3.2.5.1. Coeficientes de fricción**

| Condición del cable | Tipo de acero de pretensado | Coeficiente de desviación o curvatura accidental K | Coeficiente de fricción por curvatura μ_p |
|---|---|---|---|
| Cables inyectados en vainas metálicas | Cables de alambre | 0,0033 – 0,0049 | 0,15 – 0,25 |
| Cables inyectados en vainas metálicas | Barras de alta resistencia | 0,0003 – 0,0020 | 0,08 – 0,30 |
| Cables inyectados en vainas metálicas | Cordones de 7 alambres | 0,0016 – 0,0066 | 0,15 – 0,25 |
| Cables no adherentes cubiertos con Mastic | Cables de alambre | 0,0033 – 0,0066 | 0,05 – 0,15 |
| Cables no adherentes cubiertos con Mastic | Cordones de 7 alambres | 0,0033 – 0,0066 | 0,05 – 0,15 |
| Cables no adherentes pre-engrasados | Cables de alambre | 0,0010 – 0,0066 | 0,05 – 0,15 |
| Cables no adherentes pre-engrasados | Cordones de 7 alambres | 0,0010 – 0,0066 | 0,05 – 0,15 |

=== p171U1
**Figura 10.3.2.6.1**

{{IMG}}

*Descripción de la figura:* variación de la fuerza en el cable a partir del anclaje activo. La recta superior, con pendiente p, es la variación de la fuerza debida solamente a la fricción (antes de anclar). La recta de trazos inferior, con la misma pendiente p en sentido contrario, es la variación de la fuerza luego de anclar. Ambas se cortan a una distancia igual a la «Longitud afectada». En el anclaje la diferencia entre ellas es ΔP_{corrimiento}. El área rayada es la comprendida entre las dos rectas.

=== p171U3
**Figura 10.4.1.1**

{{IMG}}

*Descripción de la figura:* viga simplemente apoyada con cable parabólico (excentricidad «e» en los apoyos y flecha «f»), con las cargas actuantes en el momento del tesado y las fuerzas P (t=0) en los extremos. Tensiones admisibles:

| Sección | Tracción (arriba) | Compresión (abajo) |
|---|---|---|
| Extremo izquierdo | $\frac{1}{2} \cdot \sqrt{f'_{ci}}$ | 0,60 · f'_{ci} |
| Centro del tramo | $\frac{1}{4} \cdot \sqrt{f'_{ci}}$ | 0,60 · f'_{ci} |
| Extremo derecho | $\frac{1}{2} \cdot \sqrt{f'_{ci}}$ | 0,60 · f'_{ci} |

=== p172U1
a) Tensión normal de compresión ≤ $0{,}60 \cdot f'_{ci}$

=== p172U2
b) Tensión de tracción (en general) ≤ $\dfrac{1}{4} \cdot \sqrt{f'_{ci}}$

=== p172U3
c) Tensión de tracción en extremos simplemente apoyados ≤ $\dfrac{1}{2} \cdot \sqrt{f'_{ci}}$

=== p172U51
a) Tensión normal de compresión debida al pretensado más cargas de larga duración ≤ 0,45 · f'_c

b) Tensión normal de compresión debida al pretensado más la carga total ≤ 0,60 · f'_c

=== p172U4
**Figura 10.4.1.2.1**

{{IMG}}

*Descripción de la figura:* la misma viga con las Cargas de Larga Duración y las fuerzas P (t=∞) en los extremos. Tensiones admisibles, iguales en los dos extremos y en el centro del tramo: tracción arriba, $0{,}7 \text{ (U) ó } 1{,}0 \text{ (T)} \cdot \sqrt{f'_c}$; compresión abajo, 0,45 · f'_c.

=== p173U1
**Figura 10.4.1.2.2**

{{IMG}}

*Descripción de la figura:* la misma viga con la Carga Total y las fuerzas P (t=∞) en los extremos. Tensiones admisibles:

| Sección | Fibra superior | Fibra inferior |
|---|---|---|
| Extremo izquierdo | Tracción $0{,}7 \text{ (U) ó } 1{,}0 \text{ (T)} \cdot \sqrt{f'_c}$ | Compresión 0,60 · f'_c |
| Centro del tramo | Compresión 0,60 · f'_c | Tracción $0{,}7 \text{ (U) ó } 1{,}0 \text{ (T)} \cdot \sqrt{f'_c}$ |
| Extremo derecho | Tracción $0{,}7 \text{ (U) ó } 1{,}0 \text{ (T)} \cdot \sqrt{f'_c}$ | Compresión 0,60 · f'_c |

=== p173U51
| Caso | Límites |
|---|---|
| a) Debidas a la acción directa de la fuerza aplicada por el gato | ≤ 0,94 · f_{py}; ≤ 0,80 · f_{pu}; ≤ máximo valor recomendado por el fabricante del acero de pretensado o de los dispositivos de anclaje |
| b) Inmediatamente después de la transferencia del pretensado | ≤ 0,82 · f_{py}; ≤ 0,74 · f_{pu} |
| c) En los dispositivos de anclaje y acoplamiento de cables de postesado inmediatamente después de la transferencia de la fuerza de tesado | ≤ 0,70 · f_{pu} |

=== p174U1
**Figura 10.5.1.1**

{{IMG}}

*Descripción de la figura:* tres esquemas alineados.

- Sección transversal: rectangular, con armadura A_{ps} a una altura útil d_p.
- Deformaciones: diagrama lineal con ε_c = 0,003 en el borde comprimido, eje neutro a una profundidad c y deformación ε_t en el acero de pretensado.
- Tensiones y fuerzas: bloque uniforme de 0,85 · f'_c y profundidad a, con resultante de compresión C, y fuerza de tracción T en la armadura.

=== p175U1
**Figura 10.5.1.2**

{{IMG}}

*Descripción de la figura:* diagrama tensión-deformación (f_p – ε_p) del acero de pretensado: un primer tramo recto, una transición curva sin escalón de fluencia y un tramo final de poca pendiente que llega a f_{pu}. La tensión f_{ps} corresponde a una deformación total igual a la suma del pre-estiramiento (\*) y de la deformación efectiva ε_t.

=== p175U2
$$ \frac{P_{pe}}{A_{ps} \cdot E_{ps}} $$

=== p175U4
En cuanto a “ε_t”, esa es la deformación que queda pendiente resolver.

=== p176U1
$$ f_{ps} = f_{pu} \cdot \left\{ 1 - \frac{\gamma_p}{\beta_1} \cdot \left[ \rho_p \cdot \frac{f_{pu}}{f'_c} + \frac{d}{d_p} \cdot (\varpi - \varpi') \right] \right\} $$

*Nota de transcripción:* el original escribe ϖ en esta expresión y ω en las definiciones que siguen; es la misma variable.

=== p177U1
| γ_p | Condición | Tipo de acero | Artículos |
|---|---|---|---|
| 0,55 | para f_{py} / f_{pu} ≥ 0,80 | barras conformadas de pretensado | 10.0 y C18.5.1 |
| 0,40 | para f_{py} / f_{pu} ≥ 0,85 | barras, alambres y cordones de relajación normal | 10.0 y C18.5.1 |
| 0,28 | para f_{py} / f_{pu} ≥ 0,90 | alambres y cordones de baja relajación | 10.0 y C18.5.1 |

=== p177U2
i) $\left[ \rho_p \cdot \dfrac{f_{pu}}{f'_c} + \dfrac{d}{d_p} \cdot (\varpi - \varpi') \right] \geq 0{,}17$ (controla que el eje neutro no sea muy poco profundo)

=== p178U51
$$ f_{ps} = f_{se} + 70 + f'_c / (100 \cdot \rho_p) \qquad \text{con } f_{ps} \leq \begin{cases} f_{py} \\ f_{se} + 420 \end{cases} $$

=== p178U52
$$ f_{ps} = f_{se} + 70 + f'_c / (300 \cdot \rho_p) \qquad \text{con } f_{ps} \leq \begin{cases} f_{py} \\ f_{se} + 200 \end{cases} $$

=== p179U1
f_r = Módulo de rotura del hormigón o resistencia a la tracción por flexión = $0{,}7 \cdot \sqrt{f'_c}$

=== p179U2
**Figura 10.6.2.1** *(adoptada de la figura 9.3.2 del CIRSOC 201-2005)*

{{IMG}}

*Descripción de la figura:* coeficiente de reducción de resistencia φ en función de la deformación efectiva ε_t.

| Zona | ε_t | φ con zunchos | φ con estribos cerrados |
|---|---|---|---|
| Secciones controladas por compresión | hasta 0,002 | 0,70 | 0,65 |
| Interpolación | de 0,002 a 0,005 | φ = 0,7 + (ε_t – 0,002) · (200/3) | φ = 0,65 + (ε_t – 0,002) · (250/3) |
| Secciones controladas por tracción | desde 0,005 | 0,90 | 0,90 |

=== p179U3
$$ c \leq \frac{0{,}003}{0{,}003 + 0{,}005} \cdot d_p = 0{,}375 \cdot d_p $$

=== p180U1
**Figura 10.7.1**

{{IMG}}

*Descripción de la figura:* área A_{ct} (rayada), comprendida entre el eje baricéntrico (cg) de la sección y el borde más traccionado, en tres casos:

- sección rectangular con armadura A_s: la parte inferior al eje baricéntrico;
- sección T con momento negativo: el ala y la parte superior del alma;
- sección T con momento positivo: la parte inferior del alma.

=== p181U1
{{IMG}}

*Descripción de la figura:* sección doble T (placa con dos nervios). Ancho total 3,00 m; altura total 0,60 m; espesor de la placa 0,05 m; ancho de cada nervio 0,15 m arriba y 0,10 m abajo. Se indica el centro de gravedad (CG).

=== p182U1
**Momentos flectores [kNm]**

| Sección | Dist. al apoyo izquierdo [m] | En el momento del tesado (t=0) | Luego de pérdidas (t=∞), carga Semi-permanente | Luego de pérdidas (t=∞), carga Total |
|---|---|---|---|---|
| Transferencia | 0,635 | 32,84 | No interesa (\*) | No interesa (\*) |
| En L/2 | 7,50 | 202,50 | 286,88 | 455,63 |

=== p182U2
**Tensiones [MPa]**

| Sección | Fibra | En el momento del tesado (t=0) | Luego de pérdidas (t=∞), carga Semi-permanente | Luego de pérdidas (t=∞), carga Total |
|---|---|---|---|---|
| Transferencia | Superior | 0,57 | No interesa | No interesa |
| Transferencia | Inferior | -1,58 | No interesa | No interesa |
| En L/2 | Superior | 3,54 | 5,02 | 7,98 |
| En L/2 | Inferior | -9,75 | -13,81 | -21,93 |

=== p183U1
| Etapa | Tensión | Expresión reglamentaria | Valor en [MPa] |
|---|---|---|---|
| En el momento del tesado, t = 0 | Compresión | 0,60 · f'_{ci} | 14,70 |
| En el momento del tesado, t = 0 | Tracción en apoyos simples | 0,50 · f'_{ci}^{1/2} | 2,47 |
| En el momento del tesado, t = 0 | Tracción | 0,25 · f'_{ci}^{1/2} | 1,24 |
| Luego de pérdidas, t = ∞ | Comp. cargas permanentes | 0,45 · f'_c | 15,75 |
| Luego de pérdidas, t = ∞ | Compresión carga total | 0,60 · f'_c | 21,00 |
| Luego de pérdidas, t = ∞ | Tracción | f'_c^{1/2} | 5,92 |

=== p183U2
$$ \text{Cantidad necesaria de cordones} = \frac{1{,}07 \cdot 1032{,}9 \text{ kN}}{1379 \text{ MPa} \cdot 98{,}7 \text{ mm}^2} \cdot 1000 \, \frac{\text{MN} \, \text{mm}^2}{\text{kN} \, \text{m}^2} = 8{,}12 $$

=== p186U1
**Tiempo t = 0 (Transferencia)**

| | Transferencia, Sup. | Transferencia, Inf. | Centro tramo, Sup. | Centro tramo, Inf. |
|---|---|---|---|---|
| P_{pi} / A_g | 3,84 | 3,84 | 3,84 | 3,84 |
| P_{pi} · e · y / I_g | -4,84 | 13,32 | -4,84 | 13,32 |
| M · y / I_g | 0,57 | -1,58 | 3,54 | -9,75 |
| Total | -0,43 | 15,58 | 2,54 | 7,41 |
| Trac. Adm. | -2,47 | ----- | -1,24 | ----- |
| Comp. Adm. | 14,70 | 14,70 | 14,70 | 14,70 |

**Tiempo t = ∞ (luego de pérdidas), Sección en L/2**

| | Cargas Permanentes, Sup. | Cargas Permanentes, Inf. | Cargas Totales, Sup. | Cargas Totales, Inf. |
|---|---|---|---|---|
| P_e / A_g | 3,59 | 3,59 | 3,59 | 3,59 |
| P_e · e · y / I_g | -4,52 | 12,43 | -4,52 | 12,43 |
| M · y / I_g | 5,02 | -13,81 | 7,98 | -21,93 |
| Total | 4,09 | 2,21 | 7,04 | -5,92 |
| Trac. Adm. | -5,92 | -5,92 | -5,92 | -5,92 |
| Comp. Adm. | 15,75 | 15,75 | 21,00 | 21,00 |

=== p187U1
$$ f_{ps} = f_{pu} \cdot \left\{ 1 - \frac{\gamma_p}{\beta_1} \cdot \left[ \rho_p \cdot \frac{f_{pu}}{f'_c} + \frac{d}{d_p} \cdot (\varpi - \varpi') \right] \right\} = 1842 \text{ MPa} $$

=== p188U1
{{IMG}}

*Descripción de la figura:* trazado parabólico del cable en un tramo extremo y medio tramo interior, simétrico respecto del centro del segundo tramo.

- Luces: 7,50 m el tramo extremo; 8,30 / 2 = 4,15 m el medio tramo interior.
- Longitudes de los tramos de parábola, desde el anclaje: 3,00 m; 4,1175 m; 0,3825 m; 0,3528 m; 3,7972 m.
- Espesor de la losa: 0,125 m a cada lado del eje. Excentricidad máxima en el tramo y sobre el apoyo interior: e = 0,085 m.

=== p189U1
{{IMG}}

*Descripción de la figura:* ángulos de las parábolas del cable sobre el mismo esquema: α_1 en el primer tramo de parábola desde el anclaje; α_2 = α_3 a la izquierda del apoyo interior; α_5 = α_4 a la derecha del apoyo interior. Luces 7,50 m y 8,30 / 2 = 4,15 m; 0,125 m a cada lado del eje.

=== p189U2
| Parábola | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Long. parcial | 3,00 | 4,1175 | | | 3,7972 |
| Long. acum. | 3,00 | 7,1175 | | | 11,65 |
| Flecha | 0,085 | 0,1556 | | | 0,1556 |
| α_{pi} | 0,0567 | 0,0756 | 0,0756 | 0,0819 | 0,0819 |

=== p190U1
| ℓ_{px} [m] | Δℓ_{px} [m] | α_{pi} [rad] | Σ α_{pi} [rad] | e^{–(μ_p · Σα_{pi} + K · ℓ_{px})} |
|---|---|---|---|---|
| 0,00 | ---- | 0,0000 | 0,0000 | 1,0000 |
| 3,00 | 3,00 | 0,0567 | 0,0567 | 0,9828 |
| 7,1175 | 4,1175 | 0,0756 | 0,1322 | 0,9601 |
| 7,50 | 0,3825 | 0,0756 | 0,2078 | 0,9450 |
| 7,8528 | 0,3528 | 0,0820 | 0,2898 | 0,9290 |
| 11,65 | 3,7972 | 0,0820 | 0,3717 | 0,9070 |
| 15,4472 | 3,7972 | 0,0820 | 0,4537 | 0,8855 |
| 15,80 | 0,3528 | 0,0820 | 0,5356 | 0,8705 |
| 16,1825 | 0,3825 | 0,0756 | 0,6112 | 0,8567 |
| 20,30 | 4,1175 | 0,0756 | 0,6868 | 0,8370 |
| 23,30 | 3,00 | 0,0567 | 0,7435 | 0,8226 |

=== p191U1
{{IMG}}

*Descripción de la figura:* fuerza de tesado [kN] a lo largo del cable, desde el anclaje activo (izquierda) hasta el anclaje pasivo (derecha).

- Considerando sólo fricción: 147,2 – 145 – 141 – 139 – 137 – 133 – 130 – 128 – 126 – 123 – 121.
- Fricción + Corrim. Anclaje: 125,3 en el anclaje activo y 131 en el punto donde la otra poligonal vale 141; de ahí sube hasta encontrarse con ella cerca del punto que vale 137.
- El área sombreada es la comprendida entre las dos poligonales.
