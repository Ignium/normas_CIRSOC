=== p090C11
**Figura C 2.1-1. Aplicación de la carga mínima de viento**

{{IMG}}

*Descripción de la figura:* dos vistas en perspectiva de un edificio con cubierta a dos aguas y, junto a cada una, la carga mínima aplicada horizontalmente sobre su proyección vertical. Viento perpendicular a la cumbrera: +0,75 kN/m² en la altura de la pared y +0,40 kN/m² en la altura de la cubierta. Viento paralelo a la cumbrera: +0,75 kN/m² en toda la superficie del frente, incluido el tímpano. Nota: los valores están en kN/m².

=== p094R11
**Tabla 2.2-1. Pasos para calcular las cargas de viento para el SPRFV de edificios cerrados, parcialmente cerrados, parcialmente abiertos y abiertos de todas las alturas**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo de aplicación, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de efecto de ráfaga, $G$, ver artículo 1.9.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1. |
| 4 | Obtener el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica $q_z$ o $q_h$, ver expresión (1.13-1). |
| 6 | Obtener el coeficiente de presión externa, $C_p$ o $C_N$:<br>• Figura 2.4-1 para paredes y cubiertas planas, cubiertas a dos y a cuatro aguas, cubiertas a vertiente única y cubiertas en mansarda,<br>• Figura 2.4-2 para cubiertas en cúpula,<br>• Figura 2.4-3 para cubiertas abovedadas,<br>• Figura 2.4-4 para cubierta de vertiente única, edificios abiertos,<br>• Figura 2.4-5 para cubierta a dos aguas, edificios abiertos,<br>• Figura 2.4-6 para cubierta a dos aguas con diedro negativo, edificios abiertos,<br>• Figura 2.4-7 para el caso de carga de viento paralelo a la generatriz de cubiertas de vertiente única, a dos aguas con diedro positivo o negativo, edificios abiertos. |
| 7 | Calcular la presión de viento, $p$, sobre cada superficie del edificio:<br>• expresión (2.4-1) para edificios rígidos y flexibles,<br>• expresión (2.4-3) para edificios abiertos. |

=== p096R11
**Tabla 2.4-1. Coeficientes de empuje por fricción**

| Tipo de superficie | Coeficiente de empuje por fricción |
|---|---|
| Superficies lisas sin ondulaciones o nervaduras transversales a la dirección del viento | 0,01 |
| Superficies con ondulaciones transversales a la dirección del viento | 0,02 |
| Superficies con nervaduras transversales a la dirección del viento | 0,04 |

=== p097R1
$$ e = \frac{e_Q + 1{,}7\,I_{\bar z}\sqrt{\left(g_Q\,Q\,e_Q\right)^2 + \left(g_R\,R\,e_R\right)^2}}{1 + 1{,}7\,I_{\bar z}\sqrt{\left(g_Q Q\right)^2 + \left(g_R R\right)^2}} \tag{2.4-5} $$

=== p101R11
**Tabla 2.5-1. Pasos para calcular las cargas de viento sobre los SPRFV de edificios cerrados o parcialmente cerrados de diafragma simple ($h \le 10$ m)**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Verificar que el edificio no esté sometido a efectos topográficos, $K_{zt} = 1$, ver artículo 1.8 y Figura 1.8-1.<br>• Clasificación de cerramientos, ver artículo 1.10. |
| 4 | Las cargas de viento para el sistema principal resistente a la fuerza del viento se obtienen a partir de la Tabla 2.5-2. Las cargas de viento de diseño se deben aplicar normales a la superficie, y se considerará que actúan simultáneamente con la presión neta combinada de pared aplicada sobre todas las superficies de pared a barlovento, y con la presión neta de cubierta aplicada sobre todas las superficies de cubierta. |
| 5 | Las cargas sobre componentes y revestimientos (C&R) se obtienen de acuerdo con el Capítulo 5, Parte 2 [sic]. |

*Nota de transcripción:* el paso 5 remite a la Parte 2 del Capítulo 5, que trata edificios con altura mayor que 20 m; el procedimiento simplificado para C&R de edificios de baja altura está en la Parte 6 (artículo 5.13).

=== p102R11
**Tabla 2.5-2. Sistema principal resistente a la fuerza del viento – Presiones del viento de diseño para edificios de diafragma simple, cerrados, parcialmente cerrados y parcialmente abiertos, con $h \le 10$ m. Procedimiento simplificado. Paredes y cubiertas.**

Presión del viento de diseño (N/m²), según la clasificación del edificio:

| Velocidad básica del viento (m/s) | Cubiertas: edificio cerrado o parcialmente abierto | Cubiertas: edificio parcialmente cerrado | Paredes: edificio cerrado, parcialmente cerrado o parcialmente abierto |
|---|---|---|---|
| 40,0 | -756 | -974 | 750 |
| 42,9 | -870 | -1120 | 750 |
| 45,7 | -987 | -1271 | 849 |
| 46,0 | -1000 | -1288 | 860 |
| 49,0 | -1135 | -1461 | 976 |
| 51,4 | -1249 | -1608 | 1074 |
| 52,5 | -1303 | -1678 | 1120 |
| 55,1 | -1435 | -1848 | 1234 |
| 57,1 | -1541 | -1984 | 1325 |
| 59,1 | -1651 | -2126 | 1419 |
| 61,2 | -1770 | -2280 | 1522 |
| 62,8 | -1864 | -2400 | 1603 |
| 65,7 | -2040 | -2627 | 1754 |
| 67,4 | -2147 | -2765 | 1846 |
| 68,5 | -2217 | -2856 | 1907 |
| 73,5 | -2553 | -3288 | 2195 |

Notas:

1. Las presiones del viento indicadas representan lo siguiente:<br>Cubierta: Presión neta (suma de las presiones externa e interna) aplicada normalmente a todas las superficies de la cubierta.<br>Paredes: Presión neta combinada (suma de las presiones a barlovento y sotavento, externas e internas) aplicada normalmente a toda superficie de pared a barlovento.
2. Los valores indicados son para exposición B. Para otras exposiciones, estos valores se deben multiplicar por los siguientes factores: exposición C, 1,41; exposición D, 1,68.
3. Los valores indicados para la cubierta se basan en un área tributaria menor o igual que 10 m [sic, m²]. Para áreas tributarias mayores, los valores se deben multiplicar por los siguientes factores de reducción. Se permite interpolación lineal del factor para áreas intermedias a los valores indicados: área ≤ 10 m², 1,0; 25 m², 0,9; ≥ 100 m², 0,8.
4. Los signos más y menos indican presiones que actúan hacia y desde la superficie exterior, respectivamente.
5. Para cubiertas se dan dos valores de presión, que consideran la posibilidad de sobrepresiones o succiones internas, alternativamente. Deben emplearse ambos casos.
6. Para valores intermedios de velocidad se permite interpolar cuadráticamente las presiones.
7. Las presiones son para el diseño del SPRFV. Los elementos de paredes y cubiertas se deben diseñar, además, para las presiones indicadas como C&R.

*Nota de transcripción:* la nota 5 habla de dos valores de presión para cubiertas, pero la tabla del original da un solo valor para cada clasificación del edificio.

=== p104R1
**Figura 2.4-1. Coeficientes de presión externa, $C_p$. Sistema principal resistente a la fuerza del viento. Edificios cerrados, parcialmente cerrados o parcialmente abiertos. Para todo $h$. Paredes y cubiertas**

{{IMG}}

*Descripción de la figura:* plantas y elevaciones con las presiones sobre paredes y cubiertas para tres tipos de cubierta: a dos y a cuatro aguas; de vertiente única, con el viento hacia el lado bajo y hacia el lado alto (Nota 4); y en mansarda (Nota 6). La pared a barlovento lleva $q_z G C_p$, variable con la altura; la pared a sotavento, las paredes laterales y la cubierta llevan $q_h G C_p$. La pendiente de cubierta a barlovento se dibuja con flechas en los dos sentidos (presión y succión); la de sotavento, con succión.

Simbología:

- $B$ = dimensión horizontal del edificio, en m, medida normal a la dirección del viento.
- $L$ = dimensión horizontal del edificio, en m, medida paralela a la dirección del viento.
- $h$ = altura media de la cubierta en m. Para $\theta \le 10°$, $h$ será la altura del alero.
- $z$ = altura sobre el terreno, en m.
- $G$ = factor de efecto de ráfaga.
- $q_z$, $q_h$ = presión dinámica, en N/m², evaluada a la altura respectiva.
- $\theta$ = ángulo del plano de la cubierta respecto de la horizontal, en grados.

*Nota de transcripción:* en las elevaciones, la cota vertical de la pared a barlovento está rotulada $B$ en el original [sic], aunque $B$ es una dimensión en planta.

=== p105R1
**Figura 2.4-1 (cont.). Coeficientes de presión externa, $C_p$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios cerrados, parcialmente cerrados o parcialmente abiertos. Para todo $h$. Paredes y cubiertas**

**Coeficientes de presión en paredes, $C_p$**

| Superficie | $L/B$ | $C_p$ | Usar con |
|---|---|---|---|
| Pared a barlovento | Todos los valores | 0,8 | $q_z$ |
| Pared a sotavento | 0 – 1 | -0,5 | $q_h$ |
| Pared a sotavento | 2 | -0,3 | $q_h$ |
| Pared a sotavento | ≥ 4 | -0,2 | $q_h$ |
| Paredes laterales | Todos los valores | -0,7 | $q_h$ |

**Coeficientes de presión para cubiertas, $C_p$, para usar con $q_h$**

Viento normal a la cumbrera, para $\theta \ge 10°$. Barlovento, según el ángulo $\theta$ en grados:

| $h/L$ | 10 | 15 | 20 | 25 | 30 | 35 | 45 | ≥ 60 ^# |
|---|---|---|---|---|---|---|---|---|
| ≤ 0,25 | -0,7<br>-0,18 | -0,5<br>0,0\* | -0,3<br>0,2 | -0,2<br>0,3 | -0,2<br>0,3 | 0,0\*<br>0,4 | 0,4 | 0,01 θ |
| 0,5 | -0,9<br>-0,18 | -0,7<br>-0,18 | -0,4<br>0,0\* | -0,3<br>0,2 | -0,2<br>0,2 | -0,2<br>0,3 | 0,0\*<br>0,4 | 0,01 θ |
| ≥ 1,0 | -1,3\*\*<br>-0,18 | -1,0<br>-0,18 | -0,7<br>-0,18 | -0,5<br>0,0\* | -0,3<br>0,2 | -0,2<br>0,2 | 0,0\*<br>0,3 | 0,01 θ |

Viento normal a la cumbrera, para $\theta \ge 10°$. Sotavento, según el ángulo $\theta$ en grados:

| $h/L$ | 10 | 15 | ≥ 20 |
|---|---|---|---|
| ≤ 0,25 | -0,3 | -0,5 | -0,6 |
| 0,5 | -0,5 | -0,5 | -0,6 |
| ≥ 1,0 | -0,7 | -0,6 | -0,6 |

Viento normal a la cumbrera para $\theta < 10°$, y paralelo a la cumbrera para todo $\theta$:

| $h/L$ | Distancia horizontal desde el borde a barlovento | $C_p$ |
|---|---|---|
| ≤ 0,5 | 0 a $h/2$ | -0,9 ; -0,18 |
| ≤ 0,5 | $h/2$ a $h$ | -0,9 ; -0,18 |
| ≤ 0,5 | $h$ a $2h$ | -0,5 ; -0,18 |
| ≤ 0,5 | > $2h$ | -0,3 ; -0,18 |
| ≥ 1,0 | 0 a $h/2$ | -1,3\*\* ; -0,18 |
| ≥ 1,0 | > $h/2$ | -0,7 ; -0,18 |

\* Se da el valor para fines de interpolación.

\*\* El valor puede reducirse linealmente con el área sobre la cual es aplicable como sigue:

| Área (m²) | Factor de reducción |
|---|---|
| ≤ 10 | 1,0 |
| 25 | 0,9 |
| ≥ 100 | 0,8 |

^# Para cubiertas con pendiente mayor que 80° se debe usar $C_p = 0{,}8$.

Notas:

1. Los signos más y menos significan presiones que actúan acercándose a la superficie o alejándose de ella, respectivamente.
2. Se permite la interpolación lineal para valores de $L/B$, $h/L$ y $\theta$ distintos a los indicados. La interpolación sólo se llevará a cabo entre valores del mismo signo. Donde no se dan valores del mismo signo, se toma 0,0 a los fines de la interpolación.
3. Donde se listan dos valores de $C_p$ se quiere indicar que la pendiente de la cubierta a barlovento está sujeta a presiones positivas o negativas y la estructura de la cubierta se debe calcular para ambas condiciones. La interpolación para relaciones intermedias de $h/L$ en este caso se puede llevar a cabo solamente entre valores de $C_p$ del mismo signo.
4. Para cubiertas con una sola pendiente, la superficie completa de la misma es superficie a barlovento o a sotavento.
5. Referirse a la Figura 2.4-2 para cúpulas y Figura 2.4-3 para cubiertas abovedadas.
6. Para cubiertas en mansarda, la superficie superior horizontal y la superficie inclinada a sotavento se consideran en la tabla como superficies a sotavento.
7. El corte horizontal total, no debe ser menor que el determinado despreciando las fuerzas de viento sobres [sic] las superficies del techo, excepto para SPRFVs en el techo consistentes en entramados resistentes a momento.

=== p106R1
**Figura 2.4-2. Coeficientes de presión externa, $C_p$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios cerrados, parcialmente abiertos, parcialmente cerrados con cubiertas en forma de cúpula de planta circular. Para todo $h$. Cúpulas**

{{IMG}}

*Descripción de la figura:* elevación y planta de una cúpula de diámetro $D$ y flecha $f$ sobre una base de altura $h_D$. El punto A está en el arranque a barlovento, B en la clave (y en todo el arco B-B-B perpendicular al viento) y C en el arranque a sotavento. El gráfico da $C_p$ en A, B y C en función de la relación flecha/diámetro $f/D$ (de 0,05 a 0,5). Las curvas son poligonales; entre los puntos de la tabla siguiente varían linealmente.

**Valores de $C_p$ leídos del gráfico (aproximados)**

| Punto | $h_D/D$ | Vértices de la poligonal: $f/D$ → $C_p$ |
|---|---|---|
| A | 0 | 0,05 → +0,15 ; 0,5 → +0,8 |
| A | 0,25 | 0,05 → -1,4 ; 0,5 → +0,8 |
| A | ≥ 1,0 | 0,05 → -1,4 ; 0,10 → -1,7 ; 0,33 → -1,4 ; 0,5 → +0,8 |
| B | 0 | 0,05 → -0,25 ; 0,5 → -1,2 |
| B | ≥ 0,5 | 0,05 → -0,5 ; 0,10 → -0,8 ; 0,25 → -1,2 ; 0,5 → -1,5 |
| C | 0 | 0,0 constante |
| C | ≥ 0,5 | -0,5 constante |

