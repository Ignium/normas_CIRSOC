# Capítulo 23. Método puntal-tensor

*Reglamento CIRSOC 201-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 443–460.*

## 23.1. Alcance

> **Comentario C 23.1.** Alcance. Una discontinuidad en la distribución de tensiones se produce en un cambio de geometría de un elemento estructural o en una carga o reacción concentrada. El principio de Saint Venant señala que las tensiones debidas a cargas axiales y flexión se acercan a una distribución lineal a una distancia aproximadamente igual a la altura total del elemento, h, lejos de la discontinuidad. Por esta razón, se supone que las discontinuidades se extienden una distancia h medida desde la sección donde se produce la carga o el cambio de geometría.
>
> Las zonas sombreadas en la Figura C 23.1(a) y (b) muestran las discontinuidades geométricas típicas en Regiones-D (Schlaich et al., 1987). La hipótesis que las secciones planas permanecen planas presentada en el artículo 22.2.1.2 no es aplicable en estas regiones. En general, cualquier parte de un elemento localizada por fuera de una Región-D se denomina una Región-B donde la hipótesis de secciones planas permaneciendo planas de la teoría de flexión puede ser aplicada. El método de diseño de puntal-tensor, como se describe en este capítulo, se basa en la hipótesis que las Regiones-D pueden analizarse y diseñarse utilizando un reticulado ideal con uniones articuladas compuesto por puntales y tensores conectados en los nodos.
>
> El reticulado ideal especificado en el artículo 23.2.1, que conforma la base del método de puntal-tensor, no se desarrolló para ser utilizado en reticulados como tales debido a los efectos secundarios, como momentos, que no se incluyen en el modelo.
>
> **Figura C 23.1(a). Regiones-D y discontinuidades.**
>
> ![](../figuras/fig-C23.1a.jpg)
>
> *Descripción de la figura:* (a) discontinuidades geométricas: las regiones-D (sombreadas) se extienden una distancia igual a la altura del elemento ($h$, $h_1$ o $h_2$) a cada lado de la discontinuidad: cambios bruscos de altura (rebajes), aberturas en el alma, esquinas de pórticos y fundaciones bajo columnas.
>
> **Figura C 23.1(b). Regiones-D y discontinuidades.**
>
> ![](../figuras/fig-C23.1b.jpg)
>
> *Descripción de la figura:* (b) discontinuidades geométricas y de cargas: extremos de vigas sobre apoyos (región-D de longitud $h$), cargas concentradas (región-D de longitud $2h$ centrada en la carga), vigas de gran altura cargadas uniformemente y columnas con ménsulas cortas, donde la región-D se extiende una distancia $h$ por encima y por debajo de la ménsula.

**23.1.1.** Este capítulo se aplica al diseño de elementos de hormigón estructural, o regiones de estos elementos, donde la carga o discontinuidad geométrica provoca una distribución no lineal de la deformación unitaria dentro de la sección transversal.

**23.1.2.** Cualquier elemento de hormigón estructural, o región de discontinuidad en un elemento, se puede diseñar modelando el elemento o región como un reticulado idealizado de acuerdo con los requisitos de este capítulo.

## 23.2. Generalidades

**23.2.1.** Los modelos puntal-tensor deben consistir en puntales y tensores conectados en zonas nodales para formar un reticulado ideal en dos o tres dimensiones.

> **Comentario C 23.2.1.** En el reticulado ideal, los puntales son los elementos a compresión, los tensores son los elementos a tracción y los nodos son las uniones del reticulado. Las cargas uniformemente distribuidas se idealizan como una serie de cargas concentradas aplicadas en los nodos. De igual forma, la armadura distribuida generalmente se idealiza como unidades de tensores representando grupos de barras o alambres individuales. Los detalles del uso de los modelos puntal-tensor se encuentran en Schlaich et al. (1987), Collins and Mitchell (1991), MacGregor (1997), FIP (1999), Menn (1986), Muttoni et al. (1997), y ACI 445R. En las publicaciones ACI SP-208 (Reineck, 2002) y ACI SP-273 (Reineck and Novak, 2010) se dan ejemplos de diseño de modelos puntal-tensor. El proceso de diseño por el método de puntal-tensor para resistir las fuerzas impuestas que actúan sobre y dentro de una Región-D se denomina método del puntal-tensor y consta de los siguientes cuatro pasos:
>
> (1) Definir y aislar cada Región-D.
>
> (2) Calcular las fuerzas resultantes en las fronteras de cada Región-D.
>
> (3) Seleccionar un modelo y calcular las fuerzas resultantes en los puntales y tensores para transferir estas fuerzas resultantes a través de la Región-D. Los ejes de los puntales y tensores se seleccionan para que coincidan aproximadamente con los ejes de los campos de compresión y de tracción, respectivamente.
>
> (4) Diseñar los puntales, tensores y zonas nodales de tal manera que tengan resistencia suficiente. Los anchos efectivos de los puntales y zonas nodales se determinan considerando las resistencias efectivas del hormigón definidas en los artículos 23.4.3 y 23.9.2. Se dimensiona la armadura para los tensores considerando las resistencias del acero definidas en los artículos 23.7.2. La armadura debería anclarse en o más allá de las zonas nodales.
>
> Los componentes de un modelo puntal-tensor de una viga de gran altura simplemente apoyada sobre la que actúa una carga concentrada se presentan en la Figura C 23.2.1. Las dimensiones de la sección transversal de un puntal o tensor se designan espesor y ancho y ambos son perpendiculares al eje del puntal o tensor. El espesor es perpendicular al plano del modelo tensor-puntal y el ancho está contenido dentro del plano del modelo puntal-tensor. Un tensor consiste en armadura pretensada o no pretensada más una porción del hormigón que lo circunda concéntrica con el eje del tensor. El hormigón que lo circunda se incluye para definir la zona donde deben anclarse las fuerzas de los tensores. El hormigón de un tensor no se usa para resistir la fuerza axial del tensor. Aunque no se considera de manera explícita en el diseño, el hormigón circundante reducirá las elongaciones del tensor, especialmente bajo cargas de servicio.
>
> **Figura 23.2.1. Descripción del modelo puntal-tensor.**
>
> ![](../figuras/fig-23.2.1.jpg)
>
> *Descripción de la figura:* viga de gran altura simplemente apoyada con una carga concentrada: puntales de borde e interiores inclinados (ángulo $\theta$) que transmiten la carga a los apoyos, un tensor horizontal inferior entre apoyos y zonas nodales en los encuentros de puntales y tensor.

