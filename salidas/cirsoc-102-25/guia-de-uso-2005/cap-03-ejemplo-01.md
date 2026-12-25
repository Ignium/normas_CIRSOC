# 3.1. Ejemplo 1. Edificio comercial con muros de bloques de hormigón

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 22–28.*

![](figuras/fig-p022-2.jpg)

*Descripción de la figura:* edificio de planta rectangular de 10 m × 20 m y 5 m de altura, con cubierta plana. Muros de bloques de H°, correas metálicas reticuladas c/ 1,50 m paralelas al lado de 10 m y paneles de cubierta de 0,60 m × 6 m.

**Figura 3.1. Dimensiones y configuración estructural del edificio.**

En este ejemplo se determinarán las presiones de viento de diseño para un edificio típico de mampostería portante de un piso, Figura 3.1. Los datos del edificio son los siguientes:

Ubicación: Telsen, Provincia del Chubut  
Topografía: Homogénea  
Terreno: Plano, abierto  
Dimensiones: 10 m × 20 m × 5 m, cubierta plana  
Configuración Estructural: Muros de bloques de hormigón sobre tres lados. Pórtico de acero en el frente vidriado. Correas reticuladas metálicas de 10 m de luz, separadas 1,50 m, cubiertas con paneles metálicos actuando como diafragma de cubierta.  
Revestimientos: Los paneles metálicos de cubierta son de 0,60 m de ancho y 6 m de largo. Las puertas y vidriados varían de tamaño; el vidrio es resistente a impactos.

Se utilizará para este ejemplo el procedimiento analítico de este Reglamento para edificios rígidos de todas las alturas. En el ejemplo 2 se ilustra, sobre el mismo edificio, el procedimiento simplificado del Capítulo 4 de este Reglamento.

**Velocidad básica del viento**

La elección de la velocidad básica de viento se realiza según al artículo 5.4. de este Reglamento. Para la localidad de Telsen en la provincia del Chubut corresponde, según el mapa de la Figura 1.A, una velocidad básica de viento de 58 m/s.

**Exposición**

El edificio está ubicado en un terreno plano abierto, por lo tanto corresponde usar la Exposición C según el artículo 5.6.

**Clasificación del edificio**

El edificio es comercial. No se considera una instalación esencial. Resulta apropiada la Categoría II.

**Presión dinámica**

La presión dinámica se calcula mediante:

q_z = 0,613 K_z K_{zt} K_d V^2 I [N/m^2] (13)

siendo:

K_z = 0,87 de la Tabla 5 para Caso 1 (C&R) y Caso 2 (SPRFV). Para 0 a 5 m hay un solo valor;  
K_{zt} = 1,00 para topografía homogénea, ver artículo 5.7.;  
K_d = 0,85 para edificios, ver la Tabla 6;  
V = 58 m/s, ver la Figura 1.A;  
I = 1,00 para edificios de Categoría II, ver la Tabla A.1.

q_z = 0,613 × 0,87 × 1,00 × 0,85 × 58^2 × 1,00 = 1525 N/m^2  
q_h = 1525 N/m^2 para h = 5,00 m.

**Factor de efecto de ráfaga, G**

El edificio se considera una estructura rígida. El artículo 5.8.1. permite el uso de G = 0,85.

Si se utiliza el procedimiento detallado para una estructura rígida, el valor calculado de G resulta de 0,89; no obstante este Reglamento permite el uso de G = 0,85. El cálculo detallado de G se ilustra en el Ejemplo 3.

Para este ejemplo se usará G = 0,85.

**Coeficiente de presión interna, (GC_{pi})**

El edificio está ubicado en una zona de vientos intensos. El artículo 5.9.3. establece que los vidriados se deben considerar como aberturas, salvo que estén protegidos o que sean resistentes a impactos.

El edificio del ejemplo tiene vidriados resistentes a impactos y las restantes aberturas son tales que no lo califican como edificio parcialmente cerrado.

Se usará (GC_{pi}) = ± 0,18 para edificios cerrados, de la Tabla 7.

**Presiones de viento de diseño para el SPRFV**

Las presiones de viento de diseño se determinan usando la expresión:

**p = q GC_p – q_i (GC_{pi}) (15)**

