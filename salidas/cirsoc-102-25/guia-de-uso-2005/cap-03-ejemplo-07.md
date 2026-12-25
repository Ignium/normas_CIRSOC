# 3.7. Ejemplo 7. Edificio de un piso para comercio o industria, con cubierta a dos aguas

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 54–64.*

En este ejemplo, las presiones de viento de diseño se determinarán para un edificio de un piso de considerables dimensiones, destinado a comercio e industria. Los datos son:

Ubicación: Provincia de Tucumán.  
Terreno: Rural, plano.  
Dimensiones: 60 m x 75 m en planta.  
Altura de alero 6 m.  
Pendiente de la cubierta 1:3 (18º 26’).  
Configuración Estructural: Pórticos rígidos salvando la luz de 60 m.  
Separación entre pórticos: 7,5 m.  
Arriostramientos en dirección de los 75 m.  
Correas de paredes y cubierta: luz = 7,5 m.  
Separación entre correas de paredes: 2 m.  
Separación entre correas de cubierta: 1,5 m.  
Revestimientos: Dimensiones de paneles de cubierta: 0,6 m x 6 m. Separación entre fijadores de cubierta: 0,3 m entre ejes.  
Dimensiones de paneles en paredes: 0,6 m x 6 m.  
Separación entre fijadores en paredes: 0,3 m entre ejes.  
Aberturas distribuidas uniformemente.

![](figuras/fig-p054-1.jpg)

*Descripción de la figura:* edificio con cubierta a dos aguas de pendiente 1:3, de 60 m (30 m + 30 m) × 75 m en planta y 6 m de altura de alero. Pórticos cada 7,5 m, con correas de cubierta, correas de pared y arriostramientos. La cumbrera es paralela al lado de 75 m.

**Figura 3.14. Dimensiones y configuración estructural del edificio.**

**Exposición y clasificación del edificio**

El edificio se localiza en un terreno rural plano, correspondiéndole la categoría de exposición C. Su función es la actividad comercial-industrial, por lo cual no es factible que lo ocupen 300 personas al mismo tiempo. Se considera apropiada la categoría II (Tabla 1).

**Velocidad básica del viento**

La velocidad básica del viento se elige según el artículo 5.4. de este Reglamento. A la provincia de Tucumán le corresponde el valor V = 40 m/s.

**Presión dinámica**

Las presiones dinámicas se calculan con la expresión:

q_z = 0,613 K_z K_{zt} K_d V^2 I (N/m^2)

Para este ejemplo, K_z se obtiene de la Tabla 5. K_{zt} = 1 (no se presentan efectos topográficos). K_d = 0,85 se obtiene de la Tabla 6. Para categoría II es I = 1,0. Sustituyendo valores resulta:

q_z = 0,613 x 1,0 x 0,85 x 40^2 x 1,0 K_z = 834 K_z

En la Tabla siguiente se muestran los valores de K_z y las presiones dinámicas asociadas con las diferentes alturas. La altura media de la cubierta es igual a 11,0 m.

**Presiones dinámicas, N/m^2**

| Altura (m) | K_z | q_z (N/m^2) |
|---|---|---|
| 0-5 | 0,87 | 725 |
| Alero h_t = 6 | 0,90 | 750 |
| 9 | 0,98 | 817 |
| h = 11 | 1,02 | 850* |
| 12 | 1,04 | 867 |
| 15 | 1,09 | 909 |
| Cumbrera h_t = 16 | 1,10 | 917 |

**Nota:** q_h = 850 N/m^2

**Presiones de viento de diseño para el SPRFV**

Las expresiones para determinar las presiones y fuerzas de diseño para un edificio u otras estructuras se dan en el artículo 5.12.2. de este Reglamento. La expresión para el SPRFV en edificios de todas las alturas es:

p = q GC_p – q_i(GC_{pi})  
siendo:

q = q_z para pared a barlovento a la altura z sobre el terreno.  
q = q_h para pared a sotavento, paredes laterales y cubierta.

q_i = q_h para paredes a barlovento, paredes laterales, paredes a sotavento y cubiertas de edificios cerrados y para la evaluación de la presión interna negativa en edificios parcialmente cerrados.  
q_i = q_z para la evaluación de la presión interna positiva en edificios parcialmente cerrados, donde la altura z está definida como el nivel de la abertura más elevada del edificio que puede afectar la presión interna positiva. Para la evaluación de la presión interna positiva, q_i se puede calcular conservativamente a la altura h (q_i = q_h).  
G = 0,85, factor de efecto de ráfaga según el artículo 5.8.1.  
C_p valores obtenidos de la Figura 3.  
(GC_{pi}) valores obtenidos de la Tabla 7.