Notación:

- $f$ = flecha de la cúpula, en m.
- $h_D$ = altura a la base del domo, en m.
- $D$ = diámetro, en m.
- $\theta$ = ángulo del plano del techo respecto de la horizontal, en grados.

Notas:

1. Se considerarán dos casos de carga:<br>Caso A: Los valores de $C_p$ entre A y B y entre B y C se determinarán mediante interpolación lineal a lo largo de arcos en la cúpula paralelos a la dirección del viento;<br>Caso B: $C_p$ será el valor constante de A para $\theta \le 25°$, y se determinará mediante interpolación lineal de 25° a B y de B a C.
2. Los valores de $C_p$ se debe [sic] usar con $q_{(h_D+f)}$ donde $h_D + f$ es la altura en la parte superior del domo.
3. Los signos más y menos significan presiones que actúan acercándose a la superficie o alejándose de ella, respectivamente.
4. $C_p$ es constante en la superficie del domo para arcos de círculos perpendiculares a la dirección del viento; por ejemplo, el arco que pasa por B-B-B y todos los arcos paralelos a B-B-B.
5. Para valores de $h_D/D$ entre los enumerados en las curvas del gráfico, se permitirá la interpolación lineal.
6. $\theta = 0°$ en la línea de arranque, $\theta = 90°$ en el punto superior del centro del domo. $f$ se mide a partir de la línea de arranque hasta la clave.
7. El corte horizontal total no debe ser menor que el determinado despreciando las fuerzas del viento en la superficie del techo.
8. Para valores de $f/D$ menores que 0,05 use la Figura 2.4-1.

=== p107R1
**Figura 2.4-3. Coeficientes de presión externa, $C_p$. Sistema principal resistente a la fuerza del viento. Edificios cerrados, parcialmente cerrados o parcialmente abiertos. Para todo $h$. Cubiertas abovedadas**

{{IMG}}

*Descripción de la figura:* zonas de una cubierta abovedada. Para viento normal a la cumbrera (elevación), la bóveda se divide en tres tercios: Zona I, tercio a barlovento; Zona II, tercio central; Zona III, tercio a sotavento (en la leyenda del original figura como «Zona II: Tercio a sotavento» [sic]; el dibujo la rotula III). Para viento paralelo a la cumbrera (planta de ancho $B$), medidas desde el borde a barlovento: Zona 1, de 0 a $B/10$; Zona 2, de $B/10$ a $B/2$; Zona 3, más allá de $B/2$.

**Coeficientes de presión externa, $C_p$. Viento normal a la cumbrera**

| $r$ | Zona | $C_p$ (-) | $C_p$ (+) |
|---|---|---|---|
| < 0,1 | I | -1,2 | Ver nota 2 |
| 0,1 a 0,3 | I | -1,65 + 4,5 $r$ | Ver nota 2 |
| > 0,3 | I | -0,3 | Ver nota 2 |
| Para todo $r$ | II | -0,75 | — |
| Para todo $r$ | III | -0,5 | — |

**Coeficientes de presión externa, $C_p$. Viento paralelo a la cumbrera**

| $r$ | Zona | $C_p$ |
|---|---|---|
| ≤ 0,1 | 1 | -1,35 |
| ≤ 0,1 | 2 | -0,8 |
| ≤ 0,1 | 3 | -0,4 |
| 0,1 a 0,3 | 1 | -1,1 |
| 0,1 a 0,3 | 2 | -0,8 |
| 0,1 a 0,3 | 3 | -0,4 |
| 0,3 a 0,5 | 1 | -1,1 |
| 0,3 a 0,5 | 2 | -1,0 |
| 0,3 a 0,5 | 3 | -0,5 |

Notación: $r$ = relación flecha/luz.

Notas:

1. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
2. Considerar $C_p = 0{,}105 + 1{,}39\,r$ sobre la mitad a barlovento de la Zona I.
3. Sobre las zonas II, III y la mitad de la zona I más cercana a la cumbrera, sólo actuarán presiones negativas. En la mitad de la zona I más cercana al alero se considerarán ambas situaciones de presiones positivas y negativas.

=== p108R1
**Figura 2.4-4. Coeficientes de presión neta, $C_N$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios abiertos. Cubiertas aisladas de vertiente única. $0{,}25 \le h/L \le 1{,}0$; $\theta \le 45°$; $\gamma = 0°, 180°$**

{{IMG}}

