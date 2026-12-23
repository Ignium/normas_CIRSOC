=== p117R11
**Tabla 4.1-1. Pasos para calcular las cargas de viento sobre SPRFV de equipamientos sobre superficies de cubiertas y otras estructuras**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad de viento $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de efecto de ráfaga, $G$, ver artículo 1.9.<br>• Factor de altitud del terreno, $K_e$, ver artículo 1.12. |
| 4 | Obtener el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica, $q_z$ o $q_h$, ver expresión (1.13-1). |

=== p118R11
**Tabla 4.1-1 (Cont.). Pasos para calcular las cargas de viento sobre SPRFV de equipamientos sobre superficies de cubiertas y otras estructuras**

| Paso | Descripción |
|---|---|
| 6 | Obtener el coeficiente de fuerza, $C_f$, o de presión (GC):<br>• carteles libres llenos o paredes libres llenas, Figura 4.4-1,<br>• chimeneas, tanques, equipamiento sobre azoteas, Figura 4.5-1,<br>• carteles abiertos, entramados, Figura 4.5-2,<br>• torres reticuladas, Figura 4.5-3,<br>• coeficiente combinado para equipos en cubierta, $(GC_r)$, ver artículo 4.5.1,<br>• coeficiente para paneles solares en cubierta, $(GC_{rn})$, ver artículo 4.5.3 y 4.5.4 o<br>• coeficiente para paneles solares en el terreno, $(GC_{gn})$ y $(GC_{gm})$, ver artículo 4.5.5. |
| 7 | Calcular la fuerza de viento, $F$:<br>• expresión (4.4-1) para carteles y paredes,<br>• expresión (4.5-2) y expresión (4.5-3) para estructuras y equipamiento sobre cubiertas,<br>• expresión (4.5-1) para otras estructuras, (4.5-8) para paneles solares en el terreno. |

=== p118R12
**Tabla 4.1-2. Pasos para calcular las cargas de viento sobre SPRFV de recipientes cilíndricos circulares verticales, silos y tanques**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad de viento $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de efecto de ráfaga, $G$, ver artículo 1.9.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11.<br>• Factor de altitud del terreno, $K_e$, ver artículo 1.12. |
| 4 | Obtener el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica, $q_h$, ver expresión (1.13-1). |
| 6 | Obtener el coeficiente de fuerza en paredes, ver artículos 4.5.2.1 y 4.5.2.4. |
| 7 | Obtener el coeficiente de presión externa $(GC_p)$ en cubiertas y superficies inferiores, si está elevado, ver artículos 4.5.2.2 y 4.5.2.3. |
| 8 | Calcular la fuerza de viento, $F$, o presión, $p$:<br>• expresión (4.5-1) para paredes,<br>• expresión (4.5-4) para cubiertas. |

=== p129C11
**Figura C 4.5-1. Ejemplo de edificio con planta irregular para uso con cargas de viento en paneles solares montados en el techo**

{{IMG}}

*Descripción de la figura:* planta de un edificio irregular de lados $W_L$ (mayor) y $W_S$ (menor) con las zonas de techo. La Zona 2 es una franja perimetral de ancho $2h$ y la Zona 3 está en las esquinas. No se requiere Zona 3 en los escalones de la planta de dimensión $\le h$, en las esquinas con ángulo interior $\ge 135°$ ni en las esquinas de reentrada.

- $h$ = altura del edificio, en m.
- $W_L$ = ancho de un edificio en su lado más largo, en m.
- $W_S$ = ancho de un edificio en su lado más corto, en m.

=== p135R1
$$ N_s = n L_c/V \tag{4.5-12} $$

=== p134R3
$$ GC_{gn} = [\pm(GC_{gn_{estático}}) \pm (GC_{gn_{dinámico}})] \tag{4.5-10} $$

=== p134R4
$$ GC_{gm} = [\pm(GC_{gm_{estático}}) \pm (GC_{gm_{dinámico}})] \tag{4.5-11} $$

=== p138C1
**Figura C 4.6-1. Presiones de viento de diseño en parapetos**

{{IMG}}

*Descripción de la figura:* arriba, «Metodología utilizada para calcular presiones de parapeto exterior (SPRFV y Componentes y revestimientos)»: sección de un edificio con parapetos a barlovento (+) y a sotavento (-). El parapeto a barlovento recibe la presión positiva sobre la pared en el frente y la presión negativa sobre el techo en el contrafrente; el parapeto a sotavento, la presión positiva sobre la pared en el frente y la presión negativa sobre la pared en el contrafrente. Abajo, «Presión exterior e inferior [sic] sobre el parapeto (únicamente Componentes y revestimientos)»: sección de un parapeto con la presión exterior en ambas caras y la presión interior (+/-).