Hay dos procedimientos alternativos para determinar las presiones de viento para SPRFV en edificios de baja altura. Los coeficientes de presión que se muestran en la Figura 3 son aplicables a edificios de todas las alturas, en tanto que los presentados en la Figura 4 se refieren solamente a edificios de baja altura, en los cuales la altura media h es menor o igual a 20 m. En este ejemplo se usarán los coeficientes de la Figura 3, y en el Ejemplo 8 se ilustrará el procedimiento usando los coeficientes de la Figura 4.

En este ejemplo, cuando el viento es normal a la cumbrera, la cubierta a barlovento recibe presiones externas tanto positivas como negativas. Combinando estas presiones externas con las presiones internas positivas y negativas resultan cuatro casos de carga cuando el viento es normal a la cumbrera. Cuando el viento es paralelo a la cumbrera, las presiones internas positivas y negativas dan lugar a dos casos de carga.

**Valores C_p para paredes**

Los coeficientes de presión para la pared a barlovento y paredes laterales según la Figura 3, son 0,8 y (-0,7) respectivamente, para todas las relaciones L/B.

El coeficiente de presión para la pared a sotavento es una función de L/B. Para viento normal a la cumbrera, L/B = 60/75 = 0,8, siendo el coeficiente de presión (-0,5). Para el flujo paralelo a la cumbrera, L/B = 75/60 = 1,25, se puede interpolar el valor de C_p. Todos los valores del coeficiente C_p se resumen en la Tabla que sigue.

**Coeficiente de presión C_p para paredes**

| Superficie | Dirección del viento | Relación L/B | C_p |
|---|---|---|---|
| Pared a barlovento | Todas | Todas | 0,80 |
| Pared a sotavento | ⊥ a la cumbrera | 0,80 | -0,50 |
| Pared a sotavento | ∥ a la cumbrera | 1,25 | -0,45 (interpolación) |
| Paredes laterales | Todas | Todas | -0,70 |

Coeficientes de presión C_p para cubierta (Viento normal a la cumbrera)

Estos coeficientes para el SPRFV se obtienen de la Tabla continuación de la Figura 3. Para el ángulo 18º26’ de la cubierta, se usa interpolación lineal para determinar C_p. Para viento normal a la cumbrera, h/L = 11/60 = 0,18.

**Coeficientes de presión C_p para la cubierta (Viento normal a la cumbrera)**

| Superficie | 15º | 18º 26' | 20º |
|---|---|---|---|
| Cubierta a barlovento | -0,5 | -0,36 (interpolación) | -0,3 |
| Cubierta a barlovento | 0,0 | 0,14 (interpolación) | 0,2 |
| Cubierta a sotavento | -0,5 | -0,57 (interpolación) | -0,6 |

**Valores de GC_{pi} internos**

Los coeficientes de presión para edificios están contenidos en la Tabla 7 de este Reglamento. Las aberturas están distribuidas uniformemente en las paredes y en consecuencia GC_{pi} = ± 0,18.

**Presiones netas sobre el SPRFV**

p = q GC_p – q_i (GC_{pi})  
p = q(0,85)C_p – 850 (± 0,18)  
donde:  
q = q_z para pared a barlovento.  
q = q_h para pared a sotavento, paredes laterales y cubierta.  
q_i = q_h para paredes a barlovento, paredes laterales, paredes a sotavento y cubiertas de edificios cerrados y para la evaluación de la presión interna negativa en edificios parcialmente cerrados.  
q_i = q_z para la evaluación de la presión interna positiva en edificios parcialmente cerrados, donde la altura z está definida como el nivel de la abertura más elevada del edificio que puede afectar la presión interna positiva. Para la evaluación de la presión interna positiva, q_i se puede calcular conservativamente a la altura h (q_i = q_h).

Cálculo típico

Pared a barlovento, 0-5 m, viento normal a la cumbrera:  
p = 725 (0,85) (0,8) – 850 (± 0,18)  
p = 340 N/m^2 para presión interna positiva  
p = 646 N/m^2 para presión interna negativa

Las presiones netas para el SPRFV se incorporaron a las Tablas siguientes:

**Presiones sobre el SPRFV: Viento normal a la cumbrera**

