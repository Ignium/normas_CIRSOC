# 3.5 y 3.6. Ejemplos 5 y 6. Vivienda con cubierta a dos y tres aguas; la misma vivienda sobre una colina aislada

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 46–53.*

### 3.5. EJEMPLO 5. Vivienda con cubierta a dos y tres aguas

![](figuras/fig-p046-1.jpg)

*Descripción de la figura:* planta de la vivienda con la numeración de las superficies y las direcciones del viento. Voladizo de 0,60 m (típico) en todo el perímetro.

- Paredes: 1, lado izquierdo; 2, lado superior; 3, lado derecho; 4, lado inferior del cuerpo derecho; 5, lado izquierdo del cuerpo saliente, junto al porche; 6, lado inferior retirado, detrás del porche.
- Cubierta: 7, faldón triangular de la izquierda; 8, faldón superior; 9, faldón inferior; 10, faldón derecho; 11, faldón que da al porche; 12, cubierta del porche.
- Viento: A desde la izquierda, B desde arriba, C desde la derecha y D desde abajo.

**Figura 3.9 Vista en Planta de la vivienda.**

Determinar las presiones de viento para una vivienda de una planta. Los datos son los siguientes:

Ubicación: Barrio residencial de la ciudad de Córdoba  
Topografía: Homogénea  
Terreno: Suburbano  
Dimensiones en planta: 24 m x 12 m, incluído el porche  
Área del porche = 2,40 m x 14,40 m  
Altura de paredes hasta el alero = 3 m  
Angulo de inclinación de la cubierta = 15º  
Voladizo de cubierta 0,60 m de ancho en todo su perímetro  
Configuración Estructural: Construcción de madera  
Espaciamiento de montantes en paredes: 0,40 m  
Las armaduras de cubierta salvan una luz de 9,60 m y están espaciadas 1,20 m entre ejes  
Los paneles de cubierta son de 1,20 m x 2,40 m  
El vidriado es uniformemente distribuido (las presiones sobre C&R dependen del área efectiva y de la ubicación; por brevedad no se incluyen todos los items).

![](figuras/fig-p047-1.jpg)

*Descripción de la figura:* frente D. A la izquierda, el sector con porche, de 14,40 m; a la derecha, el cuerpo saliente, de 9,60 m.

**Figura 3.10. Vista del Frente D.**

![](figuras/fig-p047-3.jpg)

*Descripción de la figura:* frente A. Altura de pared de 3 m; ancho de la vivienda, 9,60 m, y del porche, 2,40 m.

**Figura 3.11. Vista lateral (Frente A).**

![](figuras/fig-p047-4.jpg)

*Descripción de la figura:* frente C. Altura de pared de 3 m y ancho de 12 m.

**Figura 3.12. Vista lateral (Frente C).**

Velocidad básica del viento: V = 41 m/s  
Factor de importancia: I = 1,0  
Factor topográfico: K_{zt} = 1,0  
Factor de direccionalidad K_d = 0,85 (para edificios)  
Tipo de exposición B

Coeficiente de exposición K_z ó K_h: Depende del tipo de exposición indicado y de la altura media de la cubierta,

$$ \text{Altura media de cubierta:} \quad 3{,}0 + \frac{4{,}80 \; tg \, 15º}{2} = 3{,}64 \text{ m} $$

Dado que K_z es constante para alturas entre 0 y 5 metros, se extrae de Tabla 5:

K_z = K_h = 0,72 para Caso 1 (C&R)  
K_z = K_h = 0,59 para Caso 2 (SPRFV)

**Presión dinámica**

q_z = 0,613 K_z K_{zt} K_d V^2 I (expresión 13)

Para el SPRFV: q_z = q_h = 0,613 x 0,59 x 1,0 x 0,85 x 41^2 x 1,0 = 517 N/m^2  
Para C&R q_z = q_h = 0,613 x 0,72 x 1,0 x 0,85 x 41^2 x 1,0 = 631 N/m^2

**Factor de efecto de ráfaga**

G = 0,85 (artículo 5.8.1.)  
(GC_{pi}) = ± 0,18 (Tabla 7)

**Presión de viento para el SPRFV**

