# Capítulo 6. Análisis estructural

*Reglamento CIRSOC 201-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 125–147.*

## 6.1. Alcance

Los requisitos de este capítulo se aplican a los métodos de análisis, los modelos analíticos de elementos y sistemas estructurales, y al cálculo de los efectos producidos por las cargas.

> **Comentario C 6.1.** Alcance. Los requisitos de este capítulo aplican a los análisis utilizados para determinar los efectos de las cargas para el diseño.
>
> El artículo 6.2 presenta requisitos generales que son aplicables a todos los procedimientos de análisis.
>
> El artículo 6.2.4 guía al profesional habilitado respecto a requisitos específicos de análisis que no se encuentran en este capítulo. Los artículos 6.2.4.1 y 6.2.4.2 identifican los requisitos de análisis específicos para losas en dos direcciones y tabiques.
>
> El artículo 6.3 presenta las hipótesis de modelado, empleadas para establecer el modelo a analizar.
>
> El artículo 6.4 establece los diferentes requisitos de disposición de la sobrecarga que deben considerarse en el análisis.
>
> El artículo 6.5 presenta un método simplificado de análisis para vigas continuas y losas en una dirección no pretensadas, el cual puede usarse en lugar de un análisis más riguroso cuando se cumplen las condiciones especificadas.
>
> El artículo 6.6 contiene requisitos para un análisis completo de primer orden linealmente elástico. En el análisis se incluyen los efectos de la fisuración y la fluencia lenta por medio del uso de rigideces efectivas.
>
> El artículo 6.7 incluye requisitos para análisis linealmente elástico de segundo orden. Se requiere incluir los efectos de la fluencia lenta y la fisuración.
>
> El artículo 6.8 incluye requisitos para análisis inelástico.
>
> El artículo 6.9 incluye los requisitos para el uso del método de elementos finitos.

## 6.2. Generalidades

**6.2.1.** Se permite modelar matemáticamente los elementos y sistemas estructurales de acuerdo con el artículo 6.3.

**6.2.2.** Todos los elementos y sistemas estructurales deben analizarse para determinar los efectos máximos producidos por las cargas, incluyendo las diferentes disposiciones de la sobrecarga de acuerdo con el artículo 6.4.

**6.2.3.** Los métodos de análisis permitidos por este capítulo comprenden de (a) hasta (e):

(a) El método simplificado para el análisis de vigas continuas y losas en una dirección con cargas gravitacionales del artículo 6.5.

(b) Análisis lineal elástico de primer orden del artículo 6.6.

(c) Análisis lineal elástico de segundo orden del artículo 6.7.

(d) Análisis inelástico del artículo 6.8.

(e) Análisis con elementos finitos del artículo 6.9.

> **Comentario C 6.2.3.** El análisis de primer orden satisface las ecuaciones de equilibrio utilizando la geometría de la estructura no deformada. Cuando se consideran solamente los resultados de un análisis de primer orden no se están teniendo en cuenta los efectos de esbeltez. Debido a que estos efectos pueden ser importantes, el artículo 6.6 presenta procedimientos para calcular tanto los efectos de esbeltez (Pδ) de los elementos individuales, así como los efectos del desplazamiento lateral de toda la estructura (PΔ) empleando los resultados del análisis de primer orden.
>
> Un análisis de segundo orden satisface las ecuaciones de equilibrio utilizando la geometría de la estructura deformada. Cuando el análisis de segundo orden emplea nodos a lo largo de los elementos a compresión, el análisis tiene en cuenta tanto los efectos de esbeltez debidos a los desplazamientos laterales a lo largo del elemento como los debidos al desplazamiento lateral de toda la estructura. Cuando el análisis de segundo orden emplea solamente nodos en la intersección de los elementos, el análisis tiene en cuenta los efectos del desplazamiento lateral de toda la estructura, pero ignora los efectos de esbeltez de los elementos individuales. En este caso, se emplea el método de amplificación de momentos (artículo 6.6.4) para determinar los efectos de la esbeltez de los elementos individuales.
>
> Un análisis inelástico i) representa la relación no lineal entre tensiones y deformaciones unitarias de los materiales que componen la estructura, ii) satisface la compatibilidad de deformaciones, y iii) satisface el equilibrio en la configuración no deformada para análisis de primer orden o en la configuración deformada para análisis de segundo orden.
>
> El análisis utilizando elementos finitos se introdujo para reconocer explícitamente un método de análisis utilizado ampliamente.

**6.2.4.** Los métodos de análisis adicionales permitidos incluyen desde el artículo 6.2.4.1 hasta el 6.2.4.4.

**6.2.4.1.** Para losas en dos direcciones, se permite el análisis para cargas gravitacionales de acuerdo con (a) o (b):

(a) Método de diseño directo para losas no pretensadas.

(b) Método del pórtico equivalente para losas no pretensadas y pretensadas.

> **Comentario C 6.2.4.1.** La edición previa de este Reglamento contenía requisitos para el uso del método de diseño directo y el método del pórtico equivalente. Estos métodos están bien fundamentados y están cubiertos en libros de texto disponibles. Estos requisitos para análisis de cargas gravitacionales de sistemas de losas en dos direcciones se han retirado del Reglamento debido a que se consideran que son solo dos de los varios métodos de análisis que se utilizan actualmente en diseño de losas en dos direcciones. El método de diseño directo y el método del pórtico equivalente del Reglamento del 2005 pueden, no obstante, ser utilizados todavía para el análisis de losas en dos direcciones para cargas gravitacionales.

**6.2.4.2.** Se permite analizar los tabiques esbeltos para efectos fuera del plano de acuerdo con el artículo 11.8.

**6.2.4.3.** Los diafragmas se pueden analizar de acuerdo con el artículo 12.4.2.

**6.2.4.4.** Se permite analizar un elemento o región usando el método puntal-tensor de acuerdo con los

requisitos del Capítulo 23.

### 6.2.5. Efectos de esbeltez

> **Comentario C 6.2.5.** Efectos de esbeltez. En muchas estructuras, los efectos de segundo orden son despreciables. En estos casos, no es necesario considerar los efectos de la esbeltez y se pueden diseñar los elementos sometidos a compresión tales como columnas, muros o arriostramientos, considerando las fuerzas determinadas por medio de un análisis de primer orden. Los efectos de la esbeltez pueden ser ignorados tanto en los sistemas arriostrados como en los no arriostrados dependiendo de la relación de esbeltez (k∙ℓ_u / r) del elemento.
>
> La convención de signos para M_1 / M_2 ha sido actualizada de tal manera que M_1 / M_2 es negativa si el elemento está deformado en curvatura simple y positiva si lo está en doble curvatura. Lo anterior corresponde a un cambio respecto a la convención de signos del Reglamento del 2005.
>
> La principal ayuda de diseño para estimar el factor de longitud efectiva k son los Ábacos de Alineamiento de Jackson y Moreland (Figura C 6.2.5.1) los cuales permiten la determinación gráfica de k para una columna de sección transversal constante en un pórtico de varios vanos (ACI SP-17(09); Column Research Council, 1966).
>
> Las ecuaciones (6.2.5.1b) y 6.2.5.1c) se basan en la ecuación (6.6.4.5.1) suponiendo que un incremento del 5 % en los momentos debido a la esbeltez es aceptable (MacGregor et al., 1970). Como primera aproximación, k puede ser igual a 1,0 en las ecuaciones (6.2.5.1b) y (6.2.5.1c).
>
> La rigidez del arriostramiento lateral se considera según las direcciones principales del sistema estructural. Los elementos de arriostramiento en las estructuras típicas constan de tabiques estructurales o arriostramientos laterales. La respuesta torsional del sistema resistente ante fuerzas laterales debido a la excentricidad del sistema estructural puede incrementar los efectos de segundo orden y debería ser considerada.

**6.2.5.1.** Se permite ignorar los efectos de esbeltez siempre que se cumpla (a) o (b):

(a) Para columnas no arriostradas contra desplazamientos laterales

$$ \frac{k\,\ell_u}{r} \le 22 \tag{6.2.5.1a} $$

(b) Para columnas arriostradas contra desplazamientos laterales

$$ \frac{k\,\ell_u}{r} \le 34 + 12\left(\frac{M_1}{M_2}\right) \tag{6.2.5.1b} $$

y

$$ \frac{k\,\ell_u}{r} \le 40 \tag{6.2.5.1c} $$

donde M_1 / M_2 es negativo si la columna presenta curvatura simple y positivo si presenta doble curvatura.

Cuando los elementos de arriostramiento de un piso tienen una rigidez total de al menos 12 veces la rigidez lateral bruta de las columnas en la dirección considerada se permite considerar que las columnas del piso están arriostradas contra desplazamientos laterales.

**6.2.5.2.** Se puede calcular el radio de giro, r, usando (a), (b), o (c):

(a) $$ r = \sqrt{\frac{I_g}{A_g}} \tag{6.2.5.2} $$

(b) 0,30 veces la dimensión de la sección en la dirección en la cual se está considerando la estabilidad para columnas rectangulares.

(c) 0,25 veces el diámetro de las columnas circulares.

**Figura C 6.2.5.1. Factor de longitud efectiva k.**

![](../figuras/fig-C6.2.5.1.jpg)

