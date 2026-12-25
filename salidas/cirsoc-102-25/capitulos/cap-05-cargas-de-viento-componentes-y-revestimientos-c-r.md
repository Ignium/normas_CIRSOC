# Capítulo 5. Cargas de viento: componentes y revestimientos (C&R)

*Reglamento CIRSOC 102-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 153–226.*

## 5.1. Alcance

> **Comentario C 5.1.** Alcance. El Capítulo 5 trata las cargas de viento sobre C&R conforme al Capítulo 30 de ASCE 7-22; a diferencia de los otros capítulos, que en general tienen la estructura de los capítulos correspondientes de ASCE 7-10 y contienen tópicos actualizados conforme a ASCE 7-16.
>
> Al desarrollar el conjunto de coeficientes de presión aplicables para el diseño de componentes y revestimientos (C&R) tal como se da en las Figuras 5.3-1, 5.3-2 A-G, 5.3-3, 5.3-4, 5.3-5A-B y 5.3-6, se siguió un enfoque envolvente, pero usando diferentes métodos que para el SPRFV de la Figura AC.3-1.
>
> Las fluctuaciones de presión entre distintos puntos de un área efectiva pequeña pueden estar altamente correlacionadas (considerar, por ejemplo, el área efectiva asociada con el diseño de un sujetador).
>
> Considérese las cargas locales sobre correas que se muestran en la Figura C AC.3-1. El enfoque involucraba promediado espacial y promediado temporal de las presiones puntuales sobre el área efectiva que transmitía cargas a la correa, mientras que el modelo del edificio rotaba 360° en el túnel de viento. Como las presiones localizadas inducidas pueden también variar ampliamente en función de la ubicación específica sobre el edificio, la altura sobre el nivel del terreno, la exposición y, lo más importante, las discontinuidades geométricas locales y la ubicación del elemento con respecto a los bordes en las superficies del edificio (paredes, líneas de cubierta), estos factores también fueron considerados al realizar la envolvente de los ensayos de túnel de viento.
>
> Por ello, las Figuras 5.3-1, 5.3-2A-G, 5.3-3, 5.3-4, 5.3-5A- B y 5.3-6 no distinguen los efectos de la direccionalidad del viento y la influencia de la exposición; y las superficies del edificio se han zonificado para reflejar una envolvente de las presiones pico posibles para una aplicación de diseño dada.
>
> Las zonas del techo y los coeficientes de presión en la Figura 5.3-2A se basan en el análisis de Kopp and Morrison (2014), que hizo uso de la extensa base de datos de túnel de viento desarrollada por Ho y asoc. (2005). St. Pierre y asoc. (2005) suministraron una evaluación de esta base de datos comparada con datos anteriores de Davenport y asoc. (1977, 1978) y ASCE 7- 02; mientras Ho y asoc. (2005) compararon los datos con datos de campo a escala natural de Texas Tech University (Metha and Levitan, 1998). Todos los datos fuente usados en el estudio están públicamente accesibles a través de la página web del National Institute of Standards and Technology (ver p. ej., Main and Fritz, 2006). Comparado a las versiones previas de este reglamento, los coeficientes de presión se han incrementado y son ahora más consistentes con los coeficientes para edificios de más de 18 m de alto.
>
> Los tamaños de las zonas también se han modificado para minimizar el incremento de los coeficientes de presión en las Zonas 1 y 2. Los datos indican que para estos edificios bajos el tamaño de las zonas del techo depende primariamente de la altura del edificio, h. Ahora hay una Zona 1' que toma en cuenta las cargas más bajas en el medio del techo de grandes edificios. La Zona 3 (esquinas del techo) tiene forma de L, consistente con la forma de la Zona 3 de edificios de más de 18 m de alto y consistente con los datos de carga de viento. En la Figura C 5-1 se ilustran cuatro potenciales configuraciones de zonas basadas en la relación de las dimensiones de planta entre los edificios más pequeños y más grandes. Además, cuando la dimensión horizontal más grande es menor que 0,4h (el edificio no corresponde a una forma típica de un edificio de baja altura), hay una única zona (Zona 3). Hay explicaciones detalladas en Kopp and Morrison (2014).
>
> Tal como se indicó en la discusión para la Figura AC.3-1, los experimentos en túnel de viento verificaron ambos terrenos de exposición B y C. Básicamente los valores de (GC_p) asociados con el terreno de exposición B serán más altos que aquellos para terreno de exposición C debido a la presión dinámica reducida en el terreno de exposición B.
>
> Los valores de (GC_p) dados en las Figuras 5.3-1, 5.3-2A- G, 5.3-3, 5.3-4, 5.3-5A-B y 5.3-6 se asocian con terreno de exposición C tal como se obtuvieron en el túnel de viento. Sin embargo, también se pueden aplicar a cualquier exposición cuando se usa la presión dinámica que representa la exposición apropiada. Los valores de (GC_p) dados en las Figuras 5.3-2 A-G están asociados con ensayos en túnel de viento realizados en ambas Exposiciones B y C.
>
> Los coeficientes de presión dados en la Figura 5.4-1 para edificios con altura media mayor que 20 m se desarrollaron siguiendo un enfoque similar, pero la influencia de la exposición no estuvo involucrada (Stathopoulos and Dumitrescu-Brulotte, 1989). Por lo tanto, se pueden usar los valores de (GC_p) con las categorías de exposición B, C, o D.

### 5.1.1. Tipos de edificio

Este capítulo se aplica al cálculo de presiones de viento sobre componentes y revestimientos (C&R) de edificios y otros tipos de estructuras.

Parte 1: se aplica a edificios cerrados, parcialmente cerrados o parcialmente abiertos

• de baja altura (ver la definición en el artículo 1.2); o

• con altura h ≤ 20 m

El edificio tiene cubierta plana, cubierta a dos aguas, cubierta a dos aguas múltiple, cubierta a cuatro aguas, cubierta de vertiente única, cubierta escalonada o cubierta en diente de sierra, y las presiones de viento se calculan a partir de una expresión de presión de viento.

Parte 2: se aplica a edificios cerrados, parcialmente cerrados o parcialmente abiertos

• con altura h > 20 m

El edificio tiene cubierta plana, cubierta de vertiente única, cubierta a dos o a cuatro aguas en mansarda, cubierta abovedada o cúpula y las presiones de viento se calculan a partir de una expresión de presión de viento.

Parte 3: se aplica a edificios abiertos de todas las alturas, con cubierta aislada a dos aguas, cubierta aislada de vertiente única o cubierta a dos aguas con diedro negativo.

Parte 4: se aplica a accesorios de edificios tales como voladizos de cubierta, parapetos, equipamientos sobre techos, paneles solares en cubiertas y elementos de solados no adheridos.

• Paneles solares en cubiertas: Edificios de todas las alturas con cubiertas planas, cubiertas a dos o cuatro aguas con inclinaciones de cubierta menor o igual a 7°;

• solados no adheridos: Edificios de todas las alturas con inclinaciones de cubierta menor o igual a 7°.

Parte 5: se aplica a otros tipos de estructuras tales como recipientes cilíndricos verticales cerrados y tanques.

• Silos, tanques y recipientes cilíndricos verticales cerrados: h ≤ 40 m.

Parte 6: es un enfoque simplificado y se puede aplicar a un edificio cerrado, parcialmente cerrado o parcialmente abierto, de diafragma simple, tal como se definen en el artículo 1.2 con una altura media de cubierta h ≤ 10 m y ángulo de inclinación de cubierta menor o igual que 10°. Las presiones de viento se obtienen directamente de una Tabla.

> **Comentario C 5.1.1.** Tipos de edificio. En ASCE (2011) se pueden encontrar lineamientos para estimar G, C_f y A_f para C&R de estructuras que se encuentran en la industria petroquímica y otras instalaciones industriales que no están incluidas en CIRSOC 102 ni ASCE 7. Este documento refiere a ASCE 7-05, por lo que debe hacerse ajustes para compatibilizar su aplicación con la presente revisión de CIRSOC 102.

### 5.1.2. Condiciones

Un edificio cuyas cargas de viento de diseño están calculadas de acuerdo con este capítulo, debe cumplir con las siguientes condiciones:

1. El edificio es de forma regular, como se define en el artículo 1.2, y

2. el edificio no tiene características de respuesta que lo hagan objeto de cargas transversales de viento, desprendimientos de vórtices, inestabilidad debida a galope y flameo, o no tiene un sitio de emplazamiento para el cual los efectos de canalización o el golpeteo en la estela debida a obstrucciones a barlovento generen consideración especial.

### 5.1.3. Limitaciones

Las disposiciones de este capítulo toman en consideración el efecto de amplificación de carga causado por ráfagas en resonancia con las vibraciones en dirección del viento de edificios flexibles.

Las cargas sobre edificios que no cumplan con los requisitos del artículo 5.1.2 o tengan forma o características de respuesta inusuales, se deben diseñar recurriendo a bibliografía reconocida que documente tales efectos de carga de viento o deben usar los procedimientos del Capítulo 6.

### 5.1.4. Protección

No habrá reducciones en la presión dinámica debidas a la aparente protección proporcionada por edificios y otras estructuras o características del terreno.

### 5.1.5. Revestimiento permeable al aire

Las cargas de viento de diseño calculadas según este capítulo se deben usar para revestimientos permeables al aire, incluyendo techos verdes modulares, a menos que se demuestren cargas menores mediante datos de ensayos aprobados o la bibliografía reconocida para el tipo de revestimiento permeable al aire que se está considerando.

> **Comentario C 5.1.5.** Revestimiento permeable al aire. Los revestimientos de pared o cubierta permeables al aire permiten una ecualización parcial de la presión de aire entre sus superficies interior y exterior. Ejemplos de esto lo constituyen sidings, fachadas ventiladas, tejas, techos verdes modulares, pisos flotantes sobre losa y cubiertas con agregados sueltos.
>
> La presión pico que actúa a través de un material de revestimiento permeable al aire depende de las características de otros componentes o capas del conjunto de la envolvente del edificio. En cualquier instante dado la presión neta total a través de un conjunto envolvente del edificio será igual a la suma de las presiones parciales a través de las capas individuales, tal como se muestra en la Figura C 5.1-1.
>
> Sin embargo, la proporción de la presión neta total transmitidas por cada capa variará de instante en instante debido a la fluctuación en las presiones internas y externas y dependerán de la porosidad y rigidez de cada capa, tanto como de los volúmenes de los espacios de aire entre las capas.
>
> Como resultado, aunque hay una carga compartida entre varias capas, la suma de las presiones pico a través de las capas individuales típicamente excederán la presión pico a través del sistema entero. En ausencia de información detallada sobre la división de las cargas, un enfoque simple y conservativo es asignar la presión diferencial completa a cada capa diseñada para soportar carga.
>
> Para maximizar la ecualización de presiones (reducción) a través de cualquier sistema de revestimiento (con independencia de la permeabilidad del revestimiento en sí), la capa o capas detrás del revestimiento deberían ser:
>
> • relativamente rígidas, en comparación al material de revestimiento y
>
> • relativamente impermeables al aire en comparación al material de revestimiento.
>
> Más aún, el espacio de aire entre el revestimiento y la superficie envolvente del edificio, próxima adyacente detrás del revestimiento (es decir la capa exterior), debe ser tan pequeño como sea posible y compartimentado para evitar comunicación o ventilación entre diferentes zonas de presión de las superficies del edificio.
>
> Las presiones de viento de diseño derivadas del Capítulo 5 representan el diferencial de presión entre las superficies interior y exterior de la envolvente exterior (sistema de paredes o cubiertas). Debido a la ecualización parcial de la presión de aire provocada por revestimientos permeables al aire, las presiones de componentes y revestimientos obtenidas a partir del Capítulo 5 pueden sobreestimar la carga sobre elementos del revestimiento permeables al aire.
>
> El diseñador puede usar las cargas derivadas del Capítulo 5 o bien las cargas derivadas de un método alternativo aprobado. Si el diseñador desea determinar el diferencial de presión a través de un elemento de revestimiento específico en combinación con otros elementos que comprenden un conjunto específico envolvente del edificio, se deberán hacer mediciones apropiadas de presión a escala natural sobre el conjunto pertinente envolvente del edificio, o se debe hacer referencia a la bibliografía reconocida (Cheung and Melbourne, 1986; Haig, 1990; Baskaran, 1992; SBCCI, 1994; Peterka y asoc., 1997; ASTM 2006, 2007; Kala y asoc., 2008; Baskaran y asoc., 2012; Kopp and Gavanski, 2012 y Cope y asoc., 2012) para documentación relacionada con cargas de viento.
>
> Tales métodos alternativos pueden variar de acuerdo con un producto de revestimiento dado o clase de productos de revestimientos o conjuntos debido a que cada uno tiene características únicas que afectan la ecualización de presiones. Es importante considerar la metodología usada para determinar la distribución de presiones de viento a través de un conjunto multicapa incluyendo una capa de revestimiento permeable al aire. Ensayos recientes a escala natural en túnel de viento han mostrado que una distribución precisa de la presión de viento en un conjunto de pared exterior multicapa debe dar cuenta de las fluctuaciones (dinámicas) de presión temporales y espaciales representativas de las verdaderas condiciones de flujo de viento (Cope y asoc., 2012). Otros factores a considerar incluyen la influencia de los caminos de flujo de aire a través del conjunto (p. ej., aberturas u orificios a través de cualquier capa dada) y métodos apropiados para obtener valores envolventes de coeficientes de presión pico para cada capa de un conjunto multicapa (p.ej., Cope y asoc., 2012) para asegurar la confiabilidad del sistema y la consistencia con la caracterización de los coeficientes de presión en este reglamento.
>
> Los techos verdes modulares consisten en vegetación y otros componentes integrados en una bandeja. Estas bandejas tienen huelgos entre ellas y una separación con aire (un mínimo de 6,25 mm) entre el módulo y el sistema de cubierta. Estas separaciones permiten la ecualización parcial de la presión de aire.

## 5.2. Requisitos generales

### 5.2.1. Parámetros de carga de viento especificados en Capítulo 1

Los siguientes parámetros de carga de viento se especifican en el Capítulo 1:

• Velocidad básica de viento V, en m/s, artículo 1.5.

• Factor de direccionalidad de viento, K_d, artículo 1.6.

• Categoría de exposición, artículo 1.7.

• Factor topográfico, K_{zt}, artículo 1.8.

• Factor de efecto de ráfaga, artículo 1.9.

• Clasificación de cerramiento, artículo 1.10.

• Coeficiente de presión interna, (GC_{pi}), artículo 1.11.

• Factor de altitud, K_e, artículo 1.12.

• Coeficiente de exposición para la presión dinámica, K_z o K_h, artículo 1.13.1, y presión dinámica, q_z, artículo 1.13.2.

### 5.2.2. Presiones de viento de diseño mínimas

La presión de viento de diseño para componentes y revestimientos de edificios y otras estructuras no debe ser menor que una presión neta de 0,80 kN/m^2 actuando en cualquier dirección normal a la superficie.

### 5.2.3. Áreas tributarias mayores que 65 m^2

Los elementos de componentes y revestimientos con áreas tributarias mayores que 65 m^2 se pueden diseñar utilizando las disposiciones para SPRFV.

### 5.2.4. Coeficientes de presión externa

Los coeficientes de presión externa para componentes y revestimientos combinados con el factor de efecto de ráfaga (GC_p), se dan en las Figuras asociadas con este capítulo. Los valores del coeficiente de presión y del factor de efecto de ráfaga no se deben separar.

## Parte 1. Edificios de baja altura

Nota para el usuario: Se debe usar la Parte 1 del Capítulo 5 para calcular las presiones de viento sobre componentes y revestimientos de edificios cerrados, parcialmente cerrados y parcialmente abiertos de baja altura que tengan formas de cubierta como las especificadas en las Figuras de aplicación.

Las disposiciones de la Parte 1 se basan en el Procedimiento Envolvente, con presiones de viento que se calculan usando la expresión específica aplicable a cada superficie del edificio.

## 5.3. Tipos de edificios

Las disposiciones del artículo 5.3 se aplican a edificios cerrados, parcialmente cerrados y parcialmente abiertos:

• de baja altura, ver definición en artículo 1.2; o

• con altura h ≤ 20 m.

El edificio tiene cubierta plana, cubierta a dos aguas, cubierta a dos aguas múltiple, cubierta a cuatro aguas, cubierta de vertiente única, cubierta escalonada o cubierta en diente de sierra.

Los pasos necesarios para el cálculo de cargas de viento sobre componentes y revestimientos para este tipo de edificios se presentan en la Tabla 5.3-1.

### 5.3.1. Condiciones

Para el cálculo de las presiones de viento de diseño sobre componentes y revestimientos utilizando las disposiciones del artículo 5.3.2, se deben aplicar las condiciones que se indican en las Figuras seleccionadas al edificio en consideración.

### 5.3.2. Presiones de viento de diseño

Las presiones de viento de diseño sobre elementos de componentes y revestimientos de edificios de baja altura y edificios con h ≤ 20 m se deben calcular mediante la siguiente expresión:

$$ p = q_h [(GC_p) – (GC_{pi})] \tag{5.3-1} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica evaluada a la altura media de cubierta h, en N/m^2, definida en artículo 1.13;

(GC_p) coeficientes de presión externa dados en:

• Figura 5.3-1, paredes.

• Figuras 5.3-2A a 5.3-2G, cubiertas planas, cubiertas a dos y a cuatro aguas; Figuras 5.5-1, 5.5-2 y 5.5-3 cubiertas libres aisladas de vertiente única, a dos aguas o con diedro negativo.

• Figura 5.3-3, cubiertas escalonadas.

• Figura 5.3-4, cubiertas a dos aguas múltiples.

• Figuras 5.3-5A y 5.3-5B, cubiertas de vertiente única.

• Figura 5.3-6, cubiertas en diente de sierra.

• Figura 5.3-7, cubiertas en forma de cúpula.

• Figura 5.3-8, cubiertas abovedadas.

• Figura 5.3-1A, superficie inferior de edificios elevados.

(GC_{pi}) coeficiente de presión interna dado en Tabla 1.11-1.

