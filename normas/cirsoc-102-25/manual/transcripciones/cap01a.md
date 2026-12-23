=== p021R11
**Figura 1.1-1. Lineamientos del proceso para evaluar las cargas de viento**

{{IMG}}

*Descripción de la figura:* diagrama de flujo con el siguiente contenido.

**Capítulo 1 – Requisitos generales:** Se usan para establecer los parámetros básicos para la obtención de cargas de viento en SPRFV y C&R. Estos parámetros básicos son:

- Velocidad básica del viento, $V$, ver Figuras 1.5-1
- Factor de direccionalidad del viento, $K_d$, ver artículo 1.6
- Categoría de exposición, ver artículo 1.7
- Factor topográfico, $K_{zt}$, ver artículo 1.8
- Factor de efecto de ráfaga, ver artículo 1.9
- Clasificación de cerramiento, ver artículo 1.10
- Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11
- Factor de altitud, $K_e$, ver artículo 1.12

| Las cargas de viento sobre el SPRFV se pueden obtener mediante | Las cargas de viento sobre C&R se pueden obtener mediante |
|---|---|
| **Capítulo 2.** Procedimiento direccional:<br>Parte 1 – para edificios de todas las alturas<br>Parte 2 – para edificios con $h \le 10$ m | **Capítulo 5:**<br>Parte 1 – para edificios de baja altura<br>Parte 2 – para edificios con $h > 20$ m<br>Parte 3 – para edificios abiertos<br>Parte 4 – para accesorios, equipamientos y estructuras sobre techos de edificios<br>Parte 5 – para otros tipos de estructuras<br>Parte 6 – para edificios con $h \le 10$ m (simplificado) |
| **Capítulo 4.** Procedimiento direccional para accesorios de edificios (voladizos y parapetos) y otras estructuras | |
| **Capítulo 6.** Procedimiento del túnel de viento para cualquier edificio u otra estructura | **Capítulo 6.** Procedimiento del túnel de viento para cualquier edificio u otra estructura |

Nota: Al comienzo de cada Capítulo, se presentan lineamientos adicionales y notas al usuario de procedimientos más detallados paso a paso para la evaluación de las cargas de viento.

*Nota de transcripción:* el recuadro del Capítulo 1 tiene un último renglón que no se ve en la página porque quedó recortado, pero que está en el texto del PDF: «Presión dinámica, q o q, ver artículo 1.13».

=== p038C1
$$ W_T = C_F\,V_{50}^2\,W_{LF}\,I \tag{C 1.5-1} $$

=== p038R11
**Figura 1.5-1A. Velocidad básica del viento para edificios y otras estructuras de Categoría de Riesgo II**

{{IMG}}

*Descripción de la figura:* mapa de la República Argentina con curvas de igual velocidad básica, en m/s. Valores rotulados en las curvas: 44,1; 46,5; 49,0; 51,4; 53,9; 56,3; 58,8; 61,2; 63,7; 66,1; 68,6; 71,0; 73,5; 75,9; 78,4; 80,8. Lectura aproximada: el mínimo (44,1) está en el noroeste (zona de Salta y Jujuy); los valores crecen hacia el sur y el este, y el máximo (80,8) está en la costa patagónica central (zona de Comodoro Rivadavia). Valores zonales rotulados fuera de las curvas: 55,1 en el noreste (Misiones) y 73,5 en Tierra del Fuego. Para las ciudades principales, usar los valores de la Figura 1.5-1D.

Notas:

1. Los valores se refieren a velocidad de ráfaga de 3 segundos en m/s a 10 m sobre el terreno para Categoría de Exposición C.
2. Es aplicable la interpolación lineal entre contornos de velocidades del viento.
3. En islas, áreas costeras y fronteras terrestres fuera del último contorno, se debe usar este último contorno de velocidad del viento.
4. Los terrenos montañosos, quebradas, promontorios marinos y regiones especiales de viento se deben examinar para condiciones inusuales de viento.
5. Las velocidades del viento de este mapa tienen aproximadamente un 6,9 % de probabilidad de ser excedidas en 50 años. La probabilidad de excedencia anual es de 0,00143 y el período de retorno 700 años.