Debido a la asimetría se consideraron las cuatro direcciones de viento (normal a las paredes). Las superficies de muros se numeraron de 1 hasta 6, las superficies de cubierta entre 7 y 11, y a la superficie del porche se asignó el número 12.

**Dirección del viento A**

**Presiones sobre paredes**

Superficie 1: p = 517 (0,85) (0,8) – 517 (±0,18) = +352 ± 93 N/m^2 (barlovento)  
Superficie 2: p = 517 (0,85)(-0,7) – 517 (±0,18) = -308 ± 93 N/m^2 (pared lateral)  
Superficie 3: p = 517 (0,85)(-0,3) – 517 (±0,18) = -132 ± 93 N/m^2 (sotavento)  
(para L/B = 24/12 = 2 → C_p = -0,3)  
Superficie 4: p = -308 ± 93 N/m^2 (pared lateral)  
Superficie 5: p = +352 ± 93 N/m^2 (barlovento)  
Superficie 6: p = -308 ± 93 N/m^2 (pared lateral)

Presiones sobre cubierta: h/L = 3,64/24 = 0,15; θ = 15º

Superficie 7: p = 517 (0,85)(-0,5) – 517 (±0,18) = -220 ± 93 N/m^2 (barlovento)  
Superficie 8: Para θ = 0º, la presión varía a lo largo de la cubierta

p = 517 (0,85)(-0,9) – 517 (±0,18) = -396 ± 93 N/m^2 hasta 3,64 m  
p = 517 (0,85)(-0,5) – 517 (±0,18) = -220 ± 93 N/m^2 entre 3,64 y 7,28 m  
p = 517 (0,85)(-0,3) – 517 (±0,18) = -132 ± 93 N/m^2 7,28 m hasta el final

Superficie 9: Las mismas presiones que en la Superficie 8.  
Superficie 10: p = 517 (0,85)(-0,5) – 517 (±0,18) = -220 ± 93 N/m^2  
Superficie 11: p = 517 (0,85)(-0,5) – 517 (±0,18) = -220 ± 93 N/m^2  
Superficie 12: los mismos valores que en Superficie 8, pero sin presión interior.

Presiones sobre voladizo: En las paredes 1 y 5

p = 517 (0,85)(0,8) = +352 N/m^2

La presión interior es del mismo signo sobre todas las superficies en que se aplica.

**Dirección del viento B**

**Presión sobre paredes**

Superficie 1: p = -308 ± 93 N/m^2 (pared lateral)  
Superficie 2: p = +352 ± 93 N/m^2 (barlovento)  
Superficie 3: p = - 308 ± 93 N/m^2 (pared lateral)  
Superficie 4: p = 517 (0,85)(-0,5) – 517 (±0,18) = -220 ± 93 N/m^2 (sotavento) (Para L/B = 12/24 = 0,5 → C_p = -0,5)  
Superficie 5: Aún cuando técnicamente se trata de una pared lateral, estará probablemente sujeta a la misma presión que la Superficie 6.  
Superficie 6: La misma presión que la Superficie 4.

Presiones sobre cubierta: h/L = 3,64/12 = 0,30; θ = 15º

Para barlovento, C_p = -0,54 (valor obtenido mediante interpolación)  
Para sotavento, C_p = -0,5  
Para dirección paralela a la cumbrera, C_p = -0,9, -0,5 y –0,3

Superficie 7: Presiones idénticas a las de Superficie 8, para la dirección A.  
Superficie 8: p = 517 (0,85)(-0,54) – 517 (±0,18) = -237 ± 93 N/m^2  
Superficie 9: p = 517 (0,85)(-0,5) – 517 (±0,18) = -220 ± 93 N/m^2  
Superficie 10: Las mismas presiones que en la Superficie 8 para la dirección A.  
Superficie 11: Las mismas presiones que en la Superficie 9 debido a su pendiente respecto a la cumbrera.  
Superficie 12: Esta superficie está localizada a una distancia mayor que 2h  
p = 517 (0,85)(-0,3) = -132 N/m^2. Sin presión interna.

Presiones sobre voladizo: En la Superficie 2:

p = 517 (0,85)(0,8) = +352 N/m^2

La presión interior es del mismo signo sobre todas las superficies en que se aplica.