*Descripción de la figura:* nomogramas (ábacos de alineamiento) para obtener el factor de longitud efectiva $k$ uniendo con una recta los valores de $\Psi_A$ y $\Psi_B$ de ambos extremos de la columna. (a) Pórticos sin desplazamiento lateral: escalas $\Psi_A$ y $\Psi_B$ de 0 a ∞ y escala central $k$ de 0,5 a 1,0. (b) Pórticos con desplazamiento lateral: escalas $\Psi_A$ y $\Psi_B$ de 0 a ∞ y escala central $k$ de 1,0 a ∞ (valores marcados 1,5; 2,0; 3,0; 4,0; 5,0; 10,0; 20,0). $\Psi$ = relación de $\sum(EI/\ell_c)$ de las columnas con respecto a $\sum(EI/\ell)$ de las vigas en el mismo plano en un extremo de la columna; $\ell$ = luz de la viga medida centro a centro de los apoyos.

**6.2.5.3.** A menos que los efectos de esbeltez se desprecien de acuerdo con el artículo 6.2.5.1, el diseño de columnas, vigas de arriostramiento y otros elementos que den soporte lateral, debe basarse en las fuerzas y momentos amplificados teniendo en cuenta los efectos de segundo orden de acuerdo con los artículos 6.6.4, 6.7 ó 6.8. M_u incluyendo los efectos de segundo orden, no debe exceder 1,4M_u debido a los efectos de primer orden.

**Figura C 6.2.5.3. Diagrama de flujo para determinar los efectos de esbeltez en columnas.**

![](../figuras/fig-C6.2.5.3.jpg)

*Descripción de la figura (diagrama de flujo):*
1. ¿Se desprecia la esbeltez? (6.2.5.1). Sí → solo requiere análisis de 1er orden (6.6). No → paso 2.
2. ¿Analiza las columnas como sin desplazamiento lateral? (6.2.5 ó 6.6.4.3).
   - Sí → efectos de esbeltez a lo largo de la longitud de la columna: método de amplificación de momento – pórticos sin desplazamiento lateral (6.6.4.1 – 6.6.4.5), o análisis de 2do orden (C 6.7.1.2 ó C 6.8.1.3). Luego paso 3.
   - No → efectos de esbeltez en los extremos de las columnas: método de amplificación de momento – pórticos con desplazamiento lateral (6.6.4.1 – 6.6.4.4 y 6.6.4.6), o análisis de 2do orden 6.7 – elástico, o 6.8 – inelástico; y luego efectos de esbeltez a lo largo de la longitud de la columna: método de amplificación de momento (6.6.4.5) o análisis de 2do orden (C 6.7.1.2 ó C 6.8.1.3). Luego paso 3.
3. ¿$M_{2do\text{-}orden} \le 1{,}4\,M_{1er\text{-}orden}$? (6.2.5.3). Sí → diseñe la columna para el momento de 2do orden. No → revise el sistema estructural.

> **Comentario C 6.2.5.3.** El diseño con efectos de segundo orden puede basarse ya sea en el procedimiento de amplificación de momento (MacGregor et al., 1970; MacGregor, 1993; Ford et al., 1981), en un análisis elástico de segundo orden, o en un análisis inelástico de segundo orden. La Figura C 6.2.5.3 se presenta para ayudar a los proyectistas en la aplicación de los requisitos de esbeltez del Reglamento.
>
> Los momentos en los extremos de los elementos en compresión, tales como columnas, muros o riostras, deberían considerarse en el diseño de los elementos a flexión adyacentes. En estructuras arriostradas contra el desplazamiento lateral, no hay necesidad de considerar los efectos de la amplificación de los momentos en los extremos en el diseño de las vigas adyacentes. En estructuras no arriostradas contra el desplazamiento lateral, la amplificación de los momentos en los extremos debería tenerse en cuenta en el diseño de los elementos a flexión adyacentes.
>
> Se han desarrollado varios métodos para evaluar los efectos de esbeltez en elementos a compresión sometidos a flexión biaxial. Una revisión crítica de algunos de estos métodos se presenta en Furlong et al. (2004).
>
> Si el peso de una estructura es alto en relación a su rigidez lateral, pueden presentarse efectos PΔ excesivos con momentos secundarios mayores que el 25 % de los momentos primarios. Los efectos PΔ pueden eventualmente presentar singularidad en la solución de las ecuaciones de equilibrio, indicando inestabilidad física de la estructura (Wilson, 1997). Investigaciones analíticas (MacGregor and Hage, 1977) de pórticos de hormigón armado indicaron que la probabilidad de falla por inestabilidad aumenta rápidamente cuando el índice de estabilidad Q, definido en la ecuación (6.6.4.4.1), excede 0,2, lo cual es equivalente a tener una relación entre momentos secundarios y primarios de 1,25. Según el ASCE/SEI 7-10, el valor máximo del coeficiente de estabilidad θ similar al coeficiente de estabilidad Q de este Reglamento, es 0,25. Este valor de 0,25 es equivalente a una relación entre momentos secundarios y primarios de 1,33. Por esta razón, se definió un límite superior de 1,4 en la relación entre momentos secundarios y primarios.

## 6.3. Hipótesis para definir el modelo

### 6.3.1. Generalidades

**6.3.1.1.** Las rigideces relativas de los elementos que forman parte del sistema estructural se deben seleccionar considerando un conjunto de hipótesis razonables. Las hipótesis deben ser congruentes a través de cada análisis.

> **Comentario C 6.3.1.1.** Pueden realizarse análisis separados con diferentes hipótesis de rigidez para diferentes objetivos, tales como la comprobación de los criterios de comportamiento en servicio y de resistencia, o evaluar las demandas en elementos donde las hipótesis de rigidez son críticas.
>
> Idealmente, las rigideces del elemento E_cI y GJ deberían reflejar el grado de fisuración y de acción inelástica que ha ocurrido a lo largo de cada elemento inmediatamente antes de la fluencia. Sin embargo, las complejidades asociadas con la selección de las diferentes rigideces de todos los elementos de la estructura, harían ineficientes los análisis estructurales durante el proceso de diseño. De allí que se requieran hipótesis más sencillas para definir las rigideces a flexión y torsión.
>
> En estructuras arriostradas contra desplazamiento lateral, los valores relativos de la rigidez son importantes. En este caso, las dos hipótesis más comunes consisten en utilizar 0,5I_g para las vigas e I_g para las columnas.
>
> Para estructuras no arriostradas contra desplazamiento lateral, es deseable disponer de una estimación realista de I y ésta debería utilizarse si se llevan a cabo análisis de segundo orden. En el artículo 6.6.3.1 se presentan guías para la selección de I en este caso.
>
> La necesidad incluir la rigidez a torsión está determinada por dos condiciones en el análisis de una estructura dada: 1) la magnitud relativa de las rigideces a torsión y flexión y 2) si se requiere de torsión para el equilibrio de la estructura (torsión de equilibrio), o si ésta es debida a la torsión de los elementos con el fin de mantener la compatibilidad de las deformaciones (torsión de compatibilidad). En el caso de la torsión de equilibrio, la rigidez torsional debería incluirse en el análisis. Es necesario, por ejemplo, considerar la rigidez torsional de las vigas de borde. En el caso de la torsión de compatibilidad, la rigidez a torsión usualmente no se incluye en el análisis. Esto se debe a que la rigidez fisurada a torsión de una viga es una fracción pequeña de la rigidez a flexión de los elementos que llega a la viga. La torsión debería ser considerada en el diseño como lo requiere el Capítulo 9.

**6.3.1.2.** Para calcular los momentos y cortes debidos a cargas gravitacionales en columnas, vigas y losas se permite usar un modelo limitado a los elementos del nivel en consideración y a las columnas inmediatamente por encima y por debajo de ese nivel. En las columnas construidas monolíticamente con la estructura, sus extremos lejanos pueden considerarse empotrados.

**6.3.1.3.** En el modelo de análisis deben considerarse los efectos de la variación de las propiedades de la

sección transversal del elemento, tales como el efecto producido por cartelas.

> **Comentario C 6.3.1.3.** En el documento Portland Cement Association (1972) se presentan coeficientes de rigidez y de momento de empotramiento de elementos acartelados.

### 6.3.2. Geometría de las vigas T

**6.3.2.1.** En la construcción de vigas T no pretensadas, construidas para soportar losas monolíticas o compuestas, el ancho efectivo de la losa usada como ala, b_f, debe incluir el ancho b_w del alma de la viga más un ancho sobresaliente efectivo del ala, de acuerdo con la Tabla 6.3.2.1, donde h es el espesor de la losa y s_w es la distancia libre a la siguiente alma.

**Tabla 6.3.2.1. Límites dimensionales del ancho sobresaliente del ala para vigas T**

| Ubicación del ala | Ancho sobresaliente efectivo del ala, más allá de la cara del alma |
|---|---|
| A cada lado del alma | El menor de: $8h$; $s_w/2$; $\ell_n/8$ |
| A un solo lado | El menor de: $6h$; $s_w/2$; $\ell_n/12$ |

> **Comentario C 6.3.2.1.** En el Reglamento CIRSOC 201-05, el ancho de la losa efectivo como ala de la viga T estaba limitado a un cuarto de la luz. El Reglamento permite ahora un octavo de la luz a cada lado del alma de la viga. Esto se hizo para simplificar la Tabla 6.3.2.1 y tiene un impacto despreciable en los diseños.

**6.3.2.2.** En vigas T no pretensadas aisladas, en las cuales se utilice la forma T para aportar por medio del ala un área adicional de compresión, el ala debe tener un espesor mayor o igual a 0,5b_w y un ancho efectivo del ala menor o igual a 4b_w.

