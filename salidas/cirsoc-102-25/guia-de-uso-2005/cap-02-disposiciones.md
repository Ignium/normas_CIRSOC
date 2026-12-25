# 2. Disposiciones para cargas de viento

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 7–20.*

Este capítulo se refiere a la presentación general y a los métodos para la evaluación de las cargas de viento. Además, se dan las expresiones de los gráficos de las Figuras 5 a 8 de este Reglamento, para los casos en que se desee efectuar la interpolación de manera más exacta. Con el fin de evitar las palabras CIRSOC 102 o Reglamento, los números de artículos, Capítulos, Tablas y Figuras se dan sin referencia adicional.

### 2.1. PRESENTACIÓN GENERAL

Las disposiciones de este Reglamento permiten determinar las cargas de viento en edificios y otras estructuras. Se le dan al diseñador tres opciones para esta evaluación:

1. Método 1 – Procedimiento Simplificado del Capítulo 4 para edificios que cumplen con ciertas condiciones (esencialmente edificios con diafragmas, que tienen una altura de cubierta menor o igual que 10 m y pendientes menores que 10°.  
2. Método 2 – Procedimiento Analítico del Capítulo 5 que se aplica a edificios y otras estructuras.  
3. Procedimiento del Túnel de Viento tal como se desarrolla en el Capítulo 6.

Los procedimientos simplificado y analítico especifican los pasos que se deben seguir en la determinación de las cargas de viento sobre sistemas principales resistentes a la fuerza del viento y sobre componentes y revestimientos por separado; según los artículos 4.2. y 5.3. respectivamente. En adelante, a los sistemas principales resistentes a la fuerza del viento se los denominará SPRFV, y a los componentes y revestimientos por su nombre completo o abreviadamente C&R. En el Capítulo 2 se define el SPRFV como la estructura total que recibe cargas de viento de más de una superficie. Los revestimientos reciben las cargas de viento directamente y en general las transfieren a otros componentes o al SPRFV. Las expresiones para la determinación de las cargas de viento usando procedimientos analíticos se dan en el cuerpo del texto.

Las expresiones para los gráficos de las Figuras 5 a 8 de este Reglamento se dan en el artículo 2.4. de esta Guía, ya que estos gráficos tal como se presentan en este Reglamento resultan difíciles para la interpolación.

### 2.2. PROCEDIMIENTOS DE DÍSEÑO

#### 2.2.1. Presión dinámica, q

El primer paso para usar el Método 2, Procedimiento Analítico es determinar los parámetros apropiados para la evaluación de la presión dinámica q.

Las definiciones de los términos de las expresiones se dan a continuación. La discusión y los antecedentes de cada término se han incluido en el Capítulo 4 de esta Guía.

La presión dinámica q, a cualquier altura sobre el terreno y a la altura media de cubierta se obtiene mediante la expresión:

q_z = 0,613 K_z K_{zt} K_d V^2 I (N/m^2) (13)

siendo:  
q la presión dinámica efectiva que se debe usar en las expresiones apropiadas para evaluar las presiones de viento sobre SPRFV y C&R; q_z está basada en K_z a cualquier altura z sobre el terreno; q_h está basada en K_h a la altura media de cubierta h.  
K_z el coeficiente de exposición a la presión dinámica que refleja el cambio de velocidad del viento con la altura y rugosidad del terreno, según la Tabla 5.  
K_{zt} el factor topográfico que contempla la aceleración del viento sobre colinas o escarpas, según la Figura 2 y K_{zt} = (1 + K_1 K_2 K_3)^2.  
K_d el factor de direccionalidad del viento, dado en Tabla 6.  
V la velocidad básica del viento, que es la velocidad de ráfaga de 3 seg a 10 m sobre el nivel del terreno para categoría de exposición C y está asociada con una probabilidad anual de 0,02 (intervalo de recurrencia medio de 50 años), dada en la Figura 1.  
I el factor de importancia, que ajusta la velocidad del viento asociada con una probabilidad anual de 0,02 (intervalo medio de recurrencia de 50 años), con otras probabilidades, según la Tabla 1.

#### 2.2.2. Método 1 – Procedimiento Simplificado

Este método se incluye para simplificar la evaluación de las cargas de diseño de edificios comunes con diafragmas simples, de forma regular, que tienen una altura media de cubierta menor o igual que 10m y pendiente de cubierta menor que 10°.

Se dispone de dos Tablas: la Tabla 2 para SPRFV y la Tabla 3 para C&R. Para SPRFV, el Método 1 combina las presiones a barlovento y sotavento en una presión de viento horizontal neta sobre las paredes, las presiones internas se anulan. El levantamiento máximo sobre la cubierta del SPRFV se basa en una presión interna positiva como caso de control. Para C&R, los valores son para edificios cerrados y parcialmente cerrados y representan la presión neta, suma de las presiones externa e interna, aplicada normal a la superficie. Se han supuesto los siguientes valores en la preparación de las Tablas:

H = 10m;  
Exposición B; K_z = 0,70;  
K_d = 0,85;  
G = 0,85;  
K_{zt} = 1,0;  
I = 1,0;  
GC_{pi} = ± 0,18 (edificio cerrado)  
GC_{pi} = ± 0,55 (edificio parcialmente cerrado)  
SPRFV coeficientes de presión de la Figura 3;  
C&R coeficientes de presión de la Figura 5.

Para exposiciones diferentes de la B, se dan los factores de multiplicación. Cuando los factores de importancia son distintos de I = 1, los valores de la Tabla se deben multiplicar por I.

#### 2.2.3. Método 2 – Procedimiento Analítico

El procedimiento analítico de este método se aplica a:

1. Edificios de todas las alturas.  
2. Edificios de baja altura con una altura media de cubierta menor o igual que 20 m y cubierta a dos aguas.  
3. Edificios abiertos y otras estructuras

El procedimiento de diseño para cada uno está dado por:

1. La velocidad básica de viento V y el factor de direccionalidad K_d se determinan según el artículo 5.4.  
2. El factor de importancia I se determina según el artículo 5.5.  
3. Se determina para cada dirección de viento, una categoría o categorías de exposición y un coeficiente de exposición para la presión dinámica K_z o K_h, el que sea aplicable según el artículo 5.6.  
4. El factor topográfico K_{zt} se determina de acuerdo con el artículo 5.7.  
5. Se determina un factor de efecto de ráfaga G o G_f, el que sea aplicable según el artículo 5.8.  
6. Se determina una clasificación de cerramiento según el artículo 5.9.  
7. El coeficiente de presión interna GC_{pi} se determina según el artículo 5.11.1.  
8. Se determinan los coeficientes de presión externa C_p o GC_{pf}, o los coeficientes de fuerza C_f, los que sean aplicables según los artículos 5.11.2. ó 5.11.3. respectivamente.  
9. Se determina la presión dinámica q_z o q_h, la que sea aplicable según el artículo 5.10.  
10. Se determina la presión, p, o la fuerza, F, de viento de diseño, la que sea aplicable según los artículos 5.12. y 5.13.

El artículo 5.12.2.3. se refiere a edificios flexibles. La esbeltez de la estructura puede provocar efectos de resonancia dinámica en la dirección del viento e incrementar la carga. En la gran mayoría de los edificios los efectos de la resonancia son despreciables por cuanto la frecuencia fundamental de vibración de la estructura es probablemente mayor que 1 ciclo por segundo (1 Hz). Se acepta que cuando la relación entre la altura del edificio y la menor dimensión horizontal es menor que 4, la frecuencia fundamental de vibración de la estructura será mayor que 1 Hz. Las expresiones para edificios flexibles son similares a aquellas para edificios rígidos, excepto por los efectos de resonancia.

Las presiones de diseño para sistemas principales resistentes a la fuerza del viento (SPRFV) y para componentes y revestimientos (C&R) se determinan separadamente. En general, las presiones de diseño para C&R serán más elevadas debido a las altas presiones localizadas que actúan sobre áreas pequeñas. Los SPRFV reciben presiones de viento de varias superficies, estas presiones, al ser promediadas espacialmente, pueden ser algo menores que aquellas para C&R.

Para el cálculo de las presiones de diseño, es necesaria la elección de los factores de efecto de ráfaga y coeficientes de presión o fuerza apropiados. La expresión para la evaluación de cargas de viento, guía al usuario en la elección de los factores y coeficientes apropiados. Los distintos factores de efecto de ráfaga y coeficientes de presión y fuerza especificados en este Reglamento son los siguientes:

G factor de efecto de ráfaga para SPRFV de edificios de todas las alturas y de otras estructuras, según el artículo 5.8.1.  
G_f factor de efecto de ráfaga para SPRFV de edificios y otras estructuras flexibles o dinámicamente sensibles obtenido usando un análisis racional, según el artículo 5.8.2.  
C_p coeficientes de presión externa para SPRFV de edificios de todas las alturas, dado en la Figura 3.  
C_f coeficientes de fuerza para edificios abiertos y otras estructuras, según Tablas 9 a 13.  
(GC_{pf}) coeficientes de presión externa para SPRFV de edificios de baja altura, según la Figura 4.  
(GC_p) coeficientes de presión externa para C&R de edificios, dados en las Figuras 5 a 8.  
(GC_{pi}) coeficientes de presión interna para SPRFV y C&R de edificios, dados en la Tabla 7.

La convención de signos es la siguiente:

**+ (signo más) significa presión actuando hacia la superficie.**  
**- (signo menos) significa presión actuando desde la superficie hacia afuera (succión).**

Siempre que se especifique el signo ±, se deben usar valores tanto positivos como negativos para obtener las cargas de diseño. Los valores de las presiones externas e internas se deben combinar algebraicamente para obtener la carga más crítica.

##### 2.2.3.1. Presiones de diseño para SPRFV: edificios de todas las alturas

Las presiones de viento de diseño para SPRFV se determinan mediante la siguiente expresión:

p = q GC_p – q_i (GC_{pi}) [N/m^2] (15)

siendo:  
q q_z o q_h según se especifica en la Figura 3;  
q_i q_h o q_z según se especifica en el artículo 5.12.2.1.;  
G el factor de efecto de ráfaga dado en el artículo 5.8.;  
C_p los coeficientes de presión externa dados en la Figura 3;  
(GC_{pi}) los coeficientes de presión interna dados en la Tabla 7.

##### 2.2.3.2. Presiones de diseño para SPRFV: edificios de baja altura

Un edificio de baja altura es aquél que tiene una altura media de cubierta menor o igual que 20 m, una cubierta a dos aguas, y con una relación de altura media de cubierta a menor dimensión horizontal menor que 1. Las presiones de diseño para SPRFV se determinan mediante la siguiente expresión:

p = q_h [(GC_{pf}) – (GC_{pi})] [N/m^2] (16)

siendo:  
q_h la presión dinámica a la altura media de cubierta usando la categoría de exposición tal como se define en el artículo 5.6.2.2.;

(GC_{pf}) los coeficientes de presión externa dados en Figura 4; se deben considerar ambos casos de carga (A y B) en cada esquina del edificio, para el diseño de pórticos (ver ejemplo en el Capítulo 3);  
(GC_{pi}) los coeficientes de presión interna dados en la Tabla 7.

##### 2.2.3.3. Presiones de diseño para SPRFV: edificios flexibles

Las presiones de viento de diseño para SPRFV de edificios flexibles se determinan mediante la siguiente expresión:

p = qG_fC_p – q_i(GC_{pi}) [N/m^2] (17)

donde:

q, q_i, C_p y (GC_{pi}) se definen en el artículo 5.12.2.1.;  
G_f factor de efecto de ráfaga que se debe determinar según el artículo 5.8.2.

##### 2.2.3.4. Presiones de diseño para C&R: edificios de baja altura y todos los edificios con alturas menores que 20 m

Las presiones de viento de diseño sobre elementos componentes y de revestimiento de edificios de baja altura y de edificios con alturas menores que 20 m se determinan mediante la siguiente expresión:

p = q_h [(GC_p) – (GC_{pi})] [N/m^2] (18)

siendo:

q_h la presión dinámica a la altura media de cubierta h, usando la categoría de exposición que se define en el artículo 5.6.3.1.;  
(GC_p) los coeficientes de presión externa dados en las Figuras 5, 6 y 7;  
(GC_{pi}) los coeficientes de presión interna dados en la Tabla 7.

##### 2.2.3.5. Presiones de diseño para C&R: edificios con alturas mayores que 20 m

Las presiones de viento de diseño sobre elementos componentes y de revestimiento para todos los edificios con alturas mayores que 20m se determinan mediante la siguiente expresión:

p = q (GC_p) – q_i(GC_{pi}) (N/m^2) (19)

siendo:

q = q_z para paredes a barlovento evaluada a la altura z sobre el terreno;  
q = q_h para paredes a sotavento, paredes laterales y cubiertas evaluada a la altura h;  
q_i = q_h para paredes a barlovento, paredes laterales, paredes a sotavento y cubiertas de edificios cerrados y para la evaluación de la presión interna negativa en edificios parcialmente cerrados;  
q_i = q_z para la evaluación de la presión interna positiva en edificios parcialmente cerrados donde la altura z está definida como el nivel de la abertura más elevada del edificio que podría afectar la presión interna positiva. Para edificios ubicados en regiones donde pueda haber proyectiles generados por el viento, con vidriado en los 20 m inferiores que no sea resistente a impacto o no esté protegido con coberturas resistentes a impacto, el vidriado se debe tratar como una abertura de acuerdo con el artículo 5.9.3. Para la evaluación de presiones internas positivas, q_i se evalúa conservativamente a la altura h, (q_i = q_h);  
(GC_p) los coeficientes de presión externa dados en la Figura 8;  
(GC_{pi}) los coeficientes de presión interna dados en la Tabla 7.

q y q_i se evalúan usando la exposición definida en el artículo 5.6.3.2.

##### 2.2.3.6. Presiones de viento de diseño alternativas para C&R en edificios con alturas comprendidas entre 20 m y 30 m

Como alternativa a los requisitos del artículo 2.2.3.5., en el diseño de C&R para edificios con altura media de cubierta mayor que 20 m y menor que 30 m, se pueden usar los valores de las Figuras 5 a 7, solamente si la relación altura/ancho es 1 ó menor, utilizándose la expresión (18), con excepción de los casos permitidos por la nota 6 de la Figura 8.

##### 2.2.3.7. Disposiciones especiales para las presiones de diseño de C&R con áreas tributarias mayores que 70 m^2

Los elementos de C&R con áreas tributarias, (NO áreas de viento efectivas), mayores de 70 m^2 se pueden diseñar usando las disposiciones para SPRFV, según el artículo 5.12.1.3. de este Reglamento.

##### 2.2.3.8. Fuerzas de diseño para SPRFV: edificios abiertos y otras estructuras

F = q_z GC_f A_f [N] (20)

siendo:

q_z la presión dinámica a la altura z del centro de gravedad del área A_f usando la categoría de exposición definida en el artículo 5.6.3.2.;  
G el factor de efecto de ráfaga dado en el artículo 5.8.;  
C_f los coeficientes de fuerza dados en las Tablas 9 a 13;  
A_f el área proyectada normal al viento, excepto donde el coeficiente C_f se especifica para el área real de la superficie, m^2.

Para estructuras flexibles el factor de efecto de ráfaga G_f se debe determinar según el artículo 5.8.2.

### 2.3. PROCEDIMIENTO DEL TÚNEL DE VIENTO

Para aquellas situaciones donde el procedimiento analítico se considera incierto o inadecuado, o donde se desean presiones de viento más exactas, se debe considerar el ensayo en túnel de viento. Este Reglamento establece un conjunto de condiciones en el Capítulo 6 que se deben cumplir para que tales ensayos se desarrollen adecuadamente. El túnel de viento es particularmente útil para obtener información detallada acerca de distribuciones de presión sobre formas complejas y la respuesta dinámica de estructuras.

Las escalas de modelos para aplicaciones estructurales pueden alcanzar desde 1:50 para una vivienda unifamiliar hasta 1:400 para edificios en altura. Se pueden usar escalas aún menores para modelar puentes de largos tramos. De igual importancia es la habilidad para modelar topografías complejas a escalas del orden de 1:10000 y evaluar efectos de características tales como colinas, montañas o gargantas de ríos sobre los vientos cercanos a la superficie del terreno. Se pueden encontrar detalles sobre el modelado en túnel de viento para aplicaciones de ingeniería civil o estructural en la Bibliografía Técnica de la Tabla A 3.

### 2.4. EXPRESIONES PARA GRÁFICOS

Las Figuras 5 a 8 dan los valores de los coeficientes de presión externa para componentes y revestimientos en edificios parcial o totalmente cerrados como una función del área efectiva de cada componente y revestimiento. Los resultados de ensayos en túnel de viento encontraron que la relación entre los coeficientes de presión y las áreas efectivas, es una función logarítmica. La escala de áreas efectivas en las figuras es una escala logarítmica, lo cual dificulta la interpolación. A continuación se dan las expresiones para cada una de las líneas en estas figuras. Las expresiones se pueden utilizar para desarrollar un programa de computación para la determinación de cargas de viento.

**Figura 5 A. Paredes para edificios con h ≤ 20 m**

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos: Zonas 4 y 5 | 1,00 | para A ≤ 1,0 m^2 |
| Positivos: Zonas 4 y 5 | 1,00 – 0,1766 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Positivos: Zonas 4 y 5 | 0,70 | para A > 50 m^2 |
| Negativos: Zona 4 | -1,10 | para A ≤ 1,0 m^2 |
| Negativos: Zona 4 | -1,10 + 0,1766 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 4 | -0,80 | para A > 50 m^2 |
| Negativos: Zona 5 | -1,40 | para A ≤ 1,0 m^2 |
| Negativos: Zona 5 | -1,40 + 0,3532 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 5 | -0,80 | para A > 50 m^2 |

**Figura 5 B. Cubiertas a dos y cuatro vertientes con h ≤ 20 m**

*Cubiertas con θ ≤ 10°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos con y sin alero: Zonas 1,2,3 | 0,30 | para A ≤ 1,0 m^2 |
| Positivos con y sin alero: Zonas 1,2,3 | 0,30 – 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos con y sin alero: Zonas 1,2,3 | 0,20 | para A > 10 m^2 |
| Negativos sin alero: Zona 1 | -1,00 | para A ≤ 1,0 m^2 |
| Negativos sin alero: Zona 1 | -1,00 + 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos sin alero: Zona 1 | -0,90 | para A > 10 m^2 |
| Negativos sin alero: Zona 2 | -1,80 | para A ≤ 1,0 m^2 |
| Negativos sin alero: Zona 2 | -1,80 + 0,70 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos sin alero: Zona 2 | -1,10 | para A > 10 m^2 |
| Negativos sin alero: Zona 3 | -2,80 | para A ≤ 1,0 m^2 |
| Negativos sin alero: Zona 3 | -2,80 + 1,70 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos sin alero: Zona 3 | -1,10 | para A > 10 m^2 |
| Negativos con alero: Zonas 1 y 2 | -1,70 | para A ≤ 1,0 m^2 |
| Negativos con alero: Zonas 1 y 2 | -1,70 + 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos con alero: Zonas 1 y 2 | -2,3153 + 0,7153 log A | para 10 m^2 < A ≤ 50 m^2 |
| Negativos con alero: Zonas 1 y 2 | -1,10 | para A > 50 m^2 |
| Negativos con alero: Zona 3 | -2,80 | para A ≤ 1,0 m^2 |
| Negativos con alero: Zona 3 | -2,80 + 2,00 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos con alero: Zona 3 | -0,80 | para A > 10 m^2 |

*Cubiertas con 10° < θ ≤ 30°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos con y sin alero: Zonas 1,2,3 | 0,50 | para A ≤ 1,0 m^2 |
| Positivos con y sin alero: Zonas 1,2,3 | 0,50 – 0,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos con y sin alero: Zonas 1,2,3 | 0,30 | para A > 10 m^2 |
| Negativos con y sin alero: Zona 1 | -0,90 | para A ≤ 1,0 m^2 |
| Negativos con y sin alero: Zona 1 | -0,90 + 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos con y sin alero: Zona 1 | -0,80 | para A > 10 m^2 |
| Negativos sin alero: Zonas 2 y 3 | -2,10 | para A ≤ 1,0 m^2 |
| Negativos sin alero: Zonas 2 y 3 | -2,10 + 0,70 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos sin alero: Zonas 2 y 3 | -1,40 | para A > 10 m^2 |

*Cubiertas con 10° < θ ≤ 30° (continuación de la Figura 5 B)*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Negativos con alero: Zona 2 | -2,20 | para cualquier A |
| Negativos con alero: Zona 3 | -3,70 | para A ≤ 1,0 m^2 |
| Negativos con alero: Zona 3 | -3,70 + 1,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos con alero: Zona 3 | -2,50 | para A > 10 m^2 |

*Cubiertas con 30° < θ ≤ 45°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos con y sin alero: Zonas 1,2,3 | 0,90 | para A ≤ 1,0 m^2 |
| Positivos con y sin alero: Zonas 1,2,3 | 0,90 – 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos con y sin alero: Zonas 1,2,3 | 0,80 | para A > 10 m^2 |
| Negativos con y sin alero: Zona 1 | -1,00 | para A ≤ 1,0 m^2 |
| Negativos con y sin alero: Zona 1 | -1,00 + 0,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos con y sin alero: Zona 1 | -0,80 | para A > 10 m^2 |
| Negativos sin alero: Zonas 2 y 3 | -1,20 | para A ≤ 1,0 m^2 |
| Negativos sin alero: Zonas 2 y 3 | -1,20 + 0,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos sin alero: Zonas 2 y 3 | -1,00 | para A > 10 m^2 |
| Negativos con alero: Zonas 2 y 3 | -2,00 | para A ≤ 1,0 m^2 |
| Negativos con alero: Zonas 2 y 3 | -2,00 + 0,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos con alero: Zonas 2 y 3 | -1,80 | para A > 10 m^2 |

**Figura 6. Cubiertas múltiples a dos pendientes con h ≤ 20 m**

*Cubiertas con 10° < θ ≤ 30°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos: Zonas 1,2,3 | 0,60 | para A ≤ 1,0 m^2 |
| Positivos: Zonas 1,2,3 | 0,60 – 0,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos: Zonas 1,2,3 | 0,40 | para A > 10 m^2 |
| Negativos: Zona 1 | -1,60 | para A ≤ 1,0 m^2 |
| Negativos: Zona 1 | -1,60 + 0,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 1 | -1,40 | para A > 10 m^2 |
| Negativos: Zona 2 | -2,20 | para A ≤ 1,0 m^2 |
| Negativos: Zona 2 | -2,20 + 0,50 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 2 | -1,70 | para A > 10 m^2 |
| Negativos: Zona 3 | -2,70 | para A ≤ 1,0 m^2 |
| Negativos: Zona 3 | -2,70 + 1,00 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 3 | -1,70 | para A > 10 m^2 |

*Cubiertas con 30° < θ ≤ 45°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos: Zonas 1,2,3 | 1,00 | para A ≤ 1,0 m^2 |
| Positivos: Zonas 1,2,3 | 1,00 – 0,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos: Zonas 1,2,3 | 0,80 | para A > 10 m^2 |
| Negativo: Zona 1 | -2,00 | para A ≤ 1,0 m^2 |
| Negativo: Zona 1 | -2,00 + 0,90 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativo: Zona 1 | -1,10 | para A > 10 m^2 |
| Negativos: Zona 2 | -2,50 | para A ≤ 1,0 m^2 |
| Negativos: Zona 2 | -2,50 + 0,80 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 2 | -1,70 | para A > 10 m^2 |
| Negativos: Zona 3 | -2,60 | para A ≤ 1,0 m^2 |
| Negativos: Zona 3 | -2,60 + 0,90 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 3 | -1,70 | para A > 10 m^2 |

**Figura 7 A. Cubiertas de una pendiente con h ≤ 20 m**

*Cubiertas con 3° < θ ≤ 10°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos: Todas las Zonas | 0,30 | para A ≤ 1,0 m^2 |
| Positivos: Todas las Zonas | 0,30 – 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos: Todas las Zonas | 0,20 | para A > 10 m^2 |
| Negativos: Zona 1 | -1,10 | para cualquier A |
| Negativos: Zona 2 | -1,30 | para A ≤ 1,0 m^2 |
| Negativos: Zona 2 | -1,30 + 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 2 | -1,20 | para A > 10 m^2 |
| Negativos: Zona 2' | -1,60 | para A ≤ 1,0 m^2 |
| Negativos: Zona 2' | -1,60 + 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 2' | -1,50 | para A > 10 m^2 |
| Negativos: Zona 3 | -1,80 | para A ≤ 1,0 m^2 |
| Negativos: Zona 3 | -1,80 + 0,60 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 3 | -1,20 | para A > 10 m^2 |
| Negativos: Zona 3' | -2,60 | para A ≤ 1,0 m^2 |
| Negativos: Zona 3' | -2,60 + 1,00 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 3' | -1,60 | para A > 10 m^2 |

*Cubiertas con 10° < θ ≤ 30°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos: Todas las Zonas | 0,40 | para A ≤ 1,0 m^2 |
| Positivos: Todas las Zonas | 0,40 – 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos: Todas las Zonas | 0,30 | para A > 10 m^2 |
| Negativos: Zona 1 | -1,30 | para A ≤ 1,0 m^2 |
| Negativos: Zona 1 | -1,30 + 0,20 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 1 | -1,10 | para A > 10 m^2 |

*Cubiertas con 10° < θ ≤ 30° (continuación de la Figura 7 A)*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Negativos: Zona 2 | -1,60 | para A ≤ 1,0 m^2 |
| Negativos: Zona 2 | -1,60 + 0,40 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 2 | -1,20 | para A > 10 m^2 |
| Negativos: Zona 3 | -2,90 | para A ≤ 1,0 m^2 |
| Negativos: Zona 3 | -2,90 + 0,90 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 3 | -2,00 | para A > 10 m^2 |

**Figura 7 B. Cubiertas en diente de sierra con h ≤ 20 m**

*Cubiertas con 10° < θ ≤ 30°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos: Zona 1 | 0,70 | para A ≤ 1,0 m^2 |
| Positivos: Zona 1 | 0,70 – 0,1766 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Positivos: Zona 1 | 0,40 | para A > 50 m^2 |
| Positivos: Zona 2 | 1,10 | para A ≤ 1,0 m^2 |
| Positivos: Zona 2 | 1,10 – 0,30 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos: Zona 2 | 0,80 | para A > 10 m^2 |
| Positivos: Zona 3 | 0,80 | para A ≤ 1,0 m^2 |
| Positivos: Zona 3 | 0,80 – 0,10 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Positivos: Zona 3 | 0,70 | para A > 10 m^2 |
| Negativos: Zona 1 | -2,20 | para A ≤ 1,0 m^2 |
| Negativos: Zona 1 | -2,20 + 0,6475 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 1 | -1,10 | para A > 50 m^2 |
| Negativos: Zona 2 | -3,20 | para A ≤ 1,0 m^2 |
| Negativos: Zona 2 | -3,20 + 0,9418 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 2 | -1,60 | para A > 50 m^2 |
| Negativos: Zona 3 (tramo A) | -4,10 | para A ≤ 1,0 m^2 |
| Negativos: Zona 3 (tramo A) | -4,10 + 0,40 log A | para 1,0 m^2 < A ≤ 10 m^2 |
| Negativos: Zona 3 (tramo A) | -5,9891 + 2,2891 log A | para 10 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 3 (tramo A) | -2,10 | para A > 50 m^2 |
| Negativos: Zona 3 (tramos BCD) | -2,60 | para A ≤ 10 m^2 |
| Negativos: Zona 3 (tramos BCD) | -3,60 + 1,000 log A | para 10 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 3 (tramos BCD) | -1,90 | para A > 50 m^2 |

**Figura 8. Cubiertas y paredes para edificios con h > 20 m**

*Cubiertas con θ ≤ 10°*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Negativos: Zona 1 | -1,40 | para A ≤ 1,0 m^2 |
| Negativos: Zona 1 | -1,40 + 0,2943 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 1 | -0,90 | para A > 50 m^2 |
| Negativos: Zona 2 | -2,30 | para A ≤ 1,0 m^2 |
| Negativos: Zona 2 | -2,30 + 0,4120 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 2 | -1,60 | para A > 50 m^2 |
| Negativos: Zona 3 | -3,20 | para A ≤ 1,0 m^2 |
| Negativos: Zona 3 | -3,20 + 0,5297 log A | para 1,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 3 | -2,30 | para A > 50 m^2 |

*Paredes para todo θ*

| Signo y zonas | (GC_p) | Área efectiva A |
|---|---|---|
| Positivos: Zonas 4 y 5 | 0,90 | para A ≤ 2,0 m^2 |
| Positivos: Zonas 4 y 5 | 0,9646 – 0,2146 log A | para 2,0 m^2 < A ≤ 50 m^2 |
| Positivos: Zonas 4 y 5 | 0,60 | para A > 50 m^2 |
| Negativos: Zona 4 | -0,90 | para A ≤ 2,0 m^2 |
| Negativos: Zona 4 | -0,9431 + 0,1431 log A | para 2,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 4 | -0,70 | para A > 50 m^2 |
| Negativos: Zona 5 | -1,80 | para A ≤ 2,0 m^2 |
| Negativos: Zona 5 | -1,9723 + 0,5723 log A | para 2,0 m^2 < A ≤ 50 m^2 |
| Negativos: Zona 5 | -1,00 | para A > 50 m^2 |