**Dirección del viento C**

**Presiones sobre paredes**

Superficies 1 y 5: p = -132 ± 93 N/m^2  
Superficies 2, 4 y 6: p = -308 ± 93 N/m^2  
Superficie 3: p = +352 ± 93 N/m^2

**Presiones sobre cubierta**

Superficies 7 y 11: p = -220 ± 93 N/m^2  
Superficies 8 y 9: Las presiones varían a lo largo de la cubierta, en forma idéntica a la Superficie 8 en la dirección del viento A.  
Superficie 10: p = -220 ± 93 N/m^2  
Superficie 12: Las mismas presiones que en la Superficie 9, sin presión interna.

Presiones sobre voladizo: En la Superficie 3

p = 517 (0,85)(0,8) = 352 N/m^2

La presión interior es del mismo signo sobre todas las superficies en que se aplica.

**Dirección del viento D**

**Presiones sobre paredes:**

Superficies 1 y 3: p = -308 ± 93 N/m^2 (pared lateral)  
Superficie 2: p = -220 ± 93 N/m^2 (sotavento)  
Superficies 4, 5 y 6: p = +352 ± 93 N/m^2 (barlovento)

**Presiones sobre cubierta:**

Superficies 7, 10 y 11: Las presiones varían a lo largo de la cubierta en forma idéntica a la Superficie 8 para dirección del viento A  
Superficie 8: p = -220 ± 93 N/m^2 (sotavento)  
Superficie 9: p = -237 ± 93 N/m^2 (barlovento)  
Superficie 12: Esta superficie estará sujeta a presiones en sus paramentos superior e inferior, que se sumarán algebraicamente:  
Para θ = 0º, h/L < 0,5 → C_p = -0,9  
p = 517 (0,85)(-0,9) – 517 (0,85)(+0,8) = -748 N/m^2

Presiones sobre voladizo: En las paredes 4,5,y 6

p = 517 (0,85)(0,8) = 352 N/m^2

**Presión de viento para C&R**

**Componentes de paredes**

Los montantes en paredes son de 3 m de longitud y están distanciados 0,40 m  
Area efectiva = valor mayor entre 3,0 x 0,40 = 1,20 m^2  
ó 3,0 x 3,0/3 = 3,00 m^2 (controla)

De Figura 5A ó de las expresiones de la guía se obtiene:

(GC_p) = +0,92 para Zonas 4 y 5  
(GC_p) = -1,02 para Zona 4

(GC_p) = -1,23 para Zona 5

Distancia “a” = el menor valor entre 0.1 x 12 = 1,20 m (controla) ó 0.4 x 3.64 = 1,46 m

**Presiones de diseño**

p = 631 (0,92 + 0,18) = +694 N/m^2 (en todas las paredes)  
p = 631 (-1,02 – 0,18) = -757 N/m^2 (en el centro)  
p = 631 (-1,23 – 0,18) = -890 N/m^2 (en esquinas)

**Componentes de cubierta**

Armaduras de cubierta: Son de 9,60 m de longitud y está distanciadas 1,20 m

Area efectiva = la mayor entre 9,60 x 1,20 = 11,5 m^2  
ó 9,60 x 9,60/3 = 30,7 m^2 (controla)

De la Figura 5B, para θ = 15º:

(GC_p) = +0,3 para Zonas 1,2 y 3  
(GC_p) = -0,8 para Zona 1  
(GC_p) = -1,4 para Zonas 2 y 3

Distancia “a” = la menor de 0,1 x 12 = 1,20 m (controla)  
ó 0,4 x 3,64 = 1,45 m

Presiones de diseño:

p = 631 (0,3 + 0,18) = 303 N/m^2 (en todas las zonas)  
p = 631 (-0,8 – 0,18) = -618 N/m^2  
p = 631 (-1,4 – 0,18) = -997 N/m^2

Presiones sobre voladizo para usar en el cálculo de reacciones y anclajes:

p = 631 (-2,2 – 0,18) = -1502 N/m^2 (en borde de cubierta)  
p = 631 (-2,5 – 0,18) = -1691 N/m^2

**Paneles de cubierta**

Area efectiva = 1,2 x 2,40 = 2,88 m^2