siendo:

q = q_z para la pared a barlovento, 1525 N/m^2 en este ejemplo.  
= q_h para la pared a sotavento, paredes laterales y cubierta.  
G = 0,85  
C_p valores de los coeficientes de presión externa  
q_i = q_h para edificios cerrados, 1525 N/m^2.  
(GC_{pi}) = ± 0,18

Los valores de los coeficientes de presión externa se obtienen de la Figura 3.

**Coeficientes de presión externa C_p para paredes**

- El coeficiente de presión para la pared a barlovento es 0,8
- El coeficiente de presión para paredes laterales es – 0,7
- El coeficiente de presión para la pared a sotavento es función de la relación L/B:

Para L/B = 0,5 → C_p = - 0,5 (viento normal a la cara de 20 m)  
Para L/B = 2,0 → C_p = - 0,3 (viento normal a la cara de 10 m)

**Coeficientes de presión externa C_p para cubierta**

Los coeficientes de presión en la cubierta son funciones de la pendiente de la cubierta y de h/L. Para θ < 10° y h/L = 0,25 y 0,50:

- C_p = - 0,9 para una distancia de 0 a h
- C_p = - 0,5 para una distancia de h a 2h
- C_p = - 0,3 para una distancia > 2h

**Presiones para el SPRFV**

**Pared a barlovento**

p = 1525 × 0,85 × 0,8 – 1525 × (± 0,18) = 1037 ± 275 N/m^2

**Pared a sotavento**

p = 1525 × 0,85 × (- 0,5) – 1525 × (± 0,18) = - 648 ± 275 N/m^2 (viento normal a la cara de 20 m)

p = 1525 × 0,85 × (- 0,3) – 1525 × (± 0,18) = - 389 ± 275 N/m^2 (viento normal a la cara de 10 m)

**Cubierta**

p = 1525 × 0,85 × (- 0,9) – 1525 × (± 0,18) =  
= - 1167 ± 275 N/m^2 para el tramo 0 a 5 m  
= - 648 ± 275 N/m^2 para el tramo 5 a 10 m  
= - 389 ± 275 N/m^2 para distancias > 5 m [sic: 10 m]

Las presiones de diseño para el SPRFV según dos direcciones se muestran en las Figuras 3.2. y 3.3. Las presiones internas que se muestran se deben sumar a las presiones externas como corresponda. Las presiones internas del mismo signo actúan sobre todas las superficies; de esta forma ellas se compensan para el corte horizontal total.

![](figuras/fig-p025-1.jpg)

*Descripción de la figura:* corte por el lado de 20 m, con el viento desde la izquierda. Pared a barlovento: 1037 hacia adentro. Pared a sotavento: 389 hacia afuera. Cubierta, hacia arriba y desde el borde a barlovento: 1167, 648 y 389. En el interior: «Sumar presiones internas + 275 y – 275 N/m^2».

**Figura 3.2. Presiones de diseño en N/m^2 para el SPRFV cuando el viento es normal a la pared de 10 m.**

![](figuras/fig-p025-3.jpg)

*Descripción de la figura:* corte por el lado de 10 m, con el viento desde la izquierda. Pared a barlovento: 1037 hacia adentro. Pared a sotavento: 648 hacia afuera. Cubierta, hacia arriba y desde el borde a barlovento: 1167 y 648. En el interior: «Sumar presiones internas + 275 y – 275 N/m^2».

**Figura 3.3. Presiones de diseño en N/m^2 para el SPRFV cuando el viento es normal a la pared de 20 m.**

**Presiones de diseño para C&R**

Las presiones de viento de diseño para C&R se determinan usando la expresión:

**p = q_h [(GC_p) – (GC_{pi})] (18)**

siendo:

q_h = 1525 N/m^2  
(GC_p) = valores obtenidos de la Figura 5; son funciones de la zona del edificio y del área efectiva de viento  
(GC_{pi}) = ± 0,18

**Presiones sobre paredes**

Los muros de bloques de hormigón están apoyados en el diafragma de cubierta y en el terreno, luz = 5 m.

El área efectiva de viento en los muros se determina usando la definición “el ancho del área efectiva no debe ser menor que un tercio de la longitud del tramo”, ver el Capítulo 2.

