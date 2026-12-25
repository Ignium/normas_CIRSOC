# Capítulo 8. Losas en dos direcciones

*Reglamento CIRSOC 201-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 161–188.*

## 8.1. Alcance

> **Comentario C 8.1.** Alcance. Los métodos de cálculo que se presentan en este capítulo se basan en el análisis de los resultados de una serie amplia de ensayos (Burns and Hemakom, 1977; Gamble et al., 1969; Gerber and Burns, 1971; Guralnick and LaFraugh, 1963; Hatcher et al., 1965, 1969; Hawkins, 1981; Jirsa et al., 1966; PTI DC20.8; Smith and Burns, 1974; Scordelis et al., 1959; Vanderbilt et al., 1969; Xanthakis and Sozen, 1963) y en el historial, bien establecido, del comportamiento de diferentes sistemas de losas. Los principios fundamentales de proyecto aplican a todo sistema estructural plano sometido a cargas transversales. Varias de las reglas específicas de proyecto, así como los precedentes históricos, limitan los tipos de estructuras a los cuales se aplica este capítulo. Los sistemas de losas que se pueden proyectar de acuerdo con este capítulo incluyen losas planas (placas planas con ábacos), placas planas, losas con vigas armadas en dos direcciones y losas nervuradas.
>
> Se excluyen las losas sobre el terreno que no transmiten cargas verticales provenientes de otras partes de la estructura al suelo.
>
> Para losas con vigas, los procedimientos explícitos de cálculo descritos en este capítulo aplican sólo cuando las vigas se encuentran en los bordes del panel y cuando las vigas están apoyadas sobre columnas u otros apoyos, esencialmente rígidos verticalmente, colocados en las esquinas del panel. Las losas en dos direcciones con vigas en una dirección, en donde tanto losa y vigas están soportadas por vigas principales en la otra dirección, se pueden calcular de acuerdo con los requisitos generales de este capítulo. Dichos cálculos se deberían basar en análisis compatibles con la posición deformada de las vigas y vigas principales de apoyo.
>
> En las losas que se apoyan sobre tabiques, los procedimientos explícitos de diseño de este capítulo consideran al tabique como una viga infinitamente rígida. Por lo tanto, cada tabique debería soportar la longitud total de un borde del panel (ver artículo 8.4.1.7). Los tabiques con una longitud menor a la longitud total del panel pueden tratarse como columnas.

**8.1.1.** Los requisitos de este capítulo se deben aplicar al proyecto de sistemas de losas no pretensadas y pretensadas armadas para flexión en dos direcciones, con o sin vigas entre los apoyos, incluyendo las descritas en (a) hasta (d):

(a) Losas macizas.

(b) Losas no compuestas construidas sobre “steel decks”.

(c) Losas compuestas con elementos de hormigón construidos en etapas diferentes pero conectadas de manera que todos los elementos resistan las fuerzas como una unidad.

(d) Sistemas de viguetas en dos direcciones de acuerdo con el artículo 8.8.

## 8.2. Generalidades

**8.2.1.** Un sistema de losa se puede calcular mediante cualquier procedimiento que cumpla con las condiciones de equilibrio y compatibilidad geométrica, siempre que la resistencia de cálculo en cada sección sea al menos igual a la resistencia requerida, y que se cumplan todos los requisitos del comportamiento en servicio. Se permite el método de cálculo directo o el método del pórtico equivalente.

> **Comentario C 8.2.1.** Esta sección permite el cálculo de solicitaciones basado directamente en los principios fundamentales de la mecánica estructural, siempre que se pueda demostrar de manera explícita que se satisfacen todos los criterios de resistencia y de comportamiento en servicio. El cálculo de la losa se puede lograr mediante el uso combinado de soluciones clásicas basadas en un medio continuo linealmente elástico, soluciones numéricas basadas en elementos discretos o análisis de líneas de fluencia, incluyendo en todos los casos la evaluación de las condiciones de tensión alrededor de los apoyos en relación con corte, torsión y flexión, así como los efectos de rigidez reducida de los elementos debida a la fisuración y la geometría de los apoyos. El cálculo de un sistema de losa implica algo más que su análisis, y cualquier variación en las dimensiones físicas de la losa con respecto a la práctica común debería ser justificada con base en el conocimiento de las cargas esperadas y en la confiabilidad de las tensiones y deformaciones calculadas para la estructura.
>
> El método de cálculo directo y el método de pórtico equivalente están limitados en su aplicación a pórticos ortogonales sometidos solo a cargas gravitacionales.

**8.2.2.** Se deben considerar en el cálculo los efectos de las cargas concentradas, de las aberturas de la losa y los vacíos de la losa.

> **Comentario C 8.2.2.** Ver artículo C 7.2.1.

**8.2.3.** Las losas pretensadas con una tensión efectiva promedio a compresión menor a 0,9 MPa deben calcularse como losas no pretensadas.

**8.2.4.** Los ábacos, en losas no pretensadas, usados para reducir el espesor mínimo requerido de acuerdo con el artículo 8.3.1.1 ó la cantidad de armadura para momento negativo sobre un apoyo, de acuerdo con el artículo 8.5.2.2, deben cumplir con (a) y (b):

(a) El ábaco debe proyectarse bajo la losa al menos una cuarta parte del espesor de la losa adyacente.

(b) El ábaco debe extenderse en cada dirección desde la línea central de apoyo por una distancia no menor a un sexto de la longitud del vano medida centro a centro de los apoyos en esa dirección.

> **Comentario C 8.2.4.** y C 8.2.5. Las dimensiones del ábaco especificadas en el artículo 8.2.4 son necesarias cuando se utiliza para reducir la cantidad de armadura de momento negativo de acuerdo con el artículo 8.5.2.2 o para satisfacer el espesor mínimo de la losa permitido en el artículo 8.3.1.1. Si las dimensiones son menores a las especificadas en el artículo 8.2.4, se puede usar la proyección como cabezales de corte para aumentar la resistencia al corte de la losa. Para losas con cambios de espesor, es necesario verificar la resistencia al corte en varias secciones (ver artículo 22.6.4.1(b)).

**8.2.5.** Cuando se use un cabezal de corte para aumentar la sección crítica para corte en un nudo losa-columna, el cabezal de corte debe proyectarse hacia abajo de la superficie inferior de la losa y extenderse una distancia horizontal medida desde la cara de la columna que sea al menos igual al espesor de la proyección bajo la superficie inferior de la losa.

### 8.2.6. Materiales

**8.2.6.1.** Las propiedades de diseño para el hormigón deben seleccionarse de acuerdo con el Capítulo 19.

**8.2.6.2.** Las propiedades de diseño para el acero de la armadura deben seleccionarse de acuerdo con el Capítulo 20.

**8.2.6.3.** Los materiales, dimensionamiento y detallado de insertos embebidos en el hormigón deben cumplir con 20.6.

### 8.2.7. Conexiones a otros elementos

> **Comentario C 8.2.7.** Conexiones a otros elementos. La seguridad de un sistema de losa requiere que se tenga en cuenta la transmisión de la carga desde la losa a las columnas por flexión, torsión y corte.

**8.2.7.1.** Las conexiones viga-columna y losa-columna deben cumplir con los requisitos del Capítulo 15.

## 8.3. Límites de diseño

### 8.3.1. Espesor mínimo de la losa

> **Comentario C 8.3.1.** Espesor mínimo de la losa. Los espesores mínimos de losa de los artículos 8.3.1.1 y 8.3.1.2 son independientes de la carga y del módulo de elasticidad del hormigón, los cuales tienen una influencia importante en las flechas. Estos espesores mínimos no son aplicables a losas con cargas de larga duración inusualmente altas o construidas con hormigón que tenga un módulo de elasticidad significativamente menor que el de hormigón común de peso normal. En estas situaciones se deben calcular las flechas.

**8.3.1.1.** Para las losas no pretensadas sin vigas interiores que se extiendan entre los apoyos en todos los lados y que tengan una relación entre los lados no mayor de 2, el espesor total de la losa h no debe ser menor que los valores dados en la Tabla 8.3.1.1 y no debe ser menor al valor dado en (a) o (b), a menos que se cumplan los límites de flechas calculadas según el artículo 8.3.2.

(a) Losas sin ábacos como se definen en el artículo 8.2.4. ................................. 120 mm

(b) Losas con ábacos como se definen en el artículo 8.2.4. ................................. 100 mm

**Tabla 8.3.1.1. Espesor mínimo de losas no pretensadas en dos direcciones sin vigas interiores (mm)** ⁽¹⁾

| $f_y$, MPa ⁽²⁾ | Sin ábacos ⁽³⁾ – Paneles exteriores sin vigas de borde | Sin ábacos – Paneles exteriores con vigas de borde ⁽⁴⁾ | Sin ábacos – Paneles interiores | Con ábacos ⁽³⁾ – Paneles exteriores sin vigas de borde | Con ábacos – Paneles exteriores con vigas de borde ⁽⁴⁾ | Con ábacos – Paneles interiores |
|---|---|---|---|---|---|---|
| 280 | $\ell_n/33$ | $\ell_n/36$ | $\ell_n/36$ | $\ell_n/36$ | $\ell_n/40$ | $\ell_n/40$ |
| 420 | $\ell_n/30$ | $\ell_n/33$ | $\ell_n/33$ | $\ell_n/33$ | $\ell_n/36$ | $\ell_n/36$ |
| 550 | $\ell_n/27$ | $\ell_n/30$ | $\ell_n/30$ | $\ell_n/30$ | $\ell_n/33$ | $\ell_n/33$ |

⁽¹⁾ $\ell_n$ es la luz libre en la dirección larga, medida entre caras de los apoyos (mm).
⁽²⁾ Para $f_y$ con valores intermedios a los dados en la tabla, el espesor mínimo debe obtenerse por interpolación lineal. A los fines de este Reglamento sólo se deberán utilizar valores de $f_y$ iguales a 220 MPa, 420 MPa y 500 MPa respectivamente. El valor correspondiente a $f_y$ = 500 MPa se deberá obtener por interpolación lineal y el valor correspondiente a $f_y$ = 220 MPa por extrapolación.
⁽³⁾ Ábaco, como se define en el artículo 8.2.4.
⁽⁴⁾ Losas con vigas entre columnas a lo largo de los bordes exteriores. Los paneles exteriores se deben considerar como sin vigas de borde si $\alpha_f$ es menor que 0,8.