> **Comentario C 5.3.2.** Presiones de viento de diseño. Los valores de coeficiente de presión que se dan en las Figuras 5.3-1 y 5.3-2 A-G se deben usar para edificios con una altura media de cubierta de 20 m o menor. Los valores de los coeficientes de cargas sobre los techos y la zonificación no son los mismos que en CIRSOC 102-2005. Los valores se revisaron en base a ensayos en túnel de viento realizados en la Universidad de Western Ontario (Davenport y asoc., 1977,1978; Ho y asoc., 2005; St. Pierre y asoc., 2005; Kopp and Morrison, 2014; Vickery y asoc., 2011; Gavanski y asoc., 2013). Los valores negativos de (GC_p) dados en estas figuras son significativamente más grandes (en valor absoluto) que en previas versiones del reglamento, pero consistentes con los valores dados en Ho y asoc. (2005). Los valores de (GC_p) de las figuras se dan en forma de ecuación en las Tablas C 5.3-1 a C 5.3-8. Note que los valores de (GC_p) dados en las Figuras 5.3-2 A-G son funciones del ángulo de inclinación de la cubierta.
>
> **Tabla C 5.3-1. Paredes de edificios con $h \le 20$ m (ver Figura 5.3-1)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Positivo. Zonas 4 y 5 | $1{,}0$ | $A \le 1{,}0$ |
> | Positivo. Zonas 4 y 5 | $1{,}0 - 0{,}1766 \log(A)$ | $1{,}0 < A \le 50{,}0$ |
> | Positivo. Zonas 4 y 5 | $0{,}7$ | $A > 50{,}0$ |
> | Negativo. Zona 4 | $-1{,}1$ | $A \le 1{,}0$ |
> | Negativo. Zona 4 | $-1{,}1 + 0{,}1766 \log(A)$ | $1{,}0 < A \le 50{,}0$ |
> | Negativo. Zona 4 | $-0{,}8$ | $A > 50{,}0$ |
> | Negativo. Zona 5 | $-1{,}4$ | $A \le 1{,}0$ |
> | Negativo. Zona 5 | $-1{,}4 + 0{,}3532 \log(A)$ | $1{,}0 < A \le 50{,}0$ |
> | Negativo. Zona 5 | $-0{,}8$ | $A > 50{,}0$ |
>
> **Tabla C 5.3-2. Cubierta a dos aguas, $\theta \le 7°$ (ver Figura 5.3-2A)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Positivo con y sin voladizo. Todas las zonas | $0{,}3$ | $A \le 1{,}0$ |
> | Positivo con y sin voladizo. Todas las zonas | $0{,}3 - 0{,}1 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Positivo con y sin voladizo. Todas las zonas | $0{,}2$ | $A > 10{,}0$ |
> | Negativo sin voladizo. Zona 1' | $-0{,}9$ | $A \le 10{,}0$ |
> | Negativo sin voladizo. Zona 1' | $-1{,}4 + 0{,}5000 \log(A)$ | $10{,}0 < A \le 100$ |
> | Negativo sin voladizo. Zona 1' | $-0{,}4$ | $A > 100$ |
> | Negativo sin voladizo. Zona 1 | $-1{,}7$ | $A \le 1{,}0$ |
> | Negativo sin voladizo. Zona 1 | $-1{,}7 + 0{,}4120 \log(A)$ | $1{,}0 < A \le 50{,}0$ |
> | Negativo sin voladizo. Zona 1 | $-1{,}0$ | $A > 50{,}0$ |
> | Negativo sin voladizo. Zona 2 | $-2{,}3$ | $A \le 1{,}0$ |
> | Negativo sin voladizo. Zona 2 | $-2{,}3 + 0{,}5297 \log(A)$ | $1{,}0 < A \le 50{,}0$ |
> | Negativo sin voladizo. Zona 2 | $-1{,}4$ | $A > 50{,}0$ |
> | Negativo sin voladizo. Zona 3 | $-3{,}2$ | $A \le 1{,}0$ |
> | Negativo sin voladizo. Zona 3 | $-3{,}2 + 1{,}0595 \log(A)$ | $1{,}0 < A \le 50{,}0$ |
> | Negativo sin voladizo. Zona 3 | $-1{,}4$ | $A > 50{,}0$ |
> | Negativo con voladizo. Zonas 1 y 1' | $-1{,}7$ | $A \le 1{,}0$ |
> | Negativo con voladizo. Zonas 1 y 1' | $-1{,}7 + 0{,}1000 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Negativo con voladizo. Zonas 1 y 1' | $-2{,}4584 + 0{,}8584 \log(A)$ | $10{,}0 < A \le 50{,}0$ |
> | Negativo con voladizo. Zonas 1 y 1' | $-1{,}0$ | $A > 50{,}0$ [sic] |
> | Negativo con voladizo. Zona 2 | $-2{,}3$ | $A \le 1{,}0$ |
> | Negativo con voladizo. Zona 2 | $-2{,}3 + 0{,}7063 \log(A)$ | $1{,}0 < A \le 50{,}0$ |
> | Negativo con voladizo. Zona 2 | $-1{,}1$ | $A > 5{,}0$ |
> | Negativo con voladizo. Zona 3 | $-3{,}2$ | $A \le 1{,}0$ |
> | Negativo con voladizo. Zona 3 | $-3{,}2 + 1{,}2360 \log(A)$ | $1{,}0 < A \le 50{,}0$ |
> | Negativo con voladizo. Zona 3 | $-1{,}1$ | $A > 50{,}0$ |
>
> *Nota de transcripción:* en la zona 2 con voladizo el original dice $A > 5{,}0$ m²; por el renglón anterior correspondería 50,0 m².
>
> **Tabla C 5.3-3. Cubierta a dos aguas, $7° < \theta \le 20°$ (ver Figura 5.3-2B)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Positivo. Todas las zonas | $0{,}6$ | $A \le 1{,}0$ |
> | Positivo. Todas las zonas | $0{,}6 - 0{,}2306 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Positivo. Todas las zonas | $0{,}3$ | $A > 20{,}0$ |
> | Negativo. Zona 1 | $-2{,}0$ | $A \le 2{,}0$ |
> | Negativo. Zona 1 | $-2{,}3839 + 1{,}2754 \log(A)$ | $2{,}0 < A \le 30{,}0$ |
> | Negativo. Zona 1 | $-0{,}5$ | $A > 30{,}0$ |
> | Negativo. Zona 2 | $-2{,}7$ | $A \le 1{,}0$ |
> | Negativo. Zona 2 | $-2{,}7 + 1{,}3067 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 2 | $-1{,}0$ | $A > 20{,}0$ |
> | Negativo. Zona 3 | $-3{,}6$ | $A \le 1{,}0$ |
> | Negativo. Zona 3 | $-3{,}6 + 1{,}800 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Negativo. Zona 3 | $-1{,}8$ | $A > 10{,}0$ |
>
> **Tabla C 5.3-4. Cubierta a dos aguas, $20° < \theta \le 27°$ (ver Figura 5.3-2C)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Positivo. Todas las zonas | $0{,}6$ | $A \le 1{,}0$ |
> | Positivo. Todas las zonas | $0{,}6 - 0{,}2306 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Positivo. Todas las zonas | $0{,}3$ | $A > 20{,}0$ |
> | Negativo. Zona 1 | $-1{,}5$ | $A \le 1{,}0$ |
> | Negativo. Zona 1 | $-1{,}5 + 0{,}5380 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 1 | $-0{,}8$ | $A > 20{,}0$ |
> | Negativo. Zona 2 | $-2{,}5$ | $A \le 1{,}0$ |
> | Negativo. Zona 2 | $-2{,}5 + 1{,}300 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Negativo. Zona 2 | $-1{,}2$ | $A > 10{,}0$ |
> | Negativo. Zona 3 | $-3{,}0$ | $A \le 1{,}0$ |
> | Negativo. Zona 3 | $-3{,}0 + 1{,}600 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Negativo. Zona 3 | $-1.4$ [sic] | $A > 10{,}0$ |
>
> **Tabla C 5.3-5. Cubierta a dos aguas, $27° < \theta \le 45°$ (ver Figura 5.3-2D)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Positivo. Todas las zonas | $0{,}9$ | $A \le 1{,}0$ |
> | Positivo. Todas las zonas | $0{,}9 - 0{,}3074 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Positivo. Todas las zonas | $0{,}5$ | $A > 20{,}0$ |
> | Negativo. Zona 1 | $-1{,}8$ | $A \le 1{,}0$ |
> | Negativo. Zona 1 | $-1{,}8 + 1{,}000 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Negativo. Zona 1 | $-0{,}8$ | $A > 10{,}0$ |
> | Negativo. Zona 2 | $-2{,}0$ | $A \le 1{,}0$ |
> | Negativo. Zona 2 | $-2{,}0 + 0{,}7686 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 2 | $-1{,}0$ | $A > 20{,}0$ |
> | Negativo. Zona 3 | $-2{,}5$ | $A \le 1{,}0$ |
> | Negativo. Zona 3 | $-2{,}5 + 1{,}1529 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 3 | $-1{,}0$ | $A > 20{,}0$ |
>
> **Tabla C 5.3-6. Cubierta a cuatro aguas, $7° < \theta \le 20°$ (ver Figura 5.3-2E)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Positivo. Todas las zonas | $0{,}7$ | $A \le 1{,}0$ |
> | Positivo. Todas las zonas | $0{,}7 - 0{,}400 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Positivo. Todas las zonas | $0{,}3$ | $A > 10{,}0$ |
> | Negativo. Zona 1 | $-1{,}8$ | $A \le 2{,}0$ |
> | Negativo. Zona 1 | $-2{,}1010 + 1{,}0000 \log(A)$ | $2{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 1 | $-0{,}8$ | $A > 20{,}0$ |
> | Negativo. Zona 2 | $-2{,}4$ | $A \le 1{,}0$ |
> | Negativo. Zona 2 | $-2{,}4 + 0{,}8455 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 2 | $-1{,}3$ | $A > 20{,}0$ |
> | Negativo. Zona 3 | $-2{,}6$ | $A \le 1{,}0$ |
> | Negativo. Zona 3 | $-2{,}6 + 0{,}9223 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 3 | $-1{,}4$ | $A > 20{,}0$ |
>
> **Tabla C 5.3-7. Cubierta a cuatro aguas, $20° < \theta \le 27°$ (ver Figura 5.3-2F)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Positivo. Todas las zonas | $0{,}7$ | $A \le 1{,}0$ |
> | Positivo. Todas las zonas | $0{,}7 - 0{,}400 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Positivo. Todas las zonas | $0{,}3$ | $A > 10{,}0$ |
> | Negativo. Zona 1 | $-1{,}4$ | $A \le 1{,}0$ |
> | Negativo. Zona 1 | $-1{,}4 + 0{,}4612 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 1 | $-0{,}8$ | $A > 20{,}0$ |
> | Negativo. Zonas 2 y 3 | $-2{,}0$ | $A \le 1{,}0$ |
> | Negativo. Zonas 2 y 3 | $-2{,}0 + 0{,}7686 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zonas 2 y 3 | $-1{,}0$ | $A > 20{,}0$ |
>
> **Tabla C 5.3-8. Cubierta a cuatro aguas, $\theta = 45°$ (ver Figura 5.3-2G)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Positivo. Todas las zonas | $0{,}7$ | $A \le 1{,}0$ |
> | Positivo. Todas las zonas | $0{,}7 - 0{,}4000 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Positivo. Todas las zonas | $0{,}3$ | $A > 10{,}0$ |
> | Negativo. Zona 1 | $-1{,}5$ | $A \le 1{,}0$ |
> | Negativo. Zona 1 | $-1{,}5 + 0{,}6149 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 1 | $-0{,}7$ | $A > 20{,}0$ |
> | Negativo. Zona 2 | $-1{,}8$ | $A \le 1{,}0$ |
> | Negativo. Zona 2 | $-1{,}8 + 0{,}7686 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 2 | $-0{,}8$ | $A > 20{,}0$ |
> | Negativo. Zona 3 | $-2{,}4$ | $A \le 1{,}0$ |
> | Negativo. Zona 3 | $-2{,}4 + 1{,}0761 \log(A)$ | $1{,}0 < A \le 20{,}0$ |
> | Negativo. Zona 3 | $-1{,}0$ | $A > 20{,}0$ |
>
> Algunas de las características de los valores en las figuras son las siguientes:
>
> 1. Son valores combinados de (GC_p). Los factores de efecto de ráfaga de estos valores, no se deben separar.
>
> 2. La presión dinámica q_h evaluada a la altura media de cubierta, se debe usar con todos los valores de (GC_p).
>
> 3. Los valores suministrados en la figura representan los límites superiores de los valores más severos para cualquier dirección del viento. La probabilidad reducida de que la velocidad de viento de diseño no ocurra en la dirección particular para la cual se registre el peor coeficiente de presión no se ha incluido en los valores que se muestran en la figura.
>
> 4. Los valores de túnel de viento, tal como se los midió, se basaron sobre la velocidad de viento media horaria, pero se modificaron para ser usados con la presión dinámica correspondiente a la ráfaga de 3 segundos. Los detalles de cómo se realiza esta adaptación se pueden encontrar en los reportes de los ensayos.
>
> Cada elemento de componentes y revestimientos se debe diseñar para las presiones máximas positivas y negativas (incluyendo las presiones internas de aplicación) que actúen sobre él. Los valores del coeficiente de presión se deben obtener para cada elemento de componentes y revestimientos sobre la base de su ubicación en el edificio y el área efectiva para el elemento.
>
> La investigación (Stathopoulos and Zhu, 1988, 1990) indicó que los coeficientes de presión suministrados en general se aplican a fachadas con características arquitectónicas tales como balcones, nervaduras, y varias texturas de fachada.
>
> Las presiones en voladizos se calculan sumando el apropiado coeficiente de presión sobre la cubierta, provenientes de los gráficos que se muestran en las Figuras 5.3-2 A-G, al coeficiente de presión positivo de la pared adyacente proveniente del gráfico que se muestra en la Figura 5.3-1. Por ejemplo, para la sustentación total de un voladizo en la Zona 3 de un techo a cuatro aguas con una pendiente de 27º ((GC_p) = -2,0 para un área efectiva de viento de 0,9 m^2), restar el coeficiente positivo de la pared adyacente. El (GC_p) de un área efectiva de viento de 0,9 m^2 para la zona 4 sobre la pared es +1,0, por lo que la sustentación total tiene un coeficiente (GC_p) de -3,0. La presión positiva sobre la pared crea una presión positiva debajo del voladizo que contribuye a aumentar la sustentación.
>
> Para áreas efectivas de viento entre 0,1 y 0,9 m^2 los valores de (GC_p) especificados en las figuras son constantes. Si el usuario desea aplicar un criterio más conservador para estimar el valor que correspondería a sistemas de cubierta (por ejemplo, techos de tejas) que tengan un área efectiva de viento menor que 0,9 m^2, puede extender la porción inclinada de la línea del gráfico de coeficiente hasta el área efectiva de viento requerida y leer en el eje de ordenadas el valor de (GC_p), a la vez que se pueden aplicar factores de reducción de combinaciones de carga provenientes de estudios o ensayos relevantes.
>
> Para techos a cuatro aguas, respecto a CIRSOC 102-2005, se cambió la definición de los rangos de pendientes cubiertos y la zonificación. La Figura 5.3-2E contiene las especificaciones para techos con pendientes de 7° a 20º, la Figura 5.3-2F las correspondientes a pendientes de 20º a 27º y la Figura 5.3-2G sólo para pendiente de 45º. Para situaciones intermedias entre 27º y 45º se pueden calcular los coeficientes de la cubierta por interpolación. La designación de las zonas se hizo para facilitar la interpolación.
>
> Para edificios con plantas de forma no rectangular, se da la siguiente guía que se basa en el juicio colectivo del comité de cargas de viento de ASCE. La Figura C 5.3-2 describe las zonas de paredes y techos cuando se tienen plantas de formas en L, formas en T y otras formas “irregulares”, para poder aplicar las especificaciones de las Figuras 5.3-1, 5.3-2, 5.3-4, 5.3-5, 5.3-6 y 5.4-1. Cuando una esquina externa sobresale desde la pared menos que la distancia a, no se requiere Zona 3 ni Zona 5; pero cuando es mayor que a, sí se requieren ambas Zonas. Las esquinas interiores (reentradas) no requieren Zonas 3 ni 5. En esquinas exteriores obtusas de más de 135º tampoco se requieren Zona 3 ni 5. Para determinar la longitud de a, se dibuja un rectángulo sobre la planta del edificio que contenga a la misma. Las dimensiones de este rectángulo son las que se usan para calcular a.
>
> La Figura 5.3-3 se actualizó en ASCE 7-22 para hacerla consistente con los cambios en la Figura 5.3-2A, de donde se obtienen los valores de (GC_p).
>
> Las Figuras 5.3-4, 5.3-5A y 5.3-5B presentan valores de (GC_p) para el diseño de componentes y revestimientos de cubierta para edificios con cubiertas a dos aguas múltiples y edificios con cubiertas de vertiente única. Los coeficientes se basan en estudios de túnel de viento (Stathopoulos and Mohammadian, 1986; Surry and Stathopoulos, 1988 y Stathopoulos and Saathoff, 1991).
>
> Los valores de (GC_p) en la Figura 5.3-6 son para el diseño de componentes y revestimientos de cubierta para edificios con cubiertas en diente de sierra y altura media de cubierta, h, menor o igual que 20 m. Se debe notar que los coeficientes para zonas de esquina sobre el segmento A difieren de aquellos coeficientes para zonas de esquina sobre los segmentos designados como B, C y D.
>
> También, cuando el ángulo de la cubierta es menor o igual que 10°, se deben usar los valores de (GC_p) para cubiertas a dos aguas regulares (Figura 5.3-2A). Los coeficientes incluidos en la Figura 5.3-6 se basan en estudios en túnel de viento registrados por Saathoff and Stathopoulos (1992).
>
> La Figura 5.3-7, para presiones sobre revestimientos de cubiertas en cúpula, se basa en Taylor (1991). Las presiones negativas se deben aplicar a la superficie completa, debido a que se aplican a lo largo de todo el arco que es perpendicular a la dirección de viento y que pasa a través de la parte superior de la cúpula.
>
> Se advierte a los usuarios que solo estaban disponibles tres formas para definir valores en esta figura (h_D/D = 0,5 y f/D = 0,5; h_D/D = 0,0 y f/D = 0,5; h_D/D = 0,0 y f/D = 0,33).
>
> A diferencia de ASCE 7, que hasta la revisión de 2022 hace un tratamiento de las cargas de viento sobre cubiertas abovedadas basado en el modelo de Albert Smith, que data de 1914 (Smith, 1914), la Figura 5.3-8 presenta un tratamiento actualizado conforme al estado del arte, basado en la revisión realizada por Natalini and Natalini (2017). Los coeficientes que se especifican provienen de ensayos en túnel de viento con simulación de capa límite atmosférica realizados en la Universidad Federal de Rio Grande do Sul, Brasil (Blessmann, 1987; Blessmann e Loredo-Souza 1988, 1989).

#### 5.3.2.1. Superficie horizontal inferior de edificios elevados sobre el terreno

Las presiones de viento de diseño sobre elementos de componentes y revestimientos de la superficie horizontal inferior de edificios elevados se calculan según la Figura 5.3-2A con las siguientes modificaciones:

1. h_B es la altura sobre el suelo de la superficie inferior del edificio elevado, como se muestra en la Figura 5.3-1A. El valor de h debe ser igual a h_B para identificar las dimensiones de las zonas de la Figura 5.3-2A. Para edificios elevados con una superficie plana horizontal inferior y ubicados sobre una pendiente, h_B se toma como la máxima altura entre la pendiente y la parte inferior del edificio elevado.

2. Áreas de superficie horizontal sobre espacios parcialmente cerrados y áreas extendiéndose una distancia a_B perpendicular a las paredes bajo el edificio elevado con dimensión en planta mayor que 1,2 m, como se muestra en las regiones sombreadas en la Figura 5.3-1A, se diseñarán para resistir una presión positiva igual a la Zona 4 de paredes, obtenida usando la Figura 5.3-1. El valor de a_B es igual a 0,4h_B o el ancho de la pared, lo que sea menor, para establecer las dimensiones de las zonas según la Figura 5.3-1A.

La convención de cargas denota la carga hacia abajo en la superficie inferior con coeficientes de presión negativos y cargas hacia arriba con coeficientes de presión positivos.

Excepción: Las disposiciones del artículo 5.3.2.1 no se aplican a edificios con h_B < 0,60 m.

**Tabla 5.3-1. Pasos para calcular cargas de viento sobre Componentes y Revestimientos de edificios de baja altura cerrados, parcialmente cerrados y parcialmente abiertos**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo de aplicación, ver Figuras 1.5-1 A-D. |
| 3 | Adoptar los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1.<br>• Factor de altitud, $K_e$, ver artículo 1.12. |
| 4 | Calcular el coeficiente de exposición para la presión dinámica, $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica, $q_h$, ver expresión (1.13-1). |
| 6 | Calcular el coeficiente de presión externa, $(GC_p)$,<br>• paredes, Figura 5.3-1,<br>• cubiertas planas, cubiertas a dos y a cuatro aguas, Figura 5.3-2,<br>• cubiertas escalonadas, Figura 5.3-3,<br>• cubiertas a dos aguas múltiples, Figura 5.3-4,<br>• cubiertas de vertiente única, Figura 5.3-5,<br>• cubiertas en dientes de sierra, Figura 5.3-6,<br>• cubiertas en forma de cúpula, Figura 5.3-7,<br>• cubiertas abovedadas, Figura 5.3-8,<br>• superficie horizontal inferior de edificios elevados, artículo 5.3.2.1. |
| 7 | Calcular la presión de viento, $p$, expresión (5.3-1). |

> **Comentario C 5.3.2.1.** Superficie horizontal inferior de edificios elevados sobre el terreno. Este artículo aborda las presiones de viento de diseño para la cara inferior (externa) de la superficie plana inferior de edificios elevados. La elevación de edificios sobre pilares u otras estructuras de apoyo deja expuesta la cara inferior del edificio al flujo de aire y presiones de viento, y observaciones de campo en han mostrado pérdidas sustanciales de revestimiento en la cara inferior del piso debido al viento.
>
> Las disposiciones en este artículo indican (1) que los coeficientes de presión de viento sobre la superficie horizontal del fondo son similares en magnitud a aquellos sobre el techo del edificio, (2) que los coeficientes de presión del techo no son afectados substancialmente por la elevación por encima del plano de referencia, y (3) que estas recomendaciones pueden no ser tomadas en cuenta para edificios que están elevados menos de 0,6 m. Esto está de acuerdo con observaciones provenientes de ensayos en túnel de viento de gran escala (Kim y asoc., 2020; Abdelfatah y asoc., 2020). En estos ensayos se determinaron valores de (GC_p) para edificios con cubierta a dos aguas de baja pendiente y fondo plano. Su validez para otras combinaciones de geometría de cubierta o del fondo no ha sido investigada. Los valores están basados en la presión dinámica a la altura media de la cubierta. Esa presión dinámica de referencia se mantuvo en estas disposiciones.
>
> Por analogía con lo observado en la parte inferior de voladizos a barlovento, en la cual la presión positiva en la pared condiciona la presión bajo el voladizo, se consideró razonable introducir una disposición adicional para coeficientes de presión positivos incrementados sobre superficies horizontales directamente arriba y adyacentes a paredes (p. ej., edificios con planta baja libre para estacionamiento y un núcleo de ingreso con escaleras y ascensores). Las paredes deben cumplir la condición de estar dentro de un espacio abierto o parcialmente cerrado. Estas áreas se ilustran en la planta de la Figura 5.3-1A, donde se indican como las áreas sombreadas alrededor del salón cerrado debajo de la estructura principal, dentro del área etiquetada como área parcialmente cerrada. El propósito de estos coeficientes de presión positivos más altos es abordar el aumento de la presión de viento causado por la restricción al flujo que resulta de la presencia de paredes o de un área cerrada, y se especifican iguales a los coeficientes usados para la cara inferior de voladizos de cubierta.
>
> Cuando un edificio con una superficie horizontal del fondo plana está situado sobre un terreno con pendiente, se debe adoptar la máxima altura entre el terreno y el fondo del edificio considerando todas las caras del mismo como altura efectiva de elevación sobre el plano de referencia, h_B. Este criterio es conservador respecto a la definición de zonas de coeficientes de viento para edificios de menos de 20 metros de altura, pero no lleva a cambios significativos en carga.

## Parte 2. Edificios con altura mayor que 20 m

Nota para el usuario: Se debe usar la Parte 2 del Capítulo 5 para calcular presiones de viento sobre componentes y revestimientos (C&R) de edificios cerrados, parcialmente cerrados y parcialmente abiertos con h > 20 m, que tengan las formas de cubierta que se especifican en las Figuras de aplicación.

Estas disposiciones se basan en el Procedimiento Direccional, con presiones de viento que se calculan usando la expresión específica que sea aplicable a cada superficie del edificio.

## 5.4. Tipos de edificios

Las disposiciones del artículo 5.4 se aplican a edificios cerrados, parcialmente cerrados o parcialmente abiertos con altura media de cubierta h > 20 m, con cubierta plana, cubierta con pendiente, cubierta a dos aguas, cubierta a cuatro aguas, cubierta en mansarda, cubierta abovedada o cubierta en forma de cúpula. Los pasos necesarios para el cálculo de cargas de viento sobre componentes y revestimientos (C&R) para este tipo de edificios se muestran en la Tabla 5.4-1.

### 5.4.1. Condiciones

Para calcular las presiones de viento de diseño sobre componentes y revestimientos utilizando las disposiciones del artículo 5.4.2, se deben aplicar al edificio en consideración las condiciones indicadas en la Figura correspondiente.

> **Comentario C 5.4.1.** Condiciones. Los coeficientes de presión que se muestran en la Figura 5.4-1 reflejan los resultados obtenidos de exhaustivos estudios en túnel de viento (Stathopoulos and Dumitrescu- Brulotte, 1989). La disponibilidad de datos de túnel de viento más exhaustivos ha permitido también una simplificación de la zonificación para los coeficientes de presión, las cubiertas planas horizontales se dividen ahora en tres zonas, y las paredes están representadas por dos zonas.
>
> Los coeficientes de presión exterior y las zonas dadas en la Figura 5.4-1 se establecieron mediante ensayos en túnel de viento sobre edificios aislados en forma de caja (Akins and Cermak, 1975; y Peterka and Cermak, 1975).
>
> Los ensayos en túnel de viento de capa límite sobre edificios en altura (mayormente en zona céntrica de ciudades) muestran que se obtienen variaciones en los coeficientes de presión y en la distribución de la presión sobre las diferentes fachadas de edificios (Templin and Cermak, 1978).
>
> Estas variaciones se deben a la geometría del edificio, edificios bajos yuxtapuestos, secciones transversales no rectangulares, retranqueos, y superficies en pendiente. Agregado a esto, los edificios de los alrededores contribuyen a variaciones en la presión.
>
> Los ensayos en túnel de viento indican que los coeficientes de presión no se distribuyen simétricamente y pueden generar cargas torsionales de viento sobre el edificio.
>
> Los ensayos en túnel de viento de capa límite que incluyen el modelado de los edificios circundantes permiten establecer magnitudes y distribuciones más exactas de (GC_p) para edificios que no están aislados o no tienen forma de caja.
>
> En la expresión (5.4-1) aparece un término de presión dinámica, q_i, que está definido como la “presión dinámica para el cálculo de la presión interna”. La presión interna positiva está dictada por la presión exterior positiva sobre la cara a barlovento en el punto donde hay una abertura.
>
> La presión exterior positiva en la abertura está gobernada por el valor de q en el nivel de la abertura, no por q_h. Ya que la evaluación de la presión interna positiva, q_i, se puede realizar conservativamente a la altura h (q_i = q_h).
>
> Para edificios bajos esto no hace mucha diferencia, pero por ejemplo para un edificio de 100 m de altura en exposición B con la abertura más alta a los 20 m, la diferencia entre q_{100} y q_{20} representa el 59 % de incremento en la presión interna. Esto no es realista y representa un grado innecesario de conservadurismo.
>
> Por consiguiente, q_i = q_z para la evaluación de la presión interna positiva en edificios parcialmente cerrados donde la altura z está definida como el nivel de la abertura más alta en el edificio que podría afectar la presión interna positiva.

### 5.4.2. Presiones de viento de diseño

Las presiones de viento de diseño sobre componentes y revestimientos para todos los edificios con h > 20 m se deben calcular de la siguiente expresión:

$$ p = q (GC_p) – q_i (GC_{pi}) \tag{5.4-1} $$

donde:

p presión de viento de diseño, en N/m^2;

q = q_z para paredes a barlovento calculada a la altura z sobre el terreno;

q = q_h para paredes a sotavento, laterales y cubiertas evaluadas a la altura h;

q_i = q_h para paredes a barlovento, laterales, a sotavento y cubiertas de edificios cerrados y para la evaluación de presión interna negativa en edificios parcialmente cerrados o parcialmente abiertos;

q_i = q_z para la evaluación de presión interna positiva en edificios parcialmente cerrados o parcialmente abiertos donde la altura z se define como el nivel de la abertura más elevada del edificio que podría afectar la presión interna positiva. Para la evaluación de la presión interna positiva, q_i se puede evaluar conservadoramente a la altura h (q_i = q_h);

(GC_p) coeficientes de presión externa dados en:

• Figura 5.4-1 para paredes y cubiertas con θ ≤ 7°.

• Figura 5.3-2A a 5.3-2G para cubiertas a dos y a cuatro aguas con θ > 7°, con q_h basado en la exposición definida en el artículo 1.7.

• Figura 5.3-5A y 5B para cubiertas de vertiente única, con q_h basado en la exposición definida en el artículo 1.7.

• Figura 5.3-7 para cubiertas en cúpula, con q_h basado en la exposición definida en el artículo 1.7.

• Figura 5.3-8, para cubiertas abovedadas, con q_h basado en la exposición definida en el artículo 1.7.

• Figura 5.4-1A, para la superficie inferior de edificios elevados.

(GC_{pi}) coeficiente de presión interna dado en Tabla 1.11-1;

q y q_i se deben evaluar usando la exposición definida en el artículo 1.7.3.

#### 5.4.2.1. Superficie horizontal inferior de edificios elevados sobre el terreno

Las presiones de viento de diseño sobre elementos de componentes y revestimientos de la superficie horizontal inferior (fondo) de edificios elevados se calcula usando los coeficientes de presión para techos según la Figura 5.4-1 con las siguientes modificaciones:

1. La presión dinámica, q, usada en la expresión (5.4-1) se calcula a una altura igual a la altura sobre el terreno de la superficie horizontal inferior más un 25 % de la altura del edificio elevado sobre la superficie horizontal inferior, calculada como [h_B + 0,25(h – h_B)]. Para edificios elevados con un fondo plano horizontal y situados sobre una pendiente, h_B se toma como la máxima altura entre la pendiente y el fondo del edificio elevado.

2. Áreas de superficie horizontal sobre espacios parcialmente cerrados y áreas extendiéndose una distancia a_B perpendicular a las paredes con dimensión en planta mayor que 1,2 m, como se muestra en las zonas sombreadas en la Figura 5.4-1A, se diseñarán para resistir una presión positiva igual a la Zona 4 de paredes, obtenida usando la Figura 5.4-1. El valor de a_B es igual a 0,4h_B o el ancho de la pared, lo que sea menor, para establecer las dimensiones de las zonas según la Figura 5.4-1A.

La convención de cargas denota la carga hacia abajo en la superficie inferior con coeficientes de presión negativos y cargas hacia arriba con coeficientes de presión positivos.

Excepción: En edificios con altura media de cubierta h mayor que 20 m y menor que 30 m, se pueden usar los valores de (GC_p) de las Figuras 5.3-1 a 5.3-6 si la altura media de cubierta h no excede la menor dimensión horizontal.

**Tabla 5.4-1. Pasos para calcular cargas de viento sobre Componentes y Revestimientos de edificios cerrados, parcialmente cerrados y parcialmente abiertos con $h > 20$ m**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo, ver Tabla 1.14-1. |
| 2 | Obtener la velocidad básica de viento, $V$ para la categoría de riesgo de aplicación, ver Figuras 1.5-1 A-D. |
| 3 | Establecer los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1.<br>• Factor de altitud, $K_e$, ver artículo 1.12. |
| 4 | Calcular el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular las presiones dinámicas $q$ correspondientes según artículo 5.4.2, ver expresión (1.13-1). |
| 6 | Obtener el coeficiente de presión externa, $(GC_p)$,<br>• paredes, ver Figura 5.4-1,<br>• cubiertas con $\theta < 10°$, ver Figura 5.4-1,<br>• cubiertas con $\theta \ge 10°$, ver Figuras 5.3-2A-G o 5.3-5B,<br>• cubiertas en forma de cúpula, ver Figura 5.3-7,<br>• cubiertas abovedadas, ver Figura 5.3-8,<br>• superficie horizontal inferior de edificios elevados, ver artículo 5.4.2.1. |
| 7 | Calcular la presión de viento, $p$, expresión (5.4-1). |

Paso 2: Obtener la velocidad básica de viento, V para la categoría de riesgo de aplicación, ver Figuras

> **Comentario C 5.4.2.1.** Superficie horizontal inferior de edificios elevados sobre el terreno. Este artículo orienta el cálculo de las presiones de viento de diseño para la cara inferior plana de edificios de más de 20 m de altura, elevados sobre el terreno. Los valores de (GC_p) se obtienen de la Figura 5.4-1. A diferencia de los edificios bajos, que usan la presión dinámica a la altura media de la cubierta, estas disposiciones usan la presión dinámica a una altura igual a la elevación del fondo del edificio más el 25 % de la altura del edificio por encima.
>
> La disposición sobre coeficientes de presión positivos incrementados sobre superficies horizontales directamente arriba y adyacentes a paredes en áreas parcialmente cerradas que se usa en edificios bajos, desarrollada en el artículo C 5.3.2.1, también se aplica aquí. Estas áreas se ilustran en la planta de la Figura 5.4-1A, donde se indican como las áreas sombreadas alrededor del salón cerrado debajo de la estructura principal, dentro del área etiquetada como área parcialmente cerrada. Cuando un edificio con una superficie horizontal del fondo plana está situado sobre un terreno con pendiente, se debe adoptar la máxima altura entre el terreno y el fondo del edificio considerando todas las caras del mismo como altura efectiva de elevación sobre el plano de referencia, h_B. Este criterio se usa para asegurar valores conservadores de la presión dinámica en edificios de más de 20 metros de altura.
>
> Para edificios elevados por encima de un estacionamiento, h_B es la distancia entre el fondo del edificio y la parte superior de la playa de estacionamiento que está debajo. Sin embargo, la altura que se usa para calcular la presión dinámica de referencia continúa siendo la altura de la superficie del fondo del edificio respecto al plano de referencia más el 25 % de la altura del edificio por encima.

## Parte 3. Edificios abiertos

Nota para el Usuario: Utilice la Parte 3 del Capítulo 5 para calcular las presiones de viento sobre componentes y revestimientos (C&R) de edificios abiertos que tienen cubiertas de vertiente única, a dos aguas o a dos aguas con diedro negativo.

Estas disposiciones se basan en el Procedimiento Direccional con presiones de viento calculadas mediante la expresión específica que sea de aplicación para cada superficie de cubierta.

## 5.5. Tipos de edificios

Las disposiciones del artículo 5.5 se aplican a edificios abiertos de todas las alturas que tengan cubierta aislada de vertiente única, a dos aguas, o a dos aguas con diedro negativo. Los pasos necesarios para el cálculo de las cargas de viento sobre componentes y revestimientos para este tipo de edificios se muestran en la Tabla 5.5-1.

> **Comentario C 5.5.** Tipos de edificios. Para determinar las cargas sobre elementos componentes y revestimientos para cubiertas de edificios abiertos usando las Figuras 5.5-1, 5.5-2 y 5.5-3, es importante para el diseñador estructural notar que el coeficiente de presión neta C_N está basado en las contribuciones de las superficies superior e inferior de la cubierta. Esto implica que el elemento recibe carga de ambas superficies. Este no sería el caso si la superficie inferior de la cubierta estuviera separada estructuralmente de la superficie superior de la cubierta. En este caso, los coeficientes de presión se deben separar para el efecto de las presiones de arriba y abajo, o conservativamente, cada superficie se podría diseñar usando el valor de C_N de las Figuras 5.5-1, 5.5-2 y 5.5-3.

### 5.5.1. Condiciones

Las disposiciones del artículo 5.5.2 para el cálculo de presiones de viento de diseño sobre componentes y revestimientos son aplicables a edificios con 0,25 ≤ h/L ≤ 1,0 y θ ≤ 45°, como se indica en las Figuras para cada tipo de construcción.

### 5.5.2. Presiones de viento de diseño

La presión neta de viento de diseño para elementos de componentes y revestimientos de edificios abiertos de todas las alturas con cubierta de vertiente única, cubierta a dos aguas, o cubierta a dos aguas con diedro negativo se debe calcular mediante la siguiente expresión:

$$ p = q_h GC_N \tag{5.5-1} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica evaluada a la altura media de cubierta, h, usando la exposición que se define en el artículo 1.7.3 que resulta de en las cargas de viento más elevadas para cualquier dirección de viento en el lugar;

G factor de efecto de ráfaga del artículo 1.9, y

C_N coeficiente de presión neta dado en:

• Figura 5.5-1 para cubierta de vertiente única,

• Figura 5.5-2 para cubierta a dos aguas,

• Figura 5.5-3 para cubierta a dos aguas con diedro negativo.

Los coeficientes de presión neta, C_N, incluyen las contribuciones de las superficies superior e inferior. Se deben investigar todos los casos de carga que se muestran para cada ángulo de cubierta.

Los signos más y menos significan presión actuando hacia y alejándose desde la superficie superior de la cubierta, respectivamente.

**Tabla 5.5-1. Pasos para calcular cargas de viento sobre componentes y revestimientos de edificios abiertos**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Adoptar los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de efecto de ráfaga, $G$, ver artículo 1.9.<br>• Factor de altitud $K_e$, ver artículo 1.12 y Tabla 1.12-1. |
| 4 | Calcular el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, Ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica $q_h$, ver expresión (1.13-1). |
| 6 | Obtener los coeficientes de presión neta, $C_N$,<br>• cubierta de vertiente única, ver Figura 5.5-1,<br>• cubierta a dos aguas, ver Figura 5.5-2,<br>• cubierta a dos aguas con diedro negativo, ver Figura 5.5-3. |
| 7 | Calcular la presión de viento, $p$, expresión (5.5-1). |

## Parte 4. Accesorios, equipamientos y estructuras sobre techos de edificios

Nota para el usuario: Utilice la Parte 4 del Capítulo 5 para calcular presiones de viento para componentes y revestimientos sobre voladizos de cubierta y parapetos de edificios. Estas disposiciones están basadas en el Procedimiento Direccional con presiones de viento calculadas a partir de expresiones específicas aplicables a cada superficie de voladizos de cubierta o parapetos.

## 5.6. Parapetos

La presión de viento de diseño para elementos de componentes y revestimientos de parapetos de edificios de todos los tipos y alturas se debe obtener de la siguiente expresión:

$$ p = q_p [(GC_p) – (GC_{pi})] \tag{5.6-1} $$

donde:

p presión de viento de diseño, en N/m^2;

q_p presión dinámica evaluada en la parte superior del parapeto;

(GC_p) coeficiente de presión externa dado en:

• Figura 5.3-1 para paredes con h ≤ 20 m,

• Figuras 5.3-2 A a 5.3-2 G para cubiertas planas, cubiertas a dos aguas y cubiertas a cuatro aguas,

• Figura 5.3-3 para cubiertas escalonadas,

• Figura 5.3-4 para cubiertas a dos aguas múltiples,

• Figuras 5.3-5 A y 5.3-5 B para cubiertas de vertiente única,

• Figura 5.3-6 para cubiertas en diente de sierra,

• Figura 5.3-7 para cubiertas en forma de cúpula de todas las alturas,

• Figura 5.4-1 para paredes y cubiertas planas con h > 20 m,

• Figura 5.3-8, para cubiertas abovedadas.

(GC_{pi}) coeficiente de presión interna de Tabla 1.11-1, basado en la porosidad de la envolvente del parapeto.

Se considerarán dos casos de carga, ver Figura 5.6-1:

Caso de carga A: Parapeto a Barlovento: consiste en aplicar la correspondiente presión positiva de pared de la Figura 5.3-1 (h ≤ 20 m) o Figura 5.4-1 (h > 20 m) a la superficie de barlovento del parapeto mientras se aplica la correspondiente presión negativa de zona de borde o esquina de cubierta de Figuras 5.3-2 (A a G), 5.3-3, 5.3-4, 5.3-5 (A o B), 5.3-6, 5.3-7, 5.3-8 o Figura 5.4-1 (h > 20 m), lo que sea de aplicación, a la superficie de sotavento del parapeto.

Caso de carga B: Parapeto a Sotavento: consiste en aplicar la correspondiente presión positiva de pared de la Figura 5.3-1 (h ≤ 20 m) o la Figura 5.4-1

(h > 20 m) a la superficie de barlovento del parapeto mientras se aplica la correspondiente presión negativa de pared de la Figura 5.3-1 (h ≤ 20 m) o la Figura 5.4-1 (h > 20 m) a la superficie de sotavento. Las zonas de borde y esquina se disponen como se muestra en las Figuras que sean de aplicación, (GC_p) se debe determinar para el ángulo de cubierta y área de viento efectiva apropiados de las Figuras que sean aplicables.

Si existe presión interna, se deben evaluar ambos casos de carga bajo la acción de la presión interna positiva y negativa.

Los pasos necesarios para el cálculo de las cargas de viento sobre componentes y revestimientos de parapetos se muestran en la Tabla 5.6-1.

**Tabla 5.6-1. Pasos para calcular cargas de viento sobre componentes y revestimientos de parapetos**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo de aplicación, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de altitud, $K_e$, ver artículo 1.12 y Tabla 1.12-1.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1. |
| 4 | Calcular el coeficiente de exposición para la presión dinámica, $K_h$, en el borde superior del parapeto, ver Tabla 5.3-1. |
| 5 | Calcular la presión dinámica $q_p$, en el borde superior del parapeto, usando la expresión (1.13-1). |
| 6 | Obtener el coeficiente de presión externa para superficies de pared y cubierta adyacentes al parapeto, $(GC_p)$,<br>• paredes con $h \le 20$ m, ver Figura 5.3-1,<br>• cubiertas planas, cubiertas a dos y a cuatro aguas, ver Figuras 5.3-2 A a 5.3-2 G,<br>• cubiertas escalonadas, ver Figura 5.3-3,<br>• cubiertas a dos aguas múltiples, ver Figura 5.3-4,<br>• cubiertas de vertiente única, ver Figuras 5.3-5 A y 5.3-5 B,<br>• cubiertas en diente de sierra, ver Figura 5.3-6,<br>• cubiertas en forma de cúpula de todas las alturas, ver Figura 5.3-7,<br>• paredes y cubiertas planas con $h > 20$ m, ver Figura 5.4-1,<br>• cubiertas abovedadas, ver Figuras 5.3-8. |
| 7 | Calcular la presión de viento, $p$, usando la expresión (5.6-1) sobre las caras a barlovento y sotavento del parapeto, considerando dos casos de carga (Casos A y B) como se muestra en la Figura 5.6-1. |

## 5.7. Voladizos de cubierta

La presión de viento de diseño para voladizos de cubierta de edificios cerrados, parcialmente cerrados y parcialmente abiertos de todas las alturas se debe calcular a partir de la siguiente expresión:

$$ p = q_h [(GC_p) – (GC_{pi})] \tag{5.7-1} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica del artículo 1.13 evaluada a la altura media de cubierta, h, usando la exposición definida en el artículo 1.7.3;

(GC_p) coeficiente de presión externa calculado como la suma de las contribuciones del (GC_p) para la superficie superior del voladizo, obtenido de la Figura correspondiente a la zona de cubierta donde se ubica el voladizo (Figuras 5.3-2 A a G, 5.3-3, 5.3-4, 5.3-5, 5.3-6 o 5.4-1) y el (GC_p) para la superficie inferior, tomado igual a la zona de pared adyacente según la Figura 5.3-1 y ajustado al área efectiva de viento;

(GC_{pi}) coeficiente de presión interna dado en Tabla 1.11-1. Cuando la separación de las superficies superior e inferior del voladizo no configure un volumen interno, se tomará (GC_{pi}) = 0.

Los pasos necesarios para el cálculo de cargas de viento sobre componentes y revestimientos de voladizos de cubierta se presentan en Tabla 5.7-1.

**Tabla 5.7-1. Pasos para calcular cargas de viento sobre componentes y revestimientos de voladizos de cubierta**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo de aplicación, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de altitud, $K_e$, ver artículo 1.12 y Tabla 1.12-1.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1. |
| 4 | Calcular el coeficiente de exposición para la presión dinámica, $K_h$, ver Tabla 5.3-1. |
| 5 | Calcular la presión dinámica $q_h$, en la altura media de cubierta, $h$, usando la expresión (1.13-1). |
| 6 | Obtener el coeficiente de presión externa, $(GC_p)$, como la composición del coeficiente en la superficie superior, obtenido para:<br>• cubiertas planas, cubiertas a dos y a cuatro aguas, ver Figuras 5.3-2 A a 5.3-2 G,<br>• cubiertas escalonadas, ver Figura 5.3-3,<br>• cubiertas a dos aguas múltiples, ver Figura 5.3-4,<br>• cubiertas de vertiente única, ver Figuras 5.3-5 A y 5.3-5 B,<br>• cubiertas en diente de sierra, ver Figura 5.3-6,<br>• edificios con $h > 20$ m, ver Figura 5.4-1, y para paredes, obtenido según Figura 5.3-1 o 5.4-1. |
| 7 | Calcular la presión de viento, $p$, utilizando la expresión (5.7-1), referirse a la Figura 5.7-1. |

## 5.8. Estructuras y equipamientos sobre techos de edificios

La presión sobre componentes y revestimientos de cada pared de una estructura sobre techo debe ser igual a la fuerza lateral calculada según el artículo 4.5.1 dividida por el área de la superficie de pared respectiva de la estructura sobre el techo y se debe considerar que actúa hacia el interior y hacia el exterior.

La presión sobre componentes y revestimientos de la cubierta del equipamiento o estructura debe ser igual a la fuerza vertical de levantamiento calculada de acuerdo con el artículo 4.5.1 dividida por el área proyectada horizontal de la cubierta de la estructura sobre techo y se debe considerar que actúa en dirección hacia arriba.

## 5.9. Aleros adosados a paredes de edificios

La presión de viento de diseño para aleros adosados a las paredes de edificios se calcula con la siguiente expresión:

$$ p = q_h (GC_p) \tag{5.9-1} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica del artículo 1.13 evaluada a la altura media de cubierta, h, usando la exposición definida en el artículo 1.7.3;

(GC_p) coeficiente de presión neta para aleros adosados a paredes dado en las Figuras 5.9-1A-B (para edificios con h ≤ 20 m) y 5.9-2A-B (para edificios con h > 20 m) para la contribución de las superficies superior e inferior respectivamente y su efecto neto combinado.

Los pasos necesarios para el cálculo de cargas de viento sobre componentes y revestimientos de aleros adosados a paredes se presentan en Tabla 5.9-1.

Excepción:

1. Como alternativa al uso de (GC_p) de la Figura 5.9-2A para edificios con altura media de cubierta entre 20 m y 30 m, el valor de (GC_p) puede ser interpolado linealmente para la altura media de cubierta de 20 m de la Figura 5.9-1A y el valor para altura media de cubierta de 30 m de la Figura 5.9-2A para cada relación h_c/h_e del alero adosado.

2. Como alternativa al uso de (GC_{pn}) de la Figura 5.9-2B para edificios con altura media de cubierta entre 20 m y 30 m, el valor de (GC_{pn}) puede ser interpolado linealmente para la altura media de cubierta de 20 m de la Figura 5.9-1B y el valor para altura media de cubierta de 30 m de la Figura 5.9-2B para cada relación h_c/h_e del alero adosado.

**Tabla 5.9-1. Pasos para calcular cargas de viento sobre aleros adosados a paredes de edificios**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo de aplicación, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de altitud, $K_e$, ver artículo 1.12 y Tabla 1.12-1. |
| 4 | Calcular el coeficiente de exposición para la presión dinámica, $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica $q_h$, en la altura media de cubierta, $h$, usando la expresión (1.13-1). |
| 6 | Obtener el coeficiente de presión por superficie $(GC_p)$ o de presión neta $(GC_{pn})$, usando las Figuras 5.9-1A-B (para edificios con $h \le 20$ m) o las Figuras 5.9-2A-B (para edificios con $h > 20$ m). |
| 7 | Calcular la presión de viento, $p$, utilizando la expresión (5.9-1). |

Figuras 5.9-1A-B (para edificios con h ≤ 20 m) o las Figuras 5.9-2A-B (para edificios con

> **Comentario C 5.9.** Aleros adosados a paredes de edificios. Las disposiciones de esta sección se basan en los resultados de ensayos en túnel de viento reportados por Zisis y Stathopoulos (2010); Zisis y asoc. (2011); Candelario y asoc. (2014); Zisis y asoc. (2017); Sakib y asoc. (n.d.); y Naeiji y asoc. (2020). Los datos experimentales que se disponen para esta tipología son limitados y por ello se restringe la aplicabilidad de esta sección a aleros planos con pendiente menor o igual a 2 %. Las Figuras 5.9-1A y 5.9-1B se usan para edificios de hasta 20 m de alto, y las Figuras 5.9-2A y 5.9-2B se usan para edificios de más de 20 m de alto. Los aleros adosados son diferentes de los voladizos de cubierta, que son simplemente extensiones de las cubiertas, de igual pendiente.
>
> Para edificios de hasta 20 m de alto con aleros con dos superficies físicas, se necesita aplicar ambas Figuras: 5.9-1A y 5.9-1B. La Figura 5.9-1A, que especifica los coeficientes sobre las superficies superior e inferior por separado, se usa para dimensionar las fijaciones de los elementos de la superficie superior e inferior. La Figura 5.9-1B se usa para dimensionar la estructura del alero (por ejemplo, vigas, columnas y fijaciones al edificio). Si el alero consta de una única superficie, solo se aplica la Figura 5.9-1B. Para edificios de más de 20 m de alto se procede de forma análoga con las Figuras 5.9-2A y 5.9-2B.
>
> Los valores de (GC_p) de las figuras se dan en formato de ecuación en las Tablas C 5.9-1 a C 5.9-4.
>
> **Tabla C 5.9-1. Coeficientes de presión sobre superficies de aleros adosados a edificios con $h \le 20$ m (ver Figura 5.9-1A)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Valores negativos para superficie superior | $-1{,}15$ | $A \le 1{,}0$ |
> | Valores negativos para superficie superior | $-1{,}15 + 0{,}4 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para superficie superior | $-0{,}75$ | $A > 10{,}0$ |
> | Valores negativos para superficie inferior | $-0{,}8$ | $A \le 1{,}0$ |
> | Valores negativos para superficie inferior | $-0{,}8 + 0{,}15 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para superficie inferior | $-0{,}65$ | $A > 10{,}0$ |
> | Valores positivos para ambas superficies | $0{,}8$ | $A \le 1{,}0$ |
> | Valores positivos para ambas superficies | $0{,}8 - 0{,}2 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores positivos para ambas superficies | $0{,}6$ | $A > 10{,}0$ |
>
> **Tabla C 5.9-2. Coeficientes de presión neta sobre aleros adosados a edificios con $h \le 20$ m (ver Figura 5.9-1B)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Valores negativos para $0{,}9 \le h_c/h_e \le 1$ | $-1{,}4$ | $A \le 1{,}0$ |
> | Valores negativos para $0{,}9 \le h_c/h_e \le 1$ | $-1{,}4 + 0{,}3 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para $0{,}9 \le h_c/h_e \le 1$ | $-1{,}1$ | $A > 10{,}0$ |
> | Valores negativos para $0{,}5 < h_c/h_e < 0{,}9$ | $-0{,}9$ | $A \le 1{,}0$ |
> | Valores negativos para $0{,}5 < h_c/h_e < 0{,}9$ | $-0{,}9 + 0{,}25 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para $0{,}5 < h_c/h_e < 0{,}9$ | $-0{,}65$ | $A > 10{,}0$ |
> | Valores negativos para $h_c/h_e \le 0{,}5$ | $-0{,}6$ | $A \le 1{,}0$ |
> | Valores negativos para $h_c/h_e \le 0{,}5$ | $-0{,}6 + 0{,}1 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para $h_c/h_e \le 0{,}5$ | $-0{,}5$ | $A > 10{,}0$ |
> | Valores positivos para todo $h_c/h_e$ | $0{,}9$ | $A \le 1{,}0$ |
> | Valores positivos para todo $h_c/h_e$ | $0{,}9 - 0{,}25 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores positivos para todo $h_c/h_e$ | $0{,}65$ | $A > 10{,}0$ |
>
> **Tabla C 5.9-3. Coeficientes de presión sobre superficies de aleros adosados a edificios con $h > 20$ m (ver Figura 5.9-2A)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Valores negativos para superficie superior | $-1{,}9$ | $A \le 1{,}0$ |
> | Valores negativos para superficie superior | $-1{,}9 + 0{,}2 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para superficie superior | $-2{,}4 + 0{,}7 \log(A)$ | $10{,}0 < A \le 100$ |
> | Valores negativos para superficie inferior | $-1{,}0$ | $A \le 1{,}0$ |
> | Valores negativos para superficie inferior | $-1{,}0 + 0{,}2 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para superficie inferior | $-1{,}1 + 0{,}3 \log(A)$ | $10{,}0 < A \le 100$ |
> | Valores positivos para ambas superficies | $0{,}8$ | $A \le 1{,}0$ |
> | Valores positivos para ambas superficies | $0{,}8 - 0{,}2 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores positivos para ambas superficies | $0{,}6$ | $A > 10{,}0$ |
>
> **Tabla C 5.9-4. Coeficientes de presión neta sobre aleros adosados a edificios con $h > 20$ m (ver Figura 5.9-2B)**
>
> | Caso | $GC_p$ | Área efectiva $A$ (m²) |
> |---|---|---|
> | Valores negativos para $0{,}9 \le h_c/h_e \le 1$ | $-2{,}3$ | $A \le 1{,}0$ |
> | Valores negativos para $0{,}9 \le h_c/h_e \le 1$ | $-2{,}3 + 0{,}2 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para $0{,}9 \le h_c/h_e \le 1$ | $-3{,}0 + 0{,}9 \log(A)$ | $10{,}0 < A \le 100$ |
> | Valores negativos para $0{,}1 < h_c/h_e < 0{,}9$ | $-1{,}3$ | $A \le 1{,}0$ |
> | Valores negativos para $0{,}1 < h_c/h_e < 0{,}9$ | $-1{,}3 + 0{,}55 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores negativos para $0{,}1 < h_c/h_e < 0{,}9$ | $-0{,}75$ | $A > 10{,}0$ |
> | Valores positivos para todo $h_c/h_e$ | $0{,}9$ | $A \le 1{,}0$ |
> | Valores positivos para todo $h_c/h_e$ | $0{,}9 - 0{,}25 \log(A)$ | $1{,}0 < A \le 10{,}0$ |
> | Valores positivos para todo $h_c/h_e$ | $0{,}65$ | $A > 10{,}0$ |

## Parte 5. Otros tipos de estructuras

## 5.10. Silos, tanques y recipientes cilíndricos verticales con h ≤ 40 m

Las presiones de viento en las superficies de silos, tanques y recipientes cilíndricos verticales aislados se calculan según los artículos 5.10.1 a 5.10.5.

Los silos, tanques y recipientes cilíndricos verticales de similar tamaño con espaciamiento de centro a centro mayor que 2 diámetros se tratan como estructuras aisladas. Para espaciamientos menores de 1,25 diámetros, las estructuras se tratan como agrupadas y las presiones de viento se calculan según el artículo 5.10.6. Para espaciamientos intermedios los valores de C_p o C_f se obtienen por interpolación lineal. Los pasos requeridos para el cálculo se muestran en la Tabla 5.10-1.

**Tabla 5.10-1. Pasos para calcular cargas de viento sobre: Silos, tanques y recipientes cilíndricos verticales**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo de aplicación, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1.<br>• Factor de altitud, $K_e$, ver artículo 1.12 y Tabla 1.12-1. |
| 4 | Calcular el coeficiente de exposición para la presión dinámica, $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica $q_h$, en la altura media de cubierta, $h$, usando la expresión (1.13-1). |
| 6 | Obtener el coeficiente de presión por superficie $(GC_p)$,<br>• paredes, ver artículos 5.10.2 y 5.10.6.<br>• cubiertas, ver artículos 5.10.4 y 5.10.6. |
| 7 | Calcular la presión de viento, $p$, utilizando la expresión (5.10-1). |

> **Comentario C 5.10.** Silos, tanques y recipientes cilíndricos verticales con h ≤ 40 m. El artículo 5.10 contiene las recomendaciones para evaluar las presiones de viento sobre las paredes y techos de silos y tanques. Los resultados de silos aislados y agrupados se basan mayormente en Standards Australia (2011) y en los ensayos de viento de Sabransky and Melbourne (1987) y Macdonald y asoc. (1988, 1990). En los ensayos en túnel de viento se encontraron incrementos significativos en las presiones medias de silos agrupados, por ello las especificaciones de silos y tanques agrupados se incluyen en esta sección.

### 5.10.1. Presión de viento de diseño

La presión de viento de diseño en componentes y revestimientos (C&R) de silos, tanques y recipientes cilíndricos verticales aislados se calcula con la siguiente expresión:

$$ p = q_h [(GC_p) – (GC_{pi})] \tag{5.10-1} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica del artículo 1.13 evaluada a la altura media de cubierta, h, usando la exposición definida en el artículo 1.7.3;

(GC_p) coeficiente de presión externa dado en:

• artículo 5.10.2 para las paredes,

• artículo 5.10.4 para los techos,

• artículo 5.10.5 para las superficies inferiores;

(GC_{pi}) coeficiente de presión interna dado en Tabla 1.11-1 y artículo 5.10.3.

### 5.10.2. Paredes externas de silos, tanques y recipientes cilíndricos verticales aislados

Las presiones externas en paredes de silos, tanques y recipientes cilíndricos verticales aislados se calculan con los coeficientes de presión externa (GC_p) en función del ángulo α con la expresión (5.10-2), para el rango de relaciones de dimensiones que se indica.

$$ C_{p(\alpha)} = k_b\,C_{(\alpha)} \tag{5.10-2} $$

donde el cilindro de diámetro D está apoyado en el suelo o soportado por columnas que lo separan una altura C menor que la altura del cilindro H, como se muestra en la Figura 5.10-1.

La relación H/D está dentro del rango 0,25 a 4,0 inclusive, el ángulo α se mide entre la dirección del viento y el punto de la pared analizado, en grados.

$$ k_b = 1{,}0 \quad \text{para } C_{(\alpha)} \ge -0{,}15 $$

$$ k_b = 1{,}0 - 0{,}55\,(C_{(\alpha)} + 0{,}15)\log_{10}(H/D) \quad \text{para } C_{(\alpha)} < -0{,}15 \tag{5.10-3} $$

$$ C_{(\alpha)} = -0{,}5 + 0{,}4\cos\alpha + 0{,}8\cos 2\alpha + 0{,}3\cos 3\alpha - 0{,}1\cos 4\alpha - 0{,}05\cos 5\alpha \tag{5.10-4} $$

La Figura 5.10-1 proporciona los coeficientes de presión externa para paredes (GC_p), incluyendo la distribución gráfica de los mismos, alrededor del perímetro de la pared.

> **Comentario C 5.10.2.** Paredes externas de silos, tanques y recipientes cilíndricos verticales aislados. Este artículo especifica los coeficientes de presión externa C_p(α) para las paredes de recipientes cilíndricos, silos y tanques. Los coeficientes de presión para silos aislados se adoptan de AS/NZS 1170.2:2011 (Standards Australia, 2011). Se hace notar que a diferencia de ASCE 7-22, en este reglamento se especifica el valor de C_p(α) en la expresión (5.10-2) (equivalente a la (30.10-2) de ASCE 7) en lugar de (GC_p(α)). Esto está en línea con el formato de CIRSOC 102-2005 y equipara el valor de la carga de diseño a lo que se obtendría aplicando la norma AS/NZS 1170.2:2011; de otra manera habría una sobreestimación respecto a estos criterios.

**5.10.3.** Presiones en las superficies interiores de las paredes exteriores de silos, tanques y recipientes cilíndricos verticales aislados y abiertos en la parte superior

Las presiones en las superficies interiores de las paredes exteriores de silos, tanques y recipientes cilíndricos verticales abiertos en la parte superior se calculan con la expresión (5.10-5).

$$ (GC_{pi}) = -0,9 – 0,35 log_{10}(H/D) \tag{5.10-5} $$

> **Comentario C 5.10.3.** Presiones en las superficies interiores de las paredes exteriores de silos, tanques y recipientes cilíndricos verticales aislados y abiertos en la parte superior
>
> Esta sección específica los coeficientes de presión interna (GC_{pi}) para las paredes de silos, tanques y recipientes cilíndricos verticales. Los coeficientes de presión (GC_{pi}) se adoptan de Standards Australia (2011). En base a los resultados de ensayos en túnel de viento, las presiones medias sobre paredes para silos, tanques y recipientes cilíndricos verticales con la parte superior abierta son diferentes de aquellos con techos cónicos o planos. La Tabla C 5.10-1 lista los coeficientes de presión media (GC_p – (GC_{pi})) para silos, tanques y recipientes cilíndricos verticales con la parte superior abierta en base a las expresiones (5.10-2) y (5.10-5). La distribución de presión alrededor del perímetro de la pared se muestra en la Figura C 5.10-1.
>
> **Tabla C 5.10-1. Coeficientes medios de presión $(GC_p - (GC_{pi}))$ para tanques abiertos en la parte superior**
>
> Columnas: relación de aspecto $H/D$.
>
> | Ángulo $\alpha$ | 0,25 | 0,50 | 1 | 2 | 3 | 4 |
> |---|---|---|---|---|---|---|
> | 0° | 1,69 | 1,80 | 1,9 | 2 | 2,07 | 2,11 |
> | 15° | 1,39 | 1,50 | 1,6 | 1,7 | 1,77 | 1,81 |
> | 30° | 0,99 | 1,10 | 1,2 | 1,3 | 1,37 | 1,41 |
> | 45° | 0,39 | 0,50 | 0,6 | 0,7 | 0,77 | 0,81 |
> | 60° | -0,01 | -0,01 | -0,01 | -0,1 | -0,13 | -0,09 |
> | 75° | -0,11 | -0,31 | -0,5 | -0,7 | -0,83 | -0,89 |
> | 90° | -0,11 | -0,31 | -0,5 | -0,7 | -0,83 | -0,89 |
> | 105° | -0,01 | -0,11 | -0,2 | -0,3 | -0,33 | -0,29 |
> | 120° | 0,09 | 0,10 | 0,2 | 0,2 | 0,27 | 0,21 |
> | 135° | 0,29 | 0,30 | 0,4 | 0,5 | 0,47 | 0,51 |
> | 150° | 0,29 | 0,40 | 0,5 | 0,5 | 0,57 | 0,61 |
> | 165° | 0,29 | 0,40 | 0,5 | 0,5 | 0,57 | 0,61 |
> | 180° | 0,29 | 0,40 | 0,5 | 0,5 | 0,57 | 0,61 |
>
> Tabla C 5.10-1. Coeficientes medios de presión

### 5.10.4. Cubiertas de silos, tanques y recipientes cilíndricos verticales aislados

Las presiones externas sobre las cubiertas o tapas de silos, tanques y recipientes cilíndricos verticales aislados se calcularán con los coeficientes de presión externa (GC_p) dados en la Figura 5.10-2 para las Zonas 1, 2, 3 y 4.

La Zona 3 es aplicable a los bordes a barlovento de cubiertas con un ángulo de inclinación menor o igual a 30°, y la Zona 4 es aplicable a la región cercana al ápex del cono para cubiertas con un ángulo de inclinación mayor a 15°. Las áreas a las que se aplica cada valor se muestran en la Figura 5.10-2.

> **Comentario C 5.10.4.** Cubiertas de silos, tanques y recipientes cilíndricos verticales aislados. Esta sección específica los coeficientes de presión externa (GC_p) para cubiertas de silos, tanques y recipientes cilíndricos verticales. Como se muestra en la Figura 5.10-2, se cubren dos condiciones: cubiertas de Clase 1, que tienen un ángulo θ < 10º, y cubiertas de Clase 2, que tienen 10º ≤ θ ≤ 30º. Las Zonas 1 se definen de forma distinta para cada clase. Para la Clase 1, la Zona 1 se incrementan con la altura. Para la Clase 2, se incrementa con el diámetro. Las presiones de la Zona 3 corresponden a las presiones locales cerca de los bordes de barlovento de ambas clases, mientras que la Zona 4 corresponde a la zona cerca del ápex sólo de las estructuras de Clase 2. La Figura C 5.10-2 es la representación gráfica de la vista en elevación para los coeficientes de presión externa (GC_p). Para las cubiertas de Clase 1, los coeficientes de presión externa se basan en comparaciones con cubiertas en forma de cúpula y cubiertas planas del Capítulo 27 de ASCE 7-10, para máximas condiciones de sustentación. Los resultados de cubiertas de Clase 2 son consistentes con Sabransky and Melbourne (1987) y Macdonald y asoc. (1988).

### 5.10.5. Superficie inferior de silos, tanques y recipientes cilíndricos verticales aislados, separados del suelo

Los valores de (GC_p) para la superficie inferior de silos, tanques y recipientes cilíndricos verticales aislados separados del suelo se tomará igual a 1,2 y -0,9 para la Zona 3 y 0,8 y 0,6 para las Zonas 1 y 2, como se muestra en la Figura 5.10-2.

### 5.10.6. Cubiertas y paredes de silos, tanques y recipientes cilíndricos verticales agrupados

Para los grupos con espaciamientos menores que 1,25D, los coeficientes de presión externa (GC_p) se tomarán de la Figura 5.10-3 para las Zonas 1, 2, 3a, 3b y 4 para cubiertas y de la Figura 5.10-4 para Zonas 5a, 5b, 8 y 9 para paredes.

> **Comentario C 5.10.6.** Cubiertas y paredes de silos, tanques y recipientes cilíndricos verticales agrupados. Los valores de (GC_p) para cubiertas y paredes de silos agrupados se basan mayormente en AS/NZS 1170.2 (Standards Australia, 2011) y en ensayos en túnel de viento de Sabransky and Melbourne (1987) y Macdonald y asoc. (1990). Los resultados de Sabransky and Melbourne (1987) sobre un grupo de tres silos alineados con un espacio igual a 0,25D entre paredes adyacentes (1,25D de centro a centro) indicaron que los coeficientes de presión media en las zonas próximas al espacio entre silos se incrementaron 70 % en relación a un silo aislado. Un resultado similar se observó sobre el techo en la zona cercana a la pared. Se concluyó que un espaciamiento de 0,25D produce la máxima interferencia entre dos cilindros finitos.
>
> Los resultados de Macdonald y asoc. (1990) sobre un grupo de cinco silos alineados, con varios espaciamientos entre centros, indicaron que la región de presión positiva en la cara a barlovento abarca un sector de ángulo de circunferencia mayor que en el caso de un silo aislado; y que altas presiones medias negativas ocurren cerca del punto de mínima distancia entre silos adyacentes y en la esquina exterior de los grupos.

### 5.10.7. Fuerza total de empuje en las paredes

La fuerza total de empuje para la pared de depósitos, silos y tanques circulares, elevados o apoyados sobre el terreno, se calcula con la expresión:

$$ F_e = 0,63 q_h D H \tag{5.10-7} $$

donde:

F_e fuerza total de empuje en la pared, en N;

q_h presión dinámica del artículo 1.13 evaluada a la altura h, usando la exposición definida en el artículo 1.7.3.

## 5.11. Paneles solares sobre cubiertas de edificios de todas las alturas con cubiertas planas o a dos aguas con inclinaciones menores a 7º

Las presiones de viento de diseño para módulos y paneles solares ubicados en cubiertas se calculan de acuerdo con el artículo 4.5.3 para conjuntos que cumplan los requerimientos geométricos del artículo 4.5.3.

## 5.12. Solados de cubiertas de edificios de todas las alturas con inclinaciones menores o iguales a 7º

Las presiones de diseño netas de levantamiento para las piezas de solados de cubiertas de edificios de todas las alturas con inclinaciones menores o iguales a 7º se calculan con la siguiente expresión:

$$ p = q_h C_{Lnet} \tag{5.12-1} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica del artículo 1.13 evaluada a la altura media de cubierta, h, de la cubierta sobre la cual el solado está colocado, usando la exposición definida en el artículo 1.7.3;

C_{Lnet} Coeficiente de presión neta de levantamiento, tomado como:

• el valor del coeficiente de presión externa, GC_p, de las Figuras 5.3-2A y 5.4-1, o bien,

• obtenido por ensayos aprobados realizados de acuerdo con el Capítulo 6, o bien,

• obtenidos por métodos descriptos en literatura reconocida.

> **Comentario C 5.12.** Solados de cubiertas de edificios de todas las alturas con inclinaciones menores o iguales a 7º. Es frecuente la colocación sobre techos de piezas de solado apoyadas sin fijaciones, con huelgos entre ellas y con un espacio debajo, entre las piezas y la membrana, usando accesorios de apoyo, tales como pedestales. Los huelgos entre piezas y otras aberturas que también pueden estar presentes cuando se trata de piezas porosas afectan sustancialmente la presión neta de sustentación (Irwin y asoc., 2012; Asghari Mooneghi y asoc., 2014, 2016, 2017). El efecto de ecualización de presiones es similar al observado en paneles solares montados paralelos a la superficie del techo (Kopp, 2013, Stenabaugh y asoc., 2015; Banks, 2012). Las sustentaciones más altas ocurren generalmente cerca de los bordes del techo, particularmente cerca de las esquinas, donde aparecen vórtices que causan altas succiones localizadas. La ecualización de presión, que depende del tamaño de los huelgos entre las piezas de solado y la altura de los pedestales sobre los cuales se los monta, ayuda a reducir la sustentación neta comparada con la presión externa calculada para un techo. Entonces, si se usa coeficientes de presión externa del techo para el diseño de solados de cubierta, opción (a) en el artículo 5.12, generalmente resulta en un diseño conservador.
>
> La alternativa (b) en el artículo 5.12 permite determinar efectos de ecualización de presión sobre las piezas de solado mediante ensayos en túnel de viento. Estos ensayos son de dos tipos: medición de C_{Lnet} por integración de presiones netas entre la superficie superior e inferior; y medición directa de la velocidad de viento al nivel de la cubierta al cual se inicia la voladura, a partir de la cual el valor efectivo de C_{Lnet} puede ser inferido. En ensayos en túnel de viento se deben considerar los siguientes factores:
>
> • Geometría del edificio y la cubierta;
>
> • Relación del tamaño del huelgo entre piezas de solado y la altura de los pedestales sobre los cuales van montados (d_g / h_g);
>
> • Interconexión entre las piezas de solado mediante cintas u otros medios que incremente el área afectiva sobre el cual actúe la sustentación, y por lo tanto el peso que puede ser sustentado;
>
> • Efectos dinámicos que impidan a las piezas de solado responder instantáneamente a fuerzas de sustentación de corta duración; y
>
> • Efectos de altura de parapeto.
>
> La alternativa (c) en el artículo 5.12 permite el uso de métodos de la literatura reconocida. Los métodos deben tomar en cuenta los cinco factores mencionados anteriormente. Para piezas de solado colocadas directamente sobre la membrana de la cubierta como parte de un sistema de lastre, se dispone de guías en ANSI/SRPI RP-4 (2013) para alturas de cubierta menores de 46 m.

## Parte 6. Edificios de baja altura – procedimiento simplificado

Nota para el usuario: La Parte 6 del Capítulo 5 es un método simplificado para el cálculo de las presiones de viento para los C&R de edificios cerrados o parcialmente cerrados de diafragma simple cuya altura es h ≤ 10 m. Las presiones de viento se obtienen directamente de una Tabla. El edificio debe tener una forma de planta y geometría de cubierta semejante a las Figuras presentadas. Este método es una simplificación del método tradicional “para todas las alturas”, contenido en la Parte 1 de este capítulo.

> **Comentario (Parte 6).**
>
> El procedimiento que se describe en el artículo 5.13 es equivalente al Procedimiento Simplificado del Capítulo 4 de CIRSOC 102-2005. A diferencia de aquél no es necesario adoptar un Factor de Importancia y la Velocidad Básica de Viento se adopta de uno de los tres mapas de las Figuras 1.5-1 A-C conforme a la Categoría de Riesgo; lo cual se relaciona a cambios generales en la estructura del Reglamento y no específicamente a este procedimiento simplificado. Debido a que las figuras de donde se extraen los coeficientes de carga para construir las tablas de valores de este método son diferentes en esta revisión a las de CIRSOC 102-2005, se limitó el método a inclinaciones de cubierta de hasta 7º para mantener la consistencia del procedimiento entre una y otra revisión. Los dieciséis valores de velocidades de viento con que se entra a la Tabla 5.13-2 se eligieron para que el usuario aplique el método en una amplia variedad de casos sin necesidad de hacer interpolaciones. Esos dieciséis valores comprenden las estructuras de categoría I, II, III y IV de CABA, Córdoba, Corrientes, Formosa, Posadas, Resistencia, Rosario, Salta, San Juan, San Luis, San Miguel de Tucumán y Santa Rosa; y estructuras de categoría I y II de Bahía Blanca, Rawson, Río Gallegos, Ushuaia y Viedma. Además, las especificaciones se desdoblaron en las correspondientes a SPRFV, que están en la Parte 2 del Capítulo 2, y las correspondientes a C&R, que están en esta sección.
>
> La Parte 6 del Capítulo 5 se incluye en este Reglamento para que el Proyectista o Diseñador Estructural de edificios de diafragma simple de baja altura (h ≤ 10 m) y forma regular pueda elegir directamente de la Tabla 5.13-2 las presiones para las paredes y la cubierta, requiriendo en algunos casos multiplicar los mismos por un factor en función de la categoría de exposición. Este tipo de edificios son relativamente comunes, lo que justifica mantener su tratamiento en forma simplificada. ASCE 7-22 no incluye un procedimiento simplificado.
>
> Para que el Proyectista o Diseñador Estructural utilice el Método Simplificado, el edificio debe cumplir la totalidad de los siete requisitos del artículo 5.13.2.; de otro modo se deben usar los métodos de la Parte 1 o la Parte 2 según corresponda. Los valores están tabulados para la exposición B; se proporcionan factores de multiplicación para las demás exposiciones comunes.
>
> Se han utilizado los siguientes valores en la preparación de las Tablas:
>
> h = 10 m,
>
> Exposición B,
>
> K_z = 0,71;
>
> K_d = 0,85;
>
> K_{zt} = 1,0;
>
> K_e = 1,0;
>
> (GC_{pi}) = ± 0,18 (edificio cerrado y parcialmente abierto)
>
> (GC_{pi}) = ± 0,55 (edificio parcialmente cerrado)
>
> Coeficientes de presión según las Figuras 5.3-1 y 5.3-2A.

## 5.13. Tipos de edificios

El procedimiento especificado en este artículo se aplica al cálculo de cargas de viento para componentes y revestimientos (C&R) de edificios que cumplan los requisitos del artículo 5.13.2.

### 5.13.1. Procedimiento de diseño

Los pasos necesarios para dicho cálculo se muestran en Tabla 5.13-1.

**Tabla 5.13-1. Pasos para calcular las cargas de viento sobre los SPRFV de edificios cerrados o parcialmente cerrados de diafragma simple ($h \le 10$ m)**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Verificar que el edificio no esté sometido a efectos topográficos, $K_{zt} = 1$, ver artículo 1.8 y Figura 1.8-1.<br>• Clasificación de cerramientos, ver artículo 1.10. |
| 4 | Calcular el área efectiva $A$ para cada componente y revestimiento a diseñar, ver artículo 1.2. |
| 5 | Las cargas de viento para cada C&R se obtienen a partir de la Tabla 5.13-2, en función del área efectiva $A$ de cada C&R y la zona en la cual se encuentra ubicado. Estas presiones netas de diseño incluyen la contribución de las presiones exteriores e interiores y se deben aplicar a cada superficie exterior. |

### 5.13.2. Campo de validez

Un edificio cerrado total o parcialmente cuyas cargas de viento de diseño se calculan de acuerdo con este apartado debe cumplir las siguientes condiciones:

1. Se trata de un edificio con diafragmas simples, tal como se define en el artículo 1.2,

2. el ángulo de inclinación de la cubierta del edificio es menor o igual a 7°,

3. la altura media de la cubierta del edificio es menor o igual a 10 m,

4. el edificio es de forma regular, como se define en el artículo 1.2,

5. el edificio no se encuadra como edificio flexible, como se define en el artículo 1.2,

6. la estructura del edificio no posee juntas de dilatación o separaciones, y

7. el edificio no está sujeto a los efectos topográficos del artículo 1.8 (esto es, K_{zt} = 1,0).

### 5.13.3. Revestimiento permeable al aire

Las cargas de viento de diseño obtenidas según la Tabla 5.13-2 se deben usar para todo revestimiento permeable al aire, a menos que se garanticen cargas menores a través de datos de ensayos aprobados o de bibliografía reconocida para el tipo de revestimiento permeable considerado.

## Figuras y tablas del final del capítulo

**Figura 5.3-1. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Paredes. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-1.jpg)

*Descripción de la figura:* perspectiva de un edificio con cubierta a dos aguas. En cada pared, la Zona 5 es la franja vertical de ancho $a$ junto a cada esquina y la Zona 4 es el resto. El gráfico da $(GC_p)$ en función del área efectiva de viento, en escala logarítmica.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, la que sea menor, pero no menos que 4 % de la menor dimensión horizontal o 1 m. **Excepción:** para edificios con $\theta = 0°$ a 7° y una dimensión horizontal mínima superior a 90 m, la dimensión $a$ se limitará a un máximo de $0{,}8h$.
- $h$ = altura media de la cubierta, en m. Para $\theta \le 10°$, se utilizará la altura del alero.
- $\theta$ = ángulo del plano de la cubierta con la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 4 (negativo) | -1,1 en 1 m² | -0,8 en 50 m² |
| 5 (negativo) | -1,4 en 1 m² | -0,8 en 50 m² |
| 4 y 5 (positivo) | +1,0 en 1 m² | +0,7 en 50 m² |

Las expresiones de estas curvas están en la Tabla C 5.3-1 (Comentario).

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. En escala horizontal se llevan las áreas de viento efectivas, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente se debe diseñar para presiones máximas positivas y negativas.
5. Los valores de $(GC_p)$ para paredes se deben reducir en un 10 % cuando $\theta \le 10°$.

**Figura 5.3-1A. Zonas de coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Superficie horizontal inferior de edificios elevados. Edificios cerrados, parcialmente cerrados o parcialmente abiertos con espacios abiertos o parcialmente cerrados en la parte inferior**

![](../figuras/fig-5.3-1A.jpg)

*Descripción de la figura:* planta del cielorraso inferior reflejado y elevación de un edificio elevado, con alturas $h$ y $h_B$. Zona 2: franja perimetral de ancho $0{,}6h_B$. Zona 3: esquinas en forma de L, con lados de $0{,}6h_B$ y ancho $0{,}2h_B$. Zona 1: franja siguiente hacia el interior, de ancho $0{,}6h_B$. Zona 1': el resto del interior. Zona $4^+$: franja de ancho $a_B$ alrededor del área cerrada de la planta inferior (donde la pared mide más de 1,20 m) y el espacio entre paredes que sobresalen más de 1,20 m. No da valores de $(GC_p)$; ver la nota 8 de la Figura 5.3-2A.

**Figura 5.3-2A. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas a dos aguas, $\theta \le 7°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-2A.jpg)