**23.2.2.** Para determinar la geometría del reticulado ideal, se deben considerar las dimensiones de los puntales, tensores, zonas nodales, áreas de reacción y apoyos.

> **Comentario C 23.2.2.** Los puntales, tensores y zonas nodales que conforman el modelo puntal-tensor tienen todos anchos finitos, típicamente en el plano del modelo, y espesores, típicamente en la dimensión fuera del plano de la estructura, los cuales deberían tenerse en cuenta al seleccionar las dimensiones del reticulado. Las Figuras C 23.2.2(a) y (b) muestran un nodo y su zona nodal correspondiente. Las fuerzas verticales y horizontales equilibran la fuerza en el puntal inclinado.
>
> Si más de tres fuerzas actúan en una zona nodal, en un modelo puntal-tensor bidimensional, como se aprecia en la Figura C 23.2.2(a), se sugiere resolver algunas de las fuerzas en una sola resultante de tal manera que se cuente solo con tres fuerzas que se intersectan. Las fuerzas de los puntales que actúan sobre las caras A-E y C-E en la Figura C 23.2.2(a) pueden ser reemplazadas por una sola fuerza que actúa sobre la cara A-C, como se muestra en la Figura C 23.2.2(b). Esta fuerza pasa a través del nodo en D.
>
> Alternativamente, el modelo puntal-tensor puede ser analizado suponiendo que las fuerzas de los puntales actúan a través del nodo en D, como se muestra en la Figura C 23.2.2(c). En este caso, las fuerzas en los dos puntales del lado derecho del nodo D pueden ser resueltas en una sola fuerza que actúe a través del punto D, como se aprecia en la Figura C 23.2.2(d).
>
> Si el ancho del apoyo en la dirección perpendicular al elemento es menor que el ancho del elemento, se puede requerir armadura transversal para evitar la falla por hendimiento vertical en el plano del nodo. Esto puede ser modelado usando un modelo puntal-tensor transversal.
>
> **Figura C 23.2.2. Resolución de las fuerzas en una zona nodal.**
>
> ![](../figuras/fig-C23.2.2.jpg)
>
> *Descripción de la figura:* (a) los puntales A-E y C-E pueden reemplazarse por A-C; (b) tres puntales actuando en una zona nodal (zona nodal triangular ABC con el nodo D); (c) cuatro fuerzas actuando en el nodo D; (d) las fuerzas actuando a la derecha en (c) resueltas en una sola resultante.

**23.2.3.** Los modelos puntal-tensor deben ser capaces de transferir todas las cargas mayoradas a los apoyos o Regiones-B adyacentes.

> **Comentario C 23.2.3.** Los resultados de un análisis por el método de puntal-tensor representan la frontera inferior de los estados límites de resistencia. El artículo 23.5.1 requiere armaduras distribuidas en las Regiones D diseñadas por medio de este capítulo, a menos que los puntales estén restringidos lateralmente. El uso de armadura distribuida para Regiones-D mejora el comportamiento en servicio. Además, el ancho de las fisuras en un tensor puede controlarse usando los requisitos del artículo 24.3.2, suponiendo que el tensor está embebido en un prisma de hormigón correspondiente al área del tensor definido en el artículo C 23.8.1.

**23.2.4.** Las fuerzas internas en el modelo puntaltensor deben estar en equilibrio con las cargas aplicadas y las reacciones.

**23.2.5.** Se permite que los tensores atraviesen los puntales y otros tensores.

**23.2.6.** Los puntales deben intersectarse o superponerse sólo en los nodos.

> **Comentario C 23.2.6.** Por definición, una zona nodal hidrostática presenta tensiones iguales en las caras cargadas y estas caras son perpendiculares al eje de los puntales y tensores que actúan en el nodo. Este tipo de nodo se considera una zona nodal hidrostática porque las tensiones en el plano son iguales en todas direcciones. Estrictamente hablando, esta terminología es incorrecta porque las tensiones en el plano no son iguales a las tensiones fuera del plano.
>
> La parte (i) de la Figura C 23.2.6a muestra una zona nodal C-C-C. Si las tensiones en las caras de la zona nodal son iguales en los tres puntales, la relación de las longitudes de los lados de la zona nodal, w_{n1}: w_{n2}: w_{n3} tiene las mismas proporciones que las tres fuerzas C_1: C_2: C_3.
>
> Una zona nodal C-C-T puede ser representada como una zona nodal hidrostática si se supone que el tensor se extiende a través del nodo para ser anclado mediante una placa en el lado más alejado del nodo, como lo muestra en la Figura C 23.2.6a(ii), siempre y cuando el tamaño de la placa lleve a tensiones de aplastamiento iguales a las tensiones en los puntales. La placa de apoyo del lado izquierdo de la Figura C 23.2.6a(ii) corresponde a un anclaje de tensor real. La fuerza del tensor puede ser anclada a una placa o por medio de elementos embebidos tales como barras rectas [Figura C 23.2.6a(iii)], barras con cabeza o con gancho. Para nodos que no sean hidrostáticos, la cara con las mayores tensiones controlará las dimensiones del nodo.
>
> Las áreas con sombreado claro en la Figura C 23.2.6b corresponden a zonas nodales extendidas. Una zona nodal extendida es aquella parte de un elemento circunscrita por la intersección del ancho efectivo del puntal, w_s, y el ancho efectivo del tensor, w_t.
>
> Para satisfacer el equilibrio en el modelo puntal-tensor, deberían actuar al menos tres fuerzas en cada nodo, como se aprecia en la Figura C 23.2.6c. Los nodos se clasifican de acuerdo con los signos de estas fuerzas. Un nodo C-C-C resiste tres fuerzas de compresión, un nodo C-C-T resiste dos fuerzas de compresión y una fuerza de tracción, y un nodo C-T-T resiste una fuerza de compresión y dos fuerzas de tracción.
>
> **Figura C 23.2.6a. Nodos hidrostáticos.**
>
> ![](../figuras/fig-C23.2.6.jpg)
>
> *Descripción de la figura:* (i) geometría de una zona nodal hidrostática con tres puntales $C_1$, $C_2$, $C_3$ cuyas caras $w_{n1}$, $w_{n2}$, $w_{n3}$ son perpendiculares a los ejes de los puntales; (ii) fuerza de tracción $T$ anclada por una placa: el tensor de ancho $w_t$ se equilibra con los puntales $C_1$ (ancho $w_s$) y $C_2$; (iii) fuerza de tracción anclada por empotramiento: la armadura del tensor se ancla una longitud $\ell_{anc}$ (ver art. C 23.8.2) más allá de la sección crítica para el anclaje.
>
> **Figura C 23.2.6b. Zona nodal extendida que muestra los efectos de la distribución de la fuerza.**
>
> **Figura C 23.2.6c. Clasificación de nodos.**
>
> ![](../figuras/fig-C23.2.6-p448C1.jpg)
>
> *Descripción de las figuras:* (b) zona nodal extendida sobre un apoyo de longitud $\ell_b$ con un puntal inclinado $\theta$ y un tensor $T$: (i) una capa de armadura con $w_t = 2c_b$; (ii) armadura distribuida en una altura $w_t$. El ancho del puntal es $w_s = w_t\cos\theta + \ell_b\,\mathrm{sen}\,\theta$; la armadura del tensor se ancla una longitud $\ell_{anc}$ (ver art. C 23.8.2) medida hasta la sección crítica para el anclaje. (c) clasificación de nodos: (i) nodo C-C-C (tres compresiones); (ii) nodo C-C-T (dos compresiones y una tracción); (iii) nodo C-T-T (una compresión y dos tracciones).

