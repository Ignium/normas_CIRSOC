# 3.8. Ejemplo 8. El edificio anterior, usando disposiciones por baja altura

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 65–73.*

Este ejemplo ilustra el empleo de las disposiciones de este Reglamento, para la determinación de las presiones de diseño en los SPRFV de edificios de baja altura. Con este propósito, el edificio a considerar presenta las mismas dimensiones que el edificio del Ejemplo 7. Las presiones de diseño sobre componentes y revestimientos son las mismas que en el Ejemplo 7. Los datos del edificio son:

Ubicación: Provincia de Tucumán.  
Terreno: Rural, plano.  
Dimensiones: 60 m x 75 m en planta.  
Altura de alero 6 m.  
Pendiente de la cubierta 1:3 (18º26’).  
Configuración Estructural: Pórticos rígidos salvando la luz de 60 m.  
Separación entre pórticos: 7,5 m.  
Arriostramientos en dirección de los 75 m.  
Aberturas uniformemente distribuidas.

**Edificios de baja altura**

Este Reglamento presenta dos condiciones para calificar a un edificio como de baja altura:  
1) La altura media de la cubierta debe ser menor que 20 m, y  
2) La altura media de la cubierta no debe exceder la mínima dimensión horizontal (Capítulo 2). Un edificio que cumpla estas condiciones se considera de baja altura y los coeficientes de presión externa se extraen de la Figura 4.

**Exposición, clasificación del edificio y velocidad básica de viento**

Las mismas del Ejemplo 7: Exposición C  
Categoría II  
V = 40 m/s

![](figuras/fig-p065-1.jpg)

**Figura 3.18. Dimensiones y configuración estructural del edificio.**

*Descripción de la figura:* el edificio del Ejemplo 7: cubierta a dos aguas de pendiente 1:3, 60 m (30 m + 30 m) × 75 m en planta, 6 m de altura de alero y pórticos cada 7,5 m. La Esquina 1 y la Esquina 2 son los dos extremos del mismo lado de 60 m.

**Presiones dinámicas**

Las disposiciones de este Reglamento para el SPRFV de edificios de baja altura establecen el uso de la presión dinámica a la altura media de la cubierta en el cálculo de las presiones internas y externas, incluyendo la pared a barlovento.

Altura media de la cubierta: h =11 m  
Las presiones dinámicas se computan con:

q_h = 0,613 K_h K_{zt} K_d V^2 I (N/m^2)

siendo:  
q_h presión dinámica a la altura media h de la cubierta.  
K_h = 1,02 para Exposición C.  
K_{zt} = 1,0 (factor topográfico).  
K_d = 0,85 factor de direccionalidad, de la Tabla 6.  
V = 40 m/s, velocidad básica.  
I = 1,0 para Categoría II.

Presión dinámica a la altura media h de la cubierta.

q_h = 0,613 x 1,02 x 1,0 x 0,85 x 1,0 x 40^2 = 850 N/m^2,

**Presiones de diseño para el SPRFV**

La expresión para el SPRFV en edificios de baja altura es, según el artículo 5.12.2.2.:

p = q_h[(GC_{pf}) – (GC_{pi})]  
siendo:  
q_h presión dinámica para la altura media de la cubierta, en Exposición C.  
(GC_{pf}) coeficientes de presión externa, según la Figura 4.  
(GC_{pi}) coeficientes de presión interna, según laTabla 7.

Para obtener las acciones críticas de viento para el SPRFV, incluyendo la torsión, se deben aplicar por separado los dos casos de carga, A y B, indicados en la Figura 4, en cada esquina del edificio (ver Figura C-2). Para cada uno de ellos se deben considerar las presiones internas tanto negativas como positivas, con lo cual se llega a un total de 16 condiciones de carga diferentes. Sin embargo, si el edificio es simétrico, tal número se reduce a 8 (2 casos de carga, 2 esquinas a barlovento y 2 presiones internas).

Al aplicar las cargas de los casos A y B a la esquina 2 que se muestra en la Figura 3.9. [sic: 3.18] (edificio rotado 90 grados), las zonas 2 y 3 se suponen separadas por una línea de cumbrera imaginaria, orientada normalmente a la línea de cumbrera real y bisectando la misma. Además, el ángulo de cubierta θ se admite nulo cuando se eligen los valores de (GC_{pf}) para el caso de carga A en la esquina 2 (ver la Figura C-2).

**Valores de los coeficientes (GC_{pf}) externos**