*Descripción de la figura:* planta y elevación de la cubierta. Zona 2: franja perimetral de ancho $0{,}6h$. Zona 3: esquinas en forma de L, con lados de $0{,}6h$ y ancho $0{,}2h$. Zona 1: franja siguiente hacia el interior, de ancho $0{,}6h$. Zona 1': el resto del interior. Hay dos gráficos de $(GC_p)$ en función del área efectiva de viento: «CUBIERTAS» y «ALERO».

Notación:

- $h$ = la altura del alero, en m.
- $\theta$ = ángulo del plano de la cubierta con la horizontal, en grados.

**Cubiertas.** $(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1' (negativo) | -0,9 en 10 m² | -0,4 en 100 m² |
| 1 (negativo) | -1,7 en 1 m² | -1,0 en 50 m² |
| 2 (negativo) | -2,3 en 1 m² | -1,4 en 50 m² |
| 3 (negativo) | -3,2 en 1 m² | -1,4 en 50 m² |
| Todas (positivo) | +0,3 en 1 m² | +0,2 en 10 m² |

**Alero (voladizo).** $(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 | Vértice 3 |
|---|---|---|---|
| 1 y 1' (negativo) | -1,7 en 1 m² | -1,6 en 10 m² | -1,0 en 50 m² |
| 2 (negativo) | -2,3 en 1 m² | -1,1 en 50 m² | — |
| 3 (negativo) | -3,2 en 1 m² | -1,1 en 50 m² | — |

Las expresiones de estas curvas están en la Tabla C 5.3-2 (Comentario).

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente se debe diseñar para presiones máximas, positivas y negativas.
5. Si existe un parapeto de 1 m o más alto alrededor del perímetro de la cubierta, los valores negativos de $(GC_p)$ en la Zona 3 deben igualar a los de la Zona 2, y los valores positivos de $(GC_p)$ en las Zonas 2 y 3 se deben igualar a los de las Zonas de pared 4 y 5, respectivamente, en la Figura 5.3-1.
6. Los valores de $(GC_p)$ para los voladizos de cubierta incluyen las contribuciones de presión de las superficies superior e inferior.
7. Si existen voladizos, la dimensión horizontal menor del edificio no incluirá ninguna dimensión de voladizo, pero la distancia al borde, $a$, se medirá desde el borde exterior del voladizo.
8. Para superficie inferior de edificios separados del suelo, según Figura 5.3-1A los valores en la zona $4^+$ se obtienen de la curva positiva para zona 4 de la Figura 5.3-1.

**Figura 5.3-2B. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas a dos aguas, $7° < \theta \le 20°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-2B.jpg)

*Descripción de la figura:* planta y elevación de la cubierta. Zona 3: esquinas de $a \times a$ en los extremos de la cumbrera, a cada lado. Zona 2: franjas de ancho $a$ a cada lado de la cumbrera y a lo largo de los bordes de hastial. Zona 1: el resto. El gráfico da $(GC_p)$ en función del área efectiva de viento, en escala logarítmica.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. Si existe un voladizo, la distancia al borde se medirá desde el borde exterior del voladizo. Las dimensiones horizontales utilizadas para calcular la distancia al borde no incluirán ninguna dimensión del voladizo.
- $h$ = altura media de la cubierta, en m. Para $\theta \le 10°$, se utilizará la altura del alero.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante. En el gráfico, el tramo inclinado de la Zona 2 termina cerca de 25 m²; se da el límite de la Tabla C 5.3-3 (20 m²).

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -2,0 en 2 m² | -0,5 en 30 m² |
| 2 (negativo) | -2,7 en 1 m² | -1,0 en 20 m² |
| 3 (negativo) | -3,6 en 1 m² | -1,8 en 10 m² |
| Todas (positivo) | +0,6 en 1 m² | +0,3 en 20 m² |

Las expresiones de estas curvas están en la Tabla C 5.3-3 (Comentario).

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente se debe diseñar para presiones máximas, positivas y negativas.
5. Los valores de $(GC_p)$ para los voladizos de cubierta se deben determinar conforme al artículo 5.7.

**Figura 5.3-2C. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas a dos aguas, $20° < \theta \le 27°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-2C.jpg)