> **Comentario C 8.3.1.1.** Los espesores mínimos dados en la Tabla 8.3.1.1 corresponden a aquellos que se han desarrollado a través de los años. El uso de armadura longitudinal con f_y > 550 MPa puede conducir a mayores flechas a largo plazo que en los casos con f_y < 550 MPa a menos que las tensiones de servicio asociadas calculadas para secciones fisuradas sean menores que 280 MPa. Debería realizarse un cálculo cuidadoso de las flechas.

**8.3.1.2.** Para losas no pretensadas con vigas entre apoyos en todos los lados, el espesor total de la losa h debe cumplir con los límites dados en la Tabla 8.3.1.2 a menos que la flecha calculada cumpla con los límites dados en el artículo 8.3.2.

**Tabla 8.3.1.2. Espesor mínimo de las losas no pretensadas de dos direcciones con vigas entre los apoyos en todos los lados**

| $\alpha_{fm}$ ⁽¹⁾ | Espesor mínimo, $h$, mm | |
|---|---|---|
| $\alpha_{fm} \le 0{,}2$ | Se aplica 8.3.1.1. | (a) |
| $0{,}2 < \alpha_{fm} \le 2{,}0$ | Mayor de: $h = \dfrac{\ell_n\left(0{,}8 + \dfrac{f_y}{1400}\right)}{36 + 5\beta(\alpha_{fm} - 0{,}2)}$ | (b) ⁽²⁾⁽³⁾ |
| | y 120 | (c) |
| $\alpha_{fm} > 2{,}0$ | Mayor de: $h = \dfrac{\ell_n\left(0{,}8 + \dfrac{f_y}{1400}\right)}{36 + 9\beta}$ | (d) |
| | y 90 | (e) |

⁽¹⁾ α_{fm} es el valor promedio de α_f para todas las vigas en el borde de un panel. ⁽²⁾ ℓ_n corresponde a la luz libre en la dirección larga, medida cara a cara de las vigas (mm). ⁽³⁾ El término β es la relación de la luz libre en la dirección larga a la luz libre en la dirección corta de la losa.

> **Comentario C 8.3.1.2.** Para paneles que tengan una relación entre la luz larga y la luz corta mayor que 2, el uso de las ecuaciones (b) y (d) de la Tabla 8.3.1.2, que indican el espesor mínimo como una fracción de la luz larga, pueden conducir a resultados no razonables. Para dichos paneles deberían usarse las reglas para losas en una dirección del artículo 7.3.1.

**8.3.1.2.1.** En bordes discontinuos de losas que cumplen con el artículo 8.3.1.2, debe disponerse una viga de borde con un α_f ≥ 0,80, o bien se debe aumentar el espesor mínimo requerido por (b) o (d) de la Tabla 8.3.1.2, por lo menos un 10 % en el panel que tenga un borde discontinuo.

**8.3.1.3.** El espesor de una capa de terminación de hormigón puede incluirse en h siempre que se construya monolíticamente con la losa, o cuando dicha capa se proyecte para que actúe como un elemento compuesto de acuerdo con el artículo 16.4.

> **Comentario C 8.3.1.3.** El Reglamento no especifica un espesor adicional para superficies de desgaste sometidas a condiciones poco usuales de desgaste. Se deja a discreción del profesional habilitado aumentar el espesor para condiciones poco usuales.

**8.3.1.4.** Si se emplean estribos de una o varias ramas como armadura de corte, la losa debe tener el espesor suficiente para satisfacer los requisitos para d dados en el artículo 22.6.7.1.

### 8.3.2. Límites para la flecha según cálculo

**8.3.2.1.** Las flechas inmediatas y a largo plazo deben calcularse de acuerdo con el artículo 24.2 y no deben exceder los límites establecidos en el artículo 24.2.2 para las losas en dos direcciones definidas en (a) hasta (c):

(a) Losas no pretensadas que no cumplen con el artículo 8.3.1.

(b) Losas no pretensadas sin vigas interiores entre apoyos en todos los lados y que tienen una relación entre los lados corto y lado largo mayor de 2,0.

(c) Losas pretensadas.

> **Comentario C 8.3.2.1.** En losas planas pretensadas continuas con dos o más vanos en cada dirección, la relación luz-espesor generalmente no debería exceder 42 para entrepisos y 48 para cubiertas. Estos límites pueden incrementarse a 48 y 52, respectivamente, cuando los cálculos indican que la flecha tanto a corto como a largo plazo, la contraflecha, así como la frecuencia natural de vibración y su amplitud, no sean objetables.
>
> La flecha a corto y a largo plazo y la contraflecha deberían calcularse y verificarse con los requisitos de comportamiento en servicio de la estructura.

**8.3.2.2.** Para las losas de hormigón compuestas no pretensadas que cumplan con el artículo 8.3.1.1 ó 8.3.1.2, no es necesario calcular la flecha que ocurre después de que el elemento se vuelve compuesto. Las flechas que ocurren antes de que el elemento se vuelva compuesto se deben investigar, a menos que el espesor antes de la acción compuesta también cumpla con el artículo 8.3.1.1 ó 8.3.1.2.

> **Comentario C 8.3.2.2.** Si cualquier parte de un elemento compuesto es pretensado, o si el elemento se pretensa después de que se han construido los componentes, las disposiciones del artículo 8.3.2.1 aplican y deben calcularse las flechas. Para elementos compuestos no pretensados las flechas deben calcularse y compararse con los valores exigidos por la Tabla 24.2.2, sólo cuando la altura del elemento o de la parte prefabricada del elemento sea menor que la altura mínima dada en la Tabla 8.3.1.1. En construcción sin apuntalar, la altura correspondiente depende de si la flecha se considera antes o después de lograr una acción compuesta efectiva.

### 8.3.3. Límite de la deformación específica de la armadura en losas no pretensadas

**8.3.3.1.** Las losas no pretensadas deben ser controladas por tracción de acuerdo con la Tabla 21.2.2.

> **Comentario C 8.3.3.1.** Los fundamentos para el límite de la deformación unitaria de losas en dos direcciones son los mismos que para vigas. En el artículo C 9.3.3 se presenta información adicional.

### 8.3.4. Límites de las tensiones en losas pretensadas

**8.3.4.1.** Las losas pretensadas deben diseñarse como Clase U con f_t ≤ 0,50√f'_c. Las tensiones en losas pretensadas inmediatamente después de la transferencia del pretensado y bajo las cargas de servicio no deben exceder las tensiones permitidas en los artículos 24.5.3 y 24.5.4, respectivamente.

## 8.4. Resistencia requerida

### 8.4.1. Generalidades

**8.4.1.1.** La resistencia requerida se debe calcular de acuerdo con las combinaciones de mayoración de cargas definidas en el Capítulo 5.

**8.4.1.2.** La resistencia requerida se debe calcular de acuerdo con los procedimientos de análisis definidos en el Capítulo 6.

> **Comentario C 8.4.1.2.** Para determinar los momentos en servicio, momentos mayorados, así como los cortes en sistemas de losas pretensadas se requiere el empleo de un análisis numérico y no de enfoques simplificados tales como el método de diseño directo. El método de análisis del pórtico equivalente es un método numérico que ha demostrado en ensayos de modelos estructurales de gran escala predecir satisfactoriamente los momentos y cortes mayorados en sistemas de losas pretensadas (Smith and Burns 1974; Burns and Hemakom 1977; Hawkins 1981; PTI DC20.8; Gerber and Burns 1971; Scordelis et al. 1959). Las investigaciones referidas también demuestran que un análisis que emplea secciones prismáticas u otras aproximaciones a la rigidez puede producir resultados erróneos e inseguros. Se permite la redistribución de momentos para losas pretensadas de acuerdo con el artículo 6.6.5. El documento PTI DC20.8 da guías para el diseño de sistemas de losas de hormigón pretensadas.

**8.4.1.3.** En losas pretensadas, los efectos de las reacciones inducidas por el pretensado deben tenerse en cuenta de acuerdo con el artículo 5.3.11.

**8.4.1.4.** En un sistema de losa apoyado sobre columnas o tabiques, las dimensiones c_1, c_2 y ℓ_n deben basarse en un área de apoyo efectiva. El área de apoyo efectiva está definida por la intersección de la superficie inferior de la losa, o del ábaco o cabezal de corte si lo hubiera, con el mayor cono circular recto, pirámide recta, o volumen en forma de cuña, cuyas superficies estén localizadas dentro de la columna y el capitel o cartela, y que estén orientadas a un ángulo no mayor de 45° con respecto al eje de la columna.

**8.4.1.5.** Una faja de columna es una faja de diseño con un ancho a cada lado del eje de la columna igual a 0,25ℓ_2 ó 0,25ℓ_1, el que sea menor. Las fajas de columna deben incluir las vigas dentro de la faja, si las hay.

**8.4.1.6.** Una faja central es una faja de diseño limitada por dos fajas de columna.

**8.4.1.7.** Un panel de losa está circunscrito por los ejes de las columnas, vigas o tabiques que existan en sus bordes.

> **Comentario C 8.4.1.7.** Un panel de losa incluye todos los elementos a flexión comprendidos entre los ejes de las columnas. Por lo tanto, la faja de columnas incluye las vigas, si las hay.

**8.4.1.8.** Para construcción monolítica o totalmente compuesta que soporte losas en dos direcciones, una viga incluye la parte de la losa que está situada a cada lado de la viga, por una distancia igual a la proyección de la viga hacia arriba o hacia abajo de la losa, la que sea mayor, pero no mayor que 4 veces el espesor de la losa.

> **Comentario C 8.4.1.8.** Para sistemas monolíticos o totalmente compuestos, las vigas incluyen partes de losa como si fueran alas. En la Figura C 8.4.1.8 se presentan dos ejemplos de la regla de este artículo.
>
> **Figura C 8.4.1.8. Ejemplos de la parte de losa que debe incluirse con la viga, según el artículo 8.4.1.8.**
>
> ![](../figuras/fig-C8.4.1.8.jpg)
>
> *Descripción de la figura:* (arriba) viga interior: la porción de losa incluida tiene un ancho total $b_w + 2h_b \le b_w + 8h_f$, donde $h_b$ es la proyección de la viga por debajo de la losa y $h_f$ el espesor de la losa. (abajo) viga de borde: la losa incluida se extiende a un solo lado una distancia $h_b \le 4h_f$.

**8.4.1.9.** Se permite combinar los resultados del análisis de cargas gravitacionales con los resultados de un análisis de cargas laterales.

### 8.4.2. Momento mayorado