Los coeficientes de cubierta y pared son función de la pendiente θ de la cubierta. Se destacan en el edificio 8 superficies definidas para el caso A: 4 superficies interiores con respecto a los bordes del edificio y 4 superficies de zonas extremas. Para el caso B se identifican 12 superficies: 6 superficies interiores y 6 superficies de zonas extremas.

Ancho de una superficie de zona extrema: 2a = 2(0,1)(60) = 12 m  
ó 2(0,4)(11) = 8,8 m (valor a adoptar)  
pero > 2(0,04)(60) = 4,8 m  
\> 2(1,0) = 2 m

Esquina 1: Caso A, GC_{pf} (θ = 18º 26')

| θ (º) | 1 | 2 | 3 | 4 | 1E | 2E | 3E | 4E |
|---|---|---|---|---|---|---|---|---|
| 0-5 | 0,40 | -0,69 | -0,37 | -0,29 | 0,61 | -1,07 | -0,53 | -0,43 |
| 18°26 ⁽*⁾ | 0,52 | -0,69 | -0,47 | -0,42 | 0,78 | -1,07 | -0,67 | -0,62 |
| 20 | 0,53 | -0,69 | -0,48 | -0,43 | 0,80 | -1,07 | -0,69 | -0,64 |

Las columnas 1 a 4E son las superficies.

**Nota:** ⁽*⁾ Interpolado linealmente

**Esquinas 1 y 2: Caso B, GC_{pf}**

| Ubicación | Superficie 1 | Superficie 2 | Superficie 3 | Superficie 4 | Superficie 5 | Superficie 6 |
|---|---|---|---|---|---|---|
| Interior | -0,45 | -0,69 | -0,37 | -0,45 | 0,40 | -0,29 |
| Borde ⁽*⁾ | -0,48 | -1,07 | -0,53 | -0,48 | 0,61 | -0,43 |

**Nota:** ⁽*⁾ Zonas 1E, 2E, 3E, 4E, 5E y 6E en la Figura 4

Esquina 2: Caso A, GC_{pf} ( θ = 0º)

| θ (º) | 1 | 2 | 3 | 4 | 1E | 2E | 3E | 4E |
|---|---|---|---|---|---|---|---|---|
| 0-5 | 0,40 | -0,69 | -0,37 | -0,29 | 0,61 | -1,07 | -0,53 | -0,43 |

Las columnas 1 a 4E son las superficies.

**Valores de los coeficientes (GC_{pi}) internos**

Las aberturas se suponen uniformemente distribuidas en las paredes. El coeficiente de presión interna dado en la Tabla 7 es:

(GC_{pi}) = ± 0,18

Presiones de diseño (N/m^2)

Cálculo típico para las presiones de diseño:

Esquina 1, Caso A: Superficie 1

p = 850[(0,52) – (± 0,18)]  
p = 595 N/m^2 con presión interna negativa

p = 289 N/m^2 con presión interna positiva

Esquina 1. Caso A: Superficie 2E

p = 850[(-1,07) – (± 0,18)]  
p = -757 N/m^2 con presión interna negativa  
p = -1063 N/m^2 con presión interna positiva

**Presiones de diseño, Esquina 1: Caso A**

| Superficie | (GC_{pf}) | Presiones de diseño, N/m^2 (+GC_{pi}) | Presiones de diseño, N/m^2 (-GC_{pi}) |
|---|---|---|---|
| 1 | 0,52 | 289 | 595 |
| 2 | -0,69 | -740 | -434 |
| 3 | -0,47 | -553 | -247 |
| 4 | -0,42 | -510 | -204 |
| 1E | 0,78 | 510 | 816 |
| 2E | -1,07 | -1063 | -757 |
| 3E | -0,67 | -723 | -417 |
| 4E | -0,62 | -680 | -374 |

**Presiones de diseño, Esquinas 1 y 2: Caso B**

| Superficie | (GC_{pf}) | Presiones de diseño, N/m^2 (+GC_{pi}) | Presiones de diseño, N/m^2 (-GC_{pi}) |
|---|---|---|---|
| 1 | -0,45 | -536 | -230 |
| 2 | -0,69 | -740 | -434 |
| 3 | -0,37 | -468 | -162 |
| 4 | -0,45 | -536 | -230 |
| 5 | 0,40 | 187 | 493 |
| 6 | -0,29 | -400 | -94 |
| 1E | -0,48 | -561 | -255 |
| 2E | -1,07 | -1063 | -757 |
| 3E | -0,53 | -604 | -298 |
| 4E | -0,48 | -561 | -255 |
| 5E | 0,61 | 366 | 672 |
| 6E | -0,43 | -519 | -213 |

**Presiones de diseño. Esquina 2: Caso A**

| Superficie | (GC_{pf}) | Presiones de diseño, N/m^2 (+GC_{pi}) | Presiones de diseño, N/m^2 (-GC_{pi}) |
|---|---|---|---|
| 1 | 0,40 | 187 | 493 |
| 2 | -0,69 | -740 | -434 |
| 3 | -0,37 | -468 | -162 |
| 4 | -0,29 | -400 | -94 |
| 1E | 0,61 | 366 | 672 |
| 2E | -1,07 | -1063 | -757 |
| 3E | -0,53 | -604 | -298 |
| 4E | -0,43 | -519 | -213 |

**Aplicación de presiones en superficies 2 y 3 del edificio**

La nota al pie 4(a) de la Figura 4 establece que el coeficiente de presión (GC_{pf}) sobre la cubierta, si es negativo en zona 2, se aplica en dicha zona en correspondencia con una distancia desde el borde de la cubierta igual a 0,5 veces la dimensión horizontal del edificio medida perpendicularmente a la línea del alero ó 2,5h, se debe adoptar el menor valor de ambos; al resto de la zona 2, que se extiende hasta la línea de cumbrera, le corresponde el coeficiente de presión GC_{pf} para la zona 3.

0,5(60) = 30 m  
2,5h = 2,5(11) = 27,5 m (valor a adoptar)

En consecuencia, la zona 3 se aplica sobre una distancia igual a 31,6 – 27,5 = 4,10 m, es decir en lo que normalmente se considera zona 2 adyacente a la línea de cumbrera

**Casos de carga**

Debido a la simetría del edificio, los ocho casos muestran todas las combinaciones necesarias, en tanto y en cuanto el diseño se ejecute aplicando las cargas para cada una de las cuatro esquinas. Estas combinaciones de carga presentadas en las Figuras 3.19. a 3.26. se deben usar para diseñar el pórtico rígido y los arriostramientos.

Las presiones de diseño en componentes y revestimientos son las mismas que en el Ejemplo 7.

![](figuras/fig-p070-1.jpg)

*Descripción de la figura:* el viento llega entre la dirección normal a la cumbrera y la diagonal sobre la Esquina 1. La franja extrema rayada, de 8,80 m, está en el lado de las Esquinas 1 y 2. Presiones, en N/m^2:

- Pared a barlovento: 289 hacia adentro; 510 en la franja extrema.
- Faldón a barlovento: 740 hacia arriba; 1063 en la franja extrema.
- Faldón a sotavento: 553 hacia arriba; 723 en la franja extrema.
- Pared a sotavento: 510 hacia afuera; 680 en la franja extrema.

NOTA: Las presiones de 740 y 1063 N/m^2 actúan hasta 27,5 m; los 4,1 m restantes hasta la línea de cumbrera tendrán presiones de 553 y 723 N/m^2.

**Figura 3.19. Presiones de diseño para Caso A en Esquina 1 con presión interna positiva.**

![](figuras/fig-p070-2.jpg)

*Descripción de la figura:* igual disposición que la Figura 3.19. Presiones, en N/m^2:

- Pared a barlovento: 595 hacia adentro; 816 en la franja extrema de 8,80 m.
- Faldón a barlovento: 434 hacia arriba; 757 en la franja extrema.
- Faldón a sotavento: 247 hacia arriba; 417 en la franja extrema.
- Pared a sotavento: 204 hacia afuera; 374 en la franja extrema.

NOTA: Las presiones de 434 y 757 N/m^2 actúan hasta 27,5 m; los 4,1 m restantes hasta la línea de cumbrera tendrán presiones de 247 y 417 N/m^2.

**Figura 3.20. Presiones de diseño para Caso A en Esquina 1 con presión interna negativa.**

![](figuras/fig-p071-1.jpg)

*Descripción de la figura:* el viento llega entre la dirección paralela a la cumbrera y la diagonal sobre la Esquina 1. Presiones, en N/m^2:

- Pared a barlovento (la del lado de las Esquinas 1 y 2): 187 hacia adentro; 366 en la franja de 4,40 m junto a la Esquina 1.
- Pared opuesta: 400 hacia afuera; 519 en el extremo del lado de la Esquina 1.
- Pared paralela a la cumbrera, del lado de la Esquina 1: 536 hacia afuera; 561 en la franja extrema de 8,80 m.
- Pared paralela a la cumbrera, del lado de la Esquina 2: 536 hacia afuera; 561 en la franja extrema.
- Faldón del lado de la Esquina 1: 740 hacia arriba; 1063 en la franja extrema.
- Faldón del lado de la Esquina 2: 468 hacia arriba; 604 en la franja extrema.

**Figura 3.21. Presiones de diseño para Caso B en Esquina 1 con presión interna positiva.**

![](figuras/fig-p071-2.jpg)

*Descripción de la figura:* igual disposición que la Figura 3.21. Presiones, en N/m^2:

- Pared a barlovento (la del lado de las Esquinas 1 y 2): 493 hacia adentro; 672 en la franja de 4,40 m junto a la Esquina 1.
- Pared opuesta: 94 hacia afuera; 213 en el extremo del lado de la Esquina 1.
- Pared paralela a la cumbrera, del lado de la Esquina 1: 230 hacia afuera; 255 en la franja extrema de 8,80 m.
- Pared paralela a la cumbrera, del lado de la Esquina 2: 230 hacia afuera; 255 en la franja extrema.
- Faldón del lado de la Esquina 1: 434 hacia arriba; 757 en la franja extrema.
- Faldón del lado de la Esquina 2: 162 hacia arriba; 298 en la franja extrema.

**Figura 3.22. Presiones de diseño para Caso B en Esquina 1 con presión interna negativa.**

![](figuras/fig-p072-1.jpg)

**Figura 3.23. Presiones de diseño para Caso A en Esquina 2 con presión interna positiva.**

*Descripción de la figura:* el edificio girado 90°, con la Esquina 2 a barlovento. Una línea de cumbrera imaginaria, normal a la cumbrera real, separa las zonas 2 y 3 de la cubierta; otra línea paralela a ella marca los 27,5 m medidos desde el borde a barlovento. Franja extrema rayada de 8,80 m. Presiones, en N/m^2:

- Pared a barlovento: 187 hacia adentro; 366 en la franja extrema.
- Cubierta, del lado a barlovento (zona 2): 740 hacia arriba; 1063 en la franja extrema.
- Cubierta, del lado a sotavento (zona 3): 468 hacia arriba; 604 en la franja extrema.
- Pared a sotavento: 400 hacia afuera; 519 en la franja extrema.

![](figuras/fig-p072-2.jpg)

*Descripción de la figura:* igual disposición que la Figura 3.23. Presiones, en N/m^2:

- Pared a barlovento: 493 hacia adentro; 672 en la franja extrema.
- Cubierta, del lado a barlovento (zona 2): 434 hacia arriba; 757 en la franja extrema.
- Cubierta, del lado a sotavento (zona 3): 162 hacia arriba; 298 en la franja extrema.
- Pared a sotavento: 94 hacia afuera; 213 en la franja extrema.

**Figura 3.24. Presiones de diseño para Caso A en Esquina 2 con presión interna negativa.**

![](figuras/fig-p073-1.jpg)

*Descripción de la figura:* el edificio girado 90°, con la Esquina 2 a barlovento, y la línea de cumbrera imaginaria normal a la cumbrera real. Franja extrema rayada de 8,80 m y franja de 4,40 m en la pared a barlovento. Presiones, en N/m^2:

- Pared a barlovento: 187 hacia adentro; 366 en la franja de 4,40 m junto a la Esquina 2.
- Pared opuesta: 400 hacia afuera; 519 en el extremo del lado de la Esquina 1.
- Pared del lado de las Esquinas 1 y 2: 536 hacia afuera; 561 en la franja extrema.
- Pared opuesta a esa: 536 hacia afuera; 561 en la franja extrema.
- Cubierta, del lado de las Esquinas 1 y 2 hasta la línea imaginaria: 740 hacia arriba; 1063 en la franja extrema.
- Cubierta, del otro lado de la línea imaginaria: 468 hacia arriba; 604 en la franja extrema.

**Figura 3.25. Presiones de diseño para Caso B en Esquina 2 con presión interna positiva.**

![](figuras/fig-p073-2.jpg)

*Descripción de la figura:* igual disposición que la Figura 3.25. Presiones, en N/m^2:

- Pared a barlovento: 493 hacia adentro; 672 en la franja de 4,40 m junto a la Esquina 2.
- Pared opuesta: 94 hacia afuera; 213 en el extremo del lado de la Esquina 1.
- Pared del lado de las Esquinas 1 y 2: 230 hacia afuera; 255 en la franja extrema.
- Pared opuesta a esa: 230 hacia afuera; 255 en la franja extrema.
- Cubierta, del lado de las Esquinas 1 y 2 hasta la línea imaginaria: 434 hacia arriba; 757 en la franja extrema.
- Cubierta, del otro lado de la línea imaginaria: 162 hacia arriba; 298 en la franja extrema.

**Figura 3.26 Presiones de diseño para Caso B en Esquina 2 con presión Interna negativa.**
