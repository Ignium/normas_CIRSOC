# Capítulo 9. Particularidades de diseño y construcción

*Reglamento INPRES-CIRSOC 103 Parte I-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 87–90; del PDF de Comentarios: 65–66.*

## 9.0. Simbología

A_B área en planta de una base de fundación.

C coeficiente sísmico de diseño de Tabla 4.1 o apartado 6.2.2. según corresponda.

H altura de la construcción.

H_u fuerza horizontal aplicada en la base o zapata analizada.

L_{mín} dimensión mínima de la planta.

L_F distancia entre puntos de apoyo considerados.

N^* carga vertical actuante en la fundación menos cargada de dos que se conectan.

N_u carga axial en el arriostramiento de fundaciones.

S_u solicitación requerida para cada estado límite a verificar.

S_n capacidad nominal de la fundación (Solicitación última del suelo).

c cohesión del suelo de fundación.

∆L desplazamiento relativo entre fundaciones no vinculadas.

f_d factor dado por la Tabla 9.1.

ø factor de reducción de resistencia.

ø^* ángulo de fricción suelo fundación.

## 9.1. Diafragmas

Los diafragmas que conforman las estructuras de cubiertas y entrepisos pueden ser materializados con cualquier tipo estructural o constructivo.

### 9.1.1. Solicitaciones en el diafragma debidas a la acción sísmica

El diafragma deberá ser diseñado y dimensionado para resistir solicitaciones en su plano. Con las fuerzas actuantes sobre el diafragma se evaluarán las solicitaciones en su plano aplicando los métodos de análisis correspondientes al tipo estructural del diafragma. Las solicitaciones de origen sísmico se combinarán con las debidas a otras acciones que corresponda considerar simultáneamente.

### 9.1.2. Verificación de conexiones y colectores

Las conexiones entre los diafragmas y los elementos verticales, así como las conexiones entre los diafragmas y las masas concentradas que pudieran aplicar acciones sísmicas al diafragma deben ser diseñadas para garantizar tanto la trasmisión de los esfuerzos resultantes de sus propias acciones como la distribución de las acciones sísmicas.

Si se utilizaran colectores para transferir las acciones entre los elementos resistentes y el diafragma o entre partes del mismo diafragma se deberá presentar un análisis racional de las acciones y solicitaciones en ellos, diseñándolos por capacidad.

> **Comentario C 9.1.2.** Verificación de conexiones y colectores. Se distingue entre conexiones, que son las uniones entre los distintos componentes y los colectores, que son componentes de transferencia. Un colector debe emplearse cuando la unión directa entre componentes del diafragma o entre el diafragma y un elemento de rigidización carece de capacidad suficiente.

## 9.2. Fundaciones

El proyecto de fundaciones deberá realizarse de acuerdo con principios establecidos de la Mecánica de Suelos, basados en la capacidad de carga (carga última) de las mismas o en el control de deformaciones.

Los reglamentos específicos o la Autoridad de Aplicación correspondientes establecerán la extensión y el alcance de los estudios de suelo a realizar para el proyecto de fundaciones en cada jurisdicción. Para construcciones eximidas de estudios geotécnicos la Autoridad de Aplicación definirá los parámetros para el diseño de las fundaciones.

> **Comentario C 9.2.** Fundaciones. La aplicación de los principios del diseño por capacidad puede conducir a solicitaciones mayores que las solicitaciones que corresponderían a la construcción en comportamiento elástico. Es lógico limitar el valor de diseño a estas últimas porque son el límite correspondiente al terremoto de diseño.

### 9.2.1. Capacidad del suelo de fundación

La evaluación de la capacidad del suelo tomará en cuenta la cercanía a los límites del predio y la superposición de efectos con otras fundaciones.

Se admite adoptar una distribución uniforme de presiones en estado último, cuya resultante debe pasar por el punto de aplicación de la acción. Para cada combinación de cargas se debe cumplir:

$$ S_u \le \phi\,S_n \tag{9.1} $$

Para combinaciones de acciones que no incluyen sismo

$$ \phi = 0{,}4 \tag{9.2} $$

Para combinaciones de acciones que incluyen sismo

$$ \phi = 0{,}7 \tag{9.3} $$

Si las solicitaciones en las fundaciones se determinan a partir de las condiciones de diseño por capacidad en la superestructura, se puede adoptar ø = 1 en las combinaciones que incluyan sismo. El límite superior de las solicitaciones son las correspondientes al comportamiento elástico del sistema estructural.