=== p039R11
**Figura 1.5-1B. Velocidad básica del viento para edificios y otras estructuras de Categoría de Riesgo III y IV**

{{IMG}}

*Descripción de la figura:* mapa de la República Argentina con curvas de igual velocidad básica, en m/s. Valores rotulados en las curvas: 47,3; 49,9; 52,5; 55,2; 57,8; 60,4; 63,0; 65,7; 68,3; 70,9; 73,5; 76,2; 78,8; 81,4; 84,1; 86,7. Lectura aproximada: el mínimo (47,3) está en el noroeste (zona de Salta y Jujuy); los valores crecen hacia el sur y el este, y el máximo (86,7) está en la costa patagónica central (zona de Comodoro Rivadavia). Valores zonales rotulados fuera de las curvas: 59,1 en el noreste (Misiones) y 78,8 en Tierra del Fuego. Para las ciudades principales, usar los valores de la Figura 1.5-1D.

Notas:

1. Los valores se refieren a velocidad de ráfaga de 3 segundos en m/s a 10 m sobre el terreno para Categoría de Exposición C.
2. Es aplicable la interpolación lineal entre contornos de velocidades del viento.
3. En islas, áreas costeras y fronteras terrestres fuera del último contorno, se debe usar este último contorno de velocidad del viento.
4. Los terrenos montañosos, quebradas, promontorios marinos y regiones especiales de viento se deben examinar para condiciones inusuales de viento.
5. Las velocidades del viento de este mapa tienen aproximadamente un 2,9 % de probabilidad de ser excedidas en 50 años y un 5,7 % en 100 años. La probabilidad de excedencia anual es de 0,00059 y el período de retorno 1.700 años.

=== p040R11
**Figura 1.5-1C. Velocidad básica del viento para edificios y otras estructuras de Categoría de Riesgo I**

{{IMG}}

*Descripción de la figura:* mapa de la República Argentina con curvas de igual velocidad básica, en m/s. Valores rotulados en las curvas: 41,1; 43,4; 45,7; 48,0; 50,3; 52,5; 54,8; 57,1; 59,4; 61,7; 64,0; 66,3; 68,5; 70,8; 73,1; 75,4. Lectura aproximada: el mínimo (41,1) está en el noroeste (zona de Salta y Jujuy); los valores crecen hacia el sur y el este, y el máximo (75,4) está en la costa patagónica central (zona de Comodoro Rivadavia). Valores zonales rotulados fuera de las curvas: 51,4 en el noreste (Misiones) y 68,5 en Tierra del Fuego. Para las ciudades principales, usar los valores de la Figura 1.5-1D.

Notas:

1. Los valores se refieren a velocidad de ráfaga de 3 segundos en m/s a 10 m sobre el terreno para Categoría de Exposición C.
2. Es aplicable la interpolación lineal entre contornos de velocidades del viento.
3. En islas, áreas costeras y fronteras terrestres fuera del último contorno, se debe usar este último contorno de velocidad del viento.
4. Los terrenos montañosos, quebradas, promontorios marinos y regiones especiales de viento se deben examinar para condiciones inusuales de viento.
5. Las velocidades del viento de este mapa tienen aproximadamente un 6,5 % de probabilidad de ser excedidas en 20 años y un 15,4 % en 50 años. La probabilidad de excedencia anual es de 0,00334 y el período de retorno 300 años.

=== p041R11
**Figura 1.5-1D. Velocidades básicas del viento en ciudades**

$V$ (m/s), según la categoría de riesgo:

| Ciudad | I | II | III y IV |
|---|---|---|---|
| Bahía Blanca | 62,8 | 67,4 | 72,2 |
| Bariloche | 52,5 | 56,3 | 60,4 |
| Buenos Aires | 51,4 | 55,1 | 59,1 |
| Catamarca | 49,1 | 52,7 | 56,5 |
| Comodoro Rivadavia | 77,1 | 82,7 | 88,7 |
| Córdoba | 51,4 | 55,1 | 59,1 |
| Corrientes | 52,5 | 56,3 | 60,4 |
| Formosa | 51,4 | 55,1 | 59,1 |
| La Plata | 52,5 | 56,3 | 60,4 |
| La Rioja | 50,3 | 53,9 | 57,8 |
| Mar del Plata | 58,3 | 62,5 | 67,0 |
| Mendoza | 44,6 | 47,8 | 51,2 |
| Neuquén | 54,8 | 58,8 | 63,0 |
| Paraná | 59,4 | 63,7 | 68,3 |
| Posadas | 51,4 | 55,1 | 59,1 |
| Rawson | 68,5 | 73,5 | 78,8 |
| Resistencia | 51,4 | 55,1 | 59,1 |
| Río Gallegos | 68,5 | 73,5 | 78,8 |
| Rosario | 57,1 | 61,2 | 65,7 |
| Salta | 40,0 | 42,9 | 46,0 |
| San Juan | 45,7 | 49,0 | 52,5 |
| San Luis | 51,4 | 55,1 | 59,1 |
| San Miguel de Tucumán | 45,7 | 49,0 | 52,5 |
| San Salvador de Jujuy | 38,8 | 41,6 | 44,7 |
| Santa Fe | 58,3 | 62,5 | 67,0 |
| Santa Rosa | 57,1 | 61,2 | 65,7 |
| Santiago del Estero | 49,1 | 52,7 | 56,5 |
| Ushuaia | 68,5 | 73,5 | 78,8 |
| Viedma | 68,5 | 73,5 | 78,8 |

=== p039C1
$$ V_T/V_{50} = [0{,}36 + 0{,}1 \ln(12T)] \tag{C 1.5-2} $$

=== p039C2
$$ W_T = C_F\,V_T^2 = C_F\,V_{50}^2\,W_{LF} \tag{C 1.5-3} $$

=== p039C3
$$ V_T/V_{50} = [0{,}36 + 0{,}1 \ln(12T)] = \sqrt{W_{LF}} \tag{C 1.5-4} $$

=== p039C4
$$ T = 0{,}00228\,e^{\left(10\sqrt{W_{LF}}\right)} \tag{C 1.5-5} $$

=== p039C11
$$ V_{design} = V_{709}/\sqrt{W_{LF}} \approx V_{700}/\sqrt{W_{LF}} $$

=== p039C5
$$ T = 0{,}00228\,e^{\left(10\,(V_{100}/V_{50})\sqrt{W_{LF}}\right)} \tag{C 1.5-6} $$

=== p041C11
$$ V_T = \sqrt{1{,}5\,(V_{50})^2\,I} \tag{C 1.5-6.1} $$

=== p041C2
$$ P_n = 1 - (1 - P_a)^n \tag{C 1.5-7} $$

=== p041C3
$$ P_n = 1 - e^{(-1/IRM)} \tag{C 1.5-8} $$

=== p043C1
**Figura C 1.5-1. Relación de velocidad máxima promediada sobre $t$ (s) a la velocidad media por hora**

{{IMG}}

*Descripción de la figura:* curva decreciente de $V_t/V_{3600}$ (1,00 a 1,80) en función de la duración de la ráfaga en segundos (escala logarítmica, 1 a 10000).

Valores leídos del gráfico (aproximados):

| $t$ (s) | 1 | 3 | 10 | 30 | 60 | 100 | 300 | 1000 | 3600 |
|---|---|---|---|---|---|---|---|---|---|
| $V_t/V_{3600}$ | 1,57 | 1,52 | 1,43 | 1,33 | 1,25 | 1,19 | 1,10 | 1,04 | 1,00 |

=== p045R11
**Tabla 1.6-1. Factor de direccionalidad de viento, $K_d$**

| Tipo de estructura | Factor de direccionalidad $K_d$ \* |
|---|---|
| Edificios: sistema principal resistente a la fuerza de viento | 0,85 |
| Edificios: componentes y revestimientos | 0,85 |
| Cubiertas abovedadas | 0,85 |
| Chimeneas, tanques y estructuras similares: cuadradas | 0,90 |
| Chimeneas, tanques y estructuras similares: hexagonales | 0,95 |
| Chimeneas, tanques y estructuras similares: redondas | 1,00 ⁽ᵅ⁾ |
| Chimeneas, tanques y estructuras similares: octagonales | 1,00 ⁽ᵅ⁾ |
| Carteles llenos | 0,85 |
| Carteles abiertos y estructura reticulada | 0,85 |
| Torres reticuladas: triangular, cuadrada, rectangular | 0,85 |
| Torres reticuladas: toda otra sección transversal | 0,95 |