*Descripción de la figura:* planta y elevación de la cubierta. Zona 3: esquinas de $a \times a$ en los extremos de la cumbrera, a cada lado. Zona 2: franjas de ancho $a$ a cada lado de la cumbrera y a lo largo de los bordes de hastial. Zona 1: el resto. El gráfico da $(GC_p)$ en función del área efectiva de viento, en escala logarítmica.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. Si existe un voladizo, la distancia al borde se medirá desde el borde exterior del voladizo. Las dimensiones horizontales utilizadas para calcular la distancia al borde no incluirán ninguna dimensión del voladizo.
- $h$ = altura media de la cubierta, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,5 en 1 m² | -0,8 en 20 m² |
| 2 (negativo) | -2,5 en 1 m² | -1,2 en 10 m² |
| 3 (negativo) | -3,0 en 1 m² | -1,4 en 10 m² |
| Todas (positivo) | +0,6 en 1 m² | +0,3 en 20 m² |

Las expresiones de estas curvas están en la Tabla C 5.3-4 (Comentario).

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente se debe diseñar para presiones máximas positivas y negativas.
5. Los valores de $(GC_p)$ para los voladizos de cubierta se deben determinar conforme al artículo 5.7.

**Figura 5.3-2D. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas a dos aguas, $27° < \theta \le 45°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-2D.jpg)