De la Figura 5B, para θ = 15º (Nota: Zonas 2 y 3 están en voladizo)

(GC_p) = +0,41 para zonas 1,2 y 3  
(GC_p) = -0,85 para Zona 1  
(GC_p) = -2,2 para Zona 2 (con voladizo)  
(GC_p) = -3,1 para Zona 3 (con voladizo)

Distancia “a” = la menor entre 0,1 x 12 = 1,20 m (controla)  
ó 0,4 x 3,64 = 1,45 m

Presiones de diseño:

p = 631 (0,41 + 0,18) = +372 N/m^2 (todas las zonas)  
p = 631 (-0,85 – 0,18) = -650 N/m^2 (interior de la cubierta)  
p = 631 (-2,2 – 0,18) = -1502 N/m^2 (bordes de la cubierta)  
p = 631 (-3,1 – 0,18) = -2070 N/m^2 (esquinas de cubierta)

### 3.6. EJEMPLO 6. La vivienda del Ejemplo 5 sobre una colina aislada

En este ejemplo, la vivienda del Ejemplo 5 se supondrá ubicada sobre una colina para ilustrar el efecto topográfico. Solamente es necesario determinar la presión dinámica q_z, y compararla con la del Ejemplo 5.

Los datos de la vivienda son los mismos que en el Ejemplo 5. El parámetro significativo es la altura media de cubierta, que es h = 3,64 m

Las dimensiones topográficas de la colina tridimensional axialsimétrica se presentan en la Figura 3.11 [sic: 3.13].

![](figuras/fig-p052-2.jpg)

*Descripción de la figura:* perfil de la colina, de 45 m de altura. La vivienda está a 75 m de la cresta, en horizontal. El punto a media altura (22,5 m) está a 180 m de la cresta.

**Figura 3.13. Vivienda de una planta sobre una colina aislada.**

**Velocidad básica del viento, exposición y clasificación del edificio**

Las mismas que en Ejemplo 5:

Velocidad básica del viento V = 41 m/s  
Categoría II: I = 1,0  
Exposición B, K_z = K_h = 0,59 para Caso 2 (SPRFV)  
K_h = 0,72 para Caso 1 (C&R)  
Factor de direccionalidad: K_d = 0,85  
Clasificación: Cerrada

El efecto topográfico se aplica solamente si se reúnen las siguientes condiciones, según el artículo 5.7.1.:

1. La colina se encuentra aislada y sin obstrucciones a barlovento generadas por otros rasgos topográficos similares, en una distancia igual al mayor valor entre

100H= 4500 m (controla)  
ó 3000 m,

2. No existe ninguna colina más alta que 22,5 m en una distancia de 3000 m,  
3. El edificio está ubicado en la mitad superior de la colina,  
4. H/L_h = 45/180 = 0,25 ≥ 0,2,  
5. H = 45 m ≥ 20 m para Exposición B.

El factor topográfico es:

K_{zt} = (1 + K_1.K_2.K_3)^2 (expresión 1)

Para H/L_h = 0,25, x = 75 m y Exposición B (Figura 2)

K_1 = (0,95)(0,25) = 0,24

$$ K_2 = \left( 1 - \frac{75}{(1{,}5)(180)} \right) = 0{,}72 $$

$$ K_3 = e^{-\frac{4(5)}{180}} = 0{,}89 \quad \text{(se adopta } z = 5 \text{ m para ser consistente con } K_z \text{)} $$

Por lo tanto:

K_{zt} = [1 + 0,24 x 0,72 x 0,89]^2 = 1,33

**Presión dinámica**

q_z = 0,613 K_z K_{zt} K_d V^2 I (expresión 13)

q_z = 0,613 x 0,59 x 1,33 x 0,85 x 41^2 x 1,0 = 687 N/m^2

**Comentario al efecto topográfico**

La presión dinámica (por lo tanto la presión de diseño) se incrementa en un 33% (687N/m^2 frente a 517 N/m^2) para el SPRFV cuando la vivienda se encuentra ubicada sobre la colina. El incremento de la presión dinámica para C&R será también del 33%. El incremento resultaría del 48% si la vivienda se ubicara en la cresta de la colina.