\* El factor de direccionalidad $K_d$ se ha calibrado con las combinaciones de carga especificadas en el Apéndice B. Este factor se debe aplicar solo cuando se use conjuntamente con las combinaciones de carga especificadas en B.3 o en los respectivos reglamentos de aplicación.

⁽ᵅ⁾ Se permitirá el factor de direccionalidad $K_d = 0{,}95$ para redondos u octogonales. Estructuras con sistemas estructurales no asimétricos [sic].

=== p046C11
**Tabla C 1.7-1. Rango de $z_0$ por categoría de Exposición**

| Categoría de Exposición | Límite inferior de $z_0$ [m] | Valor típico de $z_0$ [m] | Límite superior de $z_0$ [m] | $z_0$ implícito en los valores de $K_z$ tabulados en Tabla 1.13-1 [m] |
|---|---|---|---|---|
| A | $0{,}7 \le z_0$ | 2 | — | (en blanco) |
| B | $0{,}15 \le z_0$ | 0,3 | $z_0 < 0{,}7$ | 0,3 |
| C | $0{,}01 \le z_0$ | 0,03 | $z_0 < 0{,}15$ | 0,03 |
| D | — | 0,005 | $z_0 < 0{,}01$ | 0,005 |

=== p046C12
**Tabla C 1.7-2. Clasificación de Davenport de rugosidad del terreno**

| Clase | $z_0$ [m] | Descripción del paisaje y del flujo de viento |
|---|---|---|
| 1 | 0,0002 | Mar (*sea*): Mar abierto o lago (independientemente del tamaño de olas), llanura de marea, llanura plana cubierta de nieve, desierto sin relieve, asfalto y hormigón con una distancia de alcance libre de varios kilómetros. |
| 2 | 0,005 | Suave (*smooth*): Superficie sin rasgos distintivos, sin ningún obstáculo notable con poca vegetación (p. ej., playas, hielo a la deriva sin grandes bordes, ciénagas en climas fríos, campo abierto en barbecho o cubierto de nieve). |
| 3 | 0,03 | Abierto (*open*): Campo llano con vegetación baja (p. ej., césped) y obstáculos aislados con separaciones de al menos 50 veces las alturas de los obstáculos (p. ej., tierra de pastoreo sin cortinas cortavientos, páramo, tundra, área de carreteo en aeropuertos). Hielo con crestas transversales al viento. |
| 4 | 0,10 | Más o menos abierto (*Roughly open*): Área natural o cultivada con cobertura vegetal o cultivos bajos, o campo moderadamente abierto con obstáculos ocasionales (p. ej., crestas bajas, edificios bajos aislados o árboles) a distancias horizontales relativas de al menos 20 veces la altura de los obstáculos. |

=== p047C11
**Tabla C 1.7-2 (Cont.). Clasificación de Davenport de rugosidad del terreno**

| Clase | $z_0$ [m] | Descripción del paisaje y del flujo de viento |
|---|---|---|
| 5 | 0,25 | Rugoso (*Rough*): Área natural o con cultivos altos o cultivos de varias alturas y obstáculos a distancias relativas de 12 a 15 veces la altura de los obstáculos para objetos porosos (p. ej., cortinas cortavientos) u 8 a 12 veces para objetos sólidos bajos (p. ej. edificios). |
| 6 | 0,5 | Muy rugoso (*Very rough*): Paisaje intensamente cultivado con muchos grupos de obstáculos más bien grandes (grandes granjas, parches de bosque) separados por espacios abiertos de alrededor de 8 veces la altura de los obstáculos. Vegetación mayor baja plantada densamente, como matorrales altos, huertos de frutales, bosques jóvenes. También, área moderadamente cubierta por edificios bajos interespaciados de 3 a 7 alturas de los edificios y sin árboles altos. |
| 7 | 1,0 | *Skimming*: Paisaje cubierto regularmente con obstáculos grandes de tamaño similar, con espacios abiertos del mismo orden de magnitud de la altura de los edificios (p. ej., bosques maduros regulares, áreas ocupadas densamente por edificios sin mucha variación de la altura de los edificios). |
| 8 | ≥ 2 | Caótico (*Chaotic*): Centro de ciudad con mezcla de edificios altos y bajos, o grandes bosques de altura irregular con muchos claros (se aconseja análisis en túnel de viento). |