Área efectiva de viento en muros:

A = 5,00 × ( 5,00 / 3 ) = 8,33 m^2

En la nota 5 de la Figura 5A se sugiere que los valores de los coeficientes de presión para paredes pueden reducirse un 10 % para pendientes de cubierta de 10° o menos. Los valores de (GC_p) se obtienen de la figura o de las expresiones de los gráficos.

La distancia para la Zona 5 de esquina será la menor de:

a = 0,1 × 10,0 = 1,00 m (controla)  
a = 0,4 × 5,0 = 2,00 m

Zona 5 de esquina

p = 1525 [ (- 1,07) – ( ± 0,18) ] = - 1743 N/m^2  
p = 1525 [ (0,84) – ( ± 0,18) ] = + 1427 N/m^2

Zona 4 intermedia

p = 1525 [ (- 0,94) – ( ± 0,18) ] = - 1565 N/m^2  
p = 1525 [ (0,84) – ( ± 0,18) ] = + 1427 N/m^2

> **Nota de transcripción:** los (GC_p) impresos para las zonas 4 y 5 (- 1,07, 0,84 y - 0,94) no incluyen la reducción del 10 % que permite la nota 5 de la Figura 5A, pero los resultados sí. Por ejemplo, 1525 × (- 1,07 × 0,9 – 0,18) = - 1743 N/m^2.

Nota: Los muros reciben la presión de levantamiento de la cubierta la cual se debe determinar sobre la base del SPRFV.

Las presiones sobre vidriados y montantes se deben determinar de manera similar con las respectivas áreas efectivas de viento.

**Presiones sobre correas de cubierta**

Las correas de cubierta tienen 10 m de luz y están separadas 1,50 m entre sí. La correa puede encontrarse en Zona 1 (interior de la cubierta) o en Zona 2 (área de alero). La Zona 3 (área de esquina) actúa solamente sobre una parte de la correa.

El ancho de las Zonas 2 y 3 (Figura 5) será el menor de:

a = 0,1 × 10,0 = 1,00 m (controla), ó  
a = 0,4 × 5,0 = 2,00 m

El área efectiva de viento para la correa será la mayor de:

A = 10,0 × 1,50 = 15,00 m^2, ó  
A = 10,0 × (10,0 / 3) = 33,33 m^2 (controla)

Los valores de (GC_p) se obtienen de la Figura 5B ó de las expresiones de los gráficos usando el área efectiva A = 33,33 m^2.

Zona 1 interior

p = 1525 [ - 0,90 ± 0,18 ] = - 1647 N/m^2  
p = 1525 [ + 0,20 ± 0,18 ] = + 580 N/m^2

Zona 2 de alero y Zona 3 de esquina

p = 1525 [ - 1,10 ± 0,18 ] = - 1952 N/m^2  
p = 1525 [ + 0,20 ± 0,18 ] = + 580 N/m^2

**Presiones sobre paneles de cubierta**

Si bien la longitud de los paneles es de 6 m, cada panel cubre una luz de 1,50 m entre correas.

Área efectiva del panel de cubierta

A = 1,50 × 0,60 = 0,90 m^2 (controla), ó  
A = 1,50 × (1,50 / 3) = 0,75 m^2

Ancho de Zonas 2 y 3 = 1,00 m

Zona 1 interior

p = 1525 [ - 1,00 ± 0,18 ] = - 1800 N/m^2  
p = 1525 [ + 0,30 ± 0,18 ] = + 732 N/m^2

Zona 2 de alero

p = 1525 [ - 1,80 ± 0,18 ] = - 3020 N/m^2  
p = 1525 [ + 0,30 ± 0,18 ] = + 732 N/m^2

Zona 3 de esquina

p = 1525 [ - 2,80 ± 0,18 ] = - 4545 N/m^2  
p = 1525 [ + 0,30 ± 0,18 ] = + 732 N/m^2

Notas:

1. El coeficiente de presión interna ± 0,18 se usa de modo de obtener las presiones críticas.  
2. Las presiones de diseño para fijadores de paneles de cubierta son las mismas que para los paneles por cuanto los valores de (GC_p) son constantes para áreas efectivas de viento inferiores a 1 m^2.