**8.4.2.1.** Para losas construidas integralmente con sus apoyos, se permite calcular M_u en los apoyos en la cara del apoyo.

#### 8.4.2.2. Momento mayorado resistido por la columna

**8.4.2.2.1.** Si las cargas gravitacionales, de viento, sismo u otras causan transferencia de momento entre la losa y la columna, una fracción de M_{sc}, el momento mayorado de la losa resistido por la columna en un nudo, debe ser transferida por flexión, de acuerdo con los artículos 8.4.2.2.2 hasta 8.4.2.2.5.

> **Comentario C 8.4.2.2.1.** Esta sección es principalmente referente a los sistemas de losas sin vigas.

**8.4.2.2.2.** La fracción del momento mayorado de la losa resistida por una columna, γ_fM_{sc}, se debe considerar transmitida por flexión y γ_f se calcula por medio de:

$$ \gamma_f = \frac{1}{1 + \left(\dfrac{2}{3}\right)\sqrt{\dfrac{b_1}{b_2}}} \tag{8.4.2.2.2} $$

**8.4.2.2.3.** El ancho efectivo de la losa b_{slab} para resistir γ_fM_{sc} debe ser el ancho de la columna o capitel más una distancia a cada lado de acuerdo con la Tabla 8.4.2.2.3.

**Tabla 8.4.2.2.3. Límites dimensionales del ancho efectivo de la losa**

| Condición | Distancia a cada lado de la columna o capitel |
|---|---|
| Sin ábaco o cabezal de corte | Menor de: $1{,}5h$ de la losa; distancia al borde de la losa |
| Con ábaco o cabezal de corte | Menor de: $1{,}5h$ del ábaco o cabezal de corte; distancia al borde del ábaco o cabezal de corte más $1{,}5h$ de la losa |

> **Comentario C 8.4.2.2.3.** A menos que se adopten medidas para resistir los esfuerzos torsionales y de corte, toda la armadura que resista la parte del momento que se transfiere a la columna por flexión debería colocarse dentro de líneas ubicadas a una distancia igual a una y media veces el espesor de la losa o ábaco, 1,5h, a cada lado de la columna.

**8.4.2.2.4.** Para losas no pretensadas, donde se satisfacen las limitaciones de v_{uv} y ε_t de la Tabla 8.4.2.2.4, se permite aumentar γ_f a los valores máximos modificados dados en la Tabla 8.4.2.2.4, donde v_c se calcula de acuerdo con el artículo 22.6.5.

**Tabla 8.4.2.2.4. Valores máximos modificados de $\gamma_f$ para losas de dos direcciones no pretensadas**

| Localización de la columna | Dirección de la luz | $v_{uv}$ | $\varepsilon_t$ (dentro de $b_{slab}$) | $\gamma_f$ máximo modificado |
|---|---|---|---|---|
| Columna de esquina | Cualquier dirección | $\le 0{,}5\phi v_c$ | $\ge \varepsilon_{ty} + 0{,}003$ | 1,0 |
| Columna de borde | Perpendicular al borde | $\le 0{,}75\phi v_c$ | $\ge \varepsilon_{ty} + 0{,}003$ | 1,0 |
| Columna de borde | Paralelo al borde | $\le 0{,}4\phi v_c$ | $\ge \varepsilon_{ty} + 0{,}008$ | $\dfrac{1{,}25}{1 + \left(\frac{2}{3}\right)\sqrt{\frac{b_1}{b_2}}} \le 1{,}0$ |
| Columna interior | Cualquier dirección | $\le 0{,}4\phi v_c$ | $\ge \varepsilon_{ty} + 0{,}008$ | $\dfrac{1{,}25}{1 + \left(\frac{2}{3}\right)\sqrt{\frac{b_1}{b_2}}} \le 1{,}0$ |

> **Comentario C 8.4.2.2.4.** Es posible cierta flexibilidad en la distribución del M_{sc} transferido por corte y flexión, tanto en columnas exteriores como interiores. Las columnas interiores, exteriores y de esquina se refieren a conexiones losa-columna para las cuales el perímetro crítico de columnas rectangulares tiene cuatro, tres y dos lados, respectivamente.
>
> En columnas exteriores, en el caso de M_{sc} alrededor de un eje paralelo al borde, la porción del momento transmitida por excentricidad de corte γ_vM_{sc} puede reducirse, siempre y cuando el corte mayorado en la columna (excluyendo el corte producido por la transferencia de momento) no exceda el 75 % de la resistencia al corte φv_c, como se define en el artículo 22.6.5.1, para columnas de borde o 50 % para columnas de esquina. Los ensayos (Moehle, 1988; ACI 352.1R) indican que no hay una interacción significativa entre el corte y M_{sc} en las columnas exteriores en estos casos. Es evidente que a medida que γ_vM_{sc} decrece, γ_fM_{sc} aumenta.
>
> En las columnas interiores es posible cierta flexibilidad en la distribución entre corte y flexión de M_{sc}, pero con limitaciones más severas que en el caso de columnas exteriores. Para columnas interiores, se permite que M_{sc} transmitido por flexión se incremente hasta en un 25 %, siempre y cuando el corte mayorado (excluyendo el corte producido por el momento transferido) en la columna interior no exceda 40 % de la resistencia al corte φv_c, como se define en el artículo 22.6.5.1.
>
> Cuando el corte mayorado para una conexión losa-columna es grande, el nudo losa-columna no siempre puede anclar toda la armadura colocada en el ancho efectivo. Las modificaciones para conexiones losa-columna interiores, especificadas en este requisito se permiten sólo cuando la armadura requerida para desarrollar γ_fM_{sc} dentro del ancho efectivo tiene una deformación específica neta en tracción ε_t no menor de ε_{ty} + 0,008 donde el valor de ε_{ty} se determina en el artículo 21.2.2. El uso de la ecuación (8.4.2.2.2), sin las modificaciones permitidas en este requisito es indicativo generalmente de condiciones de sobretensión en el nudo. Este requisito pretende mejorar el comportamiento dúctil del nudo losa-columna. Cuando se produce una inversión de momento en las caras opuestas de una columna interior, tanto la armadura superior como la inferior deberían concentrarse dentro del ancho efectivo. Se ha observado que una relación entre la armadura superior y la inferior de aproximadamente 2 es adecuada.
>
> Antes del Reglamento, los límites de la deformación específica de ε_t dados en la Tabla 8.4.2.2.4 eran constantes con valores de 0,004 y 0,010. A partir del Reglamento, para tener en cuenta armadura no tesa con resistencia a la fluencia mayores, estos límites fueron substituidos por las expresiones ε_{ty} + 0,003 y ε_{ty} + 0,008, respectivamente. La primera expresión es la misma que se usaba para el límite en ε_t para la clasificación de elementos controlados por tracción en la Tabla 21.2.2; esta expresión se describe adicionalmente en el artículo C 21.2.2. La segunda expresión presenta un límite para ε_t con resistencia a la fluencia de 420 MPa que es aproximadamente el mismo valor de la antigua constante 0,010.

**8.4.2.2.5.** La armadura sobre la columna debe concentrarse utilizando una separación menor o por medio de armadura adicional para resistir el momento en el ancho efectivo de la losa definido en los artículos 8.4.2.2.2 y 8.4.2.2.3.

**8.4.2.2.6.** La fracción de M_{sc} que no se resiste por flexión debe suponerse que se transmite por excentricidad de corte, de acuerdo con el artículo 8.4.4.2.

### 8.4.3. Corte mayorado en una dirección

**8.4.3.1.** Para losas construidas integralmente con los apoyos, se permite que V_u en el apoyo se calcule en la cara del apoyo.

**8.4.3.2.** Las secciones localizadas entre la cara del apoyo y una sección crítica ubicadas a una distancia d medida desde la cara del apoyo para losas no pretensadas y a una distancia h / 2 medida desde la cara del apoyo en losas pretensadas, pueden diseñarse para el V_u en la sección crítica siempre que se cumplan las condiciones (a) hasta (c):

(a) La reacción en el apoyo en dirección del corte aplicado introduce compresión en las zonas del extremo de la losa.

(b) Las cargas son aplicadas en o cerca de la cara superior de la losa.

(c) No hay carga concentrada alguna aplicada entre la cara del apoyo y la sección crítica.

### 8.4.4. Corte mayorado en dos direcciones

> **Comentario C 8.4.4.** Corte mayorado en dos direcciones. Las tensiones de corte calculadas en la losa alrededor de la columna deben cumplir con los requisitos del artículo 22.6.

#### 8.4.4.1. Sección crítica

**8.4.4.1.1.** Las losas deben ser evaluadas al corte en dos direcciones en la proximidad de columnas, de cargas concentradas y de zonas de reacción en las secciones críticas de acuerdo con el artículo 22.6.4.

**8.4.4.1.2.** Las losas armadas al corte con estribos o pernos con cabeza se deben evaluar al corte en dos direcciones en las secciones críticas de acuerdo con el artículo 22.6.4.2.

#### 8.4.4.2. Tensión de corte mayorada en dos direcciones debida al corte y momento mayorados de la losa resistidos por la columna

**8.4.4.2.1.** Para corte en dos direcciones con momento mayorado de la losa resistido por la columna, la tensión de corte mayorada v_u se debe calcular en las secciones críticas definidas en el artículo 8.4.4.1. La tensión de corte mayorada v_u corresponde a una combinación de v_{uv} y de la tensión de corte producida por γ_vM_{sc}, donde γ_v se define en el artículo 8.4.4.2.2 y M_{sc} se define en el artículo 8.4.2.2.1.

**8.4.4.2.2.** La fracción de M_{sc} transferida por excentricidad de corte, γ_vM_{sc}, debe aplicarse en el centro de gravedad de la sección crítica definida en 8.4.4.1, y:

$$ γ_v = 1 – γ_f \tag{8.4.4.2.2} $$

> **Comentario C 8.4.4.2.2.** Hanson and Hanson (1968) encontraron que cuando el momento se transfiere entre la columna y la losa, el 60 % del momento debería considerarse transmitido por flexión a través del perímetro de la sección crítica definida en el artículo 22.6.4.1, y el 40 % por excentricidad del corte respecto al centro de gravedad de la sección crítica. Para columnas rectangulares, la porción del momento transferido por flexión aumenta a medida que el ancho de la cara de la sección crítica que resiste el momento aumenta, como se indica en la ecuación (8.4.2.2.2).
>
> La mayoría de los datos utilizados por Hanson and Hanson (1968) se obtuvieron de ensayos hechos con columnas cuadradas. Se dispone de poca información para columnas redondas. No obstante, éstas pueden ser aproximadas como columnas cuadradas que tienen la misma área de sección transversal.