=== p047C1
$$ z_0 = 0{,}5\,H_{ob}\,\frac{S_{ob}}{A_{ob}} \tag{C 1.7-1} $$

=== p048C11
$$ z_0 = 0{,}5 \times 6 \times \frac{100}{1000} = 0{,}3 \text{ m} $$

=== p050C11
**Figura C 1.7-1. Condiciones de rugosidad de la superficie a barlovento necesarias para la exposición B**

{{IMG}}

*Descripción de la figura:* perfil del terreno con el viento hacia el edificio de altura $h$; la rugosidad B debe extenderse a barlovento una distancia $d_1$ y, más allá, la rugosidad puede ser cualquiera. Para $h \le 10$ m, $d_1 \ge 450$ m. Para $h > 10$ m, $d_1 \ge 800$ m o $20h$ (lo que sea mayor).

=== p050C12
**Figura C 1.7-2. Condiciones de rugosidad de la superficie a barlovento necesarias para la exposición D**

{{IMG}}

*Descripción de la figura:* dos perfiles del terreno con el viento hacia el edificio de altura $h$. (a) La rugosidad D llega hasta el edificio: $d_1 \ge 1500$ m o $20h$ (lo que sea mayor). (b) Entre la rugosidad D y el edificio hay una franja de rugosidad B y/o C de longitud $d_2$: $d_1 \ge 1500$ m o $20h$ (lo que sea mayor) y $d_2 \le 180$ m o $20h$ (lo que sea mayor).

=== p051C11
**Figura C 1.7-3. Exposición B con parcelas abiertas a barlovento. Análisis sectorial**

{{IMG}}

*Descripción de la figura:* edificio en el centro de tres círculos de 150 m, 450 m y 800 m de radio, divididos en ocho sectores de 45° numerados del 1 al 8 en sentido horario desde el norte. En el sector 1 hay parcelas abiertas en cada uno de los anillos; a la derecha se repite ese sector para cada uno de los tres radios.

Notas:

1. Para cada dirección de viento seleccionada en la que se determinarán las cargas de viento, se determinará la exposición del edificio o estructura para los dos sectores a barlovento que se extienden 45° a cada lado de la dirección del viento seleccionada.
2. Considere parcelas abiertas de tamaños iguales o mayores que las áreas dadas en la Figura C 1.7-4 según la sección de Comentarios C 1.7.
3. Determine la proporción de parcelas abiertas en cualquier sector de 45° dentro de un radio de 150 metros, 450 metros o el mayor de 800 metros o 20 veces la altura de la estructura.
4. Si la proporción de parcelas abiertas dentro de cualquiera de los tres radios anteriores es inferior al 25 % del área del sector, se considera que el sector cumple con los requisitos de Exposición B. Cuando la proporción dentro de cualquiera de los tres radios anteriores excede el 25 % del área del sector, pero no es mayor al 50 %, los valores de $K_z$ se toman como el promedio de los valores de Exposición B y C dentro de una altura de 30 metros sobre el nivel del plano de referencia. Por encima de 30 metros, se seguirán aplicando los valores de exposición B. Cuando la proporción de parcelas abiertas dentro de cualquiera de los tres radios de la estructura supere el 50 %, los valores de $K_z$ se basarán en la exposición C.
5. Aplicar los requisitos de exposición del artículo 1.7.4 una vez que se determinan las exposiciones direccionales para cada sector. Consulte la sección de comentarios C 1.7.4.

=== p051C12
**Figura C 1.7-4. Área mínima de parcelas abiertas individuales que afecta la Calificación de la Exposición B**

{{IMG}}

*Descripción de la figura:* área mínima de parcela significativa en función de la distancia desde la estructura. Las parcelas de área mayor o igual a la mínima se consideran; las de área menor se pueden ignorar. La línea es poligonal.

Vértices leídos del gráfico (aproximados):