*Descripción de la figura:* planta y elevación de la cubierta. Zona 3: las cuatro esquinas, de $a \times a$. Zona 2: franja de ancho $a$ a lo largo de los bordes de hastial, entre las esquinas. Zona 1: el resto. El gráfico da $(GC_p)$ en función del área efectiva de viento, en escala logarítmica.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. Si existe un voladizo, la distancia al borde se medirá desde el borde exterior del voladizo. Las dimensiones horizontales utilizadas para calcular la distancia al borde no incluirán ninguna dimensión del voladizo.
- $h$ = altura media de la cubierta, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,8 en 1 m² | -0,8 en 10 m² |
| 2 (negativo) | -2,0 en 1 m² | -1,0 en 20 m² |
| 3 (negativo) | -2,5 en 1 m² | -1,0 en 20 m² |
| Todas (positivo) | +0,9 en 1 m² | +0,5 en 20 m² |

Las expresiones de estas curvas están en la Tabla C 5.3-5 (Comentario).

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente se debe diseñar para presiones máximas positivas y negativas.
5. Los valores de $(GC_p)$ para los voladizos de cubierta se deben determinar conforme al artículo 5.7.

**Figura 5.3-2E. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas a cuatro aguas, $7° < \theta \le 20°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-2E.jpg)

*Descripción de la figura:* planta y elevación de la cubierta. Zona 3: franja perimetral de ancho $a$ a lo largo de los aleros. Zona 2: franjas de ancho $a$ a cada lado de la cumbrera y de las limatesas. Zona 1: el interior de cada faldón. El gráfico da $(GC_p)$ en función del área efectiva de viento, en escala logarítmica.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. Si existe un voladizo, la distancia al borde se medirá desde el borde exterior del voladizo. Las dimensiones horizontales utilizadas para calcular la distancia al borde no incluirán ninguna dimensión del voladizo.
- $h$ = altura media de la cubierta, en m. Para $\theta \le 10°$, se utilizará la altura del alero.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,8 en 2 m² | -0,8 en 20 m² |
| 2 (negativo) | -2,4 en 1 m² | -1,3 en 20 m² |
| 3 (negativo) | -2,6 en 1 m² | -1,4 en 20 m² |
| Todas (positivo) | +0,7 en 1 m² | +0,3 en 10 m² |

Las expresiones de estas curvas están en la Tabla C 5.3-6 (Comentario).

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente se debe diseñar para presiones máximas positivas y negativas.
5. Los valores de $(GC_p)$ para los voladizos de cubierta se deben determinar conforme al artículo 5.7.

**Figura 5.3-2F. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas a cuatro aguas, $20° < \theta \le 27°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-2F.jpg)

*Descripción de la figura:* planta y elevación de la cubierta. Zona 3: franja perimetral de ancho $a$ a lo largo de los aleros. Zona 2: franjas de ancho $a$ a cada lado de la cumbrera y de las limatesas. Zona 1: el interior de cada faldón. El gráfico da $(GC_p)$ en función del área efectiva de viento, en escala logarítmica.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. Si existe un voladizo, la distancia al borde se medirá desde el borde exterior del voladizo. Las dimensiones horizontales utilizadas para calcular la distancia al borde no incluirán ninguna dimensión del voladizo.
- $h$ = altura media de la cubierta, en m. Para $\theta \le 10°$, se utilizará la altura del alero.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,4 en 1 m² | -0,8 en 20 m² |
| 2 y 3 (negativo) | -2,0 en 1 m² | -1,0 en 20 m² |
| Todas (positivo) | +0,7 en 1 m² | +0,3 en 10 m² |

Las expresiones de estas curvas están en la Tabla C 5.3-7 (Comentario).

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente se debe diseñar para presiones máximas positivas y negativas.
5. Los valores de $(GC_p)$ para los voladizos de cubierta se deben determinar conforme al artículo 5.7.

**Figura 5.3-2G. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas a cuatro aguas, $\theta = 45°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-2G.jpg)

*Descripción de la figura:* planta y elevación de la cubierta. Zona 3: franja perimetral de ancho $a$ a lo largo de los aleros. Zona 2: franjas de ancho $a$ a cada lado de la cumbrera y de las limatesas. Zona 1: el interior de cada faldón. El gráfico da $(GC_p)$ en función del área efectiva de viento, en escala logarítmica.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. Si existe un voladizo, la distancia al borde se medirá desde el borde exterior del voladizo. Las dimensiones horizontales utilizadas para calcular la distancia al borde no incluirán ninguna dimensión del voladizo.
- $h$ = altura media de la cubierta, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,5 en 1 m² | -0,7 en 20 m² |
| 2 (negativo) | -1,8 en 1 m² | -0,8 en 20 m² |
| 3 (negativo) | -2,4 en 1 m² | -1,0 en 20 m² |
| Todas (positivo) | +0,7 en 1 m² | +0,3 en 10 m² |

Las expresiones de estas curvas están en la Tabla C 5.3-8 (Comentario).

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente se debe diseñar para presiones máximas positivas y negativas.
5. Los valores de $(GC_p)$ para los voladizos de cubierta se deben determinar conforme al artículo 5.7.
6. Para pendientes de cubierta $27° < \theta \le 45°$, interpolar los coeficientes $(GC_p)$ de las Figuras 5.3-2F y 5.3-2G, para cada zona de interés. Utilice la siguiente fórmula de interpolación:

$$ \frac{[GC_p(2G) - GC_p(2F)] \cdot (\theta - 27°)}{(45° - 27°)} + GC_p(2F) $$

**Figura 5.3-3. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas escalonadas, $\theta \le 7°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-3.jpg)

*Descripción de la figura:* dos perspectivas de cubiertas escalonadas: una con un solo escalón y otra con un sector bajo entre dos altos, con anchos $W_1$, $W_2$ y $W_3$ y ancho total $W$; $h = h_1 + h_2$. En la cubierta alta, las zonas 1, 2 y 3 de la Figura 5.3-2A tienen dimensiones de $0{,}6h$ y $0{,}2h$. En la cubierta baja se marca, junto a la pared del escalón, una franja de ancho $1{,}5h_2$ (dibujo superior) o $1{,}5h_1$ (dibujo inferior); en los bordes libres, las zonas miden $0{,}6h_2$ y $0{,}2h$.

Notación:

- $h$ = altura media de la cubierta, en m.
- $h_1$ = altura del escalón 1, en m.
- $h_2$ = altura del escalón 2, en m.
- $W$ = ancho del edificio.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

Nota:

Las designaciones de las zonas corresponden a las de la Figura 5.3-2A. De esa figura se deben tomar los valores de los coeficientes de carga.

**Figura 5.3-4. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas a dos aguas múltiples. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-4.jpg)

*Descripción de la figura:* planta y elevación de una cubierta de varios módulos a dos aguas. En cada módulo, Zona 3: esquinas y extremos de cumbrera, de lado $a$; Zona 2: franjas de ancho $a$ en el perímetro y a cada lado de la cumbrera; Zona 1: el resto. Hay dos gráficos de $(GC_p)$, según la pendiente.

Notación:

- $a$ = 10 % de la menor dimensión horizontal de un módulo de un solo vano o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal de un módulo de un solo vano, ni menos de 1 m.
- $h$ = altura media de la cubierta, en m. Para $\theta \le 10°$, se utilizará la altura del alero.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

**$10° < \theta \le 30°$.** $(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,6 en 1 m² | -1,4 en 10 m² |
| 2 (negativo) | -2,2 en 1 m² | -1,7 en 10 m² |
| 3 (negativo) | -2,7 en 1 m² | -1,7 en 10 m² |
| Todas (positivo) | +0,6 en 1 m² | +0,4 en 10 m² |

**$30° < \theta \le 45°$.** $(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -2,0 en 1 m² | -1,1 en 10 m² |
| 2 (negativo) | -2,5 en 1 m² | -1,7 en 10 m² |
| 3 (negativo) | -2,6 en 1 m² | -1,7 en 10 m² |
| Todas (positivo) | +1,0 en 1 m² | +0,8 en 10 m² |

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente debe estar diseñado para presiones positivas y negativas máximas.
5. Para $\theta \le 10°$, se deben usar los valores de $(GC_p)$ de la Figura 5.3-2A.

**Figura 5.3-5A. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas de vertiente única, $3° < \theta \le 10°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-5A.jpg)

*Descripción de la figura:* planta y elevación. En el borde alto, Zona 2': franja de ancho $2a$, y Zona 3': esquinas de $2a \times 4a$. En los bordes laterales, Zona 2': franja de ancho $2a$. En el borde bajo, Zona 2: franja de ancho $a$, y Zona 3: esquinas de $2a \times 2a$. Zona 1: el interior. El gráfico da $(GC_p)$ en función del área efectiva de viento.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal, ni menos de 1 m.
- $h$ = La altura del alero se utilizará para $\theta \le 10°$.
- $\theta$ = Ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante. La curva de la Zona 1 es constante para toda área.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,1 en 1 m² | — |
| 2 (negativo) | -1,3 en 1 m² | -1,2 en 10 m² |
| 2' (negativo) | -1,6 en 1 m² | -1,5 en 10 m² |
| 3 (negativo) | -1,8 en 1 m² | -1,2 en 10 m² |
| 3' (negativo) | -2,6 en 1 m² | -1,6 en 10 m² |
| Todas (positivo) | +0,3 en 1 m² | +0,2 en 10 m² |

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente debe estar diseñado para presiones positivas y negativas máximas.
5. Para $\theta \le 3°$, se deben usar los valores de $(GC_p)$ de la Figura 5.3-2A.

**Figura 5.3-5B. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas de vertiente única, $10° < \theta \le 30°$. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-5B.jpg)