*Descripción de la figura:* cubierta aislada de vertiente única, con ángulo $\theta$, longitud horizontal $L$ y altura media $h$. $C_{NW}$ actúa en la mitad a barlovento ($0{,}5L$) y $C_{NL}$ en la mitad a sotavento ($0{,}5L$). Con $\gamma = 0°$ el viento llega por el borde alto; con $\gamma = 180°$, por el borde bajo.

Notación:

- $L$ = dimensión horizontal del techo, medida en la dirección del viento a lo largo, en m.
- $h$ = altura media del techo, en m.
- $\gamma$ = dirección del viento, en grados.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

| Ángulo techo | Caso de carga | γ = 0°, sin bloqueo: $C_{NW}$ | γ = 0°, sin bloqueo: $C_{NL}$ | γ = 0°, con bloqueo: $C_{NW}$ | γ = 0°, con bloqueo: $C_{NL}$ | γ = 180°, sin bloqueo: $C_{NW}$ | γ = 180°, sin bloqueo: $C_{NL}$ | γ = 180°, con bloqueo: $C_{NW}$ | γ = 180°, con bloqueo: $C_{NL}$ |
|---|---|---|---|---|---|---|---|---|---|
| 0° | A | 1,2 | 0,3 | -0,5 | -1,2 | 1,2 | 0,3 | -0,5 | -1,2 |
| 0° | B | -1,1 | -0,1 | -1,1 | -0,6 | -1,1 | -0,1 | -1,1 | -0,6 |
| 7,5° | A | -0,6 | -1 | -1 | -1,5 | 0,9 | 1,5 | -0,2 | -1,2 |
| 7,5° | B | -1,4 | 0 | -1,7 | -0,8 | 1,6 | 0,3 | 0,8 | -0,3 |
| 15° | A | -0,9 | -1,3 | -1,1 | -1,5 | 1,3 | 1,6 | 0,4 | -1,1 |
| 15° | B | -1,9 | 0 | -2,1 | -0,6 | 1,8 | 0,6 | 1,2 | -0,3 |
| 22,5° | A | -1,5 | -1,6 | -1,5 | -1,7 | 1,7 | 1,8 | 0,5 | -1 |
| 22,5° | B | -2,4 | -0,3 | -2,3 | -0,9 | 2,2 | 0,7 | 1,3 | 0 |
| 30° | A | -1,8 | -1,8 | -1,5 | -1,8 | 2,1 | 2,1 | 0,6 | -1 |
| 30° | B | -2,5 | -0,5 | -2,3 | -1,1 | 2,6 | 1 | 1,6 | 0,1 |
| 37,5° | A | -1,8 | -1,8 | -1,5 | -1,8 | 2,1 | 2,2 | 0,7 | -0,9 |
| 37,5° | B | -2,4 | -0,6 | -2,2 | -1,1 | 2,7 | 1,1 | 1,9 | 0,3 |
| 45° | A | -1,6 | -1,8 | -1,3 | -1,8 | 2,2 | 2,5 | 0,8 | -0,9 |
| 45° | B | -2,3 | -0,7 | -1,9 | -1,2 | 2,6 | 1,4 | 2,1 | 0,4 |

Notas:

1. $C_{NW}$ y $C_{NL}$ denotan presiones netas (contribuciones de las superficies superior e inferior) para las mitades de barlovento (*windward*) y sotavento (*leeward*) de las superficies del techo, respectivamente.
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ entre 7,5° y 45°, se permite la interpolación lineal. Para valores de $\theta$ menores a 7,5°, use coeficientes de carga para 0°.
4. Los signos más y menos significan presiones que actúan hacia y desde la superficie superior del techo, respectivamente.
5. Se aplicarán todos los casos de carga mostrados para cada ángulo de techo.

=== p109R1
**Figura 2.4-5. Coeficientes de presión neta, $C_N$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios abiertos. Cubiertas aisladas a dos aguas. $0{,}25 \le h/L \le 1{,}0$; $\theta \le 45°$; $\gamma = 0°, 180°$**

{{IMG}}

*Descripción de la figura:* cubierta aislada a dos aguas, con ángulo $\theta$ en ambas pendientes, longitud horizontal total $L$ y altura media $h$. Viento normal a la cumbrera ($\gamma = 0°$): $C_{NW}$ actúa en la pendiente a barlovento y $C_{NL}$ en la pendiente a sotavento.

Notación:

- $L$ = dimensión horizontal del techo, medida en la dirección del viento a lo largo, en m.
- $h$ = altura media del techo, en m.
- $\gamma$ = dirección del viento, en grados.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

Dirección del viento $\gamma = 0°, 180°$:

| Ángulo del techo | Caso de carga | Sin bloqueo: $C_{NW}$ | Sin bloqueo: $C_{NL}$ | Con bloqueo: $C_{NW}$ | Con bloqueo: $C_{NL}$ |
|---|---|---|---|---|---|
| 7,5° | A | 1,1 | -0,3 | -1,6 | -1 |
| 7,5° | B | 0,2 | -1,2 | -0,9 | -1,7 |
| 15° | A | 1,1 | -0,4 | -1,2 | -1 |
| 15° | B | 0,1 | -1,1 | -0,6 | -1,6 |
| 22,5° | A | 1,1 | 0,1 | -1,2 | -1,2 |
| 22,5° | B | -0,1 | -0,8 | -0,8 | -1,7 |
| 30° | A | 1,3 | 0,3 | -0,7 | -0,7 |
| 30° | B | -0,1 | -0,9 | -0,2 | -1,1 |
| 37,5° | A | 1,3 | 0,6 | -0,6 | -0,6 |
| 37,5° | B | -0,2 | -0,6 | -0,3 | -0,9 |
| 45° | A | 1,1 | 0,9 | -0,5 | -0,5 |
| 45° | B | -0,3 | -0,5 | -0,3 | -0,7 |

Notas:

1. $C_{NW}$ y $C_{NL}$ denotan presiones netas (contribuciones de las superficies superior e inferior) para las mitades de barlovento (*windward*) y sotavento (*leeward*) de las superficies del techo, respectivamente.
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ entre 7,5° y 45°, se permite la interpolación lineal. Para valores de $\theta$ menores a 7,5°, use coeficientes de carga para techos aislados de vertiente única.
4. Los signos más y menos significan presiones que actúan hacia y desde la superficie superior del techo, respectivamente.
5. Se aplicarán todos los casos de carga mostrados para cada ángulo de techo.

=== p110R1
**Figura 2.4-6. Coeficientes de presión neta, $C_N$. Sistema principal resistente a la fuerza del viento. Edificios abiertos. Cubiertas aisladas a dos aguas con diedro negativo. $0{,}25 \le h/L \le 1{,}0$; $\theta \le 45°$; $\gamma = 0°, 180°$**

{{IMG}}

*Descripción de la figura:* cubierta aislada con diedro negativo (en V), con ángulo $\theta$ en ambas pendientes, longitud horizontal total $L$ y altura media $h$. Viento normal a la limahoya ($\gamma = 0°$): $C_{NW}$ actúa en la pendiente a barlovento y $C_{NL}$ en la pendiente a sotavento.

Notación:

- $L$ = dimensión horizontal del techo, medida en la dirección del viento a lo largo, en m.
- $h$ = altura media del techo, en m.
- $\gamma$ = dirección del viento, en grados.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

Dirección del viento $\gamma = 0°, 180°$:

| Ángulo del techo | Caso de carga | Sin bloqueo: $C_{NW}$ | Sin bloqueo: $C_{NL}$ | Con bloqueo: $C_{NW}$ | Con bloqueo: $C_{NL}$ |
|---|---|---|---|---|---|
| 7,5° | A | -1,1 | 0,3 | -1,6 | -0,5 |
| 7,5° | B | -0,2 | 1,2 | -0,9 | -0,8 |
| 15° | A | -1,1 | 0,4 | -1,2 | -0,5 |
| 15° | B | 0,1 | 1,1 | -0,6 | -0,8 |
| 22,5° | A | -1,1 | -0,1 | -1,2 | -0,6 |
| 22,5° | B | -0,1 | 0,8 | -0,8 | -0,8 |
| 30° | A | -1,3 | -0,3 | -1,4 | -0,4 |
| 30° | B | -0,1 | 0,9 | -0,2 | -0,5 |
| 37,5° | A | -1,3 | -0,6 | -1,4 | -0,3 |
| 37,5° | B | 0,2 | 0,6 | -0,3 | -0,4 |
| 45° | A | -1,1 | -0,9 | -1,2 | -0,3 |
| 45° | B | 0,3 | 0,5 | -0,3 | -0,4 |

Notas:

1. $C_{NW}$ y $C_{NL}$ denotan presiones netas (contribuciones de las superficies superior e inferior) para las mitades de barlovento (*windward*) y sotavento (*leeward*) de las superficies del techo, respectivamente.
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ entre 7,5° y 45°, se permite la interpolación lineal. Para valores de $\theta$ menores a 7,5°, use coeficientes de carga para techos aislados de vertiente única.
4. Los signos más y menos significan presiones que actúan hacia y desde la superficie superior del techo, respectivamente.
5. Se aplicarán todos los casos de carga mostrados para cada ángulo de techo.

=== p111R1
**Figura 2.4-7. Coeficientes de presión neta, $C_N$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios abiertos. Cubiertas aisladas. $0{,}25 \le h/L \le 1{,}0$; $\theta \le 45°$; $\gamma = 90°, 270°$**

{{IMG}}

*Descripción de la figura:* tres cubiertas aisladas en perspectiva (vertiente única, dos aguas y diedro negativo), de ancho $L$, altura media $h$ y ángulo $\theta$, con el viento paralelo a la generatriz ($\gamma = 90°$). La distancia $x$ se mide desde el borde de barlovento en la dirección del viento.

Notación:

- $h$ = altura media del techo, en m.
- $\gamma$ = dirección del viento, en grados.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.
- $x$ = distancia desde el borde de barlovento, en m.