| Distancia desde la estructura (m) | 45 | 150 | 450 | 800 | 900 |
|---|---|---|---|---|---|
| Área de parcela abierta (m²) | 2000 | 2000 | 18200 | 37000 | 37000 |

=== p052C11
**Figura C 1.7-5(a). Exposición B: Área residencial suburbana con viviendas principalmente unifamiliares**

{{IMG}}

Estructuras bajas de menos de 10 metros de altura. En el centro de la fotografía hay sitios designados con exposición B que están rodeados por terrenos de exposición B en una distancia superior a 450 m en cualquier dirección del viento. Fotografía donada por el Sr. Marco Vanzini.

*Descripción de la figura:* vista aérea de un barrio de viviendas bajas con arbolado abundante.

=== p052C12
**Figura C 1.7-5(b). Exposición B: Área urbana con numerosas obstrucciones estrechamente espaciadas que tienen el tamaño de viviendas unifamiliares o más grandes**

{{IMG}}

Para todas las estructuras que se muestran, el terreno representativo de la rugosidad de la superficie de categoría B se extiende más de 20 veces la altura de la estructura u 800 m, lo que sea mayor, en dirección a barlovento.

*Descripción de la figura:* vista aérea de una ciudad de edificación baja y continua con algunos edificios altos aislados.

=== p053C11
**Figura C 1.7-6. Exposición C: Terreno abierto con obstrucciones dispersas que tienen alturas generalmente menores a 10 m**

{{IMG}}

En la fotografía para la mayoría de las direcciones de viento, todos los edificios con una altura media del techo generalmente de menos de 10 m están a menos de 460 m o 10 veces la altura de la estructura, la que sea mayor, desde un campo abierto, lo que impide el uso de exposición B.

*Descripción de la figura:* vista aérea de un grupo de galpones y hangares bajos rodeados de campo abierto, junto a una ruta.

=== p053C12
**Figura C 1.7-7. Exposición D: Edificios en la costa con viento que sopla sobre aguas abiertas a una distancia de al menos 1500 m**

{{IMG}}

Los edificios en primer plano se exponen a viento soplando desde aguas abiertas. Las costas en exposición D incluyen vías navegables interiores, los grandes lagos y las áreas costeras.

*Descripción de la figura:* edificios de oficinas altos frente a una costanera, vistos desde el agua.

=== p054C1
**Figura C 1.7-8. Determinación de cargas de viento desde diferentes direcciones**

{{IMG}}

*Descripción de la figura:* planta de un edificio rectangular con ejes x (este) e y (norte) y ocho sectores de 45°, numerados del 1 al 8 en sentido horario desde el norte. El sector 1 va del norte al noreste y el 2 del noreste al este.

=== p055R11
**Figura 1.8-1. Factor topográfico, $K_{zt}$**

{{IMG}}

*Descripción de la figura:* perfiles de un acantilado o escarpa y de una loma (bidimensional) o colina axialsimétrica (tridimensional). $H$ es la altura total; $L_h$, la distancia horizontal a barlovento desde la cresta hasta el punto situado a $H/2$; $x$ se mide desde la cresta hacia barlovento o sotavento, y $z$, desde el terreno local. Sobre la cresta se dibuja el aumento de velocidad respecto del perfil $V(z)$.

**Multiplicadores topográficos. Multiplicador $K_1$**

| $H/L_h$ | Loma bidim. | Escarpa bidim. | Colina tridim. axialsim. |
|---|---|---|---|
| 0,20 | 0,29 | 0,17 | 0,21 |
| 0,25 | 0,36 | 0,21 | 0,26 |
| 0,30 | 0,43 | 0,26 | 0,32 |
| 0,35 | 0,51 | 0,30 | 0,37 |
| 0,40 | 0,58 | 0,34 | 0,42 |
| 0,45 | 0,65 | 0,38 | 0,47 |
| 0,50 | 0,72 | 0,43 | 0,53 |

**Multiplicadores topográficos. Multiplicador $K_2$**