=== p139R1
**Figura 4.4-1. Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Paredes libres llenas y carteles libres llenos**

{{IMG}}

*Descripción de la figura:* elevación y secciones de un cartel lleno o pared libre de ancho $B$, alto $s$ y altura total $h$. Si $s/h < 1$, la fuerza $F$ actúa a $s/2$; si $s/h = 1$, a $0{,}05h$ por encima del centro. Vistas en planta: en el caso A, $F$ actúa en el centro con viento normal; en el caso B, a $e = 0{,}2B$ del centro hacia el borde de barlovento; en el caso C, con viento oblicuo, hay una fuerza por cada región de ancho $s$ desde el borde de barlovento y otra en el resto.

Notación:

- $B$ = dimensión horizontal del cartel, en m.
- $e$ = excentricidad de la fuerza, en m.
- $F$ = fuerza de viento de diseño para otras estructuras, en N.
- $h$ = altura del cartel, en m.
- $L_r$ = dimensión horizontal de la esquina de retorno, en m.
- $R_{min} = t / \min(B \text{ y } s)$
- $R_{max} = t / \max(B \text{ y } s)$
- $s$ = dimensión vertical del cartel, en m.
- $t$ = espesor del cartel, en m.
- $\varepsilon$ = relación entre el área sólida y el área bruta.

**Coeficientes de fuerza $C_f$, caso A y caso B**

Columnas: relación de aspecto, $B/s$.

| Relación de espacio libre, $s/h$ | ≤ 0,05 | 0,1 | 0,2 | 0,5 | 1 | 2 | 4 | 5 | 10 | 20 | 30 | ≥ 45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,80 | 1,70 | 1,65 | 1,55 | 1,45 | 1,40 | 1,35 | 1,35 | 1,30 | 1,30 | 1,30 | 1,30 |
| 0,9 | 1,85 | 1,75 | 1,70 | 1,60 | 1,55 | 1,50 | 1,45 | 1,45 | 1,40 | 1,40 | 1,40 | 1,40 |
| 0,7 | 1,90 | 1,85 | 1,75 | 1,70 | 1,65 | 1,60 | 1,60 | 1,55 | 1,55 | 1,55 | 1,55 | 1,55 |
| 0,5 | 1,95 | 1,85 | 1,80 | 1,75 | 1,75 | 1,70 | 1,70 | 1,70 | 1,70 | 1,70 | 1,70 | 1,75 |
| 0,3 | 1,95 | 1,90 | 1,85 | 1,80 | 1,80 | 1,80 | 1,80 | 1,80 | 1,80 | 1,85 | 1,85 | 1,85 |
| 0,2 | 1,95 | 1,90 | 1,85 | 1,80 | 1,80 | 1,80 | 1,80 | 1,80 | 1,85 | 1,90 | 1,90 | 1,95 |
| ≤ 0,16 | 1,95 | 1,90 | 1,85 | 1,85 | 1,80 | 1,80 | 1,85 | 1,85 | 1,85 | 1,90 | 1,90 | 1,95 |

=== p140R1
**Figura 4.4-1 (continuación). Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Paredes libres llenas y carteles libres llenos**

{{IMG}}

*Descripción de la figura:* las dos tablas del caso C y la planta de una pared o cartel de longitud $B$ con una esquina de retorno de longitud $L_r$ en el extremo de barlovento; el viento llega en diagonal hacia esa esquina.

**Coeficientes de fuerza $C_f$, caso C**

Columnas: relación de aspecto, $B/s$.

| Región (distancia horizontal desde el borde de barlovento) | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 0 a $s$ | 2,25 | 2,60 | 2,90 | 3,10\* | 3,30\* | 3,40\* | 3,55\* | 3,65\* | 3,75\* |
| $s$ a $2s$ | 1,50 | 1,70 | 1,90 | 2,00 | 2,15 | 2,25 | 2,30 | 2,35 | 2,45 |
| $2s$ a $3s$ | — | 1,15 | 1,30 | 1,45 | 1,55 | 1,65 | 1,70 | 1,75 | 1,85 |
| $3s$ a $10s$ | — | — | 1,10 | 1,05 | 1,05 | 1,05 | 1,05 | 1,00 | 0,95 |