| Distancia horizontal desde el borde de barlovento | Ángulo del techo | Caso de carga | Sin bloqueo: $C_N$ | Con bloqueo: $C_N$ |
|---|---|---|---|---|
| $x \le h$ | Todas las formas, $\theta \le 45°$ | A | -0,8 | -1,2 |
| $x \le h$ | Todas las formas, $\theta \le 45°$ | B | 0,8 | 0,5 |
| $h < x \le 2h$ | Todas las formas, $\theta \le 45°$ | A | -0,6 | -0,9 |
| $h < x \le 2h$ | Todas las formas, $\theta \le 45°$ | B | 0,5 | 0,5 |
| $x > 2h$ | Todas las formas, $\theta \le 45°$ | A | -0,3 | -0,6 |
| $x > 2h$ | Todas las formas, $\theta \le 45°$ | B | 0,3 | 0,3 |

*Nota de transcripción:* en el original, «Todas las formas» está en el renglón del caso A y «θ ≤ 45°» en el del caso B, separados por una línea; se leen como una sola condición válida para ambos casos.

Notas:

1. $C_N$ denota presiones netas (contribuciones de las superficies superior e inferior).
2. El flujo de viento claro denota un flujo de viento relativamente sin obstrucciones con un bloqueo menor o igual al 50 %. El flujo de viento obstruido denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Los signos más y menos significan presiones que actúan hacia y desde la superficie superior del techo, respectivamente.
4. Se investigarán todos los casos de carga mostrados para cada ángulo de techo.
5. Para techos de vertiente única con $\theta < 5°$, los valores de $C_N$ que se muestran se aplican también para los casos donde $\gamma = 0°$ y $0{,}05 \le h/L \le 0{,}25$. Para otros valores de $h/L$ se aplica la Figura 2.4-4.

=== p112C1
**Figura C 2.4.7-1. Excepción para cargas torsionales de viento**

{{IMG}}

*Descripción de la figura:* planta rectangular de $B \times L$ con tres tabiques paralelos al eje principal 1 (rigideces $k_{11}$, $k_{12}$, $k_{13}$, a distancias $d_{11}$, $d_{12}$, $d_{13}$ del centro de rigidez) y tres paralelos al eje principal 2 ($k_{21}$, $k_{22}$, $k_{23}$, a distancias $d_{21}$, $d_{22}$, $d_{23}$). Las excentricidades entre el centro de rigidez (c.r.) y el centro de presión (c.p.) son $e_1$ y $e_2$. La carga $W$ pasa por c.p. y la carga $0{,}75W$ está desplazada $0{,}15B$.

Notación:

- $B$ = dimensión en planta horizontal del edificio normal al viento
- $L$ = dimensión en planta horizontal del edificio paralela al viento
- c.r. = centro de rigidez
- c.p. = centro de presión del viento
- $k_{1i}$ = rigidez del tabique $i$ paralelo al eje principal 1
- $k_{2j}$ = rigidez del tabique $j$ paralelo al eje principal 2
- $d_{1i}$ = distancia del tabique $i$ a c.r. perpendicular al eje principal 1
- $d_{2j}$ = distancia del tabique $j$ a c.r. perpendicular al eje principal 2
- $e_1$ = distancia desde c.p. a c.r. perpendicular al eje principal 1
- $e_2$ = distancia desde c.p. a c.r. perpendicular al eje principal 2
- $J$ = momento polar de inercia de todos los tabiques SPRFV en el edificio
- $W$ = carga de viento según lo exige la norma
- $V_{1i}$ = fuerza del viento en el tabique $i$ paralelo al eje principal 1
- $V_{2j}$ = fuerza del viento en el tabique $j$ paralelo al eje principal 2
- $x_0$, $y_0$ = coordenadas para el c.r. desde el origen de cualquier eje conveniente $x$, $y$

Ecuaciones:

$$ y_0 = \frac{\sum_{i=1}^{n} y_{1i}\,k_{1i}}{\sum_{i=1}^{n} k_{1i}} \qquad x_0 = \frac{\sum_{i=1}^{n} x_{1i}\,k_{1i}}{\sum_{i=1}^{n} k_{1i}} $$

$$ J = \sum_{i=1}^{n} k_{1i}\,d_{1i}^2 + \sum_{j=1}^{m} k_{2j}\,d_{2j}^2 $$

$$ V_{1i} = \frac{(0{,}75W)\,k_{1i}}{\sum_{i=1}^{n} k_{1i}} + \frac{(0{,}75W)(e_1 + 0{,}15B)\,k_{1i}\,d_{1i}}{J} $$

$$ V_{2j} = \frac{(0{,}75W)\,k_{2j}}{\sum_{j=1}^{m} k_{2j}} + \frac{(0{,}75W)(e_2 + 0{,}15B)\,k_{2j}\,d_{2j}}{J} $$

*Nota de transcripción:* en la expresión de $x_0$ el original usa $x_{1i}$ y $k_{1i}$, con los mismos subíndices que en $y_0$ [sic]. En las expresiones de $V_{1i}$ y $V_{2j}$ se transcriben los subíndices tal como figuran.