**23.2.7.** El ángulo entre los ejes de cualquier puntal y de cualquier tensor entrando al mismo nodo debe ser al menos 25º.

> **Comentario C 23.2.7.** El ángulo entre los ejes de un puntal y un tensor que actúa en un nodo debería ser lo suficientemente grande para mitigar la fisuración y evitar las incompatibilidades debidas al acortamiento de los puntales y alargamiento de los tensores que ocurren aproximadamente en la misma dirección. Esta limitación del ángulo impide modelar el corte en vigas esbeltas usando puntales inclinados a menos de 25º con respecto al acero longitudinal (Muttoni et al., 1997).
>
> En algunos casos, los modelos puntal-tensor pueden ajustarse para cumplir este requisito sin excluir la armadura transversal ubicada cerca de cargas concentradas o reacciones como se ilustra en la Figura C 23.2.7.
>
> **Figura C 23.2.7. Modelo puntal-tensor de una entalladura ilustrando el ajuste requerido para cumplir con el artículo 23.2.7.**
>
> ![](../figuras/fig-C23.2.7.jpg)
>
> *Descripción de la figura:* (a) modelo puntal-tensor inválido de un extremo con entalladura (nodos a–g): el puntal a-b forma un ángulo menor que 25° con el tensor, lo que no se permite. (b) modelo ajustado para satisfacer el art. 23.2.7: se reubica el nodo b' de modo que el ángulo sea mayor que 25°. Nota: la armadura de suspensión se ancla alrededor de las barras superiores del elemento.
>
> 23.2.7.

**23.2.8.** Los efectos de pretensado deben incluirse en los modelos puntal-tensor como cargas externas con factores de carga de acuerdo con el artículo 5.3.11. Para elementos pretesados, se permite suponer que la fuerza de pretensado se aplica al final de la longitud de transferencia del cordón.

> **Comentario C 23.2.8.** El flujo de las fuerzas en el modelo puntal-tensor no es realista si los efectos del pretensado no se consideran como cargas externas. El incluir los efectos del pretensado como cargas externas se requiere para identificar regiones donde los efectos de otras cargas externas exceden las fuerzas de precompresión y viceversa. Los efectos del pretensado se simulan por medio de cargas concentradas en los anclajes y cargas transversales equivalentes al efecto de desviación y curvatura de los cordones. Se requieren diferentes factores de carga, de acuerdo con el artículo 5.3.11, dependiendo de los efectos de pretensado en el modelo puntal-tensor. La aplicación de la fuerza de pretensado al final de la longitud de transferencia podría requerir un estribo de barra corrugada donde la fuerza de pretensado se transfiere.

**23.2.9.** Las vigas de gran altura diseñadas usando el método puntal-tensor deben cumplir con los artículos 9.9.2.1, 9.9.3.1 y 9.9.4.

**23.2.10.** Las ménsulas y cartelas con una relación de luz de corte a altura a_v / d < 2,0, diseñadas usando el método puntal-tensor, deben cumplir con los artículos 16.5.2, 16.5.6 y la ecuación (23.2.10).