**6.3.2.3.** En vigas T pretensadas, se permite usar la geometría establecida en los artículos 6.3.2.1 y 6.3.2.2.

> **Comentario C 6.3.2.3.** Los requisitos empíricos de los artículos 6.3.2.1 y 6.3.2.2 fueron desarrollados para vigas T no pretensadas. En lo posible para vigas T pretensadas, debe utilizarse el ancho de ala indicado en los artículos 6.3.2.1 y 6.3.2.2 a menos que la experiencia haya demostrado que pueden variarse de forma segura y satisfactoria. Muchos productos pretensados estándar que actualmente están en uso no satisfacen los requisitos de ancho efectivo de ala de los artículos 6.3.2.1 y 6.3.2.2, pero han demostrado un comportamiento satisfactorio. Por esta razón, se deja al juicio y experiencia del profesional habilitado la determinación del ancho efectivo del ala. En el análisis elástico y en las consideraciones de diseño no es necesariamente conservador utilizar el ancho máximo de ala permitido en el artículo 6.3.2.1.

## 6.4. Disposición de la sobrecarga

**6.4.1.** En el diseño para cargas gravitacionales de entrepisos o cubiertas, se permite suponer que la sobrecarga se aplica únicamente al nivel bajo consideración.

**6.4.2.** Para sistema de losas en una dirección y vigas, se permite suponer (a) y (b):

(a) El momento máximo positivo M_u cerca del centro de la luz, ocurre con L mayorada colocada en el vano y en vanos alternados.

(b) El momento máximo negativo M_u en un apoyo ocurre con L mayorada colocada en los vanos adyacentes solamente.

> **Comentario C 6.4.2.** Deben establecerse los conjuntos más exigentes de fuerzas máximas de diseño, investigando los efectos de la sobrecarga colocada en varias disposiciones críticas.

**6.4.3.** Para sistema de losas en dos direcciones, los momentos amplificados se deben calcular según los artículos 6.4.3.1, 6.4.3.2 ó 6.4.3.3 y deben ser equivalentes, al menos, a los momentos resultantes de L mayorada aplicada simultáneamente en todos los paneles.

**6.4.3.1.** Cuando se conoce la disposición de L, el sistema de losas debe analizarse para esa distribución.

**6.4.3.2.** Cuando L sea variable, sin exceder 0,75D, o bien la naturaleza de L sea tal que todos los paneles se carguen simultáneamente, se permite suponer que se producen los M_u máximos en todas las secciones con L mayorada actuando simultáneamente en todos los paneles.

**6.4.3.3.** Para condiciones de carga distintas a las definidas en os artículos 6.4.3.1 ó 6.4.3.2, se puede suponer (a) y (b):

(a) El momento máximo positivo M_u cerca del centro de la luz del panel ocurre con un 75 % de L mayorada colocada sobre el panel y sobre paneles alternos.

(b) El momento máximo negativo M_u en un apoyo se produce con un 75 % de L mayorada colocada solamente en paneles adyacentes.

> **Comentario C 6.4.3.3.** El uso de solo el 75 % de la sobrecarga mayorada total para la disposición de carga que produce el momento máximo, se fundamenta en el hecho de que los momentos máximos positivo y negativo debidos a la sobrecarga no pueden ocurrir simultáneamente y que es posible que ocurra una redistribución de los momentos máximos antes que se presente la falla. Este procedimiento permite, en efecto, algunas sobretensiones locales bajo sobrecarga mayorada total, si ésta se distribuye en la forma prescrita; pero, aun así, asegura que la resistencia de cálculo del sistema de losa después de la redistribución de momentos no es menor que la requerida para resistir las cargas permanentes y sobrecargas mayoradas totales en todos los paneles.

## 6.5. Método de análisis simplificado para vigas continuas y losas en una dirección no pretensadas

**6.5.1.** Se permite calcular M_u y V_u para cargas gravitacionales de acuerdo con este artículo para vigas continuas y losas en una dirección que cumplan con (a) hasta (e):

(a) Los elementos son prismáticos.

(b) Las cargas están uniformemente distribuidas.

(c) L ≤ 3D.

(d) Hay dos o más vanos.

(e) La luz del mayor de dos vanos adyacentes no excede en más del 20 % de la luz del menor.

**6.5.2.** M_u debido a cargas gravitacionales debe calcularse de acuerdo con la Tabla 6.5.2.

**Tabla 6.5.2. Momentos aproximados para vigas continuas y losas en una dirección no pretensadas**

| Momento | Ubicación | Condición | $M_u$ |
|---|---|---|---|
| Positivo | Vanos extremos | Extremo discontinuo monolítico con el apoyo | $w_u \ell_n^2/14$ |
| Positivo | Vanos extremos | El extremo discontinuo no está restringido | $w_u \ell_n^2/11$ |
| Positivo | Vanos interiores | Todos | $w_u \ell_n^2/16$ |
| Negativo⁽¹⁾ | Cara interior de los apoyos exteriores | Elementos construidos monolíticamente con viga dintel de apoyo | $w_u \ell_n^2/24$ |
| Negativo⁽¹⁾ | Cara interior de los apoyos exteriores | Elementos construidos monolíticamente con columna de apoyo | $w_u \ell_n^2/16$ |
| Negativo⁽¹⁾ | Cara exterior del primer apoyo interior | Dos vanos | $w_u \ell_n^2/9$ |
| Negativo⁽¹⁾ | Cara exterior del primer apoyo interior | Más de dos vanos | $w_u \ell_n^2/10$ |
| Negativo⁽¹⁾ | Las demás caras de apoyos | Todas | $w_u \ell_n^2/11$ |
| Negativo⁽¹⁾ | Cara de todos los apoyos que cumplan (a) o (b) | (a) Losas con luces que no excedan de 3 m; (b) Vigas en las cuales la relación entre la suma de las rigideces de las columnas y la rigidez de la viga exceda de 8 en cada extremo del vano | $w_u \ell_n^2/12$ |

⁽¹⁾ Para calcular los momentos negativos, ℓ_n debe ser el promedio de las luces de los vanos adyacentes.

> **Comentario C 6.5.2.** Los momentos y cortes aproximados conducen a valores razonablemente conservadores para las condiciones indicadas cuando las vigas continuas y las losas en una dirección forman parte de un pórtico o de una construcción continua. Dado que la disposición de las cargas que produce valores críticos para los momentos en las columnas de pórticos difiere de aquella que produce momentos negativos máximos en las vigas, los momentos de columnas deberían evaluarse por separado.

**6.5.3.** Los momentos calculados según el artículo 6.5.2 no pueden ser redistribuidos.

**6.5.4.** V_u debido a cargas gravitacionales se debe calcular de acuerdo con la Tabla 6.5.4.

**Tabla 6.5.4. Cortes aproximados para vigas continuas y losas en una dirección no pretensadas**

| Ubicación | $V_u$ |
|---|---|
| Cara exterior del primer apoyo interior | $1{,}15\,w_u \ell_n/2$ |
| Cara de todos los demás apoyos | $w_u \ell_n/2$ |

**6.5.5.** Los momentos a nivel de entrepiso o cubierta deben resistirse distribuyendo el momento entre las columnas inmediatamente debajo y por encima del entrepiso bajo estudio en proporción a las rigideces relativas de las columnas considerando sus condiciones de restricción.

> **Comentario C 6.5.5.** Este artículo se incluye para asegurarse que los momentos se tengan en cuenta en el diseño de las columnas. El momento a que hace referencia corresponde a la diferencia en los momentos de los extremos de los elementos que aportican con la columna y que actúan en el eje localizado en el centro de la columna.

## 6.6. Análisis lineal elástico de primer orden

### 6.6.1. Generalidades

**6.6.1.1.** Los efectos de la esbeltez deben considerarse de acuerdo al artículo 6.6.4 a menos que el artículo 6.2.5.1 permita ignorarlos.

> **Comentario C 6.6.1.1.** Cuando se utiliza un análisis lineal elástico de primer orden, los efectos de esbeltez se calculan por medio del procedimiento de amplificación de momentos (MacGregor et al., 1970; MacGregor, 1993; Ford et al., 1981).

**6.6.1.2.** Se permite de acuerdo con el artículo 6.6.5 la redistribución de los momentos calculados por medio de un análisis elástico de primer orden.

### 6.6.2. Modelos para elementos y sistemas estructurales

**6.6.2.1.** Los momentos en cualquier entrepiso o cubierta se deben determinar distribuyendo el momento entre las columnas inmediatamente por encima y por debajo del entrepiso bajo consideración, en proporción a las rigideces relativas de las columnas y según las condiciones de restricción a flexión.

> **Comentario C 6.6.2.1.** Este artículo ha sido incluido para asegurarse que los momentos se incluyan en el diseño de las columnas si los elementos se han diseñado usando los artículos 6.5.1 y 6.5.2. El momento a que se hace referencia corresponde a la diferencia entre los momentos de los extremos de los elementos que aportican con la columna y que actúan en el eje localizado en el centro de la columna.

**6.6.2.2.** En pórticos o construcción continua deben tenerse en cuenta el efecto de la configuración y disposición de carga en la transferencia de los momentos a las columnas interiores y exteriores y a las cargas excéntricas debida a otras causas.

**6.6.2.3.** Se permite simplificar el modelo de análisis empleando (a) o (b) o ambos:

(a) Se permite analizar las losas macizas o las viguetas en una dirección construidas monolíticamente con sus apoyos, con luces libres no mayores de 3 m, como elementos continuos sobre apoyos simples, con luces iguales a las luces libres del elemento, despreciando el ancho de las vigas.

(b) En pórticos o construcción continua, se permite suponer que las regiones de intersección de los elementos son rígidas.

> **Comentario C 6.6.2.3.** Una característica común de los programas de computadora modernos para análisis estructural de pórticos es la hipótesis de que los nudos son conexiones rígidas. El artículo 6.6.2.3(b) es para uso en elementos que se intersectan en pórticos, como pueden ser los nudos vigacolumna.

### 6.6.3. Propiedades de las secciones

#### 6.6.3.1. Análisis para cargas mayoradas

> **Comentario C 6.6.3.1.** Análisis para cargas mayoradas. Para análisis ante cargas laterales, cualquiera de las rigideces presentadas en los artículos 6.6.3.1.1 ó 6.6.3.1.2 pueden ser empleadas. Ambos requisitos utilizan valores que se aproximan en edificaciones a la rigidez de sistemas de hormigón armado cargados cerca, o más allá, del nivel de fluencia y que han demostrado una correlación razonable con resultados experimentales y analíticos detallados (Moehle, 1992; Lepage, 1998). Para cargas inducidas por sismo, se deben considerar las especificaciones dadas en el INPRES-CIRSOC 103 - Parte II - 2026. En general, para las propiedades efectivas de las secciones, E_c puede calcularse de acuerdo con el artículo 19.2.2, el módulo de corte puede tomarse como 0,4E_c y las áreas pueden tomarse como se prescriben en la Tabla 6.6.3.1.1(a).

**6.6.3.1.1.** Los momentos de inercia y el área de las secciones transversales de los elementos deben calcularse de acuerdo con las Tablas 6.6.3.1.1(a) ó 6.6.3.1.1(b), a menos que se use un análisis más riguroso. Cuando existen cargas laterales de larga duración, el momento de inercia, I, para las columnas y tabiques debe dividirse por (1 + β_{ds}) donde β_{ds} es la relación entre el máximo corte mayorado de larga duración que actúa en un piso y el corte máximo mayorado de ese piso asociado con la misma combinación de carga.

**Tabla 6.6.3.1.1(a). Momentos de inercia y áreas de la sección transversal permitidos para el análisis elástico con cargas mayoradas**

| Elemento y condición | Momento de inercia | Área de la sección transversal para deformaciones axiales | Área de la sección transversal para deformaciones por corte |
|---|---|---|---|
| Columnas | $0{,}70 I_g$ | $1{,}0 A_g$ | $b_w h$ |
| Tabiques no fisurados | $0{,}70 I_g$ | $1{,}0 A_g$ | $b_w h$ |
| Tabiques fisurados | $0{,}35 I_g$ | $1{,}0 A_g$ | $b_w h$ |
| Vigas | $0{,}35 I_g$ | $1{,}0 A_g$ | $b_w h$ |
| Placas planas y losas planas | $0{,}25 I_g$ | $1{,}0 A_g$ | $b_w h$ |

**Tabla 6.6.3.1.1(b). Momentos de inercia alternativos para análisis elástico con cargas mayoradas**

| Elemento | Mínimo | $I$ (valor alternativo para análisis elástico) | Máximo |
|---|---|---|---|
| Columnas y tabiques | $0{,}35 I_g$ | $\left(0{,}8 + 25\dfrac{A_{st}}{A_g}\right)\left(1 - \dfrac{M_u}{P_u h} - 0{,}5\dfrac{P_u}{P_o}\right) I_g$ | $0{,}875 I_g$ |
| Vigas, placas planas y losas planas | $0{,}25 I_g$ | $(0{,}1 + 25\rho)\left(1{,}2 - 0{,}2\dfrac{b_w}{d}\right) I_g$ | $0{,}5 I_g$ |

**Nota:** Para elementos continuos sometidos a flexión, se permite que $I$ sea el promedio de los valores obtenidos para secciones críticas a momento positivo y negativo. $P_u$ y $M_u$ deben calcularse de la combinación de carga particular en consideración, o la combinación de $P_u$ y $M_u$ que resulta en el menor valor de $I$.

> **Comentario C 6.6.3.1.1.** Los valores de I y A se han escogido considerando resultados de ensayos de estructuras y de análisis, e incluyen una reserva por la variabilidad que pueden presentar las deformaciones calculadas. Los momentos de inercia fueron tomados de MacGregor and Hage (1977), los cuales incluyen un factor de reducción de rigidez φ_K = 0,875 (ver artículo C 6.6.4.5.2). Por ejemplo, el momento de inercia para columnas es 0,875 (0,80I_g) = 0,70I_g.
>
> El momento de inercia de vigas T se debería basar en el ancho efectivo del ala definido en los artículos 6.3.2.1 ó 6.3.2.2. En general, es suficientemente preciso tomar I_g para una viga T como 2I_g del alma, igual a 2(b_w h^3 / 12).
>
> Si los momentos y cortes amplificados, obtenidos a partir de un análisis considerando el momento de inercia de un tabique, tomado igual a 0,70I_g, indican con base en el módulo de ruptura, que el tabique se fisura en flexión, el análisis debería repetirse con I = 0,35I_g en aquellos pisos en los cuales se ha anticipado fisuración bajo las cargas mayoradas.
>
> Los valores de los momentos de inercia fueron deducidos para elementos no pretensados. Para elementos pretensados, los momentos de inercia pueden diferir dependiendo de la cantidad, ubicación y tipo de armadura, y del grado de fisuración previo a alcanzar la carga última. Los valores de rigidez para elementos de hormigón pretensado deberían incluir una tolerancia por la variabilidad de sus rigideces.
>
> Las ecuaciones de la Tabla 6.6.3.1.1(b) aportan valores más refinados de I, los cuales tienen en cuenta la carga axial, la excentricidad, la cuantía de armadura y la resistencia a la compresión del hormigón, tal como se presenta en: Khuntia and Ghosh (2004a, b). Las rigideces suministradas por estas referencias son aplicables a todos los niveles de carga, incluido servicio y última, y consideran un factor de reducción de rigidez φ_K comparable al incluido en la Tabla 6.6.3.1.1(a). Para uso en los niveles de cargas distintos al último, P_u y M_u deberían remplazarse por los valores adecuados para el nivel de carga deseado.

**6.6.3.1.2.** Para el análisis de cargas laterales mayoradas, se permite suponer I = 0,5I_g para todos los elementos o calcular I mediante un análisis más detallado que considere la rigidez efectiva de todos los elementos bajo las condiciones de carga.

> **Comentario C 6.6.3.1.2.** El desplazamiento lateral de una estructura bajo cargas laterales mayoradas puede ser sustancialmente diferente del calculado usando un análisis lineal debido, en parte, a la respuesta inelástica de los elementos y a la disminución de la rigidez efectiva. La selección de una rigidez efectiva adecuada para elementos estructurales de pórticos de hormigón armado tiene dos objetivos: 1) obtener estimativos realistas del desplazamiento lateral y 2) determinar los efectos impuestos por el desplazamiento al sistema de resistencia de cargas gravitacionales de la estructura. Un análisis no lineal detallado de la estructura podría identificar adecuadamente estos dos efectos. Una forma simple de estimar un desplazamiento lateral no lineal equivalente usando un análisis lineal es reducir la rigidez de los elementos de hormigón de la estructura utilizada en el modelo lineal. El tipo de análisis para carga lateral afecta la selección de los valores apropiados de la rigidez efectiva. Para el análisis con carga de viento, donde es deseable prevenir la respuesta no lineal en la estructura, la rigidez efectiva representativa del comportamiento antes de que se presente fluencia puede ser adecuada. Para fuerzas inducidas por sismo, se deben considerar las especificaciones dadas en el INPRES-CIRSOC 103 - Parte II - 2026.
>
> El grado de confianza en los resultados de un análisis lineal simple depende del rigor computacional utilizado para definir la rigidez efectiva de cada elemento. Esta rigidez puede basarse en el valor secante de rigidez en el punto de fluencia del acero, o el valor secante en un punto antes de la fluencia del acero, si el análisis demuestra que no se espera fluencia para la condición de carga dada.

**6.6.3.1.3.** Para el análisis de cargas laterales mayoradas de sistemas de losas en dos direcciones sin vigas, que se designan como parte de un sistema sismorresistente, se debe realizar siguiendo los lineamientos establecidos en INPRES-CIRSOC 103 - Parte II - 2026.

#### 6.6.3.2. Análisis para cargas de servicio

**6.6.3.2.1.** Las flechas inmediatas y dependientes del tiempo, provenientes de cargas gravitacionales

deben calcularse de acuerdo con el artículo 24.2.

**6.6.3.2.2.** Se permite calcular los desplazamientos laterales inmediatos usando un momento de inercia igual a 1,4 veces I definido en el artículo 6.6.3.1 o bien usando un análisis más detallado, pero el valor no debe exceder I_g.