| Superficie | z (m) | q (N/m^2) | C_p | Presión neta en N/m^2 con (+GC_{pi}) | Presión neta en N/m^2 con (-GC_{pi}) |
|---|---|---|---|---|---|
| Pared a barlovento | 0-5 | 725 | 0,8 | 340 | 646 |
| Pared a barlovento | 6 | 750 | 0,8 | 357 | 663 |
| Pared a sotavento | Todas | 850 | -0,5 | -514 | -208 |
| Paredes laterales | Todas | 850 | -0,7 | -659 | -353 |
| Cubierta a barlovento* | - | 850 | -0,36 | -413 | -107 |
| Cubierta a barlovento* | - | 850 | 0,14 | -52 | 254 |
| Cubierta a sotavento | - | 850 | -0,57 | -565 | -259 |

**Notas:** q_h = 850 N/m^2; G = 0,85; GC_{pi} = ± 0,18

(*) Dos casos de carga sobre la cubierta a barlovento y dos presiones internas dan un total de cuatro casos de carga (ver las Figuras 3.6. y 3.7 [sic: son las Figuras 3.15 y 3.16])

Coeficientes de presión C_p para cubierta (Viento paralelo a la cumbrera)

Para viento paralelo a la cumbrera h/L=11/75 = 0,147. Los valores de C_p para todos los valores de θ se obtienen de la Figura 3, y se presentan en la Tabla siguiente

**Coeficientes C_p para la cubierta (Viento paralelo a la cumbrera)**

| Superficie | h/L | Distancia desde el borde a barlovento | C_p |
|---|---|---|---|
| Cubierta | ≤ 0,5 | 0 a h | -0,9 |
| Cubierta | ≤ 0,5 | h a 2h | -0,5 |
| Cubierta | ≤ 0,5 | > 2h | -0,3 |

![](figuras/fig-p058-2.jpg)

**Figura 3.15. Presiones de diseño netas para el SPRFV para viento normal a la cumbrera con coeficiente negativo de presión externa a barlovento en cubierta.**

> **Nota de transcripción:** en la página impresa la imagen tapa este epígrafe; se tomó del texto del PDF.

*Descripción de la figura:* dos cortes por el lado de 60 m, con el viento desde la izquierda. En la pared a barlovento, el cambio de presión está a 5 m de altura.

| Superficie | Presión interna de + 153 N/m^2 | Presión interna de - 153 N/m^2 |
|---|---|---|
| Pared a barlovento, 0 a 5 m | 340 | 646 |
| Pared a barlovento, desde 5 m hasta el alero | 357 | 663 |
| Cubierta a barlovento | -413 | -107 |
| Cubierta a sotavento | -565 | -259 |
| Pared a sotavento | -514 | -208 |

![](figuras/fig-p059-1.jpg)

*Descripción de la figura:* dos cortes por el lado de 60 m, con el viento desde la izquierda. En la pared a barlovento, el cambio de presión está a 5 m de altura.

| Superficie | Presión interna de + 153 N/m^2 | Presión interna de - 153 N/m^2 |
|---|---|---|
| Pared a barlovento, 0 a 5 m | 340 | 646 |
| Pared a barlovento, desde 5 m hasta el alero | 357 | 663 |
| Cubierta a barlovento | -52 | 254 |
| Cubierta a sotavento | -565 | -259 |
| Pared a sotavento | -514 | -208 |

**Figura 3.16. Presiones de diseño netas para el SPRFV para viento normal a la cumbrera con coeficiente positivo de presión externa a barlovento en cubierta.**

**Presiones sobre el SPRFV: Viento paralelo a la cumbrera**

| Superficie | z (m) | q (N/m^2) | C_p | Presiones netas (N/m^2) con +GC_{pi} | Presiones netas (N/m^2) con -GC_{pi} |
|---|---|---|---|---|---|
| Pared a barlovento | 0-5 | 725 | 0,8 | 340 | 646 |
| Pared a barlovento | 6 | 750 | 0,8 | 357 | 663 |
| Pared a barlovento | 9 | 817 | 0,8 | 403 | 709 |
| Pared a barlovento | 12 | 867 | 0,8 | 437 | 743 |
| Pared a barlovento | 16 | 917 | 0,8 | 471 | 777 |
| Pared a sotavento | Todas | 850 | -0,45 | -478 | -172 |
| Paredes laterales | Todas | 850 | -0,7 | -659 | -353 |
| Cubierta | 0 a h* | 850 | -0,9 | -803 | -497 |
| Cubierta | h a 2h* | 850 | -0,5 | -514 | -208 |
| Cubierta | > 2h* | 850 | -0,3 | -370 | -64 |

**Notas:** q_h = 850 N/m^2; G = 0,85; GC_{pi} = ± 0,18; h = 11 m

(*) Distancia desde el borde a barlovento

![](figuras/fig-p060-2.jpg)