### 9.2.2. Fundaciones profundas

El proyectista determinará las solicitaciones mediante un análisis racional que considere la interacción del suelo con la estructura de fundación y la superestructura. Si los componentes del sistema de fundación atravesaran un estrato licuable el análisis de la interacción suelo estructura deberá considerar esa condición.

Pilotes o cilindros en tracción deberán verificarse considerando el comportamiento del suelo que rodea al pilote bajo excitación sísmica.

### 9.2.3. Fundaciones superficiales en suelos potencialmente licuables

Se admiten fundaciones superficiales en suelos potencialmente licuables sólo en construcciones de los grupos de destino A, B y C si el sistema de fundación se diseña para controlar los efectos de la licuación. Se considerarán controlados los efectos de la licuación en las construcciones de los grupos A, B o C si se cumplen simultáneamente las condiciones siguientes:

a) La estructura está constituida por muros portantes,

b) La altura es inferior a 7m y hasta dos pisos,

c) La presión media transmitida al suelo es menor que 0,06 MPa,

d) La relación H/L_{mín} es inferior a 0,7.

> **Comentario C 9.2.3.** Fundaciones superficiales en suelos potencialmente licuables. Las construcciones del grupo A_o sólo pueden tener fundaciones profundas salvo que el suelo sea estabilizado para evitar los riesgos de licuación.
>
> Para evitar los riesgos de la licuación se pueden adoptar las siguientes medidas:
>
> 1) Sustituir o mejorar por compactación o drenaje el suelo potencialmente licuable.
>
> 2) Utilizar un sistema de fundación profundo diseñado para soportar el efecto de la licuación. En este caso los cilindros o pilotes se proyectarán sin restricción lateral en la zona licuable y considerando el eventual empuje dinámico del suelo licuado. Se debe cumplir 9.2.3.
>
> 3) Utilizar un cajón único de fundación para proporcionar una fundación compensada, diseñada para soportar el peso de la construcción por flotación. La rigidez del cajón debe garantizar la ausencia de deformaciones perjudiciales para la superestructura. Las proporciones del cajón y de la construcción deben garantizar la estabilidad global.

### 9.2.4. Arriostramiento de fundaciones

Las fundaciones estructuralmente aisladas (bases, pilotes, cilindros) deben vincularse mediante un sistema de arriostramiento que limite los desplazamientos relativos entre los puntos de apoyo de la superestructura, en ambas direcciones de análisis.

Los arriostramientos deben ubicarse al nivel de los cabezales de las fundaciones profundas o entre el coronamiento y el plano de fundación de las bases y zapatas.

#### 9.2.4.1. Dimensionamiento de los arriostramientos

En las zonas sísmicas 1, 2, 3 y 4, los arriostramientos deberán ser dimensionados para las solicitaciones derivadas de la transferencia de esfuerzos entre la superestructura, la fundación y el terreno.

Los esfuerzos axiales para dimensionar el sistema de arriostramiento se determinarán mediante un análisis racional. En caso contrario se deben considerar esfuerzos axiales de tracción o compresión capaces de equilibrar una acción horizontal aplicada sobre la base igual al mayor valor entre:

$$ H_u = \pm\,C\,N^* \tag{9.4} $$

$$ H_u = \pm\,(\operatorname{tg}\phi^*\,N^* + c\,A_B) \tag{9.5} $$

Se deben considerar otras solicitaciones provenientes de la deformación de la superestructura y del suelo, como por ejemplo flexiones debidas a la rotación de los elementos. No es necesario considerar el pandeo en riostras embebidas en el terreno o losa de piso.

En la zona sísmica 0 se dimensionarán arriostramientos con los esfuerzos siguientes:

a) Para fundaciones superficiales

$$ N_u = 0{,}07\,N^* \tag{9.6} $$

b) Para fundaciones profundas

$$ N_u = 0{,}10\,N^* \tag{9.7} $$

> **Comentario C 9.2.4.1.** Dimensionamiento de los arriostramientos. Se exime un análisis racional de los esfuerzos en los arriostramientos si éstos se dimensionan para equilibrar una reacción horizontal en la base correspondiente dada por las expresiones indicadas. La fuerza H_u debe considerarse en cualquier dirección y a tal fin se dispondrán adecuadamente las riostras, eventualmente colaborando con losas o contrapisos.
>
> Si en una base concurren dos o más riostras capaces de soportar la acción H_u en una cierta dirección, los esfuerzos en cada una de ellas se determinarán por las condiciones de equilibrio y de compatibilidad.