*Descripción de la figura:* planta y elevación. En el borde alto, Zona 2: franja de ancho $2a$, y Zona 3: esquinas de $2a \times 4a$. En los demás bordes, Zona 2: franja de ancho $a$. Zona 1: el interior. El gráfico da $(GC_p)$ en función del área efectiva de viento.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal, ni menos de 1 m.
- $h$ = altura media de la cubierta, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,3 en 1 m² | -1,1 en 10 m² |
| 2 (negativo) | -1,6 en 1 m² | -1,2 en 10 m² |
| 3 (negativo) | -2,9 en 1 m² | -2,0 en 10 m² |
| Todas (positivo) | +0,4 en 1 m² | +0,3 en 10 m² |

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente debe estar diseñado para presiones positivas y negativas máximas.

**Figura 5.3-6. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 20$ m. Cubiertas en diente de sierra. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-6.jpg)

*Descripción de la figura:* planta y elevación de una cubierta de cuatro módulos, rotulados A, B, C y D en la elevación. Zona 2: franja perimetral de ancho $a$. Zona 3: esquinas de $a \times 2a$ en el lado alto y de $a \times a$ en el lado bajo. Zona 1: el interior. El gráfico da $(GC_p)$ en función del área efectiva de viento.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal, ni menos de 1 m.
- $h$ = altura media de la cubierta, en m. Para $\theta \le 10°$, se utilizará la altura del alero.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 | Vértice 3 |
|---|---|---|---|
| 1 (negativo) | -2,2 en 1 m² | -1,1 en 50 m² | — |
| 2 (negativo) | -3,2 en 1 m² | -1,6 en 50 m² | — |
| 3, curva superior (negativo) | -4,1 en 1 m² | -3,7 en 10 m² | -2,1 en 50 m² |
| 3, curva inferior (negativo) | -2,6 en 10 m² | -1,9 en 50 m² | — |
| 1 (positivo) | +0,7 en 1 m² | +0,4 en 50 m² | — |
| 2 (positivo) | +1,1 en 1 m² | +0,8 en 10 m² | — |
| 3 (positivo) | +0,8 en 1 m² | +0,7 en 10 m² | — |

*Nota de transcripción:* el gráfico tiene dos curvas negativas rotuladas «3» y no indica a qué módulos (A, B, C o D) corresponde cada una.

Notas:

1. La escala vertical contiene los valores de $(GC_p)$ que se deben usar con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Cada componente debe estar diseñado para presiones positivas y negativas máximas.
5. Para $\theta \le 10°$, se deben usar los valores de $(GC_p)$ de la Figura 5.3-2A.

**Figura 5.3-7. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. Todo $h$. Cubiertas en forma de cúpula. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-7.jpg)

*Descripción de la figura:* elevación y planta de una cúpula de base circular, con la dirección del viento, el diámetro $D$, la altura a la base $h_D$, la elevación $f$ y el ángulo $\theta$.

Notación:

- $f$ = elevación del domo, en m.
- $D$ = diámetro, en m.
- $h_D$ = altura a la base del domo, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

**Coeficientes para cúpulas de base circular, $(GC_p)$**

| | Presiones negativas | Presiones positivas | Presiones positivas |
|---|---|---|---|
| $\theta$, grados | 0-90 | 0-60 | 61-90 |
| $(GC_p)$ | -0,9 | +0,9 | +0,5 |

Notas:

1. Los valores indican $(GC_p)$ para ser usados con $q_{(h_D+f)}$ donde $h_D + f$ es la altura en la parte superior de la cúpula.
2. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
3. Cada componente debe estar diseñado para las presiones máximas positivas y negativas.
4. Los valores se aplican a: $0 \le h_D/D \le 0{,}5$, $0{,}2 \le f/D \le 0{,}5$.
5. $\theta = 0°$ en la línea de arranque del domo, $\theta = 90°$ en el punto superior del centro del domo.

**Figura 5.3-8. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. Todo $h$. Cubiertas abovedadas. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.3-8.jpg)

*Descripción de la figura:* perspectiva de una cubierta abovedada. Zona 2: franjas en los dos extremos de la bóveda. Zona 1: el sector central.

| $r$ | Zona 1 | Zona 2 | Todas las zonas |
|---|---|---|---|
| 0,5 | -1,5 | Figura 5.3-2B a Figura 5.3-2D | +0,5 |
| 0,3 | -1 | Figura 5.3-2B a Figura 5.3-2D | +0,5 |
| 0,2 | -0,75 | Figura 5.3-2B a Figura 5.3-2D | +0,5 |
| 0,1 | Figura 5.3-2A | Figura 5.3-2A | — |

Notación:

- $r$ = relación flecha/luz

Notas:

1. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
2. Cada componente debe estar diseñado para presiones positivas y negativas máximas, cuando se especifican.
3. Las cubiertas con $r \le 0{,}1$ se asimilarán a cubiertas planas y los coeficientes de carga para C&R se adoptarán de la Figura 5.3-2A.
4. Para la Zona 2 de las cubiertas con $r > 0{,}1$, los coeficientes de carga se asimilarán a los de la Zona 2 de las Figuras 5.3-2B a 5.3-2D, según corresponda al ángulo de inclinación de cubierta $\theta$ = $\arctan(2r)$.

**Figura 5.4-1. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h > 20$ m. Paredes y cubiertas. Edificios cerrados, parcialmente cerrados o parcialmente abiertos**

![](../figuras/fig-5.4-1.jpg)

*Descripción de la figura:* planta de cubierta y elevación de paredes. En la cubierta, Zona 2: franja perimetral de ancho $a$; Zona 3: esquinas en forma de L, con lados de $2a$ y ancho $a$; Zona 1: el interior. En las paredes, Zona 5: franjas verticales de ancho $a$ en los bordes; Zona 4: el resto. El gráfico da $(GC_p)$ en función del área efectiva de viento.

Notación:

- $a$ = 10 % de la menor dimensión horizontal, pero no menos de 1 m.
- $h$ = altura media de la cubierta, en m. Para $\theta \le 10°$, se utilizará la altura del alero.
- $z$ = altura sobre el suelo, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,4 en 1 m² | -0,9 en 50 m² |
| 2 (negativo) | -2,3 en 1 m² | -1,6 en 50 m² |
| 3 (negativo) | -3,2 en 1 m² | -2,3 en 50 m² |
| 4 (negativo) | -0,9 en 2 m² | -0,7 en 50 m² |
| 5 (negativo) | -1,8 en 2 m² | -1,0 en 50 m² |
| 4 y 5 (positivo) | +0,9 en 2 m² | +0,6 en 50 m² |

Notas:

1. La escala vertical indica $(GC_p)$ que se deben usar con $q_z$ o $q_h$, según corresponda.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
4. Con valores positivos de $(GC_p)$ se debe usar $q_z$ y con valores negativos se debe usar $q_h$.
5. Cada componente se debe diseñar para presiones máximas positivas y negativas.
6. Los coeficientes son para techos con ángulo $\theta \le 7°$. Para otras configuraciones de cubierta ver el artículo 5.4.2.
7. Si se proporciona un parapeto de 1 m o más alto alrededor del perímetro de la cubierta con $\theta \le 10°$, la Zona 3 se tratará como Zona 2.

**Figura 5.4-1A. Zonas de coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h > 20$ m. Superficie horizontal inferior de edificios elevados. Edificios cerrados, parcialmente cerrados o parcialmente abiertos con espacios abiertos o parcialmente cerrados en la parte inferior**

![](../figuras/fig-5.4-1A.jpg)

*Descripción de la figura:* planta del cielorraso inferior reflejado y elevación de un edificio elevado. Zona 2: franja perimetral de ancho $a$. Zona 3: esquinas de lado $2a$. Zona 1: el interior. Zona $4^+$: franja de ancho $a_B$ alrededor del área cerrada de la planta inferior, donde la pared mide más de 1,20 m. No da valores de $(GC_p)$.

**Figura 5.5-1. Coeficientes de presión neta, $C_N$. Componentes y revestimientos. $0{,}25 \le h/L \le 1{,}0$. Cubiertas aisladas de vertiente única, $\theta \le 45°$. Edificios abiertos**

![](../figuras/fig-5.5-1.jpg)

*Descripción de la figura:* elevación y planta de una cubierta aislada de una vertiente, con $h$, $L$ y $\theta$. Las zonas son anillos concéntricos de ancho $a$: Zona 3 el exterior, Zona 2 el siguiente y Zona 1 el centro.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal ni menos de 1 m.
- $h$ = altura media de la cubierta, en m.
- $L$ = dimensión horizontal del edificio, medida a lo largo de la dirección del viento, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

**Coeficientes de presión neta, $C_N$**

Cada zona tiene un valor positivo y uno negativo.

| $\theta$ | Área efectiva de viento | Sin bloqueo, Zona 3 | Sin bloqueo, Zona 2 | Sin bloqueo, Zona 1 | Con bloqueo, Zona 3 | Con bloqueo, Zona 2 | Con bloqueo, Zona 1 |
|---|---|---|---|---|---|---|---|
| 0° | $\le a^2$ | 2,4 / -3,3 | 1,8 / -1,7 | 1,2 / -1,1 | 1,0 / -3,6 | 0,8 / -1,8 | 0,5 / -1,2 |
| 0° | $> a^2$, $\le 4{,}0a^2$ | 1,8 / -1,7 | 1,8 / -1,7 | 1,2 / -1,1 | 0,8 / -1,8 | 0,8 / -1,8 | 0,5 / -1,2 |
| 0° | $> 4{,}0a^2$ | 1,2 / -1,1 | 1,2 / -1,1 | 1,2 / -1,1 | 0,5 / -1,2 | 0,5 / -1,2 | 0,5 / -1,2 |
| 7,5° | $\le a^2$ | 3,2 / -4,2 | 2,4 / -2,1 | 1,6 / -1,4 | 1,6 / -5,1 | 1,2 / -2,6 | 0,8 / -1,7 |
| 7,5° | $> a^2$, $\le 4{,}0a^2$ | 2,4 / -2,1 | 2,4 / -2,1 | 1,6 / -1,4 | 1,2 / -2,6 | 1,2 / -2,6 | 0,8 / -1,7 |
| 7,5° | $> 4{,}0a^2$ | 1,6 / -1,4 | 1,6 / -1,4 | 1,6 / -1,4 | 0,8 / -1,7 | 0,8 / -1,7 | 0,8 / -1,7 |
| 15° | $\le a^2$ | 3,6 / -3,8 | 2,7 / -2,9 | 1,8 / -1,9 | 2,4 / -4,2 | 1,8 / -3,2 | 1,2 / -2,1 |
| 15° | $> a^2$, $\le 4{,}0a^2$ | 2,7 / -2,9 | 2,7 / -2,9 | 1,8 / -1,9 | 1,8 / -3,2 | 1,8 / -3,2 | 1,2 / -2,1 |
| 15° | $> 4{,}0a^2$ | 1,8 / -1,9 | 1,8 / -1,9 | 1,8 / -1,9 | 1,2 / -2,1 | 1,2 / -2,1 | 1,2 / -2,1 |
| 30° | $\le a^2$ | 5,2 / -5,0 | 3,9 / -3,8 | 2,6 / -2,5 | 3,2 / -4,6 | 2,4 / -3,5 | 1,6 / -2,3 |
| 30° | $> a^2$, $\le 4{,}0a^2$ | 3,9 / -3,8 | 3,9 / -3,8 | 2,6 / -2,5 | 2,4 / -3,5 | 2,4 / -3,5 | 1,6 / -2,3 |
| 30° | $> 4{,}0a^2$ | 2,6 / -2,5 | 2,6 / -2,5 | 2,6 / -2,5 | 1,6 / -2,3 | 1,6 / -2,3 | 1,6 / -2,3 |
| 45° | $\le a^2$ | 5,2 / -4,6 | 3,9 / -3,5 | 2,6 / -2,3 | 4,2 / -3,8 | 3,2 / -2,9 | 2,1 / -1,9 |
| 45° | $> a^2$, $\le 4{,}0a^2$ | 3,9 / -3,5 | 3,9 / -3,5 | 2,6 / -2,3 | 3,2 / -2,9 | 3,2 / -2,9 | 2,1 / -1,9 |
| 45° | $> 4{,}0a^2$ | 2,6 / -2,3 | 2,6 / -2,3 | 2,6 / -2,3 | 2,1 / -1,9 | 2,1 / -1,9 | 2,1 / -1,9 |

Notas:

1. $C_N$ denota presiones netas (contribuciones de las superficies superior e inferior).
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ distintos a los mostrados, se permite la interpolación lineal.
4. Los signos más y menos significan presiones que actúan acercándose o alejándose de la superficie superior de la cubierta, respectivamente.
5. Los componentes y elementos de revestimiento se deben diseñar para los coeficientes de presión positiva y negativa que se muestran.

**Figura 5.5-2. Coeficientes de presión neta, $C_N$. Componentes y revestimientos. $0{,}25 \le h/L \le 1{,}0$. Cubiertas aisladas a dos aguas, $\theta \le 45°$. Edificios abiertos**

![](../figuras/fig-5.5-2.jpg)

*Descripción de la figura:* elevación y planta de una cubierta aislada a dos aguas, con $h$, $L$ y $\theta$. Las zonas son anillos concéntricos de ancho $a$: Zona 3 el exterior, Zona 2 el siguiente y Zona 1 el centro. Para $\theta < 10°$ los anillos rodean la cubierta completa; para $\theta \ge 10°$, cada faldón por separado.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal ni menos de 1 m. La dimensión $a$ es como se muestra en la Figura 5.8-1.
- $h$ = altura media de la cubierta, en m.
- $L$ = dimensión horizontal del edificio, medida a lo largo de la dirección del viento, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

*Nota de transcripción:* el original remite aquí a la «Figura 5.8-1», que no existe en este Reglamento.

**Coeficientes de presión neta, $C_N$**

Cada zona tiene un valor positivo y uno negativo.

| $\theta$ | Área efectiva de viento | Sin bloqueo, Zona 3 | Sin bloqueo, Zona 2 | Sin bloqueo, Zona 1 | Con bloqueo, Zona 3 | Con bloqueo, Zona 2 | Con bloqueo, Zona 1 |
|---|---|---|---|---|---|---|---|
| 0° | $\le a^2$ | 2,4 / -3,3 | 1,8 / -1,7 | 1,2 / -1,1 | 1,0 / -3,6 | 0,8 / -1,8 | 0,5 / -1,2 |
| 0° | $> a^2$, $\le 4{,}0a^2$ | 1,8 / -1,7 | 1,8 / -1,7 | 1,2 / -1,1 | 0,8 / -1,8 | 0,8 / -1,8 | 0,5 / -1,2 |
| 0° | $> 4{,}0a^2$ | 1,2 / -1,1 | 1,2 / -1,1 | 1,2 / -1,1 | 0,5 / -1,2 | 0,5 / -1,2 | 0,5 / -1,2 |
| 7,5° | $\le a^2$ | 2,2 / -3,6 | 1,7 / -1,8 | 1,1 / -1,2 | 1,0 / -5,1 | 0,8 / -2,6 | 0,5 / -1,7 |
| 7,5° | $> a^2$, $\le 4{,}0a^2$ | 1,7 / -1,8 | 1,7 / -1,8 | 1,1 / -1,2 | 0,8 / -2,6 | 0,8 / -2,6 | 0,5 / -1,7 |
| 7,5° | $> 4{,}0a^2$ | 1,1 / -1,2 | 1,1 / -1,2 | 1,1 / -1,2 | 0,5 / -1,7 | 0,5 / -1,7 | 0,5 / -1,7 |
| 15° | $\le a^2$ | 2,2 / -2,2 | 1,7 / -1,7 | 1,1 / -1,1 | 1,0 / -3,2 | 0,8 / -2,4 | 0,5 / -1,6 |
| 15° | $> a^2$, $\le 4{,}0a^2$ | 1,7 / -1,7 | 1,7 / -1,7 | 1,1 / -1,1 | 0,8 / -2,4 | 0,8 / -2,4 | 0,5 / -1,6 |
| 15° | $> 4{,}0a^2$ | 1,1 / -1,1 | 1,1 / -1,1 | 1,1 / -1,1 | 0,5 / -1,6 | 0,5 / -1,6 | 0,5 / -1,6 |
| 30° | $\le a^2$ | 2,6 / -1,8 | 2,0 / -1,4 | 1,3 / -0,9 | 1,0 / -2,4 | 0,8 / -1,8 | 0,5 / -1,2 |
| 30° | $> a^2$, $\le 4{,}0a^2$ | 2,0 / -1,4 | 2,0 / -1,4 | 1,3 / -0,9 | 0,8 / -1,8 | 0,8 / -1,8 | 0,5 / -1,2 |
| 30° | $> 4{,}0a^2$ | 1,3 / -0,9 | 1,3 / -0,9 | 1,3 / -0,9 | 0,5 / -1,2 | 0,5 / -1,2 | 0,5 / -1,2 |
| 45° | $\le a^2$ | 2,2 / -1,6 | 1,7 / -1,2 | 1,1 / -0,8 | 1,0 / -2,4 | 0,8 / -1,8 | 0,5 / -1,2 |
| 45° | $> a^2$, $\le 4{,}0a^2$ | 1,7 / -1,2 | 1,7 / -1,2 | 1,1 / -0,8 | 0,8 / -1,8 | 0,8 / -1,8 | 0,5 / -1,2 |
| 45° | $> 4{,}0a^2$ | 1,1 / -0,8 | 1,1 / -0,8 | 1,1 / -0,8 | 0,5 / -1,2 | 0,5 / -1,2 | 0,5 / -1,2 |

Notas:

1. $C_N$ denota presiones netas (contribuciones de las superficies superior e inferior).
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ distintos a los mostrados, se permite la interpolación lineal.
4. Los signos más y menos significan presiones que actúan acercándose o alejándose de la superficie superior de la cubierta, respectivamente.
5. Los componentes y elementos de revestimiento se deben diseñar para los coeficientes de presión positiva y negativa que se muestran.

**Figura 5.5-3. Coeficientes de presión neta, $C_N$. Componentes y revestimientos. $0{,}25 \le h/L \le 1{,}0$. Cubierta aislada a dos aguas con diedro negativo, $\theta \le 45°$. Edificios abiertos**

![](../figuras/fig-5.5-3.jpg)

*Descripción de la figura:* elevación y planta de una cubierta aislada a dos aguas invertida (faldones que bajan hacia el centro), con $h$, $L$ y $\theta$. Las zonas son anillos concéntricos de ancho $a$: Zona 3 el exterior, Zona 2 el siguiente y Zona 1 el centro. Para $\theta < 10°$ los anillos rodean la cubierta completa; para $\theta \ge 10°$, cada faldón por separado.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal ni menos de 1 m. La dimensión $a$ es como se muestra en la Figura 5.8-1.
- $h$ = altura media de la cubierta, en m.
- $L$ = dimensión horizontal del edificio, medida a lo largo de la dirección del viento, en m.
- $\theta$ = ángulo del plano de la cubierta desde la horizontal, en grados.

*Nota de transcripción:* el original remite aquí a la «Figura 5.8-1», que no existe en este Reglamento.

**Coeficientes de presión neta, $C_N$**

Cada zona tiene un valor positivo y uno negativo.

| $\theta$ | Área efectiva de viento | Sin bloqueo, Zona 3 | Sin bloqueo, Zona 2 | Sin bloqueo, Zona 1 | Con bloqueo, Zona 3 | Con bloqueo, Zona 2 | Con bloqueo, Zona 1 |
|---|---|---|---|---|---|---|---|
| 0° | $\le a^2$ | 2,4 / -3,3 | 1,8 / -1,7 | 1,2 / -1,1 | 1,0 / -3,6 | 0,8 / -1,8 | 0,5 / -1,2 |
| 0° | $> a^2$, $\le 4{,}0a^2$ | 1,8 / -1,7 | 1,8 / -1,7 | 1,2 / -1,1 | 0,8 / -1,8 | 0,8 / -1,8 | 0,5 / -1,2 |
| 0° | $> 4{,}0a^2$ | 1,2 / -1,1 | 1,2 / -1,1 | 1,2 / -1,1 | 0,5 / -1,2 | 0,5 / -1,2 | 0,5 / -1,2 |
| 7,5° | $\le a^2$ | 2,4 / -3,3 | 1,8 / -1,7 | 1,2 / -1,1 | 1,0 / -4,8 | 0,8 / -2,4 | 0,5 / -1,6 |
| 7,5° | $> a^2$, $\le 4{,}0a^2$ | 1,8 / -1,7 | 1,8 / -1,7 | 1,2 / -1,1 | 0,8 / -2,4 | 0,8 / -2,4 | 0,5 / -1,6 |
| 7,5° | $> 4{,}0a^2$ | 1,2 / -1,1 | 1,2 / -1,1 | 1,2 / -1,1 | 0,5 / -1,6 | 0,5 / -1,6 | 0,5 / -1,6 |
| 15° | $\le a^2$ | 2,2 / -2,2 | 1,7 / -1,7 | 1,1 / -1,1 | 1,0 / -2,4 | 0,8 / -1,8 | 0,5 / -1,2 |
| 15° | $> a^2$, $\le 4{,}0a^2$ | 1,7 / -1,7 | 1,7 / -1,7 | 1,1 / -1,1 | 0,8 / -1,8 | 0,8 / -1,8 | 0,5 / -1,2 |
| 15° | $> 4{,}0a^2$ | 1,1 / -1,1 | 1,1 / -1,1 | 1,1 / -1,1 | 0,5 / -1,2 | 0,5 / -1,2 | 0,5 / -1,2 |
| 30° | $\le a^2$ | 1,8 / -2,6 | 1,4 / -2,0 | 0,9 / -1,3 | 1,0 / -2,8 | 0,8 / -2,1 | 0,5 / -1,4 |
| 30° | $> a^2$, $\le 4{,}0a^2$ | 1,4 / -2,0 | 1,4 / -2,0 | 0,9 / -1,3 | 0,8 / -2,1 | 0,8 / -2,1 | 0,5 / -1,4 |
| 30° | $> 4{,}0a^2$ | 0,9 / -1,3 | 0,9 / -1,3 | 0,9 / -1,3 | 0,5 / -1,4 | 0,5 / -1,4 | 0,5 / -1,4 |
| 45° | $\le a^2$ | 1,6 / -2,2 | 1,2 / -1,7 | 0,8 / -1,1 | 1,0 / -2,4 | 0,8 / -1,8 | 0,5 / -1,2 |
| 45° | $> a^2$, $\le 4{,}0a^2$ | 1,2 / -1,7 | 1,2 / -1,7 | 0,8 / -1,1 | 0,8 / -1,8 | 0,8 / -1,8 | 0,5 / -1,2 |
| 45° | $> 4{,}0a^2$ | 0,8 / -1,1 | 0,8 / -1,1 | 0,8 / -1,1 | 0,5 / -1,2 | 0,5 / -1,2 | 0,5 / -1,2 |