*Descripción de la figura:* corte longitudinal (75 m de largo y 16 m de altura) y corte transversal, con presión interna de + 153 N/m^2 y el viento desde la izquierda en el corte longitudinal.

- Pared a barlovento, hacia adentro: 340 N/m^2 (0 a 5 m), 357 (5 a 6 m), 403 (6 a 9 m), 437 (9 a 12 m) y 471 (12 a 16 m).
- Pared a sotavento: -478 N/m^2. Paredes laterales: -659 N/m^2.
- Cubierta, desde el borde a barlovento: -803 N/m^2 (primeros 11 m), -514 (11 m siguientes) y -370 (resto), iguales en los dos faldones.

a) Con presión interna positiva

![](figuras/fig-p061-1.jpg)

*Descripción de la figura:* corte longitudinal (75 m de largo y 16 m de altura) y corte transversal, con presión interna negativa y el viento desde la izquierda en el corte longitudinal.

- Pared a barlovento, hacia adentro: 646 N/m^2 (0 a 5 m), 663 (5 a 6 m), 709 (6 a 9 m), 743 (9 a 12 m) y 777 (12 a 16 m).
- Pared a sotavento: -172 N/m^2. Paredes laterales: -353 N/m^2.
- Cubierta, desde el borde a barlovento: -497 N/m^2 (primeros 11 m), -208 (11 m siguientes) y -64 (resto), iguales en los dos faldones.

b) Con presión interna negativa

**Figura 3.17. Presiones de viento netas de diseño para SPRFV con viento paralelo a la cumbrera.**

**Presiones de diseño para componentes y revestimientos (C&R)**

Las expresiones para la presiones de diseño en componentes y revestimientos están dadas en el artículo 5.12.4.1. de este Reglamento. La expresión para edificios con h ≤ 20 m es:

**p = q_h[(GC_p) – (GC_{pi})]**

siendo:

q_h = 850 N/m^2  
(GC_p) = valores que se obtienen de la Figura 5  
(GC_{pi}) = ± 0,18

**Presiones sobre componentes y revestimientos de paredes**

Los coeficientes de presión (GC_p) son función del área efectiva de viento. La definición de área efectiva de viento para un componente o panel de revestimiento corresponde a la longitud del tramo multiplicada por el ancho efectivo, que no debe ser menor que un tercio de la longitud del tramo. Sin embargo, para el caso de un fijador, es el área tributaria asociada con un fijador individual.

Correa de pared: A = 7,5 x 2 = 15 m^2

ó 7,5 (7,5/3) = 18,75 m^2 (valor a adoptar)

Panel: A = 2 x 0,6 = 1,20 m^2  
ó 2 ( 2/3 ) = 1,33 m^2 (valor a adoptar)

Fijador: A = 2 x 0,3 = 0,6 m^2

**Coeficientes para paredes (GC_p) de la Figura 5A**

| C & R | A (m^2) | (GC_p) externos, Zonas 4 y 5 | (GC_p) externos, Zona 4 | (GC_p) externos, Zona 5 |
|---|---|---|---|---|
| Correa de pared | 18,75 | 0,77 | -0,87 | -0,95 |
| Panel | 1,33 | 0,98 | -1,08 | -1,36 |
| Fijador | 0,6 | 1,00 | -1,10 | -1,40 |
| Otros ⁽*⁾ | ≤ 1,0 | 1,00 | -1,10 | -1,40 |
| Otros ⁽*⁾ | ≥ 50,0 | 0,70 | -0,80 | -0,80 |

**Nota:** ⁽*⁾ Otros C & R pueden ser puertas, ventanas, etc.

Cálculos típicos para las presiones de diseño de una correa de pared en la Zona 4:

Para presión negativa máxima  
p = 850[(-0,87) – (± 0,18)]  
p = - 893 N/m^2 con presión interna positiva (valor a adoptar)  
p = - 587 N/m^2 con presión interna negativa

Para presión positiva máxima  
p = 850[(0,77) – (± 0,18)]  
p = 502 N/m^2 con presión interna positiva  
p = 808 N/m^2 con presión interna negativa (valor a adoptar)

**Presiones netas en componentes de paredes (N/m^2)**

| Componente | Presión de diseño que controla, Zona 4, positiva | Zona 4, negativa | Zona 5, positiva | Zona 5, negativa |
|---|---|---|---|---|
| Correa de pared | 808 | -893 | 808 | -961 |
| Panel | 986 | -1071 | 986 | -1309 |
| Fijador | 1003 | -1088 | 1003 | -1343 |
| A ≤ 1,0 m^2 | 1003 | -1088 | 1003 | -1343 |
| A ≥ 50,0 m^2 | 748 | -833 | 748 | -833 |