> **Comentario C 6.6.3.2.2.** Es necesarios realizar análisis de los desplazamientos, vibraciones y periodos de la edificación a diversos niveles de cargas de servicio (no mayoradas) (Grossman 1987, 1990) para determinar el comportamiento de la estructura en servicio. Los momentos de inercia de los elementos estructurales en el análisis para cargas de servicio deberían ser representativos del grado de fisuración en los diversos niveles de cargas de servicio investigados. A menos que se disponga de un cálculo más preciso de la fisuración en los diversos niveles de cargas de servicio, se considera satisfactorio usar 1,0 / 0,7 = 1,4 veces los momentos de inercia dados en el artículo 6.6.3.1, sin exceder I_g, para los análisis de cargas de servicio. Las consideraciones del comportamiento en servicio para vibraciones se analizan en el artículo C 24.1.

### 6.6.4. Efectos de la esbeltez, método de amplificación de momentos

**6.6.4.1.** A menos que se cumpla con el artículo 6.2.5.1, las columnas y pisos en una estructura deben clasificarse como parte de estructuras con desplazamiento lateral (no arriostradas) o sin desplazamiento lateral (arriostradas). El análisis de columnas en estructuras sin desplazamiento lateral (arriostradas) debe basarse en el artículo 6.6.4.5. El análisis de columnas en estructuras con desplazamiento lateral (no arriostradas) debe basarse en el artículo 6.6.4.6.

> **Comentario C 6.6.4.1.** Este artículo describe un procedimiento aproximado de diseño el cual usa el concepto de amplificador de momento para tener en cuenta los efectos de la esbeltez. Los momentos calculados por medio de un análisis de primer orden son multiplicados por un amplificador de momento, el cual es función de la fuerza axial mayorada P_u y de la carga crítica de pandeo P_c de la columna. En el caso con desplazamiento, el amplificador de momento es función de la suma de P_u del piso y de la suma de P_c de las columnas que resisten el desplazamiento lateral del piso bajo consideración. Las estructuras con y sin desplazamiento lateral son tratadas separadamente. Un análisis de primer orden es un análisis elástico que no incluye el efecto en las fuerzas internas causado por los desplazamientos.
>
> El método de diseño utilizando amplificación de momentos requiere que el proyectista distinga entre estructuras sin desplazamiento lateral (arriostradas), las cuales son diseñadas de acuerdo con el artículo 6.6.4.5, y estructuras con desplazamiento lateral (no arriostradas) que se diseñan de acuerdo con el artículo 6.6.4.6. Frecuentemente, esto se puede hacer comparando la rigidez lateral total de las columnas en un piso con aquella de los elementos de arriostramiento. Se puede suponer que un elemento a compresión, como puede ser una columna, muro o riostra, está arriostrado si está ubicado en un piso en el cual los elementos de arriostramiento (tabiques estructurales, celosías, u otros elementos de arriostramiento lateral) tienen una rigidez lateral suficiente para resistir las deformaciones laterales del piso, de tal manera que los desplazamientos laterales resultantes no son lo suficientemente grandes para afectar sustancialmente la resistencia de la columna. Si no es inmediatamente evidente sin hacer cálculos, el artículo 6.6.4.3 presenta dos maneras para determinar si el desplazamiento lateral puede despreciarse.

**6.6.4.2.** Las dimensiones de la sección transversal de cada elemento, utilizadas en el análisis, no deben diferir en más del 10 % de las dimensiones indicadas

en los documentos de construcción; de lo contrario se debe repetir el análisis. Cuando se usan las rigideces de la Tabla 6.6.3.1.1(b) en el análisis, la cuantía supuesta de armadura del elemento no puede variar en más del 10 % de la armadura especificada para el mismo elemento en los documentos de construcción.

**6.6.4.3.** Se permite analizar como arriostrados (sin desplazamiento lateral) las columnas y pisos de la estructura, si se cumple (a) o (b):

(a) el incremento en los momentos extremos de la columna debido a los efectos de segundo orden no excede de un 5 % de los momentos extremos de primer orden.

(b) Q calculado de acuerdo con el artículo 6.6.4.4.1 no excede 0,05.

> **Comentario C 6.6.4.3.** En el artículo 6.6.4.3(a), se indica que un piso dentro de una estructura se considera como arriostrado (sin desplazamiento lateral) si el aumento en los momentos por cargas laterales resultante del efecto PΔ no excede 5 % de los momentos de primer orden (MacGregor and Hage, 1977). El artículo 6.6.4.3(b) presenta un método alternativo para determinar si el piso se considera arriostrado basándose en el índice de estabilidad Q del piso. Al calcular Q, ΣP_u debería corresponder al caso de carga lateral para el cual ΣP_u es máximo. Debe notarse que una estructura puede contener pisos arriostrados y no arriostrados.
>
> Si los desplazamientos por carga lateral de la estructura han sido calculados usando cargas de servicio y los momentos de inercia para carga de servicio dados en el artículo 6.6.3.2.2, se permite calcular Q en la ecuación. (6.6.4.4.1) usando 1,2 veces la suma de las cargas gravitacionales de servicio, el corte del piso para cargas de servicio, y 1,4 veces los desplazamientos de primer orden del piso para carga de servicio.

#### 6.6.4.4. Propiedades de estabilidad

**6.6.4.4.1.** El índice de estabilidad para un piso, Q, debe calcularse mediante:

$$ Q = \frac{\sum P_u\,\Delta_o}{V_{us}\,\ell_c} \tag{6.6.4.4.1} $$

donde ΣP_u y V_{us} son la carga vertical total y el corte horizontal mayorados del piso, respectivamente, en el piso bajo consideración y Δ_o es el desplazamiento lateral relativo (deriva) de primer orden entre la parte superior e inferior del piso debido a V_{us}.

**6.6.4.4.2.** La carga crítica de pandeo, P_c, debe calcularse con:

$$ P_c = \frac{\pi^2 (EI)_{eff}}{(k\,\ell_u)^2} \tag{6.6.4.4.2} $$

> **Comentario C 6.6.4.4.2.** Al calcular la carga axial crítica para pandeo, la preocupación primordial es la selección de la rigidez (EI)_{eff} que aproxime razonablemente las variaciones de la rigidez debidas a fisuración, fluencia lenta y no linealidad de la curva tensión-deformación unitaria. El artículo 6.6.4.4.4 puede utilizarse para calcular.

**6.6.4.4.3.** El factor de longitud efectiva, k, debe determinarse usando un valor de E_c de acuerdo con el artículo 19.2.2 e I de acuerdo con el artículo 6.6.3.1.1. Para elementos arriostrados (sin desplazamiento lateral), se permite considerar el factor de longitud efectiva, k, como 1,0 y para elementos no arriostrados, k debe ser al menos 1,0.

> **Comentario C 6.6.4.4.3.** El factor de longitud efectiva para un elemento a compresión, tal como una columna, muro o arriostramiento bajo comportamiento arriostrado varía entre 0,5 y 1,0. Es recomendable usar un valor de k igual a 1,0. Si se usan valores menores, el cálculo de k debería basarse en un análisis estructural usando los valores I dados en el artículo 6.6.3.1.1. Los ábacos de alineamiento de Jackson y Moreland (Figura C 6.2.5.1) pueden usarse para calcular los valores apropiados de k (ACI SP-17 (09);
>
> Column Research Council, 1966).

**6.6.4.4.4.** Para columnas, (EI)_{eff} debe calcularse de acuerdo con (a), (b) o (c):

(a) $$ (EI)_{eff} = \frac{0{,}4\,E_c I_g}{1 + \beta_{dns}} \tag{6.6.4.4.4a} $$

(b) $$ (EI)_{eff} = \frac{0{,}2\,E_c I_g + E_s I_{se}}{1 + \beta_{dns}} \tag{6.6.4.4.4b} $$

(c) $$ (EI)_{eff} = \frac{E_c I}{1 + \beta_{dns}} \tag{6.6.4.4.4c} $$

donde el término β_{dns} es la relación entre la máxima carga axial de larga duración mayorada dentro de un piso y la máxima carga axial mayorada asociada con la misma combinación de carga, e I en la ecuación (6.6.4.4.4.c) debe calcularse de acuerdo con la Tabla 6.6.3.1.1(b) para columnas y tabiques.

> **Comentario C 6.6.4.4.4.** El numerador de las ecuaciones (6.6.4.4.4a) a (6.6.4.4.4c) representa la rigidez de la columna a corto plazo. La ecuación (6.6.4.4.4b) se dedujo para excentricidades pequeñas y altos niveles de carga axial. La ecuación (6.6.4.4.4a) es una aproximación simplificada de la ecuación (6.6.4.4.4b) y es menos precisa (Mirza 1990). Para mayor precisión, (EI)_{eff} puede ser aproximado usando la ecuación (6.6.4.4.4c).
>
> La fluencia lenta debida a cargas de larga duración incrementa la deformación lateral de una columna y por lo tanto la amplificación del momento. Esto se aproxima en diseño reduciendo la rigidez, (EI)_{eff}, usada para calcular P_c y por lo tanto δ, dividiendo el término EI a corto plazo del numerador de las ecuaciones (6.6.4.4.4a) hasta (6.6.4.4.4c) por (1 + β_{dns}). Para simplificar, se puede suponer que β_{dns} = 0,6. En este caso, la ecuación (6.6.4.4.4a) se vuelve (EI)_{eff} = 0,25E_c I_g.
>
> En columnas de hormigón armado sometidas a cargas de larga duración, la fluencia lenta transfiere parte de la carga del hormigón a la armadura longitudinal, aumentando las tensiones en el acero. En el caso de columnas con poca armadura esta transferencia de carga puede hacer que la armadura en compresión fluya prematuramente, resultando en una disminución del EI efectivo. En consecuencia, los términos para la armadura longitudinal y para el hormigón en la ecuación (6.6.4.4.4b) deben ser reducidos para tener en cuenta la fluencia lenta.