Notas:

1. $C_N$ denota presiones netas (contribuciones de las superficies superior e inferior).
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ distintos a los mostrados, se permite la interpolación lineal.
4. Los signos más y menos significan presiones que actúan acercándose o alejándose de la superficie superior de la cubierta, respectivamente.
5. Los componentes y elementos de revestimiento se deben diseñar para los coeficientes de presión positiva y negativa que se muestran.

**Figura 5.6-1. Cargas de viento sobre parapeto. Componentes y revestimientos. Todo $h$. Todo tipo de edificios**

![](../figuras/fig-5.6-1.jpg)

*Descripción de la figura:* sección de los dos parapetos de un edificio. Parapeto de barlovento (Caso de Carga A): $p_1$ sobre la cara exterior y $p_2$ sobre la interior, ambas en el sentido del viento; debajo, $p_5$ sobre la pared y $p_7$ (succión) sobre el techo. Parapeto de sotavento (Caso de Carga B): $p_3$ sobre la cara interior y $p_4$ sobre la exterior, ambas en el sentido del viento; debajo, $p_6$ sobre la pared y $p_7$ (succión) sobre el techo. $h_p$ es la altura desde el terreno hasta la parte superior del parapeto.

Notas:

**Parapeto de Barlovento: Caso de Carga A**

1. La presión sobre la cara de barlovento del parapeto ($p_1$) se determina utilizando las zonas de presión positiva de la pared ($p_5$) de la figura aplicable.
2. La presión sobre la cara de sotavento del parapeto ($p_2$) se determina utilizando las zonas de presión negativa del techo ($p_7$) de la figura aplicable.

**Parapeto de Sotavento: Caso de Carga B**

1. La presión sobre la cara de barlovento del parapeto ($p_3$) se determina utilizando las zonas de presión positiva de la pared ($p_5$) de la figura aplicable.
2. La presión sobre la cara de sotavento del parapeto ($p_4$) se determina utilizando las zonas de presión negativa de la pared ($p_6$) de la figura aplicable.

Ver nota 5 en Figura 5.3-2A para reducciones en las presiones del techo de los componentes y revestimientos cuando hay parapetos de 1 m o más.

**Figura 5.7-1. Cargas de viento sobre voladizos de cubierta. Componentes y revestimientos. Todo $h$. Todo tipo de edificios**

![](../figuras/fig-5.7-1.jpg)

*Descripción de la figura:* sección de un voladizo de cubierta: $p_{ovh}$ actúa hacia arriba sobre la superficie superior, $p_s$ sobre el plafón (en ambos sentidos) y $p_w$ sobre la pared (en ambos sentidos).

Notación:

- $p_{ovh}$ = presión neta de techo sobre voladizos de cubierta.
- $p_s$ = presión sobre el plafón del voladizo de cubierta.
- $p_w$ = presión en la pared.

Notas:

1. La presión neta del techo sobre los voladizos de cubierta, $p_{ovh}$, se determina a partir de las zonas interiores, de borde o de esquina, según corresponda de las figuras.
2. La presión neta de las figuras, $p_{ovh}$, incluye la contribución de presión de las superficies superior e inferior del voladizo del techo.
3. La presión positiva en el plafón del voladizo de cubierta, $p_s$, debe tomarse igual a la presión de la pared $p_w$.

**Figura 5.9-1A. Coeficientes de presión. Componentes y revestimientos. $h \le 20$ m. Aleros adosados a paredes de edificios**

![](../figuras/fig-5.9-1A.jpg)

*Descripción de la figura:* elevación de un edificio con un alero adosado a la pared a la altura $h_c$; $h_e$ es la altura del alero de la cubierta. El gráfico da los coeficientes en función del área efectiva de viento, en escala logarítmica.

Notación:

- $h_c$ = altura media del alero adosado, en m.
- $h_e$ = altura media del alero de la cubierta, en m.
- $(GC_p)$ = coeficientes de presión.
- $q_h$ = presión dinámica evaluada a la altura $z = h$, en N/m².

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Superficie | Vértice 1 | Vértice 2 |
|---|---|---|
| Superficie superior (negativo) | -1,15 en 1 m² | -0,75 en 10 m² |
| Superficie inferior (negativo) | -0,8 en 1 m² | -0,65 en 10 m² |
| Superficies superiores e inferiores (positivo) | +0,8 en 1 m² | +0,6 en 10 m² |

Las expresiones de estas curvas están en la Tabla C 5.9-1 (Comentario).

Notas:

1. Las presiones se basan en los valores más críticos para todas las relaciones de $h_c/h_e$.
2. La escala vertical denota $(GC_p)$ para usarse con $q_h$.
3. La escala horizontal indica área de viento efectiva, en m².
4. Los signos negativos significan presiones que actúan alejándose de la superficie.

**Figura 5.9-1B. Coeficientes de presión neta. Componentes y revestimientos. $h \le 20$ m. Aleros adosados a paredes de edificios**

![](../figuras/fig-5.9-1B.jpg)

*Descripción de la figura:* elevación de un edificio con un alero adosado a la pared a la altura $h_c$; $h_e$ es la altura del alero de la cubierta. El gráfico da los coeficientes en función del área efectiva de viento, en escala logarítmica.

Notación:

- $h_c$ = altura media del alero adosado, en m.
- $h_e$ = altura media del alero de la cubierta, en m.
- $(GC_{pn})$ = coeficientes de presión neta.
- $q_h$ = presión dinámica evaluada a la altura $z = h$, en N/m².

$(GC_{pn})$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_{pn})$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Relación $h_c/h_e$ | Vértice 1 | Vértice 2 |
|---|---|---|
| $0{,}9 < h_c/h_e \le 1{,}0$ (negativo) | -1,4 en 1 m² | -1,1 en 10 m² |
| $0{,}5 < h_c/h_e \le 0{,}9$ (negativo) | -0,9 en 1 m² | -0,65 en 10 m² |
| $h_c/h_e \le 0{,}5$ (negativo) | -0,6 en 1 m² | -0,5 en 10 m² |
| Todo $h_c/h_e$ (positivo) | +0,9 en 1 m² | +0,65 en 10 m² |

Las expresiones de estas curvas están en la Tabla C 5.9-2 (Comentario).

Notas:

1. La escala vertical denota $(GC_{pn})$ para usarse con $q_h$.
2. La escala horizontal indica área de viento efectiva, en m².
3. Los signos negativos y positivos significan presiones actuando hacia arriba y hacia abajo, respectivamente.
4. Cada componente debe estar diseñado para presiones positivas y negativas máximas.
5. Utilice interpolación lineal para valores intermedios de $h_c/h_e$.

**Figura 5.9-2A. Coeficientes de presión. Componentes y revestimientos. $h > 20$ m. Aleros adosados a paredes de edificios**

![](../figuras/fig-5.9-2A.jpg)

*Descripción de la figura:* elevación de un edificio con un alero adosado a la pared a la altura $h_c$; $h_e$ es la altura del alero de la cubierta. El gráfico da los coeficientes en función del área efectiva de viento, en escala logarítmica.

Notación:

- $h_c$ = altura media del alero adosado, en m.
- $h_e$ = altura media del alero de la cubierta, en m.
- $(GC_p)$ = coeficientes de presión.
- $q_h$ = presión dinámica evaluada a la altura $z = h$, en N/m².

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Superficie | Vértice 1 | Vértice 2 | Vértice 3 |
|---|---|---|---|
| Superficie superior (negativo) | -1,9 en 1 m² | -1,7 en 10 m² | -1,0 en 100 m² |
| Superficie inferior (negativo) | -1,0 en 1 m² | -0,8 en 10 m² | -0,5 en 100 m² |
| Superficies superiores e inferiores (positivo) | +0,8 en 1 m² | +0,6 en 10 m² | — |

Las expresiones de estas curvas están en la Tabla C 5.9-3 (Comentario).

Notas:

1. Las presiones se basan en los valores más críticos para todas las relaciones de $h_c/h_e$.
2. La escala vertical denota $(GC_p)$ para usarse con $q_h$.
3. La escala horizontal indica área de viento efectiva, en m².
4. Los signos negativos significan presiones que actúan alejándose de la superficie.

**Figura 5.9-2B. Coeficientes de presión neta. Componentes y revestimientos. $h > 20$ m. Aleros adosados a paredes de edificios**

![](../figuras/fig-5.9-2B.jpg)

*Descripción de la figura:* elevación de un edificio con un alero adosado a la pared a la altura $h_c$; $h_e$ es la altura del alero de la cubierta. El gráfico da los coeficientes en función del área efectiva de viento, en escala logarítmica.

Notación:

- $h_c$ = altura media del alero adosado, en m.
- $h_e$ = altura media del alero de la cubierta, en m.
- $(GC_{pn})$ = coeficientes de presión neta.
- $q_h$ = presión dinámica evaluada a la altura $z = h$, en N/m².

$(GC_{pn})$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_{pn})$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Relación $h_c/h_e$ | Vértice 1 | Vértice 2 | Vértice 3 |
|---|---|---|---|
| $0{,}9 < h_c/h_e \le 1{,}0$ (negativo) | -2,3 en 1 m² | -2,1 en 10 m² | -1,2 en 100 m² |
| $0{,}1 < h_c/h_e \le 0{,}9$ (negativo) | -1,3 en 1 m² | -0,75 en 10 m² | — |
| Todo $h_c/h_e$ (positivo) | +0,9 en 1 m² | +0,65 en 10 m² | — |

Las expresiones de estas curvas están en la Tabla C 5.9-4 (Comentario).

Notas:

1. La escala vertical denota $(GC_{pn})$ para usarse con $q_h$.
2. La escala horizontal indica área de viento efectiva, en m².
3. Los signos negativos y positivos significan presiones actuando hacia arriba y hacia abajo, respectivamente.
4. Cada componente debe estar diseñado para presiones positivas y negativas máximas.
5. Utilice interpolación lineal para valores intermedios de $h_c/h_e$.

**Figura 5.10-1. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 40$ m. $D < 40$ m y $0{,}25 < H/D < 4{,}0$. Paredes de silos, tanques y recipientes cilíndricos verticales aislados**

![](../figuras/fig-5.10-1.jpg)

*Descripción de la figura:* planta con el viento, el diámetro $D$ y el ángulo $\alpha$ medido desde la dirección del viento; elevaciones de un silo apoyado en el terreno ($h$, $H$ y $Z$) y de uno elevado ($H$ y altura libre $C \le H$). Abajo, distribución de la presión externa $(GC_{p(\alpha)})$ en el perímetro del muro: positiva a barlovento, con succión máxima en los costados, mayor para la relación 4 que para la relación 1.

Notación:

- $h$ = altura media de la cubierta, en m.
- $H$ = altura del cilindro con revestimiento, en m.
- $Z$ = altura al centroide del área proyectada de la estructura circular con revestimiento, en m.
- $\alpha$ = ángulo desde la dirección del viento hasta un punto en la pared de un contenedor circular, silo o tanque, en grados.
- $D$ = diámetro, en m.
- $C$ = altura libre sobre el suelo, en m.

**Coeficientes de presión externa, $(GC_{p(\alpha)})$, en paredes de silos, tanques y recipientes cilíndricos verticales**

Columnas: relación de aspecto, $H/D$.

| Ángulo $\alpha$ | 0,25 | 0,50 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|
| 0° | 0,7 | 0,7 | 0,7 | 0,7 | 0,7 | 0,7 |
| 15° | 0,6 | 0,6 | 0,6 | 0,6 | 0,6 | 0,6 |
| 30° | 0,3 | 0,3 | 0,3 | 0,3 | 0,3 | 0,3 |
| 45° | -0,2 | -0,2 | -0,2 | -0,3 | -0,3 | -0,3 |
| 60° | -0,6 | -0,7 | -0,8 | -0,9 | -1,0 | -1,1 |
| 75° | -0,7 | -0,9 | -1,2 | -1,4 | -1,6 | -1,7 |
| 90° | -0,7 | -0,9 | -1,2 | -1,4 | -1,6 | -1,7 |
| 105° | -0,6 | -0,8 | -0,9 | -1,1 | -1,1 | -1,2 |
| 120° | -0,5 | -0,6 | -0,6 | -0,7 | -0,7 | -0,7 |
| 135° | -0,4 | -0,4 | -0,4 | -0,5 | -0,5 | -0,5 |
| 150° | -0,3 | -0,4 | -0,4 | -0,4 | -0,4 | -0,4 |
| 165° | -0,3 | -0,4 | -0,4 | -0,4 | -0,4 | -0,4 |
| 180° | -0,3 | -0,4 | -0,4 | -0,4 | -0,4 | -0,4 |

*Nota de transcripción:* las curvas de presión del dibujo inferior están rotuladas $h/D$ = 1 y $h/D$ = 4; la tabla usa $H/D$.

**Figura 5.10-2. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 40$ m. $D < 40$ m y $0{,}25 < H/D < 4{,}0$. Cubiertas de silos, tanques y recipientes cilíndricos verticales aislados**

![](../figuras/fig-5.10-2.jpg)

*Descripción de la figura:* plantas y elevaciones para dos rangos de pendiente. Izquierda, $\theta < 10°$: Zona 1, el sector de barlovento de longitud $b$; Zona 2, el resto; Zona 3, franja de borde de ancho $a = 0{,}1D$ en el arco de barlovento, hasta 45° a cada lado de la dirección del viento. Derecha, $10° \le \theta \le 30°$: Zona 1, los $0{,}6D$ de barlovento; Zona 2, los $0{,}4D$ restantes; Zona 3, igual que en el caso anterior; Zona 4, un rectángulo de $0{,}2D$ (en la dirección del viento) por $0{,}5D$, dentro de la Zona 1 y contra el límite con la Zona 2.

Notación:

- $a$ = 10 % del diámetro.
- $b$ = dimensión horizontal especificada para la Zona 1 de un techo cónico, en m.
- $D$ = diámetro de una estructura circular, en m.
- $h$ = altura media del techo, en m.
- $H$ = altura del cilindro con revestimiento, en m.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

Notas:

Para techos con ángulos de techo promedio de menos de 10°, $b$ se determinará a partir de la siguiente tabla. Se permitirá la interpolación lineal.

| $H/D$ | 0,25 | 0,5 | ≥ 1,0 |
|---|---|---|---|
| $b$ | $0{,}2D$ | $0{,}5D$ | $0{,}1h + 0{,}6D$ |

**Figura 5.10-2 (continuación). Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 40$ m. $D < 40$ m y $0{,}25 < H/D < 4{,}0$. Cubiertas de silos, tanques y recipientes cilíndricos verticales aislados**

![](../figuras/fig-5.10-2-p213R1.jpg)

*Descripción de la figura:* gráfico de $(GC_p)$ en función del área efectiva de viento, en escala logarítmica, para las zonas 1 a 4 de la cubierta.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -0,8 en 10 m² | -0,65 en 100 m² |
| 2 (negativo) | -0,5 en 10 m² | -0,4 en 100 m² |
| 3 (negativo) | -1,2 en 10 m² | -0,95 en 100 m² |
| 4 (negativo) | -1,4 en 10 m² | -1,15 en 100 m² |
| 1, 2, 3 y 4, línea A (positivo) | +0,3 en 10 m² | +0,2 en 100 m² |
| 1, 2, 3 y 4, línea B (positivo) | +0,5 en 10 m² | +0,4 en 100 m² |

Notas:

1. La escala vertical denota $(GC_p)$ para usarse con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan hacia y desde las superficies, respectivamente.
4. Cada componente se diseñará para presiones positivas y negativas máximas.
5. Para voladizos de cubierta, $(GC_p)$ será igual a los valores de la Zona 1 multiplicados por 2.
6. Los valores de la línea A se aplicarán a los techos con ángulos de techo de menos de 10°.
7. Los valores de la línea B se aplicarán a techos con ángulos de techo mayores e iguales a 10°.

**Figura 5.10-3. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 40$ m. $D < 40$ m y $0{,}25 < H/D < 4{,}0$ (espaciado de centro a centro $< 1{,}25D$). Cubiertas de silos, tanques y recipientes cilíndricos verticales agrupados**

![](../figuras/fig-5.10-3.jpg)

*Descripción de la figura:* plantas de dos tipos de cubierta. Izquierda, cubierta plana, cónica o de cúpula con ángulo menor que 10°: Zona 1, la mitad de barlovento ($0{,}5D$); Zona 2, la de sotavento; en el arco de barlovento, hasta 60° a cada lado de la dirección del viento, una franja de borde de ancho $a = 0{,}2D$ dividida en Zona 3a (la exterior, de ancho $a/2$) y Zona 3b (la interior). Derecha, cubierta cónica con ángulo entre 10° y 30°: Zona 1, los $0{,}6D$ de barlovento; Zona 2, los $0{,}4D$ restantes; Zona 3b, franja de borde de ancho $a/2$ en el mismo arco; Zona 4, rectángulo de $0{,}2D$ por $0{,}5D$ contra el límite con la Zona 2.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 1 (negativo) | -1,3 en 10 m² | -1,05 en 100 m² |
| 2 (negativo) | -0,7 en 10 m² | -0,6 en 100 m² |
| 3a (negativo) | -2,6 en 10 m² | -2,1 en 100 m² |
| 3b y 4 (negativo) | -2,0 en 10 m² | -1,6 en 100 m² |
| 1, 2, 3a y 3b, línea A (positivo) | +0,3 en 10 m² | +0,2 en 100 m² |
| 1, 2, 3b y 4, línea B (positivo) | +0,5 en 10 m² | +0,4 en 100 m² |

Notación:

- $a$ = 20 % del diámetro.
- $D$ = diámetro, en m.
- $h$ = altura media del techo, en m.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

Notas:

1. La escala vertical denota $(GC_p)$ para usarse con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan hacia y desde las superficies, respectivamente.
4. Cada componente se diseñará para presiones positivas y negativas máximas.
5. Los valores de la línea A se aplicarán a los techos con ángulos de techo de menos de 10°.
6. Los valores de la línea B se aplicarán a techos con ángulos de techo mayores e iguales a 10°.
7. La zona 4 se aplicará a techos con ángulos de techo mayores de 15°.
8. Para voladizos de cubierta, $(GC_p)$ será igual a los valores de la Zona 1 multiplicados por 2,0.

**Figura 5.10-4. Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 40$ m. $D < 40$ m y $0{,}25 < H/D < 4{,}0$ (espaciado de centro a centro $< 1{,}25D$). Cubiertas [sic] de silos, tanques y recipientes cilíndricos verticales agrupados**

![](../figuras/fig-5.10-4.jpg)

*Descripción de la figura:* elevaciones con las zonas de pared, en el sentido del viento. Caso A ($0 < S < 0{,}25D$): Zona 5a en los primeros $0{,}2D$, Zona 9 en los $0{,}6D$ siguientes, Zona 8 en $0{,}1D$ y Zona 5b en los últimos $0{,}1D$. Caso B (silos intermedios con $S \le 0$): Zona 5a en la mitad de barlovento ($0{,}5D$) y Zona 5b en la de sotavento ($0{,}5D$). Abajo, planta de una fila de silos perpendicular al viento, con un silo final en cada extremo y silos intermedios entre ellos; $D$ es el diámetro y $S$ el espacio libre entre silos.

Notación:

- $D$ = diámetro, en m.
- $h$ = altura media del techo, en m.
- $H$ = altura del cilindro con revestimiento, en m.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

*Nota de transcripción:* el recuadro del original dice «Cubiertas», pero las zonas 5a, 5b, 8 y 9 que muestra la figura son de pared.

**Figura 5.10-4 (continuación). Coeficientes de presión externa, $(GC_p)$. Componentes y revestimientos. $h \le 40$ m. $D < 40$ m y $0{,}25 < H/D < 4{,}0$ (espaciado de centro a centro $< 1{,}25D$). Cubiertas [sic] de silos, tanques y recipientes cilíndricos verticales agrupados**

![](../figuras/fig-5.10-4-p216R1.jpg)

*Descripción de la figura:* gráfico de $(GC_p)$ en función del área efectiva de viento, en escala logarítmica, para las zonas de pared 5a, 5b, 8 y 9.

$(GC_p)$ en los vértices de cada curva (**valores leídos del gráfico, aproximados**). Entre vértices, $(GC_p)$ varía linealmente con $\log A$; antes del primero y después del último es constante.

| Zona | Vértice 1 | Vértice 2 |
|---|---|---|
| 5a | +1,2 en 10 m² | +1,0 en 100 m² |
| 5b | -1,2 en 10 m² | -1,0 en 100 m² |
| 8 | -1,6 en 10 m² | -1,3 en 100 m² |
| 9 | -2,5 en 10 m² | -2,0 en 100 m² |

Notas:

1. La escala vertical denota $(GC_p)$ para usarse con $q_h$.
2. La escala horizontal indica el área efectiva del viento, en m².
3. Los signos más y menos significan presiones que actúan hacia y desde las superficies, respectivamente.
4. Cada componente se diseñará para presiones positivas y negativas máximas.
5. La zona 9 será la región con la menor distancia entre los silos adyacentes y en las esquinas exteriores de los grupos.
6. El caso A es aplicable para los silos con espacio libre mayor que 0 y menor que $0{,}25D$. El caso B es aplicable para los silos intermedios del conjunto de silos, excluyendo los silos finales, con un espacio libre igual o menor que 0.