| Región (distancia horizontal desde el borde de barlovento) | $B/s$ = 13 | $B/s$ ≥ 45 |
|---|---|---|
| 0 a $s$ | 4,00\* | 4,30\* |
| $s$ a $2s$ | 2,60 | 2,55 |
| $2s$ a $3s$ | 2,00 | 1,95 |
| $3s$ a $4s$ | 1,50 | 1,85 |
| $4s$ a $5s$ | 1,35 | 1,85 |
| $5s$ a $10s$ | 0,90 | 1,10 |
| > $10s$ | 0,55 | 0,55 |

\* Los valores se multiplicarán por el siguiente factor de reducción cuando exista una esquina de retorno ($L_r$ es la longitud del retorno, en el extremo de barlovento):

| $L_r/s$ | Factor de reducción |
|---|---|
| 0,3 | 0,9 |
| 1 | 0,75 |
| ≥ 2 | 0,6 |

Notas:

El término "carteles" en estas notas también se aplica a las paredes libres.

1. Los carteles con aberturas que comprendan menos del 30 % del área bruta se clasifican como carteles llenos. Se permitirá multiplicar por el factor de reducción $(1 - (1 - \varepsilon)^{1{,}5})$ a los coeficientes de fuerza para carteles llenos con aberturas.
2. Para considerar ambas direcciones del viento, normal y oblicua, se deben tener en cuenta los siguientes casos:

   Para $s/h < 1$ (cartel separado del suelo):

   - Caso A: La fuerza resultante actúa perpendicular a la cara del cartel en el centro geométrico.
   - Caso B: La fuerza resultante actúa perpendicular a la cara del cartel a una distancia desde el centro geométrico hacia el borde de barlovento igual a 0,2 veces el ancho promedio del cartel.
     - Para carteles de doble cara con todos los lados cerrados y $R_{max} \le 0{,}4$, se permite usar excentricidad de fuerza, $e = (0{,}2 - 0{,}25R_{max})B$.
     - Para carteles de dos caras con todos los lados cerrados y $R_{min} \le 0{,}75$, se permite multiplicar los valores de $C_f$ tabulados en los casos A y B por el factor de reducción, $(1 - 0{,}133R_{min})$.
     - Para $B/s \ge 2$, también se debe considerar el caso C;
   - Caso C: Las fuerzas resultantes actúan de forma perpendicular a la cara del cartel en los centros geométricos de cada región.

   Para $s/h = 1$ (cartel o pared apoyando en forma continua en el suelo): Considerar los mismos casos anteriores, pero con la fuerza resultante actuando a una distancia igual a $0{,}05h$ por encima del centro geométrico.
3. Para el caso C donde $s/h > 0{,}8$, los coeficientes de fuerza se multiplicarán por el factor de reducción $(1{,}8 - s/h)$. Está permitido aplicar esta reducción con los especificados en la Nota 2.
4. Se permite la interpolación lineal para valores de $s/h$, $B/s$ y $L_r/s$ distintos de los mostrados.

=== p141R1
**Figura 4.5-1. Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Chimeneas, tanques y estructuras similares**

