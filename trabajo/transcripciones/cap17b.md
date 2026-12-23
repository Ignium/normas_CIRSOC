=== p319C1
**Figura C 17.6.2.1. (a) cálculo de $A_{Nco}$ y (b) cálculo de $A_{Nc}$ para anclajes individuales y grupos de anclajes.**

{{IMG}}

*Descripción de la figura:* (a) sección a través de un cono de falla de un anclaje a tracción $N$ con profundidad efectiva $h_{ef}$ (ángulo ≈ 35°, extensión $1{,}5h_{ef}$ a cada lado); la distancia crítica al borde para pernos con cabeza, bulones con cabeza, anclajes de expansión, anclajes de tornillos y anclajes con sobreperforación en su base es $1{,}5h_{ef}$. En planta: $A_{Nco} = (2 \times 1{,}5h_{ef}) \times (2 \times 1{,}5h_{ef}) = 9h_{ef}^2$. (b) Áreas proyectadas $A_{Nc}$:
- un anclaje con $c_{a1} < 1{,}5h_{ef}$: $A_{Nc} = (c_{a1} + 1{,}5h_{ef}) \times (2 \times 1{,}5h_{ef})$;
- dos anclajes con $c_{a1} < 1{,}5h_{ef}$ y $s_1 < 3h_{ef}$: $A_{Nc} = (c_{a1} + s_1 + 1{,}5h_{ef}) \times (2 \times 1{,}5h_{ef})$;
- cuatro anclajes cerca de una esquina con $c_{a1}$ y $c_{a2} < 1{,}5h_{ef}$, y $s_1$ y $s_2 < 3h_{ef}$: $A_{Nc} = (c_{a1} + s_1 + 1{,}5h_{ef}) \times (c_{a2} + s_2 + 1{,}5h_{ef})$.

=== p320C1
**Figura C 17.6.2.1.2. Ejemplo de tracción donde los anclajes están colocados en elementos angostos.**

{{IMG}}

*Descripción de la figura:* placa con dos anclajes separados 230 mm en un elemento angosto: distancias a los bordes de 150 mm y 100 mm (en una dirección) y 125 mm (en la otra); espesor del elemento 140 mm. En realidad $h_{ef}$ = 140 mm, pero tres bordes están a ≤ $1{,}5h_{ef}$; por lo tanto, el valor limitante de $h_{ef}$ (mostrado como $h'_{ef}$) es el mayor entre $c_{a,max}/1{,}5$ y un tercio de la máxima separación para un grupo de anclajes: $h'_{ef} = \max[(150\ \text{mm})/1{,}5;\ (230\ \text{mm})/3] = 100$ mm. Entonces se usa $h_{ef}$ = 100 mm en las ecuaciones 17.6.2.1 a 17.6.2.5, incluyendo el cálculo de $A'_{Nc} = (150\ \text{mm} + 100\ \text{mm})(125\ \text{mm} + 230\ \text{mm} + 1{,}5 \times 100\ \text{mm}) = 126250\ \text{mm}^2$. El punto A muestra la intersección de la superficie de falla supuesta para limitar $h_{ef}$ con la superficie del hormigón.

=== p321R1
$$ A_{Nco} = 9\,h_{ef}^2 \tag{17.6.2.1.4} $$

=== p321R2
$$ N_b = k_c\,\lambda_a\sqrt{f'_c}\,h_{ef}^{1{,}5} \tag{17.6.2.2.1} $$

=== p321R3
$$ N_b = 3{,}9\,\lambda_a\sqrt{f'_c}\,h_{ef}^{5/3} \tag{17.6.2.2.3} $$

=== p322C1
**Figura C 17.6.2.3.1. Definición de $e'_N$ para un grupo de anclajes.**

{{IMG}}

*Descripción de la figura:* (a) si todos los anclajes del grupo están en tracción ($T_1$, $T_2$, $T_3$), $e'_N$ es la distancia entre el baricentro de los anclajes cargados en tracción y la fuerza resultante de tracción $T_1 + T_2 + T_3$. (b) si solo algunos anclajes están en tracción (placa con momento $M$ y compresión $C$), solo se consideran los anclajes en tracción al determinar $e'_N$; la resultante de tracción es $T_1 + T_2$.

=== p322R2
$$ \psi_{ec,N} = \frac{1}{\left(1 + \dfrac{2\,e'_N}{3\,h_{ef}}\right)} \le 1{,}0 \tag{17.6.2.3.1} $$

=== p323R2
$$ \psi_{ed,N} = 0{,}7 + 0{,}3\,\frac{c_{a,min}}{1{,}5\,h_{ef}} \tag{17.6.2.4.1b} $$

=== p324R2
$$ \psi_{cp,N} = \frac{c_{a,min}}{c_{ac}} \ge \frac{1{,}5\,h_{ef}}{c_{ac}} \tag{17.6.2.6.1b} $$

=== p326R2
$$ N_{sb} = 13\,c_{a1}\sqrt{A_{brg}}\,\lambda_a\sqrt{f'_c} \tag{17.6.4.1} $$

=== p326R3
$$ N_{sbg} = \left(1 + \frac{s}{6\,c_{a1}}\right) N_{sb} \tag{17.6.4.2} $$

=== p326R4
$$ N_a = \frac{A_{Na}}{A_{Nao}}\,\psi_{ed,Na}\,\psi_{cp,Na}\,N_{ba} \tag{17.6.5.1a} $$

=== p326R5
$$ N_{ag} = \frac{A_{Na}}{A_{Nao}}\,\psi_{ec,Na}\,\psi_{ed,Na}\,\psi_{cp,Na}\,N_{ba} \tag{17.6.5.1b} $$

=== p327R1
$$ A_{Nao} = (2\,c_{Na})^2 \tag{17.6.5.1.2a} $$

=== p328C1
**Figura C 17.6.5.1. Cálculo de las áreas de influencia $A_{Nao}$ y $A_{Na}$.**

{{IMG}}

*Descripción de la figura:* (a) anclaje adhesivo individual localizado lejos de los bordes y otros anclajes: en planta, $A_{Nao} = (2c_{Na})^2$; en sección, las trayectorias de los esfuerzos principales y el cambio en el patrón de esfuerzos al haber mayor empotramiento. (b) grupo de cuatro anclajes adhesivos localizados cerca de una esquina: si $c_{a1}$ y $c_{a2} < c_{Na}$, y $s_1$ y $s_2 < 2c_{Na}$, entonces $A_{Na} = (c_{Na} + s_1 + c_{a1})(c_{Na} + s_2 + c_{a2})$.

=== p331R1
**Tabla 17.6.5.2.5. Tensión de adherencia característica mínima** ⁽¹⁾⁽²⁾

| Medio de instalación y servicio | Contenido de humedad del hormigón en el momento de la instalación del anclaje | Temperatura pico del hormigón en servicio, °C | $\tau_{cr}$, MPa | $\tau_{uncr}$, MPa |
|---|---|---|---|---|
| Exterior | Seco a totalmente saturado | 79 | 1,4 | 4,5 |
| Interior | Seco | 43 | 2,1 | 7,0 |

⁽¹⁾ Cuando el diseño del anclaje incluye cargas de tracción de larga duración, multiplique los valores de $\tau_{cr}$ y $\tau_{uncr}$ por 0,4.
⁽²⁾ Cuando el diseño del anclaje incluye fuerzas sísmicas se deben multiplicar los valores de $\tau_{cr}$ y $\tau_{uncr}$ por los valores especificados en el Reglamento INPRES-CIRSOC 103 - Parte II - 2026.