**Presiones en componentes y revestimientos de cubierta**

Areas efectivas de viento para C & R de cubierta:

Correa: A = 7,5 (1,5) = 11,25 m^2  
ó 7,5 (7,5/3) = 18,75 m^2 (valor a adoptar)  
Panel: A = 1,5 (0,6) = 0,90 m^2 (valor a adoptar)  
ó 1,5 (1,5/3) = 0,75 m^2

Fijador: A = 1,5 (0,3) = 0,45 m^2

Coeficientes (GC_p) para cubierta de la Figura 5B. 10 < θ ≤ 30º

| Componente | A (m^2) | (GC_p) externos, Zonas 1, 2 y 3 | (GC_p) externos, Zona 1 | (GC_p) externos, Zonas 2 y 3 |
|---|---|---|---|---|
| Correa | 18,75 | 0,3 | -0,8 | -1,4 |
| Panel | 0,90 | 0,5 | -0,9 | -2,1 |
| Fijador | 0,45 | 0,5 | -0,9 | -2,1 |
| Otros ⁽*⁾ | ≤ 1,0 | 0,5 | -0,9 | -2,1 |
| Otros ⁽*⁾ | ≥ 10,0 | 0,3 | -0,8 | -1,4 |

**Nota:** ⁽*⁾ Otros C & R pueden ser lucernas, etc.

Cálculos típicos para las presiones de diseño para correa en Zona 1:

Para presión negativa máxima  
p = 850[(-0,8) – (± 0,18)]  
p = - 833 N/m^2 con presión interna positiva (valor a adoptar)  
p = - 527 N/m^2 con presión interna negativa

Para presión positiva máxima  
p = 850[(0,3) – (± 0,18)]  
p = 102 N/m^2 con presión interna positiva  
p = 408 N/m^2 con presión interna negativa  
(se adopta 500 N/m^2, según el artículo 1.4. de este Reglamento)

**Presiones netas en componentes de cubierta (N/m^2)**

| Componente | Presiones de diseño que se adoptan: positiva, Zonas 1, 2 y 3 | Negativa, Zona 1 | Negativa, Zonas 2 y 3 |
|---|---|---|---|
| Correa | 500* | -833 | -1343 |
| Panel | 578 | -918 | -1938 |
| Fijador | 578 | -918 | -1938 |
| A ≤ 1,0 m^2 | 578 | -918 | -1938 |
| A ≥ 10,0 m^2 | 500 | -833 | -1343 |

**Nota:** (*) El artículo 1.4. establece un mínimo de 500 N/m^2

**Caso particular de correa que atraviesa zonas 4 y 5**

Ancho de Zona 5  
a = 0,1 x 60 = 6 m  
ó 0,4 x 11,0 = 4,40 m (valor a adoptar)  
pero > 0,04 x 60 = 2,40 m  
\> 1,0 m

Promedio ponderado de la presión de diseño =

$$ = \frac{4{,}40(-961) + (7{,}50 - 4{,}40)(-893)}{7{,}50} = -933 \text{ N/m}^2 $$

Este procedimiento de promedios ponderados se puede usar para otros C&R.

**Caso particular de correa-puntal**

Las correas que actúan como puntales en el vano extremo experimentan:

a) presiones de levantamiento como parte integrante de la cubierta, y  
b) adicionalmente están sujetas a carga axial como parte del SPRFV.

Componente de presión

La correa está ubicada en Zona 1 y Zona 2.  
Ancho de Zona 2 .............. a = 4,40 m

Promedio pesado de la presión de diseño =

$$ = \frac{4{,}40(-1343) + (7{,}50 - 4{,}40)(-833)}{7{,}50} = -1132 \text{ N/m}^2 $$

Componente axial correspondiente al SPRFV

La Figura 3.8(a) [sic: 3.17 a)] muestra las presiones de diseño sobre la pared extrema cuando el viento es paralelo a la cumbrera con presión interna positiva (consistente con el levantamiento mayor sobre la correa). Admitiendo que la pared extrema está apoyada en su borde inferior y en la parte superior en la línea de cubierta, se puede determinar la fuerza axial efectiva sobre la correa.

Carga combinada de diseño sobre la correa-puntal

![](figuras/fig-p064-3.jpg)

*Descripción de la figura:* la correa-puntal con una carga uniforme de 1132 N/m^2 hacia arriba y una fuerza axial de compresión en cada extremo. Rótulo de la fuerza: «Reacción sobre la pared extrema en el plano de la cubierta (de la Figura 3.17. a)».