#### 6.6.4.5. Método de amplificación de momentos: Estructuras sin desplazamiento lateral

**6.6.4.5.1.** El momento amplificado utilizado en el diseño de columnas y tabiques, M_c, debe ser el momento amplificado de primer orden M_2 amplificado por los efectos de curvatura del elemento, de acuerdo con la ecuación (6.6.4.5.1):

$$ M_c = δ M_2 \tag{6.6.4.5.1} $$

**6.6.4.5.2.** El factor de amplificación δ debe calcularse con:

$$ \delta = \frac{C_m}{1 - \dfrac{P_u}{0{,}75\,P_c}} \ge 1{,}0 \tag{6.6.4.5.2} $$

> **Comentario C 6.6.4.5.2.** El factor 0,75 en la ecuación (6.6.4.5.2) es un factor de reducción de rigidez φ_K, que está basado en la probabilidad de tener resistencia baja en una sola columna esbelta aislada. Los estudios descritos en Mirza et al. (1987), indican que el factor de reducción de rigidez φ_K no tiene los mismos valores que el factor de reducción de resistencia φ aplicable a la sección de la columna. Estos estudios sugieren que el valor del factor de reducción de rigidez φ_K para una columna aislada debería ser 0,75, tanto para columnas con estribos como con zunchos en espiral. En el caso de una estructura de varios pisos, los desplazamientos de la columna y de la estructura dependen de la resistencia promedio del hormigón que es mayor a la resistencia del hormigón de la columna crítica única de baja resistencia. Por esta razón, el valor φ_K implícito en los valores I en el artículo 6.6.3.1.1 es de 0,875.

**6.6.4.5.3.** C_m debe calcularse de acuerdo con (a) o (b):

(a) Para columnas sin cargas transversales aplicadas entre los apoyos

$$ C_m = 0{,}6 - 0{,}4\,\frac{M_1}{M_2} \tag{6.6.4.5.3a} $$

donde el término M_1 / M_2 es negativo si la columna presenta curvatura simple y positivo si presenta doble curvatura.

(b) Para columnas con cargas transversales aplicadas entre los apoyos

$$ C_m = 1,0 \tag{6.6.4.5.3b} $$

> **Comentario C 6.6.4.5.3.** El factor C_m es un factor de corrección que relaciona el diagrama de momentos real con un diagrama de momentos uniforme equivalente. La deducción del amplificador de momento supone que el momento máximo está en o cerca de la mitad de la altura de la columna. Si el momento máximo se produce en uno de los extremos de la columna, el diseño debería basarse en un momento uniforme equivalente C_mM_2 el cual produce el mismo momento máximo al ser amplificado (MacGregor et al., 1970).
>
> La convención de signos para M_1 / M_2 ha sido actualizada para seguir la convención de la regla de mano derecha. Por lo tanto, M_1 / M_2 es negativa si el elemento está deformado en curvatura simple y positiva si lo está en doble curvatura. Lo anterior corresponde a un cambio respecto a la convención de signos del Reglamento CIRSOC 201-05.
>
> En el caso de columnas sometidas a cargas transversales entre los apoyos, es posible que el momento máximo se produzca en una sección lejos del extremo del elemento. Si esto ocurre, el valor del máximo momento calculado en cualquier sección del elemento debería ser usado como valor de M_2 en la ecuación (6.6.4.5.1). C_m debe ser tomado igual a 1,0 para este caso.

**6.6.4.5.4.** M_2 en la ecuación. (6.6.4.5.1) debe ser al menos M_{2,min} calculado de acuerdo con la ecuación (6.6.4.5.4) en cada eje separadamente.

$$ M_{2,min} = P_u (15 + 0,03h) \tag{6.6.4.5.4} $$

Cuando M_{2,min} exceda M_2, el valor de C_m debe ser igual a 1,0 ó determinarse considerando la relación de los momentos calculados en los extremos M_1 / M_2 usando la ecuación (6.6.4.5.3a).

> **Comentario C 6.6.4.5.4.** En este Reglamento, la esbeltez se tiene en cuenta amplificando los momentos extremos de la columna. Si los momentos amplificados de la columna son muy pequeños o nulos, el diseño de columnas esbeltas debería basarse en la excentricidad mínima dada en la ecuación (6.6.4.5.4). No se pretende que la excentricidad mínima se aplique a los dos ejes simultáneamente.
>
> Cuando el diseño se base en la excentricidad mínima, los momentos extremos amplificados de la columna, obtenidos del análisis estructural, son usados en la ecuación (6.6.4.5.3a) para determinar la relación M_1 / M_2. Esto elimina lo que de otra manera sería una discontinuidad entre columnas con excentricidades calculadas menores que la excentricidad mínima y columnas con excentricidades calculadas mayores o iguales a la excentricidad mínima.

#### 6.6.4.6. Método de amplificación de momentos: estructuras con desplazamiento lateral

**6.6.4.6.1.** Los momentos M_1 y M_2 en los extremos de una columna individual deben calcularse con (a) y (b):

(a) $$ M_1 = M_{1ns} + δ_s M_{1s} \tag{6.6.4.6.1a} $$

(b) $$ M_2 = M_{2ns} + δ_s M_{2s} \tag{6.6.4.6.1b} $$

> **Comentario C 6.6.4.6.1.** El análisis descrito en este artículo se refiere sólo a estructuras planas sometidas a cargas que causan desplazamientos en su propio plano. Si los desplazamientos causados por las cargas laterales incluyen desplazamientos torsionales significativos, la amplificación de momentos de las columnas más alejadas del centro de giro puede subestimarse al usar este procedimiento. En estos casos debería emplearse un procedimiento de análisis tridimensional de segundo orden.

**6.6.4.6.2.** El amplificador de momento δ_s debe ser calculado con (a), (b) o (c). Si el δ_s calculado excede 1,5, solo se permite (b) o (c).

(a) $$ \delta_s = \frac{1}{1 - Q} \ge 1{,}0 \tag{6.6.4.6.2a} $$

(b) $$ \delta_s = \frac{1}{1 - \dfrac{\sum P_u}{0{,}75 \sum P_c}} \ge 1{,}0 \tag{6.6.4.6.2b} $$

(c) Análisis elástico de segundo orden

donde ΣP_u es la sumatoria para todas las cargas verticales mayoradas en un piso y ΣP_c es la sumatoria de todas las columnas que resisten el desplazamiento lateral en un piso. P_c se calcula usando la ecuación (6.6.4.4.2) con el valor de k determinado para elementos con desplazamiento lateral, en artículo 6.6.4.4.3 y (EI)_{eff} del artículo 6.6.4.4.4 donde β_{ds} debe substituir a β_{dns}.

> **Comentario C 6.6.4.6.2.** Se permiten tres métodos para calcular el amplificador de momento. Estos enfoques incluyen el método Q, el concepto de la suma de P y el análisis elástico de segundo orden:
>
> (a) Método Q:
>
> El análisis iterativo PΔ para obtener los momentos de segundo orden puede ser representado por una serie infinita. La solución de esta serie está dada por la ecuación (6.6.4.6.2a) (MacGregor and Hage, 1977). Lai and MacGregor (1983) muestra que la ecuación (6.6.4.6.2a) predice apropiadamente los momentos de segundo orden en estructuras no arriostradas mientras el valor de δ_s no exceda 1,5.
>
> Los diagramas de momento PΔ para columnas flexadas (deformadas) son curvos, con Δ relacionado con la línea elástica deformada de la columna. La ecuación (6.6.4.6.2a) y la mayoría de los programas de computador disponibles comercialmente para análisis de segundo orden han sido desarrollados suponiendo que los momentos PΔ resultan de fuerzas iguales y opuestas PΔ / ℓ_c aplicadas en la parte inferior y superior del piso. Estas fuerzas producen un diagrama de momentos PΔ en línea recta. Los diagramas curvos de momento PΔ producen desplazamientos laterales del orden de 15 % mayores que aquellos obtenidos de diagramas rectos de momento PΔ. Este efecto se puede incluir en la ecuación (6.6.4.6.2a) escribiendo el denominador como (1–1,15Q) en vez de (1–Q). El factor 1,15 se ha dejado fuera de la ecuación (6.6.4.6.2a) para mayor simplicidad.
>
> Si los desplazamientos han sido calculados usando cargas de servicio, Q en la ecuación (6.6.4.6.2a) debería ser calculado de la manera presentada en artículo C 6.6.4.3.
>
> El análisis de factor Q está basado en desplazamientos calculados usando los valores de I del artículo 6.6.3.1.1, los cuales incluyen un factor de reducción de la rigidez equivalente φ_K. Estos valores de I llevan a una sobre estimación del orden de 20 a 25 % de las deformaciones laterales que corresponden a un factor φ_K de reducción de rigidez entre 0,80 y 0,85 en los momentos PΔ. Como resultado, no se requiere ningún factor φ adicional. Una vez se han establecido los momentos usando la ecuación (6.6.4.6.2a), el diseño de las secciones transversales de las columnas involucra los factores de reducción de la resistencia φ del artículo 21.2.2.
>
> (b) Concepto de la suma de P
>
> Para verificar los efectos de la estabilidad del piso, δ_s se calcula como un valor promedio para el piso completo con base en el uso de ΣP_u / ΣP_c. Esto refleja la interacción en los efectos PΔ de todas las columnas que resisten el desplazamiento lateral del piso, dado que la deformación lateral de todas las columnas en el piso debería ser igual en ausencia de desplazamientos torsionales alrededor del eje vertical. Además, es posible que una columna individual particularmente esbelta en una estructura no arriostrada pueda tener desplazamientos sustanciales a media altura aún si está adecuadamente arriostrada contra desplazamientos laterales en los extremos por otras columnas en el piso. Dicha columna debe ser verificada usando el artículo 6.6.4.6.4.
>
> El término 0,75 en el denominador de la ecuación (6.6.4.6.2b) es un factor de reducción de la rigidez φ_K, tal como se indica en el artículo C 6.6.4.5.2.
>
> En el cálculo de (EI)_{eff}, β_{ds} será normalmente cero para una estructura no arriostrada, debido a que las cargas laterales son generalmente de corta duración. Las deformaciones por desplazamiento lateral, debidas a cargas de corto plazo como viento o sismo, son una función de la rigidez de corto plazo de las columnas después de un período de carga gravitatoria sostenida.
>
> Para este caso, la definición de β_{ds} en el artículo 6.6.3.1.1 da un valor β_{ds} = 0. En el caso inusual de una estructura con desplazamiento lateral donde las cargas laterales son sostenidas, β_{ds} no será igual a cero. Esto podría ocurrir si una construcción en un terreno inclinado es sometida a presiones de tierra en un lado, pero no en el otro.