| Sección transversal | Tipo de superficie | $h/D$ = 1 | $h/D$ = 7 | $h/D$ = 25 |
|---|---|---|---|---|
| Cuadrada (viento normal a la cara) | Todas | 1,3 | 1,4 | 2,0 |
| Cuadrada (viento según la diagonal) | Todas | 1,0 | 1,1 | 1,5 |
| Hexagonal u octogonal | Todas | 1,0 | 1,2 | 1,4 |
| Circular, $D\sqrt{q_z} > 5{,}3$ | Moderadamente suave | 0,5 | 0,6 | 0,7 |
| Circular, $D\sqrt{q_z} > 5{,}3$ | Rugosa ($D'/D \cong 0{,}02$) | 0,7 | 0,8 | 0,9 |
| Circular, $D\sqrt{q_z} > 5{,}3$ | Muy rugosa ($D'/D \cong 0{,}08$) | 0,8 | 1,0 | 1,2 |
| Circular, $D\sqrt{q_z} \le 5{,}3$ | Todas | 0,7 | 0,8 | 1,2 |

Notación:

- $D$ = diámetro de la sección transversal circular y menor dimensión horizontal de las secciones transversales cuadradas, hexagonales u octogonales en elevación bajo consideración, en m.
- $D'$ = profundidad de los elementos que sobresalen, como nervaduras y ribetes, en m.
- $h$ = altura de la estructura, en m.
- $q_z$ = presión dinámica evaluada a la altura $z$ sobre el suelo, en N/m².

Notas:

1. La fuerza del viento de diseño se calculará en función del área de la estructura proyectada en un plano vertical normal a la dirección del viento. Se supondrá que la fuerza actúa paralelamente a la dirección del viento.
2. Se permite la interpolación lineal para valores $h/D$ distintos de los mostrados.

=== p142R1
**Figura 4.5-2. Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Estructuras abiertas. Carteles abiertos y estructuras reticuladas**

| $\varepsilon$ | Elementos de caras planas | Elementos circulares, $D\sqrt{q_z} \le 5{,}3$ | Elementos circulares, $D\sqrt{q_z} > 5{,}3$ |
|---|---|---|---|
| < 0,1 | 2 | 1,2 | 0,8 |
| 0,1 a 0,29 | 1,8 | 1,3 | 0,9 |
| 0,3 a 0,7 | 1,6 | 1,5 | 1,1 |

Notación:

- $\varepsilon$ = relación entre el área sólida y el área bruta.
- $D$ = diámetro de un miembro redondo típico, en m.
- $q_z$ = presión dinámica evaluada a la altura $z$ sobre el suelo, en N/m².

Notas:

1. Los carteles con aberturas que representen el 30 % o más del área bruta se clasifican como carteles abiertos.
2. El cálculo de las fuerzas del viento de diseño se basará en el área de todos los miembros expuestos y elementos proyectados en un plano normal a la dirección del viento. Se supondrá que las fuerzas actúan paralelamente a la dirección del viento.
3. El área $A_f$ consistente con estos coeficientes de fuerza es el área sólida proyectada normal a la dirección del viento.

=== p143R1
**Figura 4.5-3. Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Estructuras abiertas. Torres reticuladas**

| Sección transversal de la torre | $C_f$ |
|---|---|
| Cuadrado | $4{,}0\,\varepsilon^2 - 5{,}9\,\varepsilon + 4{,}0$ |
| Triángulo | $3{,}4\,\varepsilon^2 - 4{,}7\,\varepsilon + 3{,}4$ |

Notación:

- $\varepsilon$: relación entre el área sólida y el área bruta de una cara de la torre para el segmento en consideración.

Notas:

1. Para todas las direcciones del viento consideradas, el área $A_f$ consistente con los coeficientes de fuerza especificados será el área sólida de la cara de una torre proyectada en el plano de esa cara para el segmento de torre en consideración.
2. Los coeficientes de fuerza especificados son para torres con ángulos estructurales o elementos de lados planos similares.
3. Para torres que contienen miembros redondeados, es aceptable multiplicar los coeficientes de fuerza especificados por el siguiente factor al determinar las fuerzas del viento en dichos miembros:<br>$0{,}51\,\varepsilon^2 + 0{,}57$, pero no > 1,0
4. Las fuerzas del viento se aplicarán en las direcciones que den como resultado fuerzas y reacciones máximas en los miembros. Para torres con secciones transversales cuadradas, las fuerzas del viento se multiplicarán por el siguiente factor cuando el viento se dirija a lo largo de la diagonal de una torre:<br>$1 + 0{,}75\,\varepsilon$, pero no > 1,2
5. Las fuerzas del viento en los accesorios de la torre, como escaleras, conductos, luces, ascensores, etc., se calcularán utilizando los coeficientes de fuerza apropiados para estos elementos.
6. Se debe tener en cuenta el incremento de cargas debido a la adherencia de hielo. (Ver Reglamento CIRSOC 104).

=== p144R1
**Figura 4.5-4. Nomenclatura. Otras estructuras. $h \le 40$ m, $D \le 40$ m, $0{,}25 \le H/D < 4{,}0$. Silos, tanques y recipientes cilíndricos verticales cerrados – aislados**

{{IMG}}

*Descripción de la figura:* planta de un recipiente circular de diámetro $D$ con el ángulo $\alpha$ medido desde la dirección del viento, y dos vistas: apoyado en el suelo y elevado sobre el suelo con un espaciamiento $C \le H$. En ambas se marcan $h$, $H$ y $Z$.

Notación:

- $C$ = espaciamiento, en m.
- $D$ = diámetro de una estructura circular, en m.
- $h$ = altura media de la cubierta, en m.
- $H$ = altura del cilindro sólido, en m.
- $Z$ = altura al centroide del área proyectada de la estructura circular, en m.
- $\alpha$ = ángulo de la dirección del viento, en grados.

=== p145R1
**Figura 4.5-5. Coeficientes de presión externa, $C_p$. Otras estructuras. $h \le 40$ m, $D \le 40$ m y $0{,}25 \le H/D < 4$. Techos de silos, tanques y recipientes cilíndricos verticales**

{{IMG}}

*Descripción de la figura:* plantas y elevaciones con las dos zonas del techo separadas por una línea perpendicular al viento: Zona 1 a barlovento y Zona 2 a sotavento. En techos planos, cónicos con $\theta < 10°$ o abovedados, la Zona 1 tiene un largo $b$ medido desde el borde de barlovento. En techos cónicos con $10° < \theta < 30°$, la Zona 1 mide $0{,}6D$ y la Zona 2, $0{,}4D$.

Notación:

- $h$ = altura media de la cubierta, en m.
- $H$ = altura del cilindro sólido, en m.
- $D$ = diámetro de una estructura circular, en m.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

**Coeficientes de presión externa $C_p$**

| Zona | $C_p$ |
|---|---|
| Zona 1 | -0,8 |
| Zona 2 | -0,5 |

Notas:

Para techos con $\theta$ promedio menor a 10°, la dimensión, $b$, se determinará de la siguiente manera.

| $H/D$ | $b$ |
|---|---|
| 0,25 | $0{,}2D$ |
| 0,5 | $0{,}5D$ |
| ≥ 1,0 | $0{,}1h + 0{,}6D$ |

Se permite la interpolación lineal.

=== p146R1
**Figura 4.5-6. Coeficientes de fuerza de arrastre, $(C_f)$, y coeficientes de presión del techo, $C_p$. Otras estructuras. $h \le 40$ m, $D \le 40$ m, $0{,}25 \le H/D < 4$, espacios entre centros $\le 1{,}25D$. Silos, tanques y recipientes cilíndricos verticales cerrados – agrupados**

{{IMG}}

*Descripción de la figura:* plantas y elevaciones con las dos zonas del techo separadas por una línea perpendicular al viento: Zona 1 a barlovento y Zona 2 a sotavento. En techos planos, cónicos con $\theta < 10°$ o abovedados, cada zona mide $0{,}5D$. En techos cónicos con $10° < \theta < 30°$, la Zona 1 mide $0{,}6D$ y la Zona 2, $0{,}4D$.

Notación:

- $D$ = diámetro de una estructura circular, en m.
- $h$ = altura media del techo, en m.
- $H$ = la altura del cilindro sólido, en m.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

**Coeficiente de fuerza de arrastre $(C_f)$ en paredes proyectadas**

| $H/D$ | $C_f$ | Usar con |
|---|---|---|
| < 1 | 1,3 | $q_h$ |
| 2 | 1,1 | $q_h$ |
| 4 | 1,0 | $q_h$ |

**Coeficientes de presión del techo, $C_p$, para uso con $q_h$**

| Ángulo del techo | $H/D$ | Zona 1 | Zona 2 |
|---|---|---|---|
| $\theta < 10°$ | ≤ 0,5 | -0,9 | -0,5 |
| $\theta < 10°$ | ≥ 1,0 | -1,3 | -0,7 |
| $10° < \theta < 30°$ | ≤ 4,0 | -1,0 | -0,6 |

=== p147R1
**Figura 4.5-7. Cargas de viento de diseño. Otras estructuras. Todas las alturas. Edificios cerrados, parcialmente cerrados y parcialmente abiertos. Paneles solares en techos con $\theta \le 7°$**

{{IMG}}

*Descripción de la figura:* planta del techo con las zonas: Zona 3 en las esquinas ($2h \times 2h$), Zona 2 en el resto de una franja perimetral de ancho $2h$ y Zona 1 en el interior. Elevación con un panel de cuerda $L_p$ inclinado $\omega$ respecto del techo, a $h_1$ (borde inferior) y $h_2$ (borde superior), y el parapeto $h_{pt}$. Dos gráficos dan $(GC_{rn})_{nom}$ en función del área de viento normalizada $A_n$ (escala logarítmica). Una planta de conjuntos muestra los colectores expuestos ($\gamma_E = 1{,}5$): las filas de los bordes del conjunto y los extremos de cada fila en un largo $1{,}5L_p$; los demás no están expuestos ($\gamma_E = 1{,}0$). El ejemplo dibujado corresponde a $d_0 > 0{,}5h$, $d_1 > \max(4h_2;\ 1{,}25 \text{ m})$ y $d_2 < \max(4h_2;\ 1{,}25 \text{ m})$.

**Coeficiente de presión neta nominal, $(GC_{rn})_{nom}$**

Valores en los vértices de las rectas (lineales en el logaritmo de $A_n$). Los de $A_n$ = 500 y 5000 están rotulados en el gráfico; los de $A_n \le 1$ se leyeron de la escala (aproximados).

| $\omega$ | Zona | $A_n \le 1$ | $A_n = 500$ | $A_n = 5000$ |
|---|---|---|---|---|
| $0° \le \omega \le 5°$ | 1 | 1,5 | 0,35 | 0,10 |
| $0° \le \omega \le 5°$ | 2 | 2,0 | 0,45 | 0,15 |
| $0° \le \omega \le 5°$ | 3 | 2,3 | 0,50 | 0,15 |
| $15° \le \omega \le 35°$ | 1 | 2,0 | 0,56 | 0,3 |
| $15° \le \omega \le 35°$ | 2 | 2,9 | 0,65 | 0,4 |
| $15° \le \omega \le 35°$ | 3 | 3,5 | 0,80 | 0,5 |

=== p148R1
**Figura 4.5-7 (continuación). Cargas de viento de diseño. Otras estructuras. Todas las alturas. Edificios cerrados, parcialmente cerrados y parcialmente abiertos. Paneles solares en techos con $\theta \le 7°$**

Notación:

- $A$ = área de viento efectiva, en m².
- $A_n$ = área de viento normalizada, adimensional.
- $d_0$ = para un conjunto de paneles solares en el techo, distancia horizontal ortogonal entre el borde del conjunto y el borde del edificio.
- $d_1$ = para un conjunto de paneles solares en el techo, distancia horizontal ortogonal entre bordes de conjuntos adyacentes, ignorando cualquier equipo de azotea, en m.
- $d_2$ = para paneles solares de un mismo conjunto en el techo, distancia horizontal desde el borde de un panel hasta el borde más cercano en la siguiente fila, en m.
- $h$ = altura media del techo de un edificio, excepto cuando el ángulo del techo $\theta$ sea menor o igual a 10°, en cuyo caso será la altura del alero, en m.
- $h_1$ = altura de la brecha entre los paneles y la superficie del techo, en m.
- $h_2$ = altura de un panel solar sobre el techo en el borde superior del panel, en m.
- $h_{pt}$ = altura media del parapeto sobre la superficie del techo adyacente, para usar con la ecuación 4.5-4 [sic], en m.
- $L_p$ = longitud de la cuerda del panel.
- $W_L$ = ancho de un edificio en su lado más largo, en m.
- $W_S$ = ancho de un edificio en su lado más corto, en m.
- $\gamma_E$ = factor de mayoración de borde.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.
- $\omega$ = ángulo que forma el panel solar con la superficie del techo en grados.

Notas:

1. $(GC_{rn})$ actúa hacia (+) y alejándose (-) de la superficie superior de los paneles.
2. Se permite la interpolación lineal para $\omega$ entre 5° y 15°.
3. $A_n = A \cdot (1000 / [\max(L_b;\ 4{,}5 \text{ m})^2])$, donde $A$ es el área de viento efectiva del elemento estructural del panel solar que se está considerando, y $L_b$ es el mínimo entre $0{,}4(hW_L)^{0{,}5}$ ó $h$ ó $W_s$, en m.

*Nota de transcripción:* $h_{pt}$ interviene en el factor $\gamma_p$ de la expresión (4.5-6), no en la (4.5-4).

=== p149R1
**Figura 4.5-8. Factor de ecualización de presión del panel solar, $\gamma_a$. Otras estructuras. Todas las alturas. Edificios cerrados, parcialmente cerrados y parcialmente abiertos. Paneles solares paralelos a la superficie del techo en edificios de todas las alturas e inclinaciones de techo**

{{IMG}}

*Descripción de la figura:* $\gamma_a$ en función del área de viento efectiva $A$ (m², escala logarítmica, 0,1 a 100).

Vértices leídos del gráfico (aproximados), con variación lineal en el logaritmo de $A$ entre ellos:

| $A$ (m²) | 0,1 a 1 | 10 a 100 |
|---|---|---|
| $\gamma_a$ | 0,8 | 0,4 |

=== p150R1
**Figura 4.5-9. Parámetros para la aplicación de los requisitos. Otras estructuras. Sistema de paneles solares de inclinación fija montados en el terreno**

{{IMG}}

*Descripción de la figura:* planta de un conjunto de filas de paneles con las zonas: la Zona 2 ocupa las tres filas de cada extremo en sentido transversal y un ancho $d_p$ en los extremos de las filas; la Zona 1 es el interior. Si las filas están desfasadas, el ancho de la Zona 2 depende de $d_s$. Se marcan $W_g$ (ancho del conjunto), $S$ (separación entre filas), $S_T$ (espacio libre transversal), $S_L$ (espacio libre longitudinal) y $S_p$ (espacio entre paneles). La elevación muestra la cuerda $L_c$, la inclinación $\omega$, la altura $h$ y las acciones $\pm(GC_{gn})$, $\pm F_n$ y $\pm(GC_{gn})$ [sic], $\pm M_c$.

Notas:

- $d_p$ = distancia horizontal del borde de la Zona 1 al extremo de la fila, en metros; $d_p = 4L_c$ o 9 m, el valor que resulte menor.
- $d_s$ = distancia horizontal entre extremos desfasados de filas contiguas, en m.

1. Cuando un área abierta con fines de acceso y/o de paso libre supere una distancia igual a $0{,}25L_c$ en la dirección longitudinal, o a $2S$ en la dirección transversal, se formará una nueva Zona 2 en el lugar donde se encuentran los conjuntos.
2. Cuando $d_s > 1{,}5L_c$, el ancho de la Zona 2 se incrementará hasta $d_s$ en la dirección longitudinal.
3. El ancho de la Zona 2 será siempre de tres hileras en sentido transversal.

=== p151R1
**Figura 4.5-10. Cargas de viento de diseño: coeficientes estáticos de carga de viento. Otras estructuras. Sistema de paneles solares de inclinación fija montados en el terreno**

{{IMG}}

*Descripción de la figura:* cuatro gráficos de los coeficientes estáticos (con signo ±) en función del área efectiva de viento $A$ (m², escala logarítmica, 0,1 a 1000), para las zonas 1 y 2.

Valores en los vértices de las rectas (lineales en el logaritmo de $A$ entre 1 y 500 m²). Los marcados con ⁽ᵃ⁾ se leyeron de la escala (aproximados); los demás están rotulados en el gráfico.

**Coeficientes de Presión Neta Estática para las zonas 1 y 2, $\pm(GC_{gn_{estático}})$**

| $\omega$ | Zona | $A \le 1$ m² | $A \ge 500$ m² |
|---|---|---|---|
| $0° < \omega \le 5°$ | 1 | 1,5 | 0,8 |
| $0° < \omega \le 5°$ | 2 | 2,5 | 1,5 |
| $15° \le \omega \le 60°$ | 1 | 3,0 ⁽ᵃ⁾ | 1,0 ⁽ᵃ⁾ |
| $15° \le \omega \le 60°$ | 2 | 5,0 ⁽ᵃ⁾ | 1,5 |

**Coeficientes de Momento Estático para las zonas 1 y 2, $\pm(GC_{gm_{estático}})$**

| $\omega$ | Zona | $A \le 1$ m² | $A \ge 500$ m² |
|---|---|---|---|
| $0° < \omega \le 5°$ | 1 | 0,20 ⁽ᵃ⁾ | 0,10 ⁽ᵃ⁾ |
| $0° < \omega \le 5°$ | 2 | 0,30 ⁽ᵃ⁾ | 0,20 ⁽ᵃ⁾ |
| $15° \le \omega \le 60°$ | 1 | 0,45 | 0,15 |
| $15° \le \omega \le 60°$ | 2 | 0,70 ⁽ᵃ⁾ | 0,20 ⁽ᵃ⁾ |

Notas:

1. Se permitirá la interpolación lineal para los valores de $\omega$ comprendidos entre 5° y 15°.
2. $(GC_{gn})$ representa las presiones netas (aporte de las superficies superior e inferior de los paneles solares); los signos más y menos corresponden a las fuerzas que actúan hacia y desde los paneles, respectivamente; cada elemento estructural se diseñará para soportar los máximos esfuerzos producidos por estos dos casos de carga.
3. $(GC_{gm})$ representa los momentos con respecto al centro del plano de los paneles (aporte de las superficies superior e inferior de los paneles solares) que comprende la longitud de la cuerda del panel $(L_c)$; los coeficientes positivos indican los momentos que actúan en el sentido contrario al de las agujas del reloj (ver la Figura 4.5-9), mientras que los coeficientes negativos indican los momentos que actúan en el sentido de las agujas del reloj; cada elemento estructural se diseñará para soportar los máximos esfuerzos producidos por estos dos casos de carga.

=== p152R1
**Figura 4.5-11. Cargas de viento de diseño: coeficientes dinámicos de carga de viento. Otras estructuras. Sistema de paneles solares de inclinación fija montados en el terreno**

{{IMG}}

*Descripción de la figura:* ocho gráficos de los coeficientes dinámicos (con signo ±) en función de la frecuencia reducida $N_s$ (0 a 0,8), para las zonas 1 y 2 y un amortiguamiento $\beta$ = 1 %.

Valores en los vértices de las poligonales (lineales en $N_s$). Los marcados con ⁽ᵃ⁾ se leyeron de la escala (aproximados); los demás están rotulados en el gráfico. En $0° < \omega < 15°$ no hay vértice en $N_s = 0{,}3$.

**Coeficientes de Presión Neta Dinámica para las zonas 1 y 2, $\pm(GC_{gn_{dinámico}})$**

| Área | $\omega$ | Zona | $N_s \le 0{,}2$ | $N_s = 0{,}3$ | $N_s \ge 0{,}7$ |
|---|---|---|---|---|---|
| $A \le A_1$ | $0° < \omega < 15°$ | 1 | 1,2 | — | 0,36 |
| $A \le A_1$ | $0° < \omega < 15°$ | 2 | 2,2 | — | 0,80 |
| $A \le A_1$ | $15° \le \omega \le 60°$ | 1 | 2,4 | 1,2 | 0,40 |
| $A \le A_1$ | $15° \le \omega \le 60°$ | 2 | 4,2 | 1,6 | 0,40 |
| $A \ge A_2$ | $0° < \omega < 15°$ | 1 | 0,90 | — | 0,20 |
| $A \ge A_2$ | $0° < \omega < 15°$ | 2 | 1,2 | — | 0,30 |
| $A \ge A_2$ | $15° \le \omega \le 60°$ | 1 | 1,7 | 0,8 | 0,40 |
| $A \ge A_2$ | $15° \le \omega \le 60°$ | 2 | 3,4 | 1,2 | 0,40 |

**Coeficientes de Momento Dinámico para las zonas 1 y 2, $\pm(GC_{gm_{dinámico}})$**

| Área | $\omega$ | Zona | $N_s \le 0{,}2$ | $N_s = 0{,}3$ | $N_s \ge 0{,}7$ |
|---|---|---|---|---|---|
| $A \le A_1$ | $0° < \omega < 15°$ | 1 | 0,27 | — | 0,08 |
| $A \le A_1$ | $0° < \omega < 15°$ | 2 | 0,40 ⁽ᵃ⁾ | — | 0,17 |
| $A \le A_1$ | $15° \le \omega \le 60°$ | 1 | 0,40 ⁽ᵃ⁾ | 0,26 | 0,10 ⁽ᵃ⁾ |
| $A \le A_1$ | $15° \le \omega \le 60°$ | 2 | 0,75 | 0,40 | 0,18 |
| $A \ge A_2$ | $0° < \omega < 15°$ | 1 | 0,20 ⁽ᵃ⁾ | — | 0,05 ⁽ᵃ⁾ |
| $A \ge A_2$ | $0° < \omega < 15°$ | 2 | 0,26 | — | 0,10 ⁽ᵃ⁾ |
| $A \ge A_2$ | $15° \le \omega \le 60°$ | 1 | 0,34 | 0,18 | 0,08 |
| $A \ge A_2$ | $15° \le \omega \le 60°$ | 2 | 0,64 | 0,28 | 0,08 |

Notación:

- $A_1 = 4L_c^2$ o 50 m², el que resulte menor.
- $A_2 = 15L_c^2$ o 100 m², el que resulte menor.
- $\beta$ = relación de amortiguación (% del crítico) en el modo de interés.

Notas:

1. Los coeficientes dinámicos con una relación de amortiguamiento, $\beta$, distinta del 1 % (0,01), se calcularán multiplicando los coeficientes de esta figura, por $\sqrt{(0{,}01/\beta)}$, donde $\beta \le 0{,}05$.
2. Se permitirá la interpolación lineal para valores intermedios del área de viento efectiva, $A$.