$$ A_{sc} ≥ 0,04 (f'_c / f_y) (b_w d) \tag{23.2.10} $$

**23.2.11.** Los requisitos de corte por fricción del artículo 22.9 deben aplicar solo donde sea apropiado considerar transferencia de corte a través de cualquier plano dado, tal como una fisura existente o potencial, una interfaz entre materiales disímiles, o una interfaz entre dos hormigones construidos en diferente momento.

> **Comentario C 23.2.11.** Una junta de construcción entre una ménsula y la cara de la columna es un ejemplo de una interfaz donde los requisitos de corte por fricción del artículo 22.9 son aplicables.

**23.2.12.** Los elementos diseñados utilizando modelos puntal-tensor que son parte del sistema de resistencia ante fuerzas sísmicas deben cumplir los requisitos adicionales del artículo 23.11, en caso de

que sea aplicable.

## 23.3. Resistencia de cálculo

**23.3.1.** Para cada combinación de mayoración de carga aplicable, la resistencia de cálculo de los puntales, tensores y zonas nodales en un modelo puntal-tensor debe cumplir con φS_n ≥ U, incluyendo (a) hasta (c):

(a) Puntales: φF_{ns} ≥ F_{us}

(b) Tensores: φF_{nt} ≥ F_{ut}

(c) Zonas nodales: φF_{nn} ≥ F_{un}

> **Comentario C 23.3.1.** Las cargas mayoradas se aplican al modelo puntal-tensor, y luego se calculan las fuerzas en todos los puntales, tensores y zonas nodales. Si existen varias combinaciones de carga, cada una debería ser analizada por separado. Para un puntal, tensor o zona nodal dado, F_{us}, F_{ut} o F_{un} es la mayor fuerza en ese elemento para todos los casos de carga considerados.

**23.3.2.** El factor φ debe cumplir con el artículo 21.2.

## 23.4. Resistencia de los puntales

**23.4.1.** La resistencia nominal a la compresión de un puntal, F_{ns}, debe calcularse por medio de (a) o (b):

(a) Puntal sin armadura longitudinal

$$ F_{ns} = f_{ce} A_{cs} \tag{23.4.1a} $$

(b) Puntal con armadura longitudinal

$$ F_{ns} = f_{ce} A_{cs} + A'_s f'_s \tag{23.4.1b} $$

donde F_{ns} debe ser evaluado en los dos extremos del puntal y tomarse como el menor valor; A_{cs} es el área de la sección transversal en el extremo del puntal bajo consideración; f_{ce} está dado en el artículo 23.4.3; A'_s es el área efectiva de la armadura a compresión a lo largo del puntal y f'_s es la tensión en la armadura de compresión al nivel de resistencia nominal axial del puntal. Se puede tomar f'_s igual a f_y para armadura con f_y igual a 280 ó 420 MPa.

> **Comentario C 23.4.1.** El ancho de un puntal, w_s, usado para calcular A_{cs} es la dimensión perpendicular al eje del puntal en sus extremos. Este ancho del puntal se encuentra ilustrado en la Figura C 23.2.6a(i) y en la Figura C 23.2.6b. En las estructuras de dos dimensiones, como vigas de gran altura, el espesor de los puntales puede ser tomado como el espesor del elemento, excepto en los soportes de apoyo donde el espesor del puntal debe ser igual al menor espesor del elemento o del elemento soportante.
>
> La contribución de la armadura a la resistencia del puntal está dada por el último término de la ecuación (23.4.1b). La tensión f'_s en la armadura en un puntal en el estado de resistencia nominal puede obtenerse de las deformaciones específicas cuando el puntal se aplasta. Se deben cumplir los requisitos de detallado del artículo 23.6, incluyendo la armadura de confinamiento para prevenir el pandeo de la armadura del puntal.

**23.4.2.** La resistencia efectiva a la compresión del hormigón, f_{ce}, en un puntal debe calcularse de acuerdo con el artículo 23.4.3.

> **Comentario C 23.4.2.** En el diseño, los puntales normalmente son idealizados como elementos prismáticos en compresión. Cuando el área de un puntal difiere en sus extremos, ya sea por la diferencia de las resistencias de las zonas nodales en ambos extremos o por la diferencia de las longitudes de apoyo, el puntal se idealiza como un elemento trapezoidal en compresión.

**23.4.3.** La resistencia efectiva a la compresión del hormigón, f_{ce}, en un puntal se debe calcular por medio de:

$$ f_{ce} = 0,85 β_c β_s f'_c \tag{23.4.3} $$

donde β_s debe estar de acuerdo con Tabla

23.4.3(a) y β_c debe estar de acuerdo con la Tabla 23.4.3(b).

**Tabla 23.4.3(a). Coeficiente de puntal $\beta_s$**

| Ubicación del puntal | Tipo de puntal | Criterio | $\beta_s$ | |
|---|---|---|---|---|
| Elementos a tracción o zonas a tracción dentro de los elementos | Cualquiera | Todos los casos | 0,40 | (a) |
| Todos los otros casos | Puntales de borde | Todos los casos | 1,00 | (b) |
| Todos los otros casos | Puntales interiores | Armadura que cumple con (a) o (b) de la Tabla 23.5.1 | 0,75 | (c) |
| Todos los otros casos | Puntales interiores | Localizados en regiones que cumplen con 23.4.4 | 0,75 | (d) |
| Todos los otros casos | Puntales interiores | Nudos viga-columna | 0,75 | (e) |
| Todos los otros casos | Puntales interiores | Todos los otros casos | 0,40 | (f) |

**Tabla 23.4.3(b). Factor de modificación para confinamiento de puntales y nodos $\beta_c$**

| Ubicación | | $\beta_c$ | |
|---|---|---|---|
| • Extremo de un puntal conectado a un nodo que incluye una superficie de apoyo; • Nodo que incluye una superficie de apoyo | Menor de | $\sqrt{A_2/A_1}$, donde $A_1$ se define por la superficie de apoyo | (a) |
| | | 2,0 | (b) |
| Otros casos | | 1,0 | (c) |

> **Comentario C 23.4.3.** El coeficiente de resistencia 0,85 f'_c en la ecuación (23.4.3) representa la resistencia efectiva del hormigón bajo compresión sostenida, similar a la usada en las ecuaciones (22.4.2.2) y (22.4.2.3).
>
> El valor de β_s en la expresión (a) de la Tabla 23.4.3(a) aplica, por ejemplo, al modelo transversal de una viga con ménsula lateral en la zona inferior, utilizado para dimensionar la armadura de suspensión y de la ménsula lateral en la zona inferior, donde la tracción longitudinal en el ala reduce la resistencia de los puntales transversales. El valor bajo de β_s refleja que estos puntales necesitan transferir compresión en una zona donde las tensiones de tracción actúan perpendicularmente al plano del modelo puntal-tensor.
>
> El valor de β_s en la expresión (b) de la Tabla 23.4.3(a) aplica a los puntales de borde y resulta en un estado de tensiones que es comparable al bloque de compresiones rectangular en la zona de compresión de una viga o columna. Los puntales de borde no están sometidos a tracción transversal y por lo tanto tienen una resistencia efectiva f_{ce} más alta que los puntales interiores (Figura C 23.2.1).
>
> El valor de β_s en la expresión (c) de la Tabla 23.4.3(a) refleja el efecto benéfico de la armadura distribuida.
>
> El valor de β_s en la expresión (d) de la Tabla 23.4.3(a) aplica a puntales interiores en regiones con suficiente resistencia a la tracción diagonal para cumplir con la ecuación (23.4.4).
>
> El valor de β_s en la expresión (e) de la Tabla 23.4.3(a) refleja los requisitos para armadura o confinamiento en nudos viga-columna del Capítulo 15.
>
> El valor de β_s en la expresión (f) de la Tabla 23.4.3(a) se redujo para inhibir una falla de tracción diagonal en regiones sin armadura transversal que no cumplen o no se evalúan bajo el artículo 23.4.4. La evaluación de los resultados de ensayos en la base de datos de corte del ACI en elementos sin armadura transversal indica que las fallas por tracción diagonal se pueden evitar si los puntales se dimensionan con base en un β_s de 0,4 (Reineck and Todisco, 2014). La base de datos de ACI para corte incluye resultados de ensayos de especímenes con un d promedio de 380 mm y que no exceden 960 mm; por lo tanto, el efecto de tamaño no se esperaría que reduzca significativamente la resistencia de elementos de este tamaño. Debido a que el efecto de tamaño podría ser significativo para elementos de mayor altura sin armadura transversal, se consideró apropiado exigir la evaluación por medio de la ecuación (23.4.4).
>
> La influencia del confinamiento del hormigón en la resistencia efectiva a compresión de un puntal o nodo se tiene en cuenta por medio de β_c. La superficie de apoyo puede ser una placa de apoyo o el área de una carga de compresión bien definida de otro elemento, como puede ser una columna. Es el mismo efecto de confinamiento que se utiliza en zonas de apoyo en el artículo 22.8.3. El incremento en la resistencia a la compresión asociado con el confinamiento generado por el hormigón circundante en un modelo puntal-tensor está descrito por Tuchscherer et al. (2010) y Breen et al. (1994).

**23.4.4.** Si el uso de β_s de 0,75 está basado en la fila (d) de la Tabla 23.4.3(a), las dimensiones del elemento deben definirse para cumplir con la ecuación (23.4.4), donde λ_s se define en el artículo 23.4.4.1.

$$ V_u \le \phi\,0{,}42\tan(\theta)\,\lambda\,\lambda_s\sqrt{f'_c}\,b_w d \tag{23.4.4} $$

> **Comentario C 23.4.4.** La ecuación (23.4.4) tiene como intención inhibir una falla por tracción diagonal. En regiones de discontinuidad, la resistencia a tracción diagonal aumenta en la medida que el ángulo del puntal aumenta. Para puntales muy inclinados V_u podría exceder: φ 0,85 λ λ_s √f'_c b_w d

**23.4.4.1.** El factor de modificación por efecto de tamaño λ_s, debe determinarse por medio de (a) o (b) según aplique:

(a) Si la armadura distribuida se coloca de acuerdo con el artículo 23.5, λ_s, debe tomarse como 1,0.

(b) Si la armadura distribuida no se coloca de acuerdo con el artículo 23.5, λ_s, debe tomarse de acuerdo con la ecuación (23.4.4.1).

$$ \lambda_s = \sqrt{\frac{2}{(1 + 0{,}004\,d)}} \tag{23.4.4.1} $$

donde d está en mm.

## 23.5. Armadura distribuida mínima

> **Comentario C 23.5.** Armadura distribuida mínima. El método puntal tensor se deriva del teorema del límite inferior de plasticidad; por lo tanto, un elemento diseñado utilizando este método requiere suficiente armadura para promover una redistribución de las fuerzas internas en el estado fisurado (Marti, 1985). Además de permitir la redistribución de fuerzas, la armadura distribuida controla la fisuración ante cargas de servicio y conduce a un comportamiento dúctil (Smith and Vantsiotis, 1982; Rogoswky et al., 1986, Tan et al., 1977).
>
> Los puntales interiores usualmente se orientan paralelos a los campos de tensiones de compresión y están, por esta razón, orientados perpendicularmente a los campos de tensiones de tracción. Pueden desarrollarse tensiones de tracción a través del puntal donde las tensiones de compresión se esparcen hacia afuera a lo largo de la longitud del puntal. La armadura distribuida mínima ayuda a controlar la fisuración causada por estas tensiones de tracción.
>
> La cuantía de armadura distribuida requerida por el artículo 23.5.1 es el total en ambas caras además de cualquier capa interior colocada en elementos más anchos. La Figura C 23.5.1 ilustra la armadura distribuida unidireccional atravesando puntales interiores a un ángulo α_1.
>
> Aunque la armadura distribuida mínima no se requiere donde los puntales interiores están restringidos lateralmente, la armadura distribuida es benéfica en regiones de discontinuidad grande. Una ménsula continua que apoya una losa es un ejemplo de una región de discontinuidad que incluye puntales que están restringidos lateralmente de acuerdo con el artículo 23.5.3(a). Los cabezales de pilotes y vigas repisa que sostienen cargas concentradas son ejemplos de regiones de discontinuidad que incluyen puntales que están restringidos lateralmente de acuerdo con el artículo 23.5.3(b). Las caras laterales del puntal en el artículo 23.5.3(b) son las caras paralelas al plano del modelo. En cabezales de pilotes evaluados utilizando modelos puntal-tensor tridimensionales, el plano del modelo en el artículo 23.5.3 se define por medio del puntal bajo estudio y el pilote a que se conecta.
>
> **Figura C 23.5.1. Armadura distribuida cruzando puntales interiores.**
>
> ![](../figuras/fig-C23.5.1.jpg)
>
> *Descripción de la figura:* ménsula corta con carga $V_u$ y $N_{uc}$, dos puntales interiores inclinados que forman ángulos $\alpha_1$ con la armadura distribuida horizontal. Notar que $\alpha_1$ es diferente para los dos puntales; la cantidad mínima de armadura distribuida es controlada por el menor ángulo $\alpha_1$.

**23.5.1.** En regiones D diseñadas utilizando el método de puntal-tensor, debe colocarse una armadura mínima distribuida atravesando los ejes de puntales interiores de acuerdo con la Tabla 23.5.1.

**Tabla 23.5.1. Armadura distribuida mínima**

| Restricción lateral del puntal | Configuración de la armadura | Cuantía mínima de la armadura distribuida | |
|---|---|---|---|
| Sin restricción | Disposición ortogonal | 0,0025 en cada dirección | (a) |
| Sin restricción | Armadura en una dirección cruzando el puntal con un ángulo $\alpha_1$ | $\dfrac{0{,}0025}{\mathrm{sen}^2\alpha_1}$ | (b) |
| Restringido | No se requiere armadura distribuida | | (c) |

**23.5.2.** La armadura distribuida requerida por el artículo 23.5.1 debe cumplir con (a) y (b):

(a) La separación no debe exceder 300 mm.

(b) El ángulo α_1 no debe ser menor de 40º.

**23.5.3.** Los puntales se consideran restringidos lateralmente si están restringidos perpendicularmente al plano del modelo puntal-tensor de acuerdo con (a), (b) o (c):

(a) La región de discontinuidad es continua en el plano perpendicular al modelo puntal-tensor.

(b) El hormigón que restringe al puntal se extiende más allá de la cara del puntal a cada lado una distancia no menor a la mitad del ancho del puntal.

(c) El puntal está en un nudo que está restringido de acuerdo con el artículo 15.2.8.

**23.5.4.** La armadura requerida en el artículo 23.5.1 debe anclarse más allá de la extensión del puntal de acuerdo con el artículo 25.4.

## 23.6. Detallado de la armadura del puntal

**23.6.1.** La armadura a compresión en el puntal debe colocarse paralela al eje de éste y debe estar confinada por estribos cerrados que cumplan con el artículo 23.6.3 ó por zunchos en espiral de acuerdo con el artículo 23.6.4.

> **Comentario C 23.6.1.** Ver artículo C 23.4.1.

**23.6.2.** La armadura de compresión en los puntales debe anclarse para desarrollar f'_s en la cara de la zona nodal donde f'_s se calcula de acuerdo con el artículo 23.4.1.

**23.6.3.** Los estribos cerrados que envuelven a la armadura a compresión en los puntales debe cumplir con los requisitos de detallado del artículo 25.7.2 y con los requisitos de los artículos 23.6.3.1 a 23.6.3.3.

**23.6.3.1.** La separación de los estribos cerrados, s, a lo largo del puntal no debe exceder el menor de (a) hasta (c):

(a) La menor dimensión de la sección transversal del puntal.

(b) 48d_b de la barra o alambre de los estribos cerrados.

(c) 16d_b de la armadura sometida a compresión.

**23.6.3.2.** El primer estribo cerrado debe colocarse a no más de 0,5 s desde la cara de la zona nodal en cada extremo del puntal.

**23.6.3.3.** Los estribos cerrados deben disponerse de tal forma que cada barra longitudinal de esquina y barra alterna tenga arriostramiento lateral aportado por ganchos suplementarios o por la esquina de un estribo cerrado con ganchos de un ángulo no mayor de 135º. Ninguna barra longitudinal debe estar separada a más de 15d_{be} o 150 mm libres medidos a lo largo del estribo a cada lado de la barra arriostrada lateralmente.

> **Comentario C 23.6.3.3.** Ver artículo C 25.7.2.3.

**23.6.4.** Los zunchos en espiral que envuelven la armadura a compresión en los puntales deben cumplir con los requisitos del artículo 25.7.3.

## 23.7. Resistencia de los tensores

**23.7.1.** La armadura de los tensores puede ser pretensada o no pretensada.

**23.7.2.** La resistencia nominal a tracción de un tensor, F_{nt}, debe calcularse como:

$$ F_{nt} = A_{ts} f_y + A_{tp} Δf_p \tag{23.7.2} $$

donde A_{tp} es igual a cero para los elementos no pretensados.

> **Comentario C 23.7.2.** La resistencia del tensor del artículo 23.7.2 se basa en que cualquier efecto del pretensado se trata como una carga externa de acuerdo con lo requerido en el artículo 23.2.8. La resistencia total de un tensor pretensado es A_{tp} (f_{se} + Δf_p).

**23.7.2.1.** En la ecuación (23.7.2), se permite tomar Δf_p igual a 420 MPa para la armadura pretensada adherente e igual a 70 MPa para la armadura pretensada no adherente. Se permiten otros valores de Δf_p cuando se justifiquen por medio de análisis, pero Δf_p no debe tomarse mayor que (f_{py} - f_{se}).

## 23.8. Detallado de la armadura de los tensores

**23.8.1.** En el modelo puntal-tensor, el eje del centro de gravedad de la armadura en un tensor debe coincidir con el eje del tensor supuesto.

> **Comentario C 23.8.1.** El ancho efectivo del tensor supuesto en el diseño, w_t, puede variar entre los límites siguientes, dependiendo de la distribución de la armadura del tensor:
>
> (a) Si las barras en el tensor están colocadas en una sola capa, el ancho efectivo del tensor puede ser tomado como el diámetro de las barras en el tensor más dos veces el recubrimiento medido con respecto a la superficie de las barras, como se aprecia en la Figura C 23.2.6b(i).
>
> (b) Un límite superior práctico del ancho del tensor puede tomarse como el ancho correspondiente a una zona nodal hidrostática, calculado como: w_{t,max} = F_{nt} / (f_{ce} b_s), donde f_{ce} se calcula para la zona nodal de acuerdo con el artículo 23.9.2.
>
> Si el ancho del tensor excede el valor de (a), la armadura del tensor debería distribuirse de forma aproximadamente uniforme sobre el ancho y espesor del tensor, como se ve en la Figura C 23.2.6b(ii).

**23.8.2.** La armadura del tensor debe anclarse mediante dispositivos mecánicos, anclajes de postesado, ganchos estándar o mediante el anclaje de barras rectas, de acuerdo con el artículo 23.8.3, excepto en tensores extendiéndose desde nodos de barra curva diseñados de acuerdo con el artículo 23.10.

> **Comentario C 23.8.2.** Con frecuencia, el anclaje de los tensores requiere una atención especial en las zonas de nodos de ménsulas o en las zonas nodales adyacentes a los apoyos exteriores de vigas de gran altura. La armadura en un tensor debería anclarse antes de que salga de la zona nodal extendida en el punto definido por la intersección del centro de gravedad de las barras del tensor y las extensiones del contorno, ya sea del puntal o del área de apoyo. Esta longitud es ℓ_{anc}. En la Figura C 23.2.6b, esto ocurre donde el contorno de la zona nodal extendida es atravesado por el centro de gravedad de la armadura del tensor. Parte del anclaje puede lograrse extendiendo la armadura a través de la zona nodal como lo muestra la Figura C 23.2.6a(iii) y la Figura C 23.2.6b, y anclándolo más allá de la zona nodal. Si el tensor se ancla usando ganchos de 90º, los ganchos deberían estar confinados dentro de armadura para evitar la fisuración a lo largo de la parte externa de los ganchos en la región de apoyo.
>
> En las vigas de gran altura, barras en forma de horquilla empalmadas con la armadura del tensor pueden ser empleadas para anclar las fuerzas de tracción en el tensor en los apoyos exteriores, siempre que el ancho de la viga sea lo suficientemente grande para acomodar dichas barras.
>
> La Figura C 23.8.2 muestra dos tensores anclados a una zona nodal. Se requiere anclarlos a partir de donde el centro de gravedad del tensor atraviesa el contorno de la zona nodal extendida.
>
> La longitud de anclaje de la armadura del tensor puede ser reducida por medio de ganchos, barras con cabeza, dispositivos mecánicos, confinamiento adicional o empalmándola con varias capas de barras más pequeñas.
>
> **Figura C 23.8.2. Zona nodal extendida de anclaje de dos tensores.**
>
> ![](../figuras/fig-C23.8.2.jpg)
>
> *Descripción de la figura:* nodo en el que se anclan un tensor vertical y uno horizontal ($T$) equilibrados por un puntal inclinado $C$ y una compresión $C$; se indican la zona nodal, la zona nodal extendida, el eje del puntal, el ancho del tensor $w_t$ y las longitudes de anclaje disponibles $\ell_{anc}$ de cada tensor dentro de la zona nodal extendida.

**23.8.3.** La fuerza en el tensor debe anclarse en cada dirección en el punto donde el centro de gravedad de la armadura del tensor sale de la zona nodal extendida.

## 23.9. Resistencia de las zonas nodales

**23.9.1.** La resistencia nominal a la compresión de una zona nodal, F_{nn}, debe calcularse por medio de:

$$ F_{nn} = f_{ce} A_{nz} \tag{23.9.1} $$

donde f_{ce} se encuentra definido en el artículo 23.9.2 ó el artículo 23.9.3 y A_{nz} se encuentra dado en el artículo 23.9.4 ó el artículo 23.9.5.

**23.9.2.** La resistencia efectiva a la compresión del hormigón en la cara de una zona nodal, f_{ce}, debe calcularse con:

$$ f_{ce} = 0,85 β_c β_n f'_c \tag{23.9.2} $$

donde el valor de β_n está dado en la Tabla 23.9.2 y β_c está de acuerdo con la Tabla 23.4.3(b).

**Tabla 23.9.2. Coeficiente $\beta_n$ para zonas nodales**

| Configuración de la zona nodal | $\beta_n$ | |
|---|---|---|
| Zonas nodales limitadas por puntales, áreas de apoyo, o ambas | 1,0 | (a) |
| Zonas nodales que anclan un tensor | 0,80 | (b) |
| Zonas nodales que anclan dos o más tensores | 0,60 | (c) |

> **Comentario C 23.9.2.** Los nodos en los modelos en dos dimensiones pueden clasificarse como se muestra en la Figura C 23.2.6c. La resistencia efectiva a la compresión de una zona nodal está dada por la ecuación (23.9.2), donde el valor β_n se da en la Tabla 23.9.2.
>
> Los valores menores de β_n reflejan el creciente grado de perturbación de las zonas nodales debido a la incompatibilidad de las deformaciones unitarias de tracción en los tensores y deformaciones unitarias de compresión en los puntales. La tensión en cualquier cara de la zona nodal o en cualquier sección a través de la zona nodal no debería exceder el valor dado por la ecuación (23.9.2).
>
> Como se describe en el artículo C 23.4.3, β_c tiene en cuenta el efecto del confinamiento del hormigón en la resistencia efectiva a compresión de un nodo que tenga una superficie de apoyo. β_c es el mismo para el nodo como para la interfaz nodo-puntal.

**23.9.3.** Cuando se coloque armadura de confinamiento dentro de la zona nodal y sus efectos estén respaldados por ensayos y análisis, al calcular F_{nn} se permite usar un valor incrementado de f_{ce}.

**23.9.4.** El área de cada cara de una zona nodal, A_{nz}, debe tomarse como la menor de (a) y (b):

(a) El área de la cara de la zona nodal perpendicular a la línea de acción de F_{us}.

(b) El área de una sección a través de la zona nodal, tomada en forma perpendicular a la línea de acción de la fuerza resultante en la sección.

> **Comentario C 23.9.4.** Si las tensiones en todos los puntales que se encuentran en una zona nodal son iguales, se puede utilizar una zona nodal hidrostática. Las caras de esa zona nodal son perpendiculares a los ejes de los puntales, y los anchos de las caras de la zona nodal son proporcionales a las fuerzas en los puntales.
>
> Suponiendo que las tensiones principales en los puntales y tensores actúan paralelamente a sus ejes, las tensiones en las caras perpendiculares de esos ejes constituyen las tensiones principales y se usa el artículo 23.9.4(a). Si, como lo señala la Figura C 23.2.6b(ii), la cara de una zona nodal no es perpendicular al eje del puntal, se producen tanto tensiones de corte como tensiones normales en la cara de la zona nodal. Generalmente, estas tensiones se reemplazan por la tensión normal (principal a compresión) que actúa en el área transversal A_{nz} del puntal, tomada perpendicularmente al eje del puntal como se indica en el artículo 23.9.4(a).

**23.9.5.** En un modelo puntal-tensor tridimensional, el área de cada cara de una zona nodal no debe ser menor a la dada en el artículo 23.9.4, y la forma de cada cara de la zona nodal debe ser similar a la forma de la proyección del extremo del puntal sobre la cara correspondiente de la zona nodal.

## 23.10. Nodos con barras curvas

**23.10.1.** Los nodos con barras curvas deben diseñarse y detallarse de acuerdo con esta sección.

> **Comentario C 23.10.1.** Un nodo de barra curva es formado por la región doblada de una barra, o barras, de armadura continuas donde dos tensores que se extienden desde la región del doblez son intersectados por un puntal (o la resultante de dos o más puntales) (Figura C 23.10.5), o donde un solo tensor es anclado por medio de un doblez de 180º (Figura C 23.10.2).

**23.10.2.** Si el recubrimiento libre especificado normal al plano del doblez es 2d_b o mayor, el radio del doblez r_b debe cumplir con (a) o (b), pero no debe ser menor que la mitad del diámetro de doblado especificado en el artículo 25.3.

(a) Los nodos con barras curvas con dobleces de menos de 180º:

$$ r_b \ge \frac{2\,A_{ts} f_y}{b_s f'_c} \tag{23.10.2a} $$

(b) Los tensores anclados por medio de dobleces de 180º:

$$ r_b \ge \frac{A_{ts} f_y}{w_t f'_c} \tag{23.10.2b} $$

> **Comentario C 23.10.2.** La ecuación (23.10.2a) tiene como intención evitar un f_{ce} que exceda el límite para nodos C-T-T dado en el artículo 23.9.2 (Klein, 2008). b_s es el ancho del puntal transversal al plano del modelo puntal-tensor. La ecuación (23.10.2a) aplica ya sea que las fuerzas del tensor en el nodo sean iguales o diferentes; cuando las fuerzas del tensor son diferentes, se debe cumplir también con el ℓ_{cb} requerido por el artículo 23.10.6.
>
> Los tensores anclados por dobleces de 180º pueden utilizarse en nodos C-C-T ó C-T-T. Las ramas rectas paralelas de la barra o barras que se extienden dentro del elemento constituyen un solo tensor, donde A_{ts} se toma como el área total de la armadura que se extiende desde ambos extremos de la curvatura. La ecuación (23.10.2b) tiene como intención asegurarse que f_{ce} no excede el límite para nodos C-T-T dado en el artículo 23.9.2. El ancho w_t es el ancho efectivo del tensor como se ilustra en la Figura C 23.10.2.
>
> **Figura C 23.10.2. Nodo CCT utilizando tensores anclados con dobleces de 180°.**
>
> ![](../figuras/fig-C23.10.2.jpg)
>
> *Descripción de la figura:* nodo C-C-T con barras del tensor (ancho $w_t$) ancladas mediante dobleces de 180° alrededor del nodo; ver art. C 23.10.2(b) para el radio mínimo de doblado.

**23.10.3.** Si el recubrimiento libre especificado normal al plano del doblez es menos de 2d_b, el valor de r_b requerido por el artículo 23.10.2 debe multiplicarse por la relación 2d_b / c_c, donde c_c es el recubrimiento libre especificado de la cara lateral.

> **Comentario C 23.10.3.** Se requieren mayores radios de doblez de las barras en nodos de barras curvas para reducir la posibilidad fallas por hendimiento lateral donde el recubrimiento de hormigón perpendicular al plano del doblez está limitado.

**23.10.4.** Si los nodos de barras curvas están formados por más de una capa de armadura, A_{ts} debe tomarse como el área total de armadura del tensor, y r_b debe ser el radio del doblez de la capa de armadura localizada más adentro.

> **Comentario C 23.10.4.** La Figura C 23.10.4 ilustra el uso de un nodo de barra curva con dos capas de barras de armadura. En esos casos, el área total de armadura del tensor contribuye a la tensión de compresión sobre la cara de la zona nodal (cara ab en la Figura C 23.10.4).
>
> **Figura C 23.10.4. Nodo de barra curva con dos capas de armadura (la zona nodal está sombreada).**
>
> ![](../figuras/fig-C23.10.4.jpg)
>
> *Descripción de la figura:* esquina de pórtico con dos capas de barras curvas (área $A_{ts}$, radio de doblado $r_b$) que equilibran las tracciones $T$ de ambos elementos con los puntales de compresión $C$; la zona nodal (sombreada) se ubica en la esquina entre los puntos a y b.

**23.10.5.** En las esquinas de pórticos, el nudo y la armadura deben colocarse de tal manera que el centro de curvatura de la barra esté ubicado dentro del nudo.

> **Comentario C 23.10.5.** El radio del doblez debería ser congruente con la geometría del reticulado usado en el modelo puntaltensor. La Figura C 23.10.5 ilustra la región en la cual el centro de curvatura debe localizarse para una esquina típica del pórtico.
>
> **Figura C 23.10.5. Zona donde debe localizarse el centro de curvatura en un nodo de barra curva en la esquina de un pórtico.**
>
> ![](../figuras/fig-C23.10.5.jpg)
>
> *Descripción de la figura:* barra curva en un nodo C-T-T de esquina de pórtico; el centro de curvatura de la barra debe estar ubicado dentro del nudo (área sombreada).

**23.10.6.** La longitud ℓ_{cb} debe ser suficiente para anclar cualquier diferencia en fuerza entre los tramos rectos de las barras que se extiendan hacia afuera de la región del doblez.

> **Comentario C 23.10.6.** Las fuerzas de tracción en los tensores son desiguales cuando el puntal (o la resultante de dos o más puntales) no es la bisectriz del ángulo formado por los dos tensores en cada extremo del doblez. La Figura C 23.10.6 muestra un nodo de barra curva en el cual la diferencia en las fuerzas del tensor se desarrolla en la región del doblez de la zona nodal. La armadura de compresión radial que actúa en el nodo varía, y la tensión de adherencia circunferencial se desarrolla a lo largo de la barra.
>
> La diferencia en fuerza entre los dos tensores que se extienden del doblez se desarrolla sobre la longitud del doblez ℓ_{cb} (la longitud de arco de la barra entre c y b en la Figura C 23.10.6). La siguiente ecuación para ℓ_{cb} puede ser utilizada en dobleces de 90º:
>
> ℓ_{cb} > ℓ_d (1 - tan θ_c)
>
> donde θ_c es el menor de los dos ángulos entre los ejes del puntal (o la resultante de dos o más puntales) y los tensores que se extienden fuera del nodo de barra curva, y ℓ_d es la longitud de desarrollo calculada de acuerdo con el artículo 25.4.2.2 ó el artículo 25.4.2.3 utilizando los factores de modificación aplicables del artículo 25.4.2.4.
>
> **Figura C 23.10.6. Fuerzas que actúan en un nodo de barra curva donde hay una diferencia en las fuerzas de los tensores.**
>
> ![](../figuras/fig-C23.10.6.jpg)
>
> *Descripción de la figura:* barra curva de un nodo con fuerzas en sus extremos $A_{ts} f_y$ y $A_{ts} f_y \tan\theta_c$. A lo largo del doblez (longitud $\ell_{cb}$ medida a lo largo del eje de la barra) actúan esfuerzos radiales de compresión y esfuerzos circunferenciales de adherencia; su resultante es $C_3 = \dfrac{A_{ts} f_y}{\cos\theta_c}$.

## 23.11. Diseño sismorresistente usando el modelo puntal-tensor

Las regiones de un sistema de resistencia ante fuerzas sísmicas diseñadas con el método de puntaltensor deben cumplir con lo que estipula el Reglamento INPRES-CIRSOC 103 - Parte II - 2026.