**6.6.4.6.3.** Los elementos a flexión deben diseñarse para los momentos totales amplificados de los extremos de las columnas en el nudo.

> **Comentario C 6.6.4.6.3.** La resistencia de una estructura con desplazamiento lateral está regida por la estabilidad de las columnas y por el grado de restricción en sus extremos aportado por las vigas de la estructura. Si se forma una articulación plástica en la viga de restricción, la estructura se aproxima a un mecanismo de falla y su capacidad de carga axial se ve drásticamente reducida. Este artículo presenta los medios para que el proyectista verifique que los elementos de restricción a flexión tengan la capacidad de resistir los momentos amplificados de la columna en el nudo.

**6.6.4.6.4.** Los efectos de segundo orden se deben considerar en toda la longitud de la columna en los pórticos no arriostrados. Se permite calcular estos efectos usando el artículo 6.6.4.5, donde C_m se calcula utilizando M_1 y M_2 del artículo 6.6.4.6.1.

> **Comentario C 6.6.4.6.4.** En un elemento a compresión, tales como una columna, muro o arriostramiento, el momento máximo puede ocurrir lejos de sus extremos. A pesar de que los programas de computadora para análisis de segundo orden pueden ser utilizados para evaluar la amplificación de los momentos en los extremos, la amplificación en la parte central puede no ser tenida en cuenta a menos que el elemento se subdivida a lo largo de su longitud. La amplificación puede ser evaluada usando el procedimiento descrito en el artículo 6.6.4.5.

### 6.6.5. Redistribución de momentos en elementos continuos a flexión

> **Comentario C 6.6.5.** Redistribución de momentos en elementos continuos a flexión. La redistribución de momentos depende de una adecuada ductilidad en las zonas de articulación plástica. Estas zonas de articulación plástica se desarrollan en secciones de momento máximo positivo o negativo y causan un cambio en el diagrama de momentos elásticos. El resultado habitual es una reducción en los valores de los momentos máximos negativos en las zonas de los apoyos y un incremento en los valores de los momentos positivos entre apoyos con respecto a los calculados por medio del análisis elástico. Sin embargo, como los momentos negativos se determinan usualmente para una distribución de carga y los momentos positivos para otra (ver artículo 6.4.3 para una excepción bajo ciertas condiciones carga), en ocasiones, puede obtenerse economía en las armaduras mediante la reducción de los momentos máximos elásticos positivos y el incremento de los momentos negativos, angostando así la envolvente de momentos máximos negativos y positivos en cualquier sección del tramo (Bondy, 2003). Las articulaciones plásticas permiten la utilización de la capacidad total de más secciones de un elemento a flexión al nivel de carga última.
>
> La redistribución de momentos permitida por el Reglamento se muestra en la Figura C 6.6.5. Utilizando valores conservadores para el límite de las deformaciones unitarias en el hormigón y longitudes de articulación plástica obtenidas de numerosos ensayos, se analizaron elementos sometidos a flexión con pequeña capacidad de rotación, para estudiar la redistribución de momentos, hasta un 20 %, dependiendo de la cuantía de la armadura. Como se muestra allí, los porcentajes de redistribución de momentos permitidos son conservadores con respecto a los porcentajes calculados tanto para f_y = 420 MPa como 550 MPa. Los estudios realizados por Cohn (1965) y Mattock (1959) respaldan esta conclusión e indican que la fisuración y la flecha de vigas diseñadas utilizando redistribución de momentos no son mucho mayores, bajo cargas de servicio, que las de vigas diseñadas utilizando momentos provenientes directamente de la teoría elástica. Además, estos estudios indican que queda disponible una adecuada capacidad de rotación para la redistribución de momentos permitida por el Reglamento si los elementos satisfacen los requisitos del artículo 6.6.5.1.
>
> Los requisitos para la redistribución de momentos se aplican igualmente a los elementos pretensados (Mast, 1992).
>
> Las deformaciones elásticas causadas por un cordón no concordante cambian la cantidad de rotación inelástica requerida para obtener una cantidad dada de redistribución de momentos. Por lo contrario, para una viga con una capacidad rotacional inelástica dada, la cantidad en que puede variar el momento en el apoyo cambia por una cantidad igual al momento secundario en el apoyo debido al pretensado. En consecuencia, el Reglamento requiere que los momentos secundarios causados por las reacciones generadas por las fuerzas de pretensado sean incluidos al determinar los momentos de diseño.
>
> La redistribución de momentos, permitida en el artículo 6.6.5, no debe usarse donde se utilicen momentos flexores aproximados como los obtenidos por medio del método simplificado del artículo 6.5.
>
> La redistribución de momentos tampoco es apropiada en sistemas de losa en dos direcciones que se analicen usando los requisitos de carga dados en el artículo 6.4.3.3. Estas cargas utilizan solo el 75 % de la sobrecarga total mayorada, lo cual está basado en consideraciones de redistribución de momentos.
>
> **Figura C 6.6.5. Redistribución permitida de momentos según la capacidad mínima de rotación.**
>
> ![](../figuras/fig-C6.6.5.jpg)
>
> *Descripción de la figura:* gráfico del porcentaje de variación del momento (eje vertical, 0 a 25 %) en función de la deformación unitaria neta $\varepsilon_t$ (eje horizontal, 0 a 0,025), para $\ell/d = 23$ y $b/d = 1/5$. Dos curvas muestran el porcentaje calculado disponible para $f_y = 420$ MPa y $f_y = 550$ MPa. La redistribución admisible según 6.6.5.3 (línea verde) parte de 7,5 % en la deformación unitaria neta mínima admisible $\varepsilon_t = 0{,}0075$ (línea vertical a trazos), crece linealmente hasta 20 % en $\varepsilon_t \approx 0{,}020$ y se mantiene constante en 20 % a partir de allí ($1000\,\varepsilon_t$ %, máximo 20 %).

**6.6.5.1.** Excepto cuando se empleen valores aproximados de los momentos, de acuerdo con el artículo 6.5, cuando los momentos se han calculado utilizando el artículo 6.8 o bien cuando los momentos en losas en dos direcciones se han calculado utilizando la disposición de cargas especificada en el artículo 6.4.3.3, siempre y cuando se cumplan (a) y (b) se permite disminuir los momentos calculados por medio de la teoría elástica en las secciones de

máximo momento negativo o máximo momento positivo para cualquier distribución de carga:

(a) Los elementos a flexión son continuos.

(b) ε_t ≥ 0,0075 en la sección donde se reduce el momento.

**6.6.5.2.** En elementos pretensados, los momentos incluyen aquellos debidos a las cargas mayoradas y los debidos a las reacciones inducidas por el pretensado.

**6.6.5.3.** En la sección donde el momento se reduce, la redistribución no debe exceder al menor entre 1000ε_t % y 20 %.

**6.6.5.4.** El momento reducido debe usarse para calcular los momentos redistribuidos en todas las otras secciones dentro del vano. El equilibrio estático se debe mantener después de la redistribución de los momentos para cada disposición de las cargas.

**6.6.5.5.** Los cortes y las reacciones en los apoyos deben calcularse según el equilibrio estático considerando los momentos redistribuidos para cada disposición de carga.

## 6.7. Análisis lineal elástico de segundo orden

### 6.7.1. Generalidades

> **Comentario C 6.7.1.** Generalidades. Los análisis lineales elásticos de segundo orden consideran la geometría deformada de la estructura en las ecuaciones de equilibrio para determinar los efectos PΔ. Se supone que la estructura se mantiene elástica, pero se consideran los efectos de la fisuración y fluencia lenta usando una rigidez efectiva EI. Por lo contrario, el análisis lineal elástico de primer orden satisface las ecuaciones de equilibrio usando la geometría original no deformada de la estructura y calcula los efectos PΔ amplificando los momentos en los extremos de la columna causados por el desplazamiento lateral usando la ecuación (6.6.4.6.2a) o la ecuación (6.6.4.6.2b).