**8.4.4.2.3.** La tensión de corte mayorada resultante de γ_vM_{sc} debe suponerse que varía linealmente alrededor del centro de gravedad de la sección crítica definida en el artículo 8.4.4.1.

> **Comentario C 8.4.4.2.3.** La distribución de tensiones se supone tal como se ilustra en la Figura C 8.4.4.2.3 para una columna interior o exterior.
>
> **Figura C 8.4.4.2.3. Distribución supuesta de las tensiones de corte.**
>
> ![](../figuras/fig-C8.4.4.2.3.jpg)
>
> *Descripción de la figura:* para una columna interior (sección crítica de lados $c_1 + d$ y $c_2 + d$) y una columna de borde (lados $c_1 + d/2$ y $c_2 + d$), se muestra la sección crítica ABCD, su eje baricéntrico c–c con distancias $c_{AB}$ y $c_{CD}$, y la distribución lineal de tensiones de corte combinando el corte directo $V$ y el momento transferido $M_{sc}$: tensión $v_{u,AB}$ en la cara AB, $v_{u,CD}$ en la cara CD, y la componente uniforme $v_{uv}$.
>
> El perímetro de la sección crítica, ABCD, se determina de acuerdo con el artículo 22.6.4.1. La tensión de corte mayorada v_{uv} y el momento mayorado de la losa resistido por la columna M_{sc} se determinan en el eje baricéntrico c-c de la sección crítica. La tensión de corte máxima mayorada puede calcularse a partir de:
>
> γ_v M_{sc} c_{AB} v_{u,AB} = v_{uv} - J_c
>
> o
>
> γ_v M_{sc} c_{CD} v_{u,CD} = v_{uv} - J_c
>
> donde γ_v está dado por la ecuación (8.4.4.2.2).
>
> Para una columna interior, J_c puede calcularse por medio de:
>
> J_c = propiedad de la sección crítica supuesta, análoga al momento polar de inercia
>
> $$ J_c = \frac{d\,(c_1+d)^3}{6} + \frac{(c_1+d)\,d^3}{6} + \frac{d\,(c_2+d)(c_1+d)^2}{2} $$
>
> Se pueden desarrollar ecuaciones similares a J_c para columnas localizadas en el borde o la esquina de una losa.
>
> De acuerdo con el artículo 8.4.2.2, la fracción de M_{sc} no transferida por excentricidad de corte debe transferirse por flexión. Un método conservador asigna la fracción transmitida por flexión al ancho efectivo de losa definido en el artículo 8.4.2.2.3. En muchas ocasiones se concentra la armadura de la faja de columna cercana a la columna, para resistir M_{sc}. Los datos disponibles de ensayos (Hanson and Hanson, 1968) parecen indicar que esta práctica no aumenta la resistencia al corte, pero puede ser útil para aumentar la rigidez del nudo losa-columna.
>
> Datos de ensayos (Hawkins, 1981) indican que la resistencia para transferencia de momento de una conexión losa-columna pretensada puede calcularse utilizando los procedimientos de los artículos 8.4.2.2 y 8.4.4.2.
>
> Donde se ha utilizado armadura de corte, la sección crítica más allá de la armadura de corte en general tiene una forma poligonal (Figura C 8.7.6(d) y (e)). Recomendamos la lectura del ACI 421.1R donde se hayan las ecuaciones para calcular la tensión de corte en ese tipo de secciones.

## 8.5. Resistencia de cálculo

### 8.5.1. Generalidades

**8.5.1.1.** Para cada combinación de mayoración de carga aplicable, la resistencia de cálculo debe cumplir φS_n ≥ U, incluyendo (a) hasta (d). Debe tenerse en cuenta la interacción entre efectos de carga.

(a) φM_n ≥ M_u en todas las secciones del vano en cada dirección.

(b) φM_n ≥ γ_f M_{sc} dentro de b_{slab} tal como se define en el artículo 8.4.2.2.3.

(c) φV_n ≥ V_u para corte de una dirección en todas las secciones del vano en cada dirección.

(d) φv_n ≥ v_u para corte de dos direcciones en las secciones críticas definidas en el artículo 8.4.4.1.

> **Comentario C 8.5.1.1.** Ver artículo C 9.5.1.1.

**8.5.1.2.** El valor de φ debe estar de acuerdo con el artículo 21.2.

### 8.5.2. Momento

**8.5.2.1.** M_n se debe calcular de acuerdo con el artículo 22.3.

**8.5.2.2.** Al calcular M_n en losas no pretensadas con ábacos, el espesor del ábaco bajo la losa no debe adoptarse para el cálculo mayor a un cuarto de la distancia medida desde el borde del ábaco a la cara de la columna o capitel.

**8.5.2.3.** Al calcular M_n en losas pretensadas, los cordones externos deben considerarse como cordones no adherentes a menos que los cordones externos tengan adherencia efectiva a la losa en toda su longitud.

### 8.5.3. Corte

**8.5.3.1.** La resistencia de cálculo al corte de losas en la cercanía de columnas, de cargas concentradas o zonas de reacción está regida por la más severa de las condiciones de los artículos 8.5.3.1.1 y 8.5.3.1.2.

> **Comentario C 8.5.3.1.** Es necesario diferenciar entre una losa larga y angosta que actúa como una viga, y una losa que actúa en dos direcciones en la cual la falla puede ocurrir por punzonamiento en una superficie de cono truncado o pirámide alrededor de una carga concentrada o zona de reacción.

**8.5.3.1.1.** Para corte de una dirección, en donde cada una de las secciones críticas que deben investigarse se extienden en un plano a través del ancho total de la losa, V_n debe calcularse de acuerdo con el artículo 22.5.

**8.5.3.1.2.** Para corte en dos direcciones, v_n debe calcularse de acuerdo con el artículo 22.6.

**8.5.3.2.** Para losas compuestas de hormigón, la resistencia al corte horizontal, V_{nh} debe calcularse de acuerdo con el artículo 16.4.

### 8.5.4. Aberturas en los sistemas de losas

**8.5.4.1.** Se permite dejar aberturas de cualquier tamaño en los sistemas de losas si se demuestra por medio de análisis que se cumplen todos los requisitos de resistencia y condiciones de servicio, incluyendo los límites especificados para las flechas.

**8.5.4.2.** Como alternativa al artículo 8.5.4.1, en los sistemas de losas sin vigas se permite dejar aberturas de acuerdo con (a) hasta (d):

(a) Se permite dejar aberturas de cualquier tamaño en la zona común a dos fajas centrales que se intersecten, siempre que se mantenga como mínimo la cantidad total de armadura requerida para la losa sin aberturas.

(b) Donde dos fajas de columna se intersecten esta área no debe perforarse con aberturas de más de un octavo del ancho de la faja de columna de cualquiera de los dos vanos. En los lados de la abertura, debe añadirse una cantidad de armadura equivalente a la interrumpida por la abertura.

(c) En la zona común a una faja de columna y una faja central no más de un cuarto de la armadura en cada faja puede interrumpirse por aberturas. Una cantidad de armadura equivalente a la interrumpida por la abertura debe añadirse a los lados de ésta.

(d) Cuando las aberturas están situadas una distancia menor a 4h de la periferia de una columna, de una carga concentrada o zona de reacción, se debe cumplir con el artículo 22.6.4.3.

## 8.6. Límites de armadura

### 8.6.1. Armadura mínima a flexión en losas no pretensadas

**8.6.1.1.** Se debe colocar un área mínima de armadura a flexión, A_{s,min} de 0,0018A_g, o como se define en el artículo 8.6.1.2, cerca de la cara en tracción de la losa en la dirección de la luz bajo consideración.

> **Comentario C 8.6.1.1.** El área requerida de armadura conformada o malla electrosoldada utilizada como armadura mínima a flexión es la misma que la prevista para la armadura de contracción y temperatura del artículo 24.4.3.2. Sin embargo, mientras que se permite distribuir la armadura de contracción y temperatura entre las dos caras de la losa según se considere apropiado para condiciones específicas, la armadura mínima a flexión debería ser colocada lo más cerca posible de la cara del hormigón en tracción debido a las cargas aplicadas.
>
> La Figura C 8.6.1.1 ilustra la disposición de la armadura mínima requerida cerca de la cara superior de una losa en dos direcciones sometida a carga gravitacional uniformemente distribuida. Los puntos de terminación de las barras están basados en los requisitos mostrados en la Figura 8.7.4.1.3.
>
> Para mejorar el control de fisuración y para intersectar las fisuras de corte por punzonamiento con armadura a tracción, el Proyectista Estructural debería considerar especificar armadura continua en cada dirección cerca a ambas caras en losas gruesas en dos direcciones tales como losas de transferencia, losas de podios y plateas de fundación. Ver también el artículo C 8.7.4.1.3.
>
> **Figura C 8.6.1.1. Disposición de la armadura mínima cerca de la superficie superior de una losa en dos direcciones.**
>
> ![](../figuras/fig-C8.6.1.1.jpg)
>
> *Descripción de la figura:* planta de un panel de losa alrededor de una columna con barras de armadura mínima en ambas direcciones concentradas sobre la columna y distribuidas hacia los ejes centrales del panel.

**8.6.1.2.** Si v_{uv} > φ 0,17 λ_s λ √f'_c en la sección crítica para corte en dos direcciones alrededor de una columna, carga concentrada, o área de reacción, el A_{s,min} que se coloque en el ancho b_{slab} debe cumplir con la ecuación (8.6.1.2).

$$ A_{s,min} = \frac{5\,v_{uv}\,b_{slab}\,b_o}{\phi\,\alpha_s\,f_y} \tag{8.6.1.2} $$

Donde b_{slab} es el ancho especificado en el artículo 8.4.2.2.3, α_s está dado en el artículo 22.6.5.3, φ es el valor para corte y λ_s está dado en el artículo 22.5.5.1.3.