#### 9.2.4.2. Prescindencia de los arriostramientos

Se podrán omitir los arriostramientos si se determina mediante un análisis racional a satisfacción de la Autoridad de Aplicación que se han tomado en cuenta los efectos de desplazamientos relativos en la evaluación de la acción sísmica y en el análisis de la estructura.

Es suficiente considerar un desplazamiento relativo entre las fundaciones no vinculadas dado por:

$$ \Delta L = L_F / f_d \tag{9.8} $$

**Tabla 9.1. Factor f_d para cálculo de desplazamientos relativos**

| Zona sísmica | Tipo Espectral 1 | Tipo Espectral 2 | Tipo Espectral 3 |
|---|---|---|---|
| 4 | 1000 | 750 | 650 |
| 3 | 1100 | 850 | 750 |
| 2 | 1200 | 950 | 850 |
| 1 | 1300 | 1050 | 950 |

#### 9.2.4.3. Losas de fundación o de arriostramiento

Las losas de fundación (plateas) o las losas construidas como arriostramiento deberán soportar las acciones establecidas en 9.2.4.1. y serán analizadas siguiendo los lineamientos establecidos para los diafragmas.

## 9.3. Separaciones y juntas de construcción

Los espacios de separaciones y juntas deben quedar completamente libres de obstáculos, escombros, etc., para permitir los desplazamientos relativos de las construcciones adyacentes, en cualquier dirección. Esta condición debe mantenerse a través del tiempo.

Cuando se empleen cubrejuntas, deberán diseñarse y construirse de manera que permitan los movimientos relativos sin alterar la función específica de la separación o junta.

Las instalaciones y equipamientos deben diseñarse y construirse de modo que permitan el movimiento pretendido en las separaciones entre cuerpos constructivos.

No es necesario prolongar las juntas o separaciones por debajo del nivel de suelo si éstas tienen por objeto la separación dinámica de las construcciones.

> **Comentario C 9.3.** Separaciones y juntas de construcción. Las zonas de separaciones y juntas sísmicas requieren una construcción esmerada para que se garantice el movimiento libre de los cuerpos de construcción adyacentes. La dimensión mínima establecida en Capítulo 8 (2,5cm) toma en cuenta la tolerancia geométrica usual en la construcción. Si fuera necesario mayor tolerancia se deberá considerar al dimensionar la junta.
>
> Los espacios de separaciones y juntas deben quedar completamente libres de obstáculos, escombros, etc., para permitir los desplazamientos relativos en cualquier dirección. Esta condición debe mantenerse durante la vida útil de la construcción.
>
> Se admite el relleno de los espacios en las separaciones si se utilizan materiales compresibles especiales que garanticen la posibilidad de cualquier desplazamiento relativo sin transmisión de fuerzas significativas o interacciones entre las partes adyacentes. El eventual uso de rellenos debe considerar la influencia de la velocidad de deformación en la rigidez del relleno.
>
> Cuando se empleen cubrejuntas, deberán diseñarse y construirse de manera que permitan los movimientos relativos sin alterar la función específica de la separación o junta. Se pueden utilizar cubrejuntas de materiales frágiles “sacrificables” siempre que se prevenga la caída de elementos peligrosos sobre sectores accesibles a personas o daños a instalaciones u otras construcciones.
>
> Generalmente es innecesario producir juntas de movimiento sísmico por debajo del nivel del terreno circundante.
>
> En la mayoría de los casos el contacto entre las construcciones adyacentes bajo el nivel del terreno es beneficioso porque limita los desplazamientos relativos. Se reconoce de este modo la situación de edificios entre medianeras y la dificultad práctica para materializar eficazmente la separación. Sin embargo el proyectista deberá verificar la posibilidad de choques entre las construcciones y en especial la posibilidad de desplazamientos relativos por diferencia entre las condiciones de los límites opuestos (en uno hay una construcción adyacente y en el otro no).
>
> El análisis estructural, incluyendo la consideración del efecto sísmico, debe incluir el subsuelo hasta el nivel de referencia, con prescindencia de la influencia de la construcción adyacente.