| $x/L_h$ | Escarpa bidim. | Todos los otros casos |
|---|---|---|
| 0,00 | 1,00 | 1,00 |
| 0,50 | 0,88 | 0,67 |
| 1,00 | 0,75 | 0,33 |
| 1,50 | 0,63 | 0,00 |
| 2,00 | 0,50 | 0,00 |
| 2,50 | 0,38 | 0,00 |
| 3,00 | 0,25 | 0,00 |
| 3,50 | 0,13 | 0,00 |
| 4,00 | 0,00 | 0,00 |

**Multiplicadores topográficos. Multiplicador $K_3$**

| $z/L_h$ | Loma bidim. | Escarpa bidim. | Colina tridim. axialsim. |
|---|---|---|---|
| 0,00 | 1,00 | 1,00 | 1,00 |
| 0,10 | 0,74 | 0,78 | 0,67 |
| 0,20 | 0,55 | 0,61 | 0,45 |
| 0,30 | 0,41 | 0,47 | 0,30 |
| 0,40 | 0,30 | 0,37 | 0,20 |
| 0,50 | 0,22 | 0,29 | 0,14 |
| 0,60 | 0,17 | 0,22 | 0,09 |
| 0,70 | 0,12 | 0,17 | 0,06 |
| 0,80 | 0,09 | 0,14 | 0,04 |
| 0,90 | 0,07 | 0,11 | 0,03 |
| 1,00 | 0,05 | 0,08 | 0,02 |
| 1,50 | 0,01 | 0,02 | 0,00 |
| 2,00 | 0,00 | 0,00 | 0,00 |

=== p056R11
**Figura 1.8-1 (Cont.). Factor topográfico, $K_{zt}$**

Notas:

1. Para valores de $H/L_h$, $x/L_h$ y $z/L_h$ distintos a los indicados, se permite la interpolación lineal.
2. Para $H/L_h > 0{,}5$, suponer que $H/L_h = 0{,}5$ para la evaluación de $K_1$, y sustituir $L_h$ por $2H$ para la evaluación de $K_2$ y $K_3$.
3. Los multiplicadores se basan en la suposición de que el viento se aproxima a la colina o escarpa en la dirección de máxima pendiente.
4. Los multiplicadores deben ser usados para cualquier exposición.

Notación:

- $H$: altura de la colina o escarpa referida al terreno ubicado a barlovento, en m.
- $L_h$: distancia hacia barlovento, desde la cresta hasta el punto en que la diferencia de elevación del terreno es la mitad de la altura de la colina o escarpa, en m.
- $K_1$: factor que tiene en cuenta las características topográficas y el efecto de máximo aumento de velocidad.
- $K_2$: factor que tiene en cuenta la reducción en el aumento de velocidad, con la distancia desde la cresta, a barlovento o sotavento.
- $K_3$: factor que tiene en cuenta la reducción en el aumento de velocidad con la altura sobre el terreno local.
- $x$: distancia (a barlovento o a sotavento) desde la cresta hasta el lugar del edificio, en m.
- $z$: altura sobre el nivel del terreno local, en m.
- $\mu$: factor de atenuación horizontal.
- $\gamma$: factor de atenuación en altura.

Expresiones ($K_1$ se obtiene de la tabla inferior):

$$ K_{zt} = (1 + K_1 K_2 K_3)^2 $$

$$ K_2 = \left(1 - \frac{|x|}{\mu L_h}\right) $$

$$ K_3 = e^{-\gamma z/L_h} $$

**Parámetros para aumento de la velocidad sobre colinas y escarpas**

| Forma de la colina | $K_1/(H/L_h)$, exposición B | $K_1/(H/L_h)$, exposición C | $K_1/(H/L_h)$, exposición D | $\gamma$ | $\mu$ a barlovento de la cresta | $\mu$ a sotavento de la cresta |
|---|---|---|---|---|---|---|
| Lomas bidimensionales (o valles con $H$ negativa en $K_1/(H/L_h)$) | 1,30 | 1,45 | 1,55 | 3 | 1,5 | 1,5 |
| Escarpas bidimensionales | 0,75 | 0,85 | 0,95 | 2,5 | 1,5 | 4 |
| Colina tridimensional axialsimétrica | 0,95 | 1,05 | 1,15 | 4 | 1,5 | 1,5 |

=== p056R12
$$ K_{zt} = (1 + K_1 K_2 K_3)^2 \tag{1.8-1} $$