=== p113R1
**Figura 2.4-8. Casos de carga de viento de diseño. Sistema principal resistente a la fuerza del viento – Parte 1. Para todo $h$**

{{IMG}}

*Descripción de la figura:* plantas del edificio con las presiones de diseño de cada caso.

| Caso | Presiones a barlovento | Presiones a sotavento | Momento torsor | Excentricidad |
|---|---|---|---|---|
| 1, eje x | $P_{WX}$ | $P_{LX}$ | — | — |
| 1, eje y | $P_{WY}$ | $P_{LY}$ | — | — |
| 2, eje x | $0{,}75P_{WX}$ | $0{,}75P_{LX}$ | $M_T = 0{,}75(P_{WX} + P_{LX})\,B_X e_X$ | $e_X = \pm 0{,}15 B_X$ |
| 2, eje y | $0{,}75P_{WY}$ | $0{,}75P_{LY}$ | $M_T = 0{,}75(P_{WY} + P_{LY})\,B_Y e_Y$ | $e_Y = \pm 0{,}15 B_Y$ |
| 3, ambos ejes a la vez | $0{,}75P_{WX}$ y $0{,}75P_{WY}$ | $0{,}75P_{LX}$ y $0{,}75P_{LY}$ | — | — |
| 4, ambos ejes a la vez | $0{,}563P_{WX}$ y $0{,}563P_{WY}$ | $0{,}563P_{LX}$ y $0{,}563P_{LY}$ | $M_T = 0{,}563(P_{WX} + P_{LX})\,B_X e_X + 0{,}563(P_{WY} + P_{LY})\,B_Y e_Y$ | $e_X = \pm 0{,}15 B_X$ ; $e_Y = \pm 0{,}15 B_Y$ |

Notación:

- $P_{WX}$, $P_{WY}$ = Presión de diseño de la cara de barlovento que actúa en el eje principal x e y, respectivamente.
- $P_{LX}$, $P_{LY}$ = Presión de diseño de la cara de sotavento que actúa en el eje principal x e y, respectivamente.
- $B_X$, $B_Y$ = Dimensiones horizontales del edificio en dirección normal al viento en las direcciones principales x e y respectivamente.
- $e_X$, $e_Y$ = Excentricidad para los ejes principales x e y de la estructura, respectivamente. La expresión que se muestra en la figura corresponde a edificios rígidos. Para edificios flexibles ver el artículo 2.4.6. Ver también nota 4.
- $M_T$ = Momento de torsión por unidad de altura que actúa sobre un eje vertical del edificio.

**Caso 1:** Presión de diseño total sobre el área de pared proyectada perpendicular a cada eje principal de la estructura, considerada separadamente a lo largo de cada eje principal. Presión de diseño total sobre paredes laterales y áreas de cubierta para viento paralelo a cada eje principal como se especifica en las Figuras 2.4-1 a 2.4-7. Todas las presiones actúan simultáneamente para cada dirección de viento principal.

**Caso 2:** Tres cuartos de la presión de viento de diseño sobre el área de pared proyectada perpendicular a cada eje principal de la estructura en conjunto con un momento torsor, considerado separadamente para cada eje principal. Las presiones sobre cubierta son el 75 % del caso 1. Todas las presiones y la torsión actúan simultáneamente para cada dirección de viento principal.

**Caso 3:** Presión del viento definida como en el Caso 1, pero con una reducción del 25 %. Para presión en la cubierta ver la nota 2. Todas las presiones actúan simultáneamente para cada dirección de viento principal.

**Caso 4:** Presión del viento y momento torsor definidos como en el Caso 2, pero con una reducción del 25 %. Para presión en la cubierta ver la nota 2. Todas las presiones y la torsión actúan simultáneamente para cada dirección de viento principal.

=== p114R1
**Figura 2.4-8 (cont.). Casos de carga de viento de diseño. Sistema principal resistente a la fuerza del viento – Parte 1. Para todo $h$**

Notas:

1. Los diagramas muestran la vista en planta del edificio.
2. Por razones de claridad no se muestran las presiones sobre la cubierta. Para los casos 3 y 4 la presión resultante sobre cualquier área de la cubierta definidas [sic] por las dos direcciones de viento principales de los casos 1 y 2 deberán ser el 100 % del mayor valor de las presiones de cubierta definidos para casos 1 y 2 respectivamente.
3. Por razones de claridad no se muestran las presiones sobre las paredes laterales para los casos 1 y 2 y no se necesita considerarlas en pisos con diafragmas rígidos continuos con las paredes.
4. Se aplicará $M_T$ sobre diafragmas rígidos. Se permitirá aplicar $M_T$ sobre pisos con diafragmas flexibles o semirrígidos o sin diafragmas usando un bloque de presión distribuida sobre todas las paredes que reciben presión de viento normal, aplicado [sic] la proporción especificada para cada pared en la Figura 2.4-1, o usando otro método racional.