> **Comentario C 8.6.1.2.** Ensayos de conexiones interiores losa-columna con o sin armadura de corte (Peiris and Ghali, 2012, Hawkins and Ospina, 2017, Widianto et al., 2009, Muttoni, 2008, and Dam et al., 2017) han demostrado que la fluencia de la armadura de tracción a flexión de la losa en la vecindad de la columna o área cargada lleva a un aumento de las rotaciones locales y a que se abra cualquier fisura inclinada existente dentro de la losa. En esos casos, el deslizamiento a lo largo de la fisura inclinada puede llevar a una falla por punzonamiento iniciada por flexión para un esfuerzo de corte menor que la resistencia que se calcula para al corte en dos direcciones con las ecuaciones de la Tabla 22.6.5.2 (para losas sin armadura de corte) y menor que la resistencia calculada de acuerdo con la Tabla 22.6.6.1 (para losas con armadura de corte).
>
> Ensayos de losas con armadura de flexión menor que A_{s,min} han demostrado que la armadura de corte no incrementa la resistencia al corte por punzonamiento. No obstante, la armadura de corte puede aumentar la capacidad de rotación plástica antes de que ocurra la falla por punzonamiento inducida por flexión (Peiris and Ghali 2012).
>
> La fisuración inclinada se desarrolla dentro del espesor de la losa para una tensión de corte de aproximadamente 0,17 λ_s λ √f'_c. Para tensiones de corte mayores, la posibilidad de una falla por punzonamiento en la losa inducida por flexión aumenta si A_{s,min} no se cumple. A_{s,min} se desarrolló para una columna interior, de tal manera que el esfuerzo de corte mayorado en la sección crítica para corte iguala al esfuerzo de corte asociado con la fluencia local en las caras de la columna.
>
> Para derivar la ecuación (8.6.1.2) el esfuerzo de corte asociado con la fluencia local se tomó como 8A_{s,min}f_yd / b_{slab} para una conexión de columna interior (Hawkins and Ospina, 2017) y se generalizó como (α_s/5)A_{s,min}f_yd / b_{slab} para tener en cuenta las condiciones de borde y esquina. Hay necesidad de colocar A_{s,min} también en la periferia de ábacos y cabezales de corte.
>
> En los artículos C 22.5.5.1 y C 22.6.5.2 se encuentran comentarios sobre el factor de efecto de tamaño.

### 8.6.2. Armadura mínima a flexión en losas pretensadas

**8.6.2.1.** Para losas pretensadas, la fuerza de pretensado efectiva A_{ps}f_{se} debe proveer una tensión de compresión promedio mínima de 0,9 MPa sobre la sección de losa tributaria al cordón o grupo de cordones. Para losas con sección transversal variable a lo largo del vano de la losa ya sea en la dirección paralela o en la perpendicular al cordón o grupo de cordones, se requiere un pretensado promedio mínimo efectivo de 0,9 MPa en cada sección transversal de losa tributaria al cordón o grupo de cordones a lo largo del vano.

> **Comentario C 8.6.2.1.** El pretensado promedio mínimo efectivo de 0,9 MPa fue utilizado en ensayos sobre paneles en dos direcciones a comienzos de la década de 1970 para prevenir fallas al corte por punzonamiento en losas poco armadas. Por esta razón, el pretensado mínimo efectivo se requiere en toda sección transversal.
>
> Si el espesor de la losa varía a lo largo del vano de una losa o perpendicularmente a él, produciendo una sección transversal variable, se requiere cumplir con el pretensado mínimo efectivo de 0,9 MPa y la separación máxima de los cordones en toda sección transversal correspondiente al cordón o grupo de cordones a lo largo del vano, considerando las secciones más gruesas o más delgadas de la losa. Debe tenerse en cuenta que esto puede llevar a un f_{pc} mayor que el mínimo en las secciones transversales más delgadas o cuando se usan cordones con separaciones menores que el máximo en secciones más gruesas a lo largo de un vano con sección variable, debido a los aspectos prácticos de la colocación de los cordones en obra.

**8.6.2.2.** Para losas con armadura de pretensado adherente, la cantidad total de A_s y A_{ps} debe ser la adecuada para desarrollar una carga mayorada de al menos 1,2 veces la carga de fisuración, calculada con base en f_r definido en el artículo 19.2.3.

> **Comentario C 8.6.2.2.** Este requisito constituye una precaución frente a fallas abruptas a flexión inmediatamente después de la fisuración. Un elemento a flexión, diseñado de acuerdo con los requisitos del Reglamento, requiere una carga adicional considerable más allá de la de fisuración para alcanzar su resistencia a flexión. Por esta razón, una flecha considerable advierte que el elemento se está aproximando a su límite de resistencia. Si la resistencia a la flexión se alcanzara poco después de la fisuración, esta flecha de advertencia podría no ocurrir. La transferencia de fuerza entre el hormigón y la armadura de pretensado, y una falla abrupta a flexión inmediatamente después de la fisuración, no ocurren cuando la armadura de pretensado no tenga adherencia (Para más información referirse al ACI 423.3R); por lo tanto, este requisito no aplica a elementos con cordones no adherentes.

**8.6.2.2.1.** En losas con resistencia de cálculo a flexión y corte de al menos el doble de la resistencia requerida se permite omitir el cumplimiento del artículo 8.6.2.2.

**8.6.2.3.** En losas pretensadas, se debe colocar un área mínima de armadura longitudinal conformada adherente, A_{s,min} en la zona de tracción precomprimida en la dirección de la luz bajo consideración de acuerdo con la Tabla 8.6.2.3.

**Tabla 8.6.2.3. Área mínima de armadura longitudinal conformada adherente, $A_{s,min}$, en losas en dos direcciones con cordones adherentes y no adherentes**