**6.7.1.1.** Un análisis lineal elástico de segundo orden debe tener en cuenta la influencia de las cargas axiales, la presencia de regiones fisuradas a lo largo del elemento y los efectos de duración de las cargas. Estas consideraciones se satisfacen usando las propiedades de la sección transversal definidas en el artículo 6.7.2.

> **Comentario C 6.7.1.1.** Las rigideces EI usadas en un análisis elástico para el cálculo por resistencia deberían representar las rigideces de los elementos inmediatamente antes de la falla. Esto es particularmente cierto para un análisis de segundo orden, el cual debería predecir los desplazamientos laterales para cargas que se están acercando a la carga última. Los valores de EI no deberían estar basados únicamente en la relación momentocurvatura para la sección más cargada a lo largo del elemento. Por el contrario, deberían corresponder a la relación momento rotación en el extremo para el elemento completo.
>
> Para tener en cuenta la variabilidad de las propiedades reales del elemento en el análisis, las propiedades del elemento usadas en el análisis deberían multiplicarse por un factor de reducción de rigidez φ_K menor que la unidad. Las propiedades de la sección definidas en el artículo 6.7.2 ya incluyen este factor de reducción de rigidez. El factor de reducción de rigidez, φ_K, puede tomarse como 0,875. Debe hacerse notar que la rigidez global se reduce aún más debido a que el módulo de elasticidad, E_c, está basado en la resistencia especificada a compresión del hormigón, mientras que los desplazamientos laterales son función de la resistencia promedio a la compresión del hormigón, la cual, por lo general, es más alta.

**6.7.1.2.** Se deben considerar los efectos de esbeltez a lo largo de la longitud de la columna. Se permite calcular estos efectos usando el artículo 6.6.4.5.

> **Comentario C 6.7.1.2.** En un elemento a compresión, el momento máximo puede ocurrir alejado de sus extremos. En los programas de computadora de análisis de segundo orden, las columnas se pueden subdividir usando nodos a lo largo de su longitud con el fin de evaluar los efectos de esbeltez en la zona entre los extremos. Cuando la columna no se subdivide a lo largo de su longitud, los efectos de esbeltez pueden evaluarse utilizando el amplificador de momentos para el caso sin desplazamiento lateral especificado en el artículo 6.6.4.5 utilizando los momentos en los extremos del elemento provenientes de un análisis de segundo orden como datos de entrada. El análisis de segundo orden considera dentro del procedimiento el desplazamiento relativo de los extremos del elemento.

**6.7.1.3.** Las dimensiones de la sección transversal de cada elemento, utilizadas en el análisis para calcular los efectos de esbeltez, no deben diferir en más del 10 % de las dimensiones indicadas en los documentos de construcción; de lo contrario se debe repetir el análisis.

**6.7.1.4.** Se permite la redistribución de los momentos calculados por medio del análisis elástico de segundo orden de acuerdo con el artículo 6.6.5.

### 6.7.2. Propiedades de la sección

#### 6.7.2.1. Análisis para carga mayorada

Se permite usar las propiedades de la sección calculadas según el artículo 6.6.3.1.

#### 6.7.2.2. Análisis para cargas de servicio

**6.7.2.2.1.** Las flechas inmediatas y dependientes del tiempo, provenientes de las cargas gravitacionales deben calcularse de acuerdo con el artículo 24.2.

**6.7.2.2.2.** De manera alternativa, se permite calcular los desplazamientos inmediatos usando un momento de inercia de 1,4 veces I definido en el artículo 6.6.3.1 o bien usando un análisis más detallado, pero el valor no debe exceder I_u.

> **Comentario C 6.7.2.2.2.** Ver artículo C 6.6.3.2.2.

## 6.8. Análisis inelástico

### 6.8.1. Generalidades

**6.8.1.1.** El análisis inelástico debe considerar la no linealidad del material. Un análisis inelástico de primer orden debe cumplir equilibrio en la

configuración no deformada. Un análisis inelástico de segundo orden debe cumplir equilibrio en la configuración deformada.

> **Comentario C 6.8.1.1.** La no linealidad de los materiales puede ser afectada por múltiples factores incluyendo la duración de las cargas, contracción y fluencia lenta.

**6.8.1.2.** El procedimiento de análisis inelástico debe demostrar que lleva al cálculo de la resistencia y las deformaciones que esté sustancialmente de acuerdo con los resultados de los ensayos físicos de componentes, ensamblajes, o sistemas estructurales de hormigón armado que muestren mecanismos de respuesta congruentes con los que se esperan en la estructura que se está diseñando.

> **Comentario C 6.8.1.2.** Una concordancia sustancial debería ser demostrada en puntos característicos de la respuesta reportada. Los puntos característicos que se seleccionen dependen del propósito del análisis, las cargas aplicadas, y la respuesta exhibida por el ensamblaje de componentes o el sistema estructural. Para análisis no lineales que sirvan de soporte al diseño bajo cargas de servicio, los puntos característicos representarán cargas y deformaciones menores a aquellas que correspondan a fluencia del acero. Para análisis no lineales que sirvan de soporte para diseño o evaluación de la respuesta bajo cargas al nivel de diseño, los puntos característicos representarán cargas y deformaciones menores que las que correspondan a fluencia del acero y también puntos que correspondan a fluencia del acero y al inicio de la pérdida de resistencia. No hay necesidad de representar la pérdida de resistencia si las cargas de proyecto no extienden la respuesta dentro del intervalo de pérdida de resistencia. Típicamente, los análisis inelásticos de apoyo al diseño deberían emplear las resistencias especificadas de los materiales y valores medios de otras propiedades de los materiales y rigideces de los componentes. El análisis no lineal, para verificar el diseño de estructuras de hormigón sismorresistentes, debe ser de acuerdo con lo especificado en INPRES-CIRSOC 103 - Parte II - 2026.

**6.8.1.3.** A menos que de acuerdo con el artículo 6.2.5 se permita despreciar los efectos de esbeltez, un análisis inelástico debe cumplir equilibrio en la configuración deformada. Se permite calcular los efectos de la esbeltez a lo largo de la longitud de la columna usando el artículo 6.6.4.5.

> **Comentario C 6.8.1.3.** Ver artículo C 6.7.1.2.

**6.8.1.4.** Las dimensiones de la sección transversal de cada elemento, utilizadas en el análisis para calcular los efectos de esbeltez, no deben diferir en más del 10 % de las dimensiones indicadas en los documentos de construcción; de lo contrario se debe repetir el análisis.

**6.8.1.5.** No se permite la redistribución de los momentos calculados por medio de un análisis inelástico.

> **Comentario C 6.8.1.5.** El artículo 6.6.5 permite la redistribución de momentos calculados utilizando análisis elástico para tener en cuenta la respuesta inelástica del sistema. Los momentos calculados por medio de análisis inelástico tienen en cuenta de forma explícita la respuesta inelástica, y por lo tanto no es apropiado realizar una redistribución de momentos adicional.

## 6.9. Aceptación de análisis utilizando elementos finitos

**6.9.1.** Se permite utilizar un análisis con elementos finitos para determinar el efecto de las cargas.

> **Comentario C 6.9.1.** Este artículo se introdujo para reconocer explícitamente una metodología de análisis ampliamente utilizada.

**6.9.2.** El modelo de elementos finitos debe ser apropiado para el propósito que se utilice.

> **Comentario C 6.9.2.** El profesional habilitado debería asegurar que el procedimiento de análisis utilizado sea apropiado para el problema particular de interés. Esto incluye la selección del programa de computadora, los tipos de elementos, el mallado del modelo y otras hipótesis del análisis.
>
> Existen diversos programas de computadora para análisis por el método de elementos finitos, incluyendo los que realizan análisis estáticos, dinámicos, elásticos e inelásticos.
>
> Los tipos de elementos utilizados deberían ser capaces de determinar la respuesta requerida. Los modelos de elementos finitos pueden incluir: elementos tipo vigacolumna para modelar elementos de pórticos, como pueden ser las vigas y columnas; complementados con elementos de tensiones en el plano; elementos de placa; elementos de cáscaras o elementos tipo ladrillo, o ambos, que pueden ser utilizados para modelar losas de entrepiso, plateas de fundación, diafragmas, tabiques y conexiones. El tamaño de la red del modelo seleccionado debería ser suficiente para determinar el comportamiento de la estructura con el nivel de detalle apropiado. Se permite el uso de cualquier conjunto de hipótesis razonables para describir la rigidez de los elementos.

**6.9.3.** Para análisis inelástico se debe realizar un análisis independiente para cada combinación de mayoración de carga.

> **Comentario C 6.9.3.** En un análisis inelástico utilizando elementos finitos, el principio de superposición lineal no es válido. Para determinar la respuesta inelástica última del elemento, por ejemplo, no es correcto determinar los efectos de las cargas de servicio y posteriormente combinar linealmente los resultados utilizando factores de carga. Debería realizarse un análisis inelástico independiente para cada combinación de cargas mayoradas.

**6.9.4.** El profesional habilitado debe confirmar que los resultados son apropiados para el propósito del análisis.

**6.9.5.** Las dimensiones de la sección transversal de cada elemento, utilizadas en el análisis, no deben diferir en más del 10 % de las dimensiones indicadas en los documentos de construcción; de lo contrario se debe repetir el análisis.

**6.9.6.** No se permite utilizar redistribución de momentos calculados por medio de un análisis inelástico.