**Tabla 5.13-2. Presiones del viento de diseño. Componentes y revestimientos. $h \le 10$ m. Procedimiento simplificado. Paredes y cubierta. Edificios cerrados, parcialmente cerrados y parcialmente abiertos**

![](../figuras/tab-5.13-2.jpg)

*Descripción de la figura:* perspectiva de un edificio de cubierta plana y altura $h$. En la cubierta, Zona 3: esquinas de lado $a$; Zona 2: franja perimetral de ancho $a$ entre las esquinas; Zona 1: el interior. En las paredes, Zona 5: franjas verticales de ancho $a$ junto a las esquinas; Zona 4: el resto.

Notas:

1. Las presiones del viento de diseño representan la presión neta (suma de las presiones externa e interna) aplicada normalmente a todas las superficies.
2. Los valores indicados corresponden a la exposición B. Para otras exposiciones los mismos se deben multiplicar por los siguientes factores: Exposición C: 1,41 y Exposición D: 1,68.
3. Se permite la interpolación lineal entre los valores de áreas tributarias.
4. Los signos más y menos significan presión actuando hacia y desde la superficie exterior, respectivamente.
5. Todos los elementos componentes y de revestimiento se deben diseñar para las presiones negativas y positivas que se indican en la tabla.
6. Simbología:
   - $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, la que sea menor, pero no menos que 4 % de la menor dimensión horizontal o 1 m.
   - $h$ = altura media de cubierta, en m.

Nota para el usuario:

- Para edificios cerrados y parcialmente abiertos, ver páginas 200-201 de este Reglamento.
- Para edificios parcialmente cerrados, ver páginas 202-203 de este Reglamento.

*Nota de transcripción:* son las páginas de las cuatro continuaciones de esta tabla, a continuación.

**Tabla 5.13-2 (cont.). Presiones del viento de diseño. Componentes y revestimientos. $h \le 10$ m. Procedimiento simplificado. Paredes y cubierta. Edificios cerrados y parcialmente abiertos**

Presiones de viento de diseño (N/m²), positiva / negativa. Columnas: velocidad básica del viento, $V$ (m/s).

| Ubicación | Zona | Área efectiva (m²) | 40 | 42,9 | 45,7 | 46 | 49 | 51,4 | 52,5 | 55,1 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cubierta | 1 | 1 | +800 / -1113 | +800 / -1280 | +800 / -1453 | +800 / -1472 | +800 / -1670 | +800 / -1837 | +800 / -1917 | +800 / -2112 |
| Cubierta | 1 | 2 | +800 / -1054 | +800 / -1212 | +800 / -1375 | +800 / -1393 | +800 / -1581 | +800 / -1740 | +800 / -1815 | +800 / -1999 |
| Cubierta | 1 | 10 | +800 / -870 | +800 / -1001 | +800 / -1136 | +800 / -1151 | +800 / -1306 | +800 / -1437 | +800 / -1499 | +800 / -1651 |
| Cubierta | 2 | 1 | +800 / -1468 | +800 / -1468 [sic] | +800 / -1916 | +800 / -1941 | +800 / -2203 | +800 / -2424 | +800 / -2529 | +800 / -2785 |
| Cubierta | 2 | 2 | +800 / -1373 | +800 / -1580 | +800 / -1792 | +800 / -1816 | +800 / -2061 | +800 / -2268 | +800 / -2366 | +800 / -2606 |
| Cubierta | 2 | 10 | +800 / -1154 | +800 / -1328 | +800 / -1507 | +800 / -1526 | +800 / -1732 | +800 / -1906 | +800 / -1988 | +800 / -2190 |
| Cubierta | 3 | 1 | +800 / -2001 | +800 / -2301 | +800 / -2611 | +800 / -2646 | +800 / -3002 | +800 / -3304 | +800 / -3446 | +800 / -3796 |
| Cubierta | 3 | 2 | +800 / -1811 | +800 / -2083 | +800 / -2364 | +800 / -2395 | +800 / -2718 | +800 / -2991 | +800 / -3120 | +800 / -3437 |
| Cubierta | 3 | 10 | +800 / -1373 | +800 / -1580 | +800 / -1792 | +800 / -1816 | +800 / -2061 | +800 / -2268 | +800 / -2366 | +800 / -2606 |
| Paredes | 4 | 1 | +800 / -800 | +803 / -871 | 912 / -989 | 924 / -1002 | 1048 / -1137 | 1153 / -1251 | 1203 / -1305 | 1325 / -1438 |
| Paredes | 4 | 5 | +800 / -800 | +800 / -800 | 819 / -896 | 830 / -908 | 942 / -1030 | 1036 / -1134 | 1081 / -1183 | 1191 / -1303 |
| Paredes | 4 | 50 | +800 / -800 | +800 / -800 | +800 / -800 | +800 / -800 | +800 / -870 | 860 / -958 | 897 / -999 | 988 / -1101 |
| Paredes | 5 | 1 | +800 / -935 | +803 / -1076 | 912 / -1221 | 924 / -1237 | 1048 / -1403 | 1153 / -1544 | 1203 / -1611 | 1325 / -1775 |
| Paredes | 5 | 5 | +800 / -800 | +800 / -906 | 834 / -1028 | 845 / -1041 | 959 / -1181 | 1056 / -1300 | 1101 / -1356 | 1213 / -1494 |
| Paredes | 5 | 50 | +800 / -800 | +800 / -800 | +800 / -800 | +800 / -800 | +800 / -870 | 860 / -958 | 897 / -999 | 988 / -1101 |

*Nota de transcripción:* para Zona 2, 1 m² y $V$ = 42,9 m/s el original repite el valor de 40 m/s (-1468). Por proporción con $V^2$, como el resto de la tabla, daría cerca de -1689.

**Tabla 5.13-2 (cont.). Presiones del viento de diseño. Componentes y revestimientos. $h \le 10$ m. Procedimiento simplificado. Paredes y cubierta. Edificios cerrados y parcialmente abiertos**

Presiones de viento de diseño (N/m²), positiva / negativa. Columnas: velocidad básica del viento, $V$ (m/s).

| Ubicación | Zona | Área efectiva (m²) | 57,1 | 59,1 | 61,2 | 62,8 | 65,7 | 67,4 | 68,5 | 73,5 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cubierta | 1 | 1 | +800 / -2268 | +800 / -2429 | +800 / -2605 | +800 / -2743 | +800 / -3002 | 807 / -3159 | 833 / -3263 | 959 / -3757 |
| Cubierta | 1 | 2 | +800 / -2147 | +800 / -2300 | +800 / -2466 | +800 / -2597 | +800 / -2842 | +800 / -2991 | +800 / -3090 | 899 / -3557 |
| Cubierta | 1 | 10 | +800 / -1773 | +800 / -1899 | +800 / -2037 | +800 / -2145 | +800 / -2347 | +800 / -2470 | +800 / -2552 | +800 / -2938 |
| Cubierta | 2 | 1 | +800 / -2991 | +800 / -3205 | +800 / -3436 | +800 / -3618 | +800 / -3960 | 807 / -4168 | 833 / -4305 | 959 / -4956 |
| Cubierta | 2 | 2 | +800 / -2798 | +800 / -2998 | +800 / -3215 | +800 / -3385 | +800 / -3705 | +800 / -3899 | +800 / -4027 | 899 / -4637 |
| Cubierta | 2 | 10 | +800 / -2352 | +800 / -2520 | +800 / -2702 | +800 / -2845 | +800 / -3114 | +800 / -3277 | +800 / -3385 | +800 / -3897 |
| Cubierta | 3 | 1 | +800 / -4077 | +800 / -4367 | +800 / -4683 | +800 / -4931 | +800 / -5397 | 807 / -5680 | 833 / -5867 | 959 / -6755 |
| Cubierta | 3 | 2 | +800 / -3691 | +800 / -3954 | +800 / -4240 | +800 / -4465 | +800 / -4886 | +800 / -5143 | +800 / -5312 | 899 / -6116 |
| Cubierta | 3 | 10 | +800 / -2798 | +800 / -2998 | +800 / -3215 | +800 / -3385 | +800 / -3705 | +800 / -3899 | +800 / -4027 | +800 / -4637 |
| Paredes | 4 | 1 | 1423 / -1544 | 1525 / -1654 | 1635 / -1774 | 1722 / -1868 | 1884 / -2044 | 1983 / -2151 | 2048 / -2222 | 2358 / -2558 |
| Paredes | 4 | 5 | 1279 / -1399 | 1370 / -1499 | 1469 / -1607 | 1547 / -1692 | 1693 / -1852 | 1781 / -1949 | 1840 / -2014 | 2118 / -2318 |
| Paredes | 4 | 50 | 1061 / -1182 | 1137 / -1266 | 1219 / -1358 | 1284 / -1430 | 1405 / -1565 | 1479 / -1647 | 1528 / -1701 | 1759 / -1959 |
| Paredes | 5 | 1 | 1423 / -1906 | 1525 / -2042 | 1635 / -2189 | 1722 / -2305 | 1884 / -2523 | 1983 / -2655 | 2048 / -2743 | 2358 / -3158 |
| Paredes | 5 | 5 | 1303 / -1604 | 1396 / -1719 | 1496 / -1843 | 1576 / -1940 | 1725 / -2124 | 1815 / -2235 | 1875 / -2309 | 2158 / -2658 |
| Paredes | 5 | 50 | 1061 / -1182 | 1137 / -1266 | 1219 / -1358 | 1284 / -1430 | 1405 / -1565 | 1479 / -1647 | 1528 / -1701 | 1759 / -1959 |

**Tabla 5.13-2 (cont.). Presiones del viento de diseño. Componentes y revestimientos. $h \le 10$ m. Procedimiento simplificado. Paredes y cubierta. Edificios parcialmente cerrados**

Presiones de viento de diseño (N/m²), positiva / negativa. Columnas: velocidad básica del viento, $V$ (m/s).

| Ubicación | Zona | Área efectiva (m²) | 40 | 42,9 | 45,7 | 46 | 49 | 51,4 | 52,5 | 55,1 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cubierta | 1 | 1 | +800 / -1332 | +800 / -1532 | +800 / -1738 | +800 / -1761 | +800 / -1999 | 831 / -2199 | 867 / -2294 | 955 / -2527 |
| Cubierta | 1 | 2 | +800 / -1273 | +800 / -1464 | +800 / -1661 | +800 / -1683 | +800 / -1910 | 801 / -2101 | 836 / -2192 | 921 / -2415 |
| Cubierta | 1 | 10 | +800 / -1089 | +800 / -1253 | +800 / -1422 | +800 / -1440 | +800 / -1634 | +800 / -1798 | +800 / -1876 | 842 / -2067 |
| Cubierta | 2 | 1 | +800 / -1687 | +800 / -1940 | +800 / -2202 | +800 / -2231 | +800 / -2531 | 831 / -2786 | 867 / -2906 | 955 / -3201 |
| Cubierta | 2 | 2 | +800 / -1592 | +800 / -1831 | +800 / -2078 | +800 / -2106 | +800 / -2389 | 801 / -2629 | 836 / -2743 | 921 / -3021 |
| Cubierta | 2 | 10 | +800 / -1373 | +800 / -1580 | +800 / -1792 | +800 / -1816 | +800 / -2061 | +800 / -2268 | +800 / -2366 | 842 / -2606 |
| Cubierta | 3 | 1 | +800 / -2220 | +800 / -2553 | +800 / -2897 | +800 / -2936 | +800 / -3331 | 831 / -3665 | 867 / -3824 | 955 / -4212 |
| Cubierta | 3 | 2 | +800 / -2030 | +800 / -2335 | +800 / -2650 | +800 / -2685 | +800 / -3047 | 801 / -3352 | 836 / -3497 | 921 / -3852 |
| Cubierta | 3 | 10 | +800 / -1592 | +800 / -1831 | +800 / -2078 | +800 / -2106 | +800 / -2389 | +800 / -2629 | +800 / -2743 | 842 / -3021 |
| Paredes | 4 | 1 | 917 / -977 | 1055 / -1123 | 1198 / -1275 | 1213 / -1292 | 1377 / -1466 | 1515 / -1613 | 1580 / -1682 | 1741 / -1853 |
| Paredes | 4 | 5 | 846 / -906 | 974 / -1042 | 1105 / -1182 | 1119 / -1198 | 1270 / -1359 | 1398 / -1495 | 1458 / -1560 | 1606 / -1718 |
| Paredes | 4 | 50 | +800 / -800 | 851 / -919 | 966 / -1043 | 979 / -1057 | 1110 / -1199 | 1222 / -1319 | 1275 / -1377 | 1404 / -1516 |
| Paredes | 5 | 1 | 917 / -1154 | 1055 / -1328 | 1198 / -1507 | 1213 / -1526 | 1377 / -1732 | 1515 / -1906 | 1580 / -1988 | 1741 / -2190 |
| Paredes | 5 | 5 | 858 / -1006 | 987 / -1157 | 1120 / -1313 | 1135 / -1331 | 1288 / -1510 | 1417 / -1662 | 1479 / -1733 | 1629 / -1909 |
| Paredes | 5 | 50 | +800 / -800 | 851 / -919 | 966 / -1043 | 979 / -1057 | 1110 / -1199 | 1222 / -1319 | 1275 / -1377 | 1404 / -1516 |

**Tabla 5.13-2 (cont.). Presiones del viento de diseño. Componentes y revestimientos. $h \le 10$ m. Procedimiento simplificado. Paredes y cubierta. Edificios parcialmente cerrados**

Presiones de viento de diseño (N/m²), positiva / negativa. Columnas: velocidad básica del viento, $V$ (m/s).

| Ubicación | Zona | Área efectiva (m²) | 57,1 | 59,1 | 61,2 | 62,8 | 65,7 | 67,4 | 68,5 | 73,5 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cubierta | 1 | 1 | 1025 / -2714 | 1098 / -2907 | 1178 / -3118 | 1240 / -3283 | 1357 / -3593 | 1428 / -3781 | 1475 / -3906 | 1699 / -4497 |
| Cubierta | 1 | 2 | 989 / -2593 | 1060 / -2778 | 1136 / -2979 | 1196 / -3137 | 1309 / -3433 | 1378 / -3613 | 1423 / -3732 | 1639 / -4297 |
| Cubierta | 1 | 10 | 905 / -2219 | 969 / -2378 | 1039 / -2550 | 1094 / -2685 | 1198 / -2938 | 1260 / -3092 | 1302 / -3194 | 1499 / -3677 |
| Cubierta | 2 | 1 | 1025 / -3438 | 1098 / -3683 | 1178 / -3949 | 1240 / -4158 | 1357 / -4551 | 1428 / -4790 | 1475 / -4947 | 1699 / -5696 |
| Cubierta | 2 | 2 | 989 / -3245 | 1060 / -3476 | 1136 / -3727 | 1196 / -3925 | 1309 / -4296 | 1378 / -4521 | 1423 / -4670 | 1639 / -5376 |
| Cubierta | 2 | 10 | 905 / -2798 | 969 / -2998 | 1039 / -3215 | 1094 / -3385 | 1198 / -3705 | 1260 / -3899 | 1302 / -4027 | 1499 / -4637 |
| Cubierta | 3 | 1 | 1025 / -4523 | 1098 / -4846 | 1178 / -5196 | 1240 / -5471 | 1357 / -5988 | 1428 / -6302 | 1475 / -6510 | 1699 / -7495 |
| Cubierta | 3 | 2 | 989 / -4137 | 1060 / -4432 | 1136 / -4753 | 1196 / -5004 | 1309 / -5477 | 1378 / -5764 | 1423 / -5954 | 1639 / -6855 |
| Cubierta | 3 | 10 | 905 / -3245 | 969 / -3476 | 1039 / -3727 | 1094 / -3925 | 1198 / -4296 | 1260 / -4521 | 1302 / -4670 | 1499 / -5376 |
| Paredes | 4 | 1 | 1870 / -1990 | 2003 / -2132 | 2148 / -2286 | 2261 / -2407 | 2475 / -2635 | 2605 / -2773 | 2691 / -2864 | 3098 / -3298 |
| Paredes | 4 | 5 | 1725 / -1845 | 1848 / -1977 | 1981 / -2120 | 2086 / -2232 | 2284 / -2443 | 2403 / -2571 | 2482 / -2656 | 2858 / -3058 |
| Paredes | 4 | 50 | 1508 / -1628 | 1615 / -1744 | 1732 / -1871 | 1824 / -1970 | 1996 / -2156 | 2101 / -2269 | 2170 / -2343 | 2498 / -2698 |
| Paredes | 5 | 1 | 1870 / -2352 | 2003 / -2520 | 2148 / -2702 | 2261 / -2845 | 2475 / -3114 | 2605 / -3277 | 2691 / -3385 | 3098 / -3897 |
| Paredes | 5 | 5 | 1749 / -2050 | 1874 / -2197 | 2009 / -2356 | 2116 / -2480 | 2315 / -2715 | 2437 / -2857 | 2517 / -2951 | 2898 / -3398 |
| Paredes | 5 | 50 | 1508 / -1628 | 1615 / -1744 | 1732 / -1871 | 1824 / -1970 | 1996 / -2156 | 2101 / -2269 | 2170 / -2343 | 2498 / -2698 |

> **Figura C 5-1. Cuatro escenarios posibles de zonas de cubierta, que dependen de las relaciones entre las dimensiones mínimas y máximas en planta, con la altura media del techo $h$**
>
> ![](../figuras/fig-C5-1.jpg)
>
> *Descripción de la figura:* cuatro plantas de cubierta con sus zonas. (1) Edificios con la menor dimensión en planta mayor a $2{,}4h$: zonas 3 (esquinas en L), 2 (franja perimetral), 1 (franja siguiente) y 1' (interior). (2) Edificios con la menor dimensión en planta mayor a $1{,}2h$ y menor a $2{,}4h$: zonas 3, 2 y 1, sin Zona 1'. (3) Edificios con la menor dimensión en planta menor a $1{,}2h$ y con la mayor dimensión en planta mayor a $1{,}2h$: las zonas 3 ocupan los extremos y la Zona 2 el centro. (4) Edificios con la mayor dimensión en planta menor a $1{,}2h$: Zona 3 en toda la franja perimetral y Zona 2 en el interior.

> **Figura C 5.1-1. Distribución de la presión sobre los componentes y el revestimiento, al actuar sobre la superficie de un edificio (envolvente del edificio), compuesto por tres elementos (capas)**
>
> ![](../figuras/fig-C5.1-1.jpg)
>
> *Descripción de la figura:* corte de una pared, del exterior al interior: revestimiento, cámara de aire, cerramiento exterior, cámara de aire entre paredes y capa interior / terminación. Los puntos de presión son: a, en el exterior; b, en la cámara de aire detrás del revestimiento; c, en la cámara de aire entre paredes; d, en el interior.
>
> - $P_a - P_b$ = gradiente de presión a través del revestimiento
> - $P_b - P_c$ = gradiente de presión a través del cerramiento exterior.
> - $P_c - P_d$ = gradiente de presión a través del cerramiento interior.

> **Figura C 5.3-2. Vista en planta de las zonas de cubierta y paredes, para cargas sobre componentes y revestimientos, en edificios de planta irregular**
>
> ![](../figuras/fig-C5.3-2.jpg)
>
> *Descripción de la figura:* planta irregular con las zonas de cubierta (1, 2 y 3) adentro y las de pared (4 y 5) afuera. Las zonas 2 y 3 forman una franja de ancho $a$ junto al borde. Las zonas 3 y 5 están en las esquinas salientes, incluida una de ángulo interior menor que 135°. No hay zonas 3 ni 5 en el escalón de longitud $X$ pequeña del borde superior, en la esquina de ángulo interior $\ge 135°$ ni en la esquina entrante.
>
> Observaciones:
>
> - $a$ = 10 % de la menor dimensión en planta o $0{,}4h$ el que resulte menor, pero mayor al 4 % de la menor dimensión en planta o 1,0 m.
> - $X$ = longitud de desfase.
>
> Notas:
>
> 1. Las etiquetas marcadas en la planta de la cubierta indican zonas sobre la cubierta; las etiquetas marcadas fuera de la planta de la cubierta indican zonas sobre las paredes.
> 2. Si $X \le a$, no es necesario aplicar las zonas 3 y 5 en esa esquina.
> 3. Si el ángulo interior es $\ge 135°$, no es necesario aplicar las zonas 3 y 5 en esa esquina.

> **Figura C 5.10-1. Distribución de coeficientes de presión media $((GC_p) - (GC_{pi}))$ sobre paredes de recipientes cilíndricos verticales con la parte superior abierta**
>
> ![](../figuras/fig-C5.10-1.jpg)
>
> *Descripción de la figura:* elevación de un cilindro de diámetro $D$ y altura $H$, y media planta con la distribución de presiones para $H/D$ = 4 (línea llena) y $H/D$ = 1 (línea de trazos): positiva a barlovento, negativa en los costados y positiva a sotavento. Los valores están en la Tabla C 5.10-1.
>
> Notación:
>
> - $D$ = diámetro de la estructura.
> - $H$ = altura del cilindro.

> **Figura C 5.10-2. Distribución de coeficientes de presión externa, $(GC_p)$, sobre cubiertas de recipientes cilíndricos verticales aislados**
>
> ![](../figuras/fig-C5.10-2.jpg)
>
> *Descripción de la figura:* tres elevaciones con la succión sobre la cubierta. Clase 1, $\theta < 10°$: Zona 1 de longitud $b$, Zona 2 el resto y Zona 3 en el borde de barlovento. Clase 2a, $10° \le \theta \le 15°$: Zona 1 de $0{,}6D$, Zona 2 el resto y Zona 3 en el borde de barlovento; hay un escalón de mayor succión junto a la cumbrera, sin rótulo. Clase 2b, $15° < \theta \le 30°$: igual, con Zona 4 a ambos lados de la cumbrera.
>
> Notación:
>
> - $b$ = dimensión horizontal especificada para la Zona 1 de una cubierta cónica. Para ángulos de cubierta inferiores a 10° (Clase 1), $b$ se calcula a partir de la tabla de coeficientes de presión externa de la Figura 5.10-2 (por ejemplo, $b = 0{,}5D$ para $H/D = 0{,}5$). Para ángulos de cubierta iguales o superiores a 10° (Clases 2a y 2b), $b = 0{,}6D$.
> - $D$ = diámetro de la estructura circular.
> - $h$ = altura media de la cubierta.
> - $H$ = altura del cilindro.
> - $\theta$ = ángulo del plano de la cubierta respecto a la horizontal.