| Zona | $f_t$ calculado después de considerar todas las pérdidas, MPa | $A_{s,min}$, mm² | |
|---|---|---|---|
| Momento positivo | $f_t \le 0{,}17\sqrt{f'_c}$ | No se requiere | (a) |
| Momento positivo | $0{,}17\sqrt{f'_c} \le f_t \le 0{,}5\sqrt{f'_c}$ | $\dfrac{N_c}{0{,}5 f_y}$ | (b) ⁽¹⁾⁽²⁾ |
| Momento negativo en la columna | $f_t \le 0{,}5\sqrt{f'_c}$ | $0{,}00075\,A_{cf}$ | (c) ⁽²⁾ |

⁽¹⁾ El valor de f_y no debe exceder 420 MPa. ⁽²⁾ Para losas con cordones adherentes, se puede reducir A_{s,min} en una cantidad igual al área de armadura de pretensado adherente localizada dentro del área utilizada para calcular N_c para momento positivo, o dentro del ancho de losa definido en el artículo 8.7.5.3(a) para momento negativo.

> **Comentario C 8.6.2.3.** El Reglamento requiere que se coloque alguna armadura adherente en losas pretensadas con el fin de limitar el ancho y separación de las fisuras para cargas de servicio cuando las tensiones de tracción exceden el módulo de ruptura y, para losas con cordones no adherentes, para garantizar un comportamiento a flexión para resistencia nominal y no un comportamiento como arco atirantado. La colocación de una armadura mínima adherente, tal como se especifica en este requisito, ayuda a garantizar un comportamiento adecuado.
>
> La cantidad mínima de armadura adherentes para losas planas en dos direcciones está basada en los informes del Joint ACI-ASCE Committee 423 (1958) y ACI 423.3R. Las investigaciones limitadas disponibles para losas planas en dos direcciones con ábacos (Odello and Mehta 1967) indican que el comportamiento de estos sistemas en particular es semejante al comportamiento de placas planas.
>
> Para cargas y luces usuales, los ensayos de placas planas resumidos en Joint ACI-ASCE Committee 423 (1958) y la experiencia acumulada desde que se adoptó el Reglamento de 1963, indican un comportamiento satisfactorio en zonas de momentos positivo sin armadura adherente donde f_t ≤ 0,17 √f'_c. En zonas de momento positivo, donde 0,17 √f'_c ≤ f_t ≤ 0,5 √f'_c, se requiere un área mínima de armadura adherente capaz de resistir N_c de acuerdo con la ecuación (8.6.2.3(b)). La fuerza de tracción N_c se calcula al nivel de cargas de servicio con base en una sección homogénea no fisurada.
>
> Las investigaciones sobre losas planas en dos direcciones, postesadas con cordones no adherentes (Joint ACI-ASCE Committee 423 1958, 1974; ACI 423.3R; Odello and Mehta 1967) muestran que la armadura adherente en las regiones de momento negativo, diseñada con base en una cuantía de 0,075 % calculada sobre la sección transversal de la faja losa-viga, aporta suficiente ductilidad y reduce la separación y ancho de fisuras. La misma área de armadura adherente se requiere en losas tanto con cordones adherentes como no adherentes. El área mínima de armadura adherente requerida por la ecuación (8.6.2.3(c)) corresponde a un área mínima independiente de la resistencia a la fluencia de diseño. Para tener en cuenta vanos tributarios adyacentes diferentes, la ecuación se incluye con base en fajas losa-viga como se definen en el artículo 2.3. Para paneles de losa rectangulares, esta ecuación es conservadora por estar basada en la mayor sección transversal de dos fajas losa-viga que se intersectan en la columna. Esto asegura que la cuantía mínima de acero recomendada por las investigaciones se coloque en las dos direcciones. Es importante la concentración de esta armadura en la parte superior de la losa, directamente sobre la columna e inmediatamente adyacente a ella. Las investigaciones demuestran de igual manera, que donde se presentan tensiones bajas de tracción al nivel de cargas de servicio, se logra también, un comportamiento satisfactorio al nivel de cargas mayoradas sin armadura adherente. Sin embargo, el Reglamento requiere una cantidad mínima de armadura adherente independientemente de los niveles de tensión para las cargas de servicio con el fin de ayudar a mejorar la continuidad y ductilidad en flexión, y para limitar el ancho de las fisuras y su separación debido a sobrecargas, variación de temperatura o contracción. Investigaciones sobre conexiones entre placas planas postesadas y columnas se presentan en Smith and Burns (1974), Burns and Hemakom (1977), Hawkins (1981), PTI TAB.1, and Foutch et al. (1990).

## 8.7. Detallado de la armadura

### 8.7.1. Generalidades

**8.7.1.1.** El recubrimiento de hormigón de la armadura debe cumplir con el artículo 20.5.1.

**8.7.1.2.** Las longitudes de anclaje de la armadura conformada y pretensada deben cumplir con el artículo 25.4.

**8.7.1.3.** Las longitudes de empalme de la armadura conformada deben cumplir el artículo 25.5.

**8.7.1.4.** Los paquetes de barras se deben detallar de acuerdo con el artículo 25.6.

### 8.7.2. Separación de la armadura para flexión

**8.7.2.1.** La separación mínima s debe cumplir con el artículo 25.2.

**8.7.2.2.** Para losas macizas no pretensadas, la separación máxima s de la armadura longitudinal conformada debe ser el menor de entre 2h y 300 mm en las secciones críticas, y el menor entre 3h y 300 mm en las otras secciones.

> **Comentario C 8.7.2.2.** El requisito de que la separación medida centro a centro de la armadura no sea mayor que dos veces el espesor de la losa, 2h, se aplica únicamente a la armadura de losas macizas, y no a viguetas o losas nervadas o reticulares. Esta limitación pretende asegurar la acción de losa, reducir la fisuración y tener en cuenta la posible existencia de cargas concentradas en áreas pequeñas de la losa. Ver también el artículo C 24.3.

**8.7.2.3.** Para losas pretensadas con cargas uniformemente distribuidas, la separación máxima s de los cordones o grupos de cordones en al menos una dirección debe ser el menor de entre 8h y 1,5 m.

> **Comentario C 8.7.2.3.** Este artículo aporta una guía específica respecto a la distribución de cordones, la cual permite el empleo de una distribución en banda de los cordones en una dirección. Mediante investigaciones estructurales (Burns and Hemakom, 1977) se ha demostrado que este método de distribución de cordones tiene comportamiento satisfactorio.

**8.7.2.4.** Se deben considerar las cargas concentradas y las aberturas en las losas al determinar la separación de los cordones.

### 8.7.3. Restricciones en las esquinas de las losas

**8.7.3.1.** En las esquinas exteriores de las losas apoyadas sobre tabiques en el borde o donde una o más vigas de borde tengan un valor de α_f mayor de 1,0, debe colocarse armadura, tanto en la parte inferior como en la superior de la losa para resistir un M_u por unidad de ancho igual al momento positivo máximo M_u por unidad de ancho del panel de la losa.

> **Comentario C 8.7.3.1.** Las esquinas no restringidas de losas de dos direcciones tienden a levantarse al ser cargadas. Si esta tendencia a levantarse es restringida por tabiques o vigas de borde, se producen momentos de flexión en la losa. Esta sección requiere la colocación de una armadura para resistir estos momentos y controlar la fisuración. Para satisfacer estos requisitos, se puede usar la armadura de flexión en las direcciones principales. Ver Figura C 8.7.3.1.
>
> **Figura C 8.7.3.1. Armadura de esquina en la losa.**
>
> ![](../figuras/fig-C8.7.3.1.jpg)
>
> *Descripción de la figura:* esquina exterior de un panel de losa con vigas de borde B-1 y B-2 (luces $L_{larga}$ y $L_{corta}$). Opción 1: armadura $A_s$ superior según 8.7.3 en dirección diagonal y $A_s$ inferior según 8.7.3 perpendicular a la diagonal, en una zona cuadrada de lado $(L_{larga})/5$ desde la esquina. Opción 2: $A_s$ según 8.7.3 superior e inferior en dos direcciones paralelas a los bordes, en la misma zona de lado $(L_{larga})/5$. Notas: 1. Aplica donde B-1 ó B-2 tiene $\alpha_f > 1{,}0$. 2. Máxima separación de barras $2h$, donde $h$ = espesor de losa.

**8.7.3.1.1.** Debe suponerse que el momento mayorado debido a los efectos de esquina, M_u, actúa alrededor de un eje perpendicular a la diagonal que parte de la esquina en la parte superior, y alrededor de un eje paralelo a la diagonal que parte de la esquina en la parte inferior de la losa.

**8.7.3.1.2.** La armadura debe colocarse a partir de la esquina por una distancia en cada dirección igual a un quinto de la longitud de la luz más grande.

**8.7.3.1.3.** La armadura debe colocarse paralelamente a la diagonal en la parte superior de la losa, y perpendicularmente a la diagonal en la parte inferior de la losa. Alternativamente, la armadura debe colocarse en dos capas paralelas a los bordes de la losa tanto en la parte superior como en la parte inferior de la losa.

### 8.7.4. Armadura para flexión en losas no pretensadas

#### 8.7.4.1. Terminación de la armadura

**8.7.4.1.1.** Donde la losa esté apoyada sobre vigas dintel, columnas o tabiques perimetrales, el anclaje de la armadura perpendicular al borde discontinuo debe cumplir con (a) y (b):

(a) La armadura para momento positivo debe prolongarse hasta el borde de la losa y tener una longitud embebida recta o en gancho, de por lo menos 150 mm en las vigas dintel, columnas o tabiques perimetrales.

(b) La armadura para momento negativo debe doblarse, formar ganchos o anclarse en las vigas dintel, tabiques perimetrales o columnas, para que desarrolle su capacidad a tracción en la cara del apoyo.

> **Comentario C 8.7.4.1.1.** y C 8.7.4.1.2. Los momentos de flexión de las losas en la unión con las vigas dintel pueden variar significativamente. Si las vigas dintel se construyen monolíticamente con tabiques, la losa está prácticamente empotrada. Si no existe un tabique construido monolíticamente, la losa tiende a estar simplemente apoyada, dependiendo de la rigidez a torsión de la viga dintel o del borde de la losa. Estos requisitos previenen condiciones desconocidas que pueden ocurrir normalmente en una estructura.

**8.7.4.1.2.** Cuando la losa no esté apoyada en una viga dintel o tabique en un borde discontinuo, o cuando la losa se prolongue en voladizo más allá del apoyo, se permite el anclaje de la armadura dentro de la losa.

**8.7.4.1.3.** Para losas sin vigas, las extensiones de la armadura deben cumplir con (a) hasta (c):

(a) Las longitudes de la armadura deben tener las extensiones mínimas prescritas en la Figura 8.7.4.1.3, y si la losa actúa como elemento principal para resistir las fuerzas laterales, las longitudes de la armadura deben ser al menos aquellas requeridas por el análisis.

(b) Cuando las luces adyacentes no sean iguales, la prolongación de la armadura para momento negativo más allá de la cara de apoyo, como se prescribe en la Figura 8.7.4.1.3, debe basarse en la luz mayor.

(c) Se permiten barras dobladas únicamente cuando la relación entre la altura y la luz permita el uso de dobleces de 45° o menos.

**Figura 8.7.4.1.3. Extensiones mínimas de la armadura conformada en losas en dos direcciones sin vigas.**

![](../figuras/fig-8.7.4.1.3.jpg)

*Descripción de la figura (tabla gráfica):*

| Faja | Ubicación | $A_s$ mínimo en la sección | Sin ábacos | Con ábacos |
|---|---|---|---|---|
| Faja de columnas | Superior | 50 % | Barras extendidas $0{,}30\ell_n$ desde la cara del apoyo (no menor de $5d$) | Barras extendidas $0{,}33\ell_n$ desde la cara del apoyo (no menor de $5d$) |
| Faja de columnas | Superior | Restante | Barras extendidas $0{,}20\ell_n$ desde la cara del apoyo | Barras extendidas $0{,}20\ell_n$ desde la cara del apoyo |
| Faja de columnas | Inferior | 100 % | Barras continuas, que penetran 150 mm en los apoyos; se permiten empalmes en la región central; al menos dos barras o alambres deben cumplir con 8.7.4.2 | Ídem |
| Faja central | Superior | 100 % | Barras extendidas $0{,}22\ell_n$ desde la cara del apoyo | Barras extendidas $0{,}22\ell_n$ desde la cara del apoyo |
| Faja central | Inferior | 50 % | Barras continuas que penetran 150 mm en los apoyos (empalme permitido sobre el apoyo interior, con 150 mm) | Ídem |
| Faja central | Inferior | Restante | Barras que penetran 150 mm en los apoyos exteriores y se interrumpen a una distancia máxima de $0{,}15\ell_n$ del apoyo interior | Ídem |

$c_1$ = dimensión de la columna; $\ell_n$ = luz libre medida entre caras de los apoyos. Apoyo exterior: sin continuidad en la losa; apoyo interior: hay continuidad.

> **Comentario C 8.7.4.1.3.** Las longitudes y extensiones mínimas de la armadura expresadas como una fracción de la luz libre en la Figura 8.7.4.1.3 se desarrollaron para losas de dimensiones normales que resisten cargas gravitacionales. Estas longitudes y extensiones mínimas pueden ser insuficientes para interceptar fisuras potenciales de corte por punzonamiento en losas en dos direcciones gruesas como pueden ser las losas de transferencia, losas de podios, y plateas de fundación. Por esta razón, el Reglamento requiere extensiones de por lo menos la mitad de las barras superiores de la faja de columna de por lo menos 5d. Para losas con ábacos, d es el espesor efectivo dentro del ábaco. En estas losas gruesas en dos direcciones es deseable colocar armadura continua en cada dirección cerca de ambas caras para mejorar la integridad estructural, el control de la fisuración y reducir las flechas por fluencia lenta.
>
> Tal como se ilustra en la Figura C 8.7.4.1.3, las fisuras de corte por punzonamiento que pueden desarrollarse con ángulos tan bajos como aproximadamente 20°, pueden no ser interceptadas por la armadura a tracción, en losas gruesas si esta armadura no se extiende al menos 5d más allá de la cara del apoyo. El requisito de la extensión de 5d gobierna cuando ℓ_n / h es menor de aproximadamente 15. Para los momentos resultantes de la combinación de cargas laterales y gravitacionales, estas longitudes y extensiones mínimas pueden resultar insuficientes.
>
> Rara vez se usan barras dobladas porque son difíciles de colocar apropiadamente. Se permiten, sin embargo, barras dobladas si cumplen con el artículo 8.7.4.1.3(c).
>
> **Figura C 8.7.4.1.3. Fisuras de corte por punzonamiento en losas normales y gruesas.**
>
> ![](../figuras/fig-C8.7.4.1.3.jpg)
>
> *Descripción de la figura:* (a) Losa de dimensiones normales: la fisura potencial de punzonamiento es interceptada por la armadura superior terminada a $0{,}3\ell_n$ de la cara de la columna (la fisura llega a la superficie a menos de $5d$). (b) Losa gruesa: la fisura potencial de punzonamiento alcanza la superficie más allá de $0{,}3\ell_n$; se requiere extender la armadura superior más allá de $0{,}3\ell_n$, hasta $5d$ de la columna, para interceptarla.

#### 8.7.4.2. Integridad estructural

**8.7.4.2.1.** Todas las barras conformadas o mallas inferiores dentro de la faja de columna, en cada dirección, deben ser continuas o estar empalmadas con empalmes mecánicos o soldados de acuerdo con el artículo 25.5.7 o empalmes a tracción Clase B de acuerdo con el artículo 25.5.2. Los empalmes deben ubicarse como lo muestra la Figura 8.7.4.1.3.

> **Comentario C 8.7.4.2.1.** y C 8.7.4.2.2. La armadura inferior continua de la faja de columna, aporta a la losa cierta capacidad residual de quedar suspendida de los apoyos adyacentes si un apoyo se daña. Las dos barras inferiores continuas de la faja de columna pueden denominarse “armadura de integridad”, y se colocan para dar a la losa alguna capacidad residual después de una falla local de corte por punzonamiento de un apoyo (Mitchell and Cook 1984). Hasta tanto se emita un documento al respecto, el lector puede consultar el ACI 352.1R quien aporta una guía de diseño de la armadura de integridad para conexiones losacolumna. En el artículo 8.7.5.6 se presentan requisitos análogos para las losas con cordones no adherentes.

**8.7.4.2.2.** Al menos dos barras inferiores de la faja de columna, en cada dirección, deben pasar a través de la región circunscrita por la armadura longitudinal de la columna y deben anclarse en los apoyos exteriores.

### 8.7.5. Armadura a flexión en losas pretensadas

**8.7.5.1.** Los cordones externos deben conectarse a la losa de manera tal que se mantenga la excentricidad especificada entre los cordones y el centro de gravedad del hormigón para todo el rango de flechas previstas para el elemento.

**8.7.5.2.** Cuando se requiera armadura longitudinal conformada adherente para cumplir los requisitos de resistencia a flexión o las condiciones de tensión de tracción, de acuerdo con la ecuación (8.6.2.3(b)), se deben cumplir los requisitos de detallado del artículo 7.7.3.

> **Comentario C 8.7.5.2.** La armadura adherente debería estar adecuadamente anclada para que desarrolle la resistencia requerida para resistir las cargas mayoradas. Los requisitos del artículo 7.7.3 llevan a que la armadura adherente que se requiere para resistencia a flexión bajo cargas mayoradas de acuerdo con el artículo 22.3.2, o para condiciones de tensión de tracción a nivel de cargas de servicio, de acuerdo con la ecuación (8.6.2.3(b)), esté anclada de manera adecuada con el fin de desarrollar las fuerzas de tracción o de compresión.

**8.7.5.3.** La armadura longitudinal conformada adherente requerida por la ecuación (8.6.2.3(c)) debe colocarse en la parte superior de la losa y debe cumplir con (a) hasta (c):

(a) La armadura debe distribuirse entre líneas que están 1,5h afuera de las caras opuestas de la columna de apoyo.

(b) Deben colocarse por lo menos cuatro barras conformadas, mallas soldadas o cordones adherentes en cada dirección.

(c) La separación máxima s entre armadura longitudinal adherente no debe exceder 300 mm.

#### 8.7.5.4. Terminación de la armadura de pretensado

**8.7.5.4.1.** Las zonas de anclajes de postesado deben calcularse y detallarse de acuerdo con el artículo 25.9.

**8.7.5.4.2.** Los anclajes y conectores de postesado deben calcularse y detallarse de acuerdo con el artículo 25.8.

#### 8.7.5.5. Terminación de la armadura conformada en losas con cordones no adherentes

**8.7.5.5.1.** La longitud de la armadura conformada requerida en el artículo 8.6.2.3 debe cumplir con (a) y (b):

(a) En zonas de momento positivo, la longitud de la armadura debe ser al menos ℓ_n / 3 y estar centrada en aquellas zonas.

(b) En zonas de momento negativo, la armadura debe prolongarse al menos ℓ_n / 6 a cada lado de la cara de apoyo.

> **Comentario C 8.7.5.5.1.** Las longitudes mínimas aplican para la armadura conformada requerida por el artículo 8.6.2.3, pero que no se requiere para resistencia a flexión de acuerdo con el artículo 22.3.2. Investigación (Odello and Mehta 1967) sobre luces continuas muestra que estas longitudes mínimas conducen a un comportamiento adecuado bajo cargas de servicio y condiciones de carga mayorada.

#### 8.7.5.6. Integridad estructural

**8.7.5.6.1.** Excepto lo permitido en el artículo 8.7.5.6.3, se debe colocar como mínimo 2 cordones,

con cordón de al menos 12,7 mm de diámetro, sobre las columnas en cada dirección de acuerdo con (a) o (b):

(a) Los cordones deben pasar a través de la región circunscrita por la armadura longitudinal de la columna.

(b) Los cordones deben anclarse dentro de la región circunscrita por la armadura longitudinal de la columna y el anclaje debe colocarse más allá del centro de gravedad de la columna y lejos del vano anclado.

> **Comentario C 8.7.5.6.1.** Los cordones de pretensado que pasan a través del nudo losa-columna en cualquier ubicación dentro del espesor de la losa permiten que la losa se cuelgue después de la falla de corte por punzonamiento, siempre que los cordones sean continuos o se encuentren anclados dentro de la región circunscrita por la armadura longitudinal de la columna y se haya evitado que produzcan un estallido de la superficie superior de la losa (ACI 352.1R).

**8.7.5.6.2.** Por fuera de las caras exteriores, de la columna o del cabezal de corte, los dos cordones de integridad estructural requeridos por el artículo 8.7.5.6.1 deben pasar bajo cualquier cordón ortogonal en vanos adyacentes.

> **Comentario C 8.7.5.6.2.** Por fuera de las caras exteriores, de la columna o del cabezal de corte, los cordones de integridad estructural deberían pasar debajo de los cordones ortogonales de los vanos adyacentes de manera que los movimientos verticales de los cordones de integridad sean restringidos por los cordones ortogonales. Cuando los cordones se encuentran distribuidos en una dirección y distribuidos en banda en la dirección ortogonal, se puede cumplir este requisito colocando primero los cordones de integridad para la dirección de los cordones y luego colocando los cordones distribuidos en banda. Donde los cordones se distribuyen en ambas direcciones, es necesario entrelazar los cordones y puede ser más practico usar los criterios del artículo 8.7.5.6.3.

**8.7.5.6.3.** Se permiten losas con cordones que no cumplan con el artículo 8.7.5.6.1 siempre que se coloque la armadura conformada inferior adherente en cada dirección, de acuerdo con el artículo 8.7.5.6.3.1 hasta 8.7.5.6.3.3.

> **Comentario C 8.7.5.6.3.** En algunas losas pretensadas, las restricciones al tendido de cordones hacen difícil colocar los cordones de integridad estructural requeridos en el artículo 8.7.5.6.1. En estas situaciones, los cordones de integridad estructural pueden ser remplazados por barras conformadas en la parte inferior (ACI 352.1R).

**8.7.5.6.3.1.** La armadura conformada mínima en la parte inferior de la losa, A_s, en cada dirección, debe ser la mayor entre (a) y (b). El valor de f_y debe estar limitado a un máximo de 500 MPa:

(a) $$ A_s = \frac{0{,}37\sqrt{f'_c}\,c_2\,d}{f_y} \tag{8.7.5.6.3.1a} $$

(b) $$ A_s = \frac{2{,}1\,c_2\,d}{f_y} \tag{8.7.5.6.3.1b} $$

donde c_2 se mide en las caras de la columna a través de la cual pasa la armadura.

**8.7.5.6.3.2.** La armadura conformada inferior, calculada en el artículo 8.7.5.6.3.1 debe pasar dentro de la zona circunscrita por la armadura longitudinal de la columna y debe anclarse en los apoyos exteriores.

**8.7.5.6.3.3.** La armadura conformada inferior debe anclarse para desarrollar f_y más allá de la cara de la columna o cabezal de corte.

### 8.7.6. Armadura de corte – Estribos

> **Comentario C 8.7.6.** Las investigaciones (Hawkins, 1974; Broms, 1990; Yamada et al., 1991; Hawkins et al., 1975; ACI 421.1R) han demostrado que la armadura para corte consistente de barras ancladas apropiadamente o estribos de una o varias ramas, o estribos cerrados, puede aumentar la resistencia al corte por punzonamiento de las losas. Los límites de separaciones dados en el artículo 8.7.6.3 corresponden a los detalles de la armadura para corte en losas, los cuales han demostrado su efectividad. El artículo 25.7.1 presenta los requisitos para el anclaje de la armadura de corte tipo estribo, los cuales también deberían ser aplicados a las barras o alambres usados como armaduras para corte en losas. Es esencial que esta armadura para corte esté atada a la armadura longitudinal tanto en la parte superior como inferior de la losa, como se aprecia en los detalles típicos de las Figuras C 8.7.6(a) a (c). De acuerdo con los requisitos del artículo 25.7.1, el anclaje de estribos puede ser difícil en losas de altura menor a 250 mm. Se ha usado exitosamente armadura para corte consistente en barras verticales mecánicamente ancladas en cada extremo por medio de una platina o cabezal capaz de desarrollar la resistencia a la fluencia de las barras (ACI 421.1R).
>
> En una conexión losa-columna en la cual la transferencia de momento sea despreciable, la armadura para corte debería ser simétrica alrededor del centro de gravedad de la sección crítica (Figuras C 8.7.6(d)). Los límites de separación definidos en el artículo 8.7.6.3 también se pueden ver en las Figuras C 8.7.6(d) y (e).
>
> En columnas de borde, o en el caso de conexiones interiores donde la transferencia de momento es significativa, se recomiendan estribos cerrados con un patrón lo más simétrico posible. Aunque las tensiones de corte promedio en las caras AD y BC de la columna exterior en la Figura C 8.7.6(e) son menores que en la cara AB, los estribos cerrados que se extienden desde las caras AD y BC aportan una cierta resistencia torsional a lo largo del borde de la losa.
>
> **Figura C 8.7.6(a)-(b). Estribos de una o varias ramas para armadura de corte en losas.**
>
> ![](../figuras/fig-C8.7.6a.jpg)
>
> *Descripción de la figura:* (a) estribo o barra de una rama, con gancho a 45° máximo y extensión $6d_b$ (75 mm mínimo) en el extremo superior; anclaje inferior según art. 25.3. (b) estribo o barra de múltiples ramas, con separación entre ramas ≤ $2d$ y tramos horizontales ≥ $12d_b$; anclajes según art. 25.3.
>
> **Figura C 8.7.6(c). Estribos cerrados para armadura de corte en losas.**
>
> **Figura C 8.7.6(d). Disposición de estribos de corte, columna interior.**
>
> ![](../figuras/fig-C8.7.6c.jpg)
>
> *Descripción de las figuras:* (c) estribos cerrados dispuestos alrededor de las barras longitudinales de la losa. (d) Columna interior, planta y alzado: líneas de estribos en las cuatro direcciones desde la columna; el primer estribo a ≤ $d/2$ de la cara de la columna, separación $s \le d/2$, separación entre ramas ≤ $2d$. Se indican la sección crítica a través de la armadura de corte de la losa (primera fila de ramas de los estribos, a $d/2$ de la columna) y la sección crítica fuera de la zona de armadura de corte (poligonal a $d/2$ del último estribo).
>
> **Figura C 8.7.6(e). Disposición de estribos de corte, columna de borde.**
>
> ![](../figuras/fig-C8.7.6e.jpg)
>
> *Descripción de la figura:* planta y alzado de una columna de borde con líneas de estribos en tres direcciones (a lo largo del borde y hacia el interior). El primer estribo a ≤ $d/2$ de la cara de la columna, separación $s \le d/2$, separación entre ramas ≤ $2d$. Se indican la sección crítica ABCD a través de la armadura de corte (a $d/2$) y la sección crítica fuera de la zona de armadura de corte de la losa (a $d/2$ del último estribo).

**8.7.6.1.** Se permiten como armadura de corte estribos de una rama, estribos en U simples y múltiples y estribos cerrados.

**8.7.6.2.** El anclaje y geometría de los estribos deben cumplir con el artículo 25.7.1.

**8.7.6.3.** Cuando se utilicen estribos, su ubicación y separación deben cumplir con la Tabla 8.7.6.3.

**Tabla 8.7.6.3. Ubicación del primer estribo y límites de la separación**

| Dirección de la medición | Descripción de la medición | Distancia o separación máxima, mm |
|---|---|---|
| Perpendicular a la cara de la columna | Distancia desde la cara de la columna al primer estribo | $d/2$ |
| Perpendicular a la cara de la columna | Separación entre estribos | $d/2$ |
| Paralelo a la cara de la columna | Separación entre las ramas verticales de los estribos | $2d$ |

### 8.7.7. Armadura de corte – Pernos con cabeza

> **Comentario C 8.7.7.** Armadura de corte – Pernos con cabeza. Usar ensamblajes para pernos con cabeza como armadura de corte en losas requiere especificar el diámetro del fuste del perno, la separación de los pernos y la altura de los ensamblajes para cada aplicación en particular.
>
> Los ensayos (ACI 421.1R) muestran que los pernos verticales anclados mecánicamente lo más cerca posible de la parte superior e inferior de la losa son efectivos para resistir el corte por punzonamiento. Los límites de toda la altura especificada logran este objetivo y aportan a la vez una tolerancia razonable al especificar esa altura como se muestra en la Figura C 20.5.1.3.6.
>
> En comparación con la rama de un estribo con dobleces en los extremos, un perno tiene menor deslizamiento, y por lo tanto produce fisuras de corte más finas. Este mejor comportamiento da como resultado mayores límites para la capacidad al corte y separación entre las líneas periféricas de los pernos con cabeza. Las distribuciones típicas de los pernos con cabeza se aprecian en la Figura C 8.7.7. La sección crítica más allá de la armadura de corte en general tiene forma poligonal. Las ecuaciones para calcular las tensiones de corte en cada sección se dan en ACI 421.1R.

**8.7.7.1.** Se permite colocar pernos con cabeza perpendicularmente al plano de la losa como armadura de corte.

**8.7.7.1.1.** La altura total del ensamblaje del perno con cabeza no debe ser menor que el espesor de la losa menos la suma de (a) hasta (c):

(a) El recubrimiento de hormigón de la armadura superior a flexión.

(b) El recubrimiento de hormigón en la platina de base.

(c) La mitad del diámetro de la barra de la armadura a tracción por flexión.

**8.7.7.1.2.** La ubicación y separación de los pernos con cabeza deben cumplir con la Tabla 8.7.7.1.2.

**Tabla 8.7.7.1.2. Ubicación de los pernos con cabeza y límites de separación**

| Dirección de la medición | Descripción de la medición | Condición | Distancia o separación máxima, mm |
|---|---|---|---|
| Perpendicular a la cara de la columna | Distancia entre la cara de la columna y la primera línea periférica de pernos con cabeza | Todas | $d/2$ |
| Perpendicular a la cara de la columna | Separación constante entre las líneas periféricas de los pernos con cabeza | Losas no pretensadas con $v_u \le \phi 0{,}5\sqrt{f'_c}$ | $3d/4$ |
| Perpendicular a la cara de la columna | Separación constante entre las líneas periféricas de los pernos con cabeza | Losas no pretensadas con $v_u > \phi 0{,}5\sqrt{f'_c}$ | $d/2$ |
| Perpendicular a la cara de la columna | Separación constante entre las líneas periféricas de los pernos con cabeza | Losas pretensadas que cumplen con 22.6.5.4 | $3d/4$ |
| Paralelo a la cara de la columna | Separación entre los pernos con cabeza adyacentes en la línea perimetral más cercana a la cara de la columna | Todas | $2d$ |

> **Comentario C 8.7.7.1.2.** La separación especificada entre las líneas periféricas de la armadura de corte está justificada por ensayos (ACI 421.1R). El espacio libre entre las cabezas de los pernos debería ser el adecuado para permitir la colocación de la armadura de flexión.
>
> **Figura C 8.7.7. Secciones críticas y disposiciones típicas de pernos con cabeza para armadura de corte.**
>
> ![](../figuras/fig-C8.7.7.jpg)
>
> *Descripción de la figura:* plantas de columna interior, de borde y de esquina con líneas de pernos con cabeza (pernos con base común) dispuestos perpendicularmente a las caras de la columna. Primera línea periférica a ≤ $d/2$ de la cara de la columna; separación $s$ entre líneas periféricas; separación ≤ $2d$ (típ.) entre pernos de la línea más cercana a la columna. Secciones críticas para corte a $d/2$ de la cara de la columna y a $d/2$ de la línea periférica de los pernos más externos. $A_v$ = área de la sección transversal de los pernos sobre cualquier línea periférica (sección A-A).

## 8.8. Sistema nervurado en dos direcciones no pretensadas

> **Comentario C 8.8.** Sistema nervurado en dos direcciones no pretensadas. 8.8.1. Generalidades
>
> Las limitaciones empíricas de tamaño y de separación para la construcción nervurada en dos direcciones no pretensada se basan en el comportamiento satisfactorio observado en el pasado usando encofrados estándar para este tipo de construcción. Para la construcción pretensada de este sistema, esta sección puede servir de guía.

### 8.8.1. Generalidades

**8.8.1.1.** La construcción nervurada no pretensada en dos direcciones consiste en una combinación monolítica de nervaduras regularmente espaciadas y una losa colocada en la parte superior, diseñadas para actuar en dos direcciones ortogonales.

**8.8.1.2.** El ancho de las nervaduras no debe ser menor de 100 mm en cualquier ubicación en su altura.

**8.8.1.3.** La altura total de las nervaduras no debe ser mayor de 3,5 veces su ancho mínimo.

**8.8.1.4.** La separación libre entre las nervaduras no debe exceder de 750 mm.

> **Comentario C 8.8.1.4.** Se requiere un límite para la separación máxima de las nervaduras debido a los requisitos que permiten mayores resistencias al corte y un recubrimiento de hormigón menor para la armadura en estos elementos repetitivos relativamente pequeños.

**8.8.1.5.** Se permite tomar V_c como 1,1 veces los valores calculados en el artículo 22.5.

> **Comentario C 8.8.1.5.** El incremento en la resistencia al corte se justifica por: 1) el comportamiento satisfactorio de construcciones con losas nervadas diseñadas con resistencias calculadas más altas al corte especificadas en anteriores ediciones del Reglamento, las cuales permitían tensiones de corte comparables y 2) el potencial de redistribución de las sobrecargas locales a los nervios adyacentes.

**8.8.1.6.** Para la integridad estructural, al menos una barra de la parte inferior en cada nervadura debe ser continua y debe anclarse para desarrollar f_y en la cara de los apoyos.

**8.8.1.7.** El área de armadura perpendicular a las nervaduras debe cumplir la resistencia requerida por flexión, considerando las concentraciones de carga y debe ser al menos igual a la armadura para contracción y temperatura requerida en el artículo 24.4.

**8.8.1.8.** La construcción de nervaduras en dos direcciones que no cumplan con las limitaciones de los artículos 8.8.1.1 hasta 8.8.1.4, deben diseñarse como losas y vigas.

### 8.8.2. Sistema nervurados con aligeramientos estructurales

**8.8.2.1.** Cuando se empleen aligeramientos permanentes cerámicos o de hormigón, que tengan una resistencia unitaria a la compresión por lo menos igual al f'_c de las nervaduras, se deben aplicar los artículos 8.8.2.1.1 y 8.8.2.1.2.

**8.8.2.1.1.** El espesor de la losa de hormigón sobre los aligeramientos no debe ser menor que 1/12 de la

distancia libre entre las nervaduras ni menor que 40 mm.

**8.8.2.1.2.** Se permite incluir la pared vertical del elemento de aligeramiento que está en contacto con la nervadura en los cálculos de resistencia al corte y momento negativo. Ninguna otra parte de los aligeramientos debe incluirse en los cálculos de resistencia.

### 8.8.3. Sistema de nervaduras con otros aligeramientos

**8.8.3.1.** Cuando se utilicen encofrados removibles o aligeramientos que no cumplan con el artículo 8.8.2.1, el espesor de la losa superior no debe ser menor que 1/12 de la distancia libre entre las nervaduras ni menor que 50 mm.

## 8.9. Construcción de losas izadas

**8.9.1.** En losas construidas con el método de losas izadas (“lift-slab”) donde no es práctico pasar los cordones, como indica el artículo 8.7.5.6.1, o las barras inferiores a través de la columna como lo requiere el artículo 8.7.4.2 ó 8.7.5.6.3, al menos dos cordones de postesado o dos barras o alambres adherentes inferiores, en cada dirección, deben pasar a través de los ganchos de izado tan cerca de la columna como sea posible y deben ser continuos o empalmarse con empalmes mecánicos o soldados de acuerdo con el artículo 25.5.7 o con empalmes por yuxtaposición Clase B a tracción de acuerdo con el artículo 25.5.2. En las columnas exteriores, la armadura debe anclarse en los ganchos de izado.
