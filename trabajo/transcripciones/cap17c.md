=== p331R2
$$ \psi_{ec,Na} = \frac{1}{\left(1 + \dfrac{e'_N}{c_{Na}}\right)} \le 1{,}0 \tag{17.6.5.3.1} $$

=== p332R2
$$ \psi_{ed,Na} = 0{,}7 + 0{,}3\,\frac{c_{a,min}}{c_{Na}} \tag{17.6.5.4.1b} $$

=== p332R4
$$ \psi_{cp,Na} = \frac{c_{a,min}}{c_{ac}} \ge \frac{c_{Na}}{c_{ac}} \tag{17.6.5.5.1b} $$

=== p333R2
$$ V_{cb} = \frac{A_{Vc}}{A_{Vco}}\,\psi_{ed,V}\,\psi_{c,V}\,\psi_{h,V}\,V_b \tag{17.7.2.1a} $$

=== p333R3
$$ V_{cbg} = \frac{A_{Vc}}{A_{Vco}}\,\psi_{ec,V}\,\psi_{ed,V}\,\psi_{c,V}\,\psi_{h,V}\,V_b \tag{17.7.2.1b} $$

=== p334C1
**Figura C 17.7.2.1a. Cálculo de $A_{Vco}$.**

{{IMG}}

*Descripción de la figura:* anclaje a distancia $c_{a1}$ del borde del hormigón cargado en corte $V$ hacia el borde. En planta, el semicono de desprendimiento (≈ 35°) se extiende $1{,}5c_{a1}$ a cada lado; la distancia crítica al borde para pernos con cabeza, bulones con cabeza, anclajes de expansión, anclajes de tornillos y anclajes con sobreperforación en su base es $1{,}5c_{a1}$. En alzado sobre el borde, el área proyectada tiene ancho $2(1{,}5c_{a1})$ y altura $1{,}5c_{a1}$: $A_{Vco} = 2(1{,}5c_{a1}) \times (1{,}5c_{a1}) = 4{,}5c_{a1}^2$.

=== p335C1
**Figura C 17.7.2.1b. Cálculo de $A_{Vc}$ para anclajes individuales y grupos de anclajes.**

{{IMG}}

*Descripción de la figura:*
- Un anclaje, si $h_a < 1{,}5c_{a1}$: $A_{Vc} = 2(1{,}5c_{a1})h_a$.
- Un anclaje cerca de una esquina, si $c_{a2} < 1{,}5c_{a1}$: $A_{Vc} = 1{,}5c_{a1}(1{,}5c_{a1} + c_{a2})$.
- Dos anclajes paralelos al borde, si $h_a < 1{,}5c_{a1}$ y $s_1 < 3c_{a1}$: $A_{Vc} = [2(1{,}5c_{a1}) + s_1]h_a$.
- Dos anclajes perpendiculares al borde (distancias $c_{a1,1}$ y $c_{a1,2}$), separación $s \ge c_{a1,1}$:
  - Caso 1: la mitad del esfuerzo de corte ($0{,}5V$) sería crítica en el anclaje del frente y su área proyectada; si $h_a < 1{,}5c_{a1}$, $A_{Vc} = 2(1{,}5c_{a1,1})h_a$, y $c_{a1}$ se toma como $c_{a1,1}$.
  - Caso 2: la totalidad del esfuerzo de corte sería crítica en el anclaje de atrás y su área proyectada; si $h_a < 1{,}5c_{a1}$, $A_{Vc} = 2(1{,}5c_{a1,2})h_a$. Sólo hay necesidad de considerar esta hipótesis cuando los anclajes están soldados a una placa común, independientemente de $s$. Para el cálculo de la resistencia al desprendimiento del hormigón, $c_{a1}$ se toma como $c_{a1,2}$.
  - Nota: para $s \ge c_{a1,1}$, tanto el Caso 1 como el Caso 2 deben evaluarse para determinar cuál controla el diseño, exceptuando lo indicado para anclajes soldados a una placa común.
- Caso 3: si $s < c_{a1,1}$, se debe aplicar la totalidad del esfuerzo de corte $V$ al anclaje del frente; si $h_a < 1{,}5c_{a1}$, $A_{Vc} = 2(1{,}5c_{a1,1})h_a$. Este caso no aplica para anclajes soldados a una placa común. Para el cálculo del desprendimiento de hormigón, $c_{a1}$ se toma como $c_{a1,1}$.

=== p336C1
**Figura C 17.7.2.1c. Esfuerzo de corte paralelo a un borde.**

**Figura C 17.7.2.1d. Esfuerzo de corte cerca de una esquina.**

{{IMG}}

*Descripción de las figuras:* (c) anclaje a distancia $c_{a1}$ de un borde con corte paralelo al borde: se verifica como corte perpendicular al borde con $V_\parallel = 2V_\perp$. (d) anclaje A cerca de una esquina con distancias $c_{a1}$ y $c_{a2}$ a los dos bordes: se verifican el corte perpendicular a un borde ($V_\perp$) y el corte paralelo al otro borde ($V_\parallel$), intercambiando $c_{a1}$ y $c_{a2}$ según el borde considerado.

=== p338C1
**Figura C 17.7.2.1.2. Ejemplo de corte donde los anclajes están localizados en elementos angostos de espesor limitado.**

{{IMG}}

*Descripción de la figura (ejemplo):* dos anclajes separados $s$ = 230 mm, con distancias a los bordes laterales $c_{a2,1}$ = 175 mm y $c_{a2,2}$ = 125 mm, espesor del elemento $h_a$ = 200 mm, cargados en corte $V$.
1. El valor real de $c_{a1}$ = 300 mm.
2. Las dos distancias al borde $c_{a2}$ al igual que $h_a$ son todas menores que $1{,}5c_{a1}$.
3. El valor limitante de $c_{a1}$ (mostrado como $c'_{a1}$ en la figura) para ser utilizado en el cálculo de $A_{Vc}$ y en las ecuaciones 17.7.2.1 a 17.7.2.6 se determina como el mayor de: $(c_{a2,max})/1{,}5 = 175/1{,}5 = 117$ mm; $(h_a)/1{,}5 = 200/1{,}5 = 133$ mm (controla); $s/3 = 230/3 = 77$ mm.
4. Para este caso: $A_{Vc} = (125 + 230 + 175)(1{,}5 \times 133) = 105735$ mm²; $A_{Vco} = 4{,}5(133)^2 = 79600$ mm²; $\psi_{ed,V} = 0{,}7 + 0{,}3(125)/(133) = 0{,}98$; $\psi_{h,V} = 1{,}0$ debido a que $c_{a1} = (h_a)/1{,}5$. El punto A muestra la intersección de la superficie de falla supuesta con la superficie del hormigón que establece el valor limitante de $c_{a1}$.

=== p338R2
$$ A_{Vco} = 4{,}5\,(c_{a1})^2 \tag{17.7.2.1.3} $$

=== p339R1
(a) $$ V_b = \left(0{,}6\left(\frac{\ell_e}{d_a}\right)^{0{,}2}\sqrt{d_a}\right)\lambda_a\sqrt{f'_c}\,(c_{a1})^{1{,}5} \tag{17.7.2.2.1a} $$

=== p339R2
(b) $$ V_b = 3{,}7\,\lambda_a\sqrt{f'_c}\,(c_{a1})^{1{,}5} \tag{17.7.2.2.1b} $$

=== p339R4
$$ V_b = \left(0{,}66\left(\frac{\ell_e}{d_a}\right)^{0{,}2}\sqrt{d_a}\right)\lambda_a\sqrt{f'_c}\,(c_{a1})^{1{,}5} \tag{17.7.2.2.2} $$

=== p340C1
**Figura C 17.7.2.3.1. Definición de $e'_V$ para un grupo de anclajes.**

{{IMG}}

*Descripción de la figura:* planta de dos anclajes separados $s$ junto al borde del hormigón, con el corte $V$ aplicado a una excentricidad $e'_V$ respecto del baricentro del grupo (ubicado a $s/2$ de cada anclaje).

=== p340R2
$$ \psi_{ec,V} = \frac{1}{\left(1 + \dfrac{2\,e'_V}{3\,c_{a1}}\right)} \le 1{,}0 \tag{17.7.2.3.1} $$

=== p340R4
$$ \psi_{ed,V} = 0{,}7 + 0{,}3\,\frac{c_{a2}}{1{,}5\,c_{a1}} \tag{17.7.2.4.1b} $$

=== p341R1
**Tabla 17.7.2.5.1. Factores de modificación donde el análisis indica fisuración al nivel de cargas de servicio, $\psi_{c,V}$**

| Condición | $\psi_{c,V}$ |
|---|---|
| Anclajes sin armadura suplementaria o con armadura de borde menor que una barra de diámetro $d_b$12 | 1,0 |
| Anclajes con armadura que consta de una barra de diámetro $d_b$12, o mayor, localizadas entre el anclaje y el borde | 1,2 |
| Anclajes con armadura que consta de una barra de diámetro $d_b$12, o mayor, localizada entre el anclaje y el borde, y con la armadura confinada por estribos separados a no más de 100 mm | 1,4 |

=== p341R2
$$ \psi_{h,V} = \sqrt{\frac{1{,}5\,c_{a1}}{h_a}} \ge 1{,}0 \tag{17.7.2.6.1} $$

=== p342C1
**Figura C 17.8. Ecuación de interacción para esfuerzo de corte y tracción.**

{{IMG}}

*Descripción de la figura:* diagrama de interacción tracción $N_n$ – corte $V_n$. La curva $\left(\frac{N_{ua}}{\phi N_n}\right)^{5/3} + \left(\frac{V_{ua}}{\phi V_n}\right)^{5/3} = 1$ se compara con el enfoque de interacción trilineal: sin reducción cuando $V_{ua} \le 0{,}2\phi V_n$ o $N_{ua} \le 0{,}2\phi N_n$, y una recta entre ambos límites.

=== p342R4
$$ \frac{N_{ua}}{\phi N_n} + \frac{V_{ua}}{\phi V_n} \le 1{,}2 \tag{17.8.3} $$

=== p343R2
**Tabla 17.9.2(a). Requisitos para separación mínima y distancias al borde**

| Parámetro de separación | Anclajes pre-instalados sin torque | Anclajes pre-instalados con torque | Anclajes post-instalados de expansión y con sobreperforación en su base | Anclajes post-instalados de tornillos |
|---|---|---|---|---|
| Separación mínima de los anclajes | $4d_a$ | $6d_a$ | $6d_a$ | Mayor de $0{,}6h_{ef}$ y $6d_a$ |
| Mínima distancia al borde | Recubrimiento especificado para la armadura de acuerdo con 20.5.1.3 | $6d_a$ | Mayor de (a), (b) y (c): (a) recubrimiento especificado para la armadura de acuerdo con 20.5.1.3; (b) dos veces el tamaño máximo del agregado; (c) requisitos para la mínima distancia al borde de acuerdo con ensayos específicos, o con la Tabla 17.9.2(b) cuando no se dispone de información del producto | Ídem columna anterior |

**Tabla 17.9.2(b). Distancia mínima al borde, en ausencia de información específica de ensayos del producto**

| Tipo de anclaje post-instalado | Distancia mínima al borde |
|---|---|
| Controlados por torque | $8d_a$ |
| Controlados por desplazamiento | $10d_a$ |
| De tornillo | $6d_a$ |
| Con sobreperforación en su base | $6d_a$ |
| Adhesivos | $6d_a$ |

=== p344R1
**Tabla 17.9.5. Distancia crítica al borde**

| Tipo de anclaje post-instalado | Distancia crítica al borde, $c_{ac}$ |
|---|---|
| Controlados por torque | $4h_{ef}$ |
| Controlados por desplazamiento | $4h_{ef}$ |
| De tornillo | $4h_{ef}$ |
| Con sobreperforación en su base | $2{,}5h_{ef}$ |
| Adhesivos | $2h_{ef}$ |

=== p345C1
**Figura C 17.11.1.1a. Ejemplos de dispositivos con llaves de corte.**

{{IMG}}

*Descripción de la figura:* (a) llave de corte construida in situ: placa base con anclajes y una llave de corte soldada bajo la placa (altura $h_{sl}$), con huecos de inspección y ventilación en la placa; $c_{sl}$ = distancia de la llave a los anclajes; $h_{ef}$ = empotramiento de los anclajes. (b) llave de corte post-instalada: perfil soldado bajo la placa base alojado en un hueco del hormigón relleno con mortero de inyección.

=== p346C1
**Figura C 17.11.1.1b. Falla por aplastamiento y subsecuente falla del acero del anclaje por una placa empotrada con llave de corte (si no es aplicable una falla por desprendimiento de hormigón).**

{{IMG}}

*Descripción de la figura:* (a) justo antes de la falla por aplastamiento: evolución de la fractura del hormigón delante de la llave de corte. (b) justo antes de la falla del acero del anclaje: la placa se desplaza, el hormigón delante de la llave se ha fracturado y los anclajes se deforman por corte.

=== p348C1
**Figura C 17.11.2.1.1. Ejemplos de áreas efectivas de aplastamiento para dispositivos con llaves de corte.**

{{IMG}}

*Descripción de la figura:* (a) llaves de corte sin rigidizadores: en alzado paralelo al esfuerzo de corte, llave de espesor $t_{sl}$; en alzado perpendicular, el área efectiva de aplastamiento $A_{ef,sl}$ excluye una franja de $2t_{sl}$ junto a la placa base. (b) llaves de corte post-instaladas con rigidizadores, en un hueco con mortero de inyección (con borde ≥ $0{,}5h_{sl}$): $A_{ef,sl}$ excluye franjas de $2t_{sl}$ junto a la placa y a cada lado de los rigidizadores. Nota: los anclajes y orificios de inspección no se muestran por claridad.

=== p349R1
$$ \psi_{brg,sl} = 1 + \frac{P_u}{n\,N_{sa}} \le 1{,}0 \tag{17.11.2.2.1a} $$

=== p349R3
$$ \psi_{brg,sl} = 1 + 4\,\frac{P_u}{A_{bp}\,f'_c} \le 2{,}0 \tag{17.11.2.2.1c} $$

=== p350C1
**Figura C 17.11.3.1. Ejemplo de $A_{Vc}$ para una llave de corte cerca de un borde.**

{{IMG}}

*Descripción de la figura:* llave de corte de ancho $b_{sl}$ y profundidad efectiva $h_{ef,sl}$ a distancia $c_{a1}$ del borde, cargada en corte $V$ hacia el borde. En alzado, el área proyectada $A_{Vc}$ tiene ancho $1{,}5c_{a1} + b_{sl} + 1{,}5c_{a1}$ y altura $1{,}5c_{a1}$ (por debajo de la superficie), descontando el área de aplastamiento $A_{ef,sl}$.
