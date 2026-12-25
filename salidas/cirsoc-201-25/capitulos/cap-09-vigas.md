# Capítulo 9. Vigas

*Reglamento CIRSOC 201-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 189–216.*

## 9.1. Alcance

**9.1.1.** Este Capítulo debe aplicarse al diseño de vigas no pretensadas y pretensadas, incluyendo:

(a) Vigas de elementos compuestos de hormigón construidos en etapas diferentes, pero interconectados de manera que respondan a las cargas como una sola unidad

(b) Sistemas de viguetas en una dirección de acuerdo con el artículo 9.8

(c) Vigas de gran altura de acuerdo con el artículo 9.9.

> **Comentario C 9.1.1.** Las vigas estructurales compuestas de hormigón y acero no forman parte del alcance de este capítulo. Hasta tanto se emita un documento al respecto, se recomienda consultar el AISC 360, el cual cubre los requisitos de diseño para vigas compuestas.

## 9.2. Generalidades

### 9.2.1. Materiales

**9.2.1.1.** Las propiedades de diseño para el hormigón deben cumplir con los requisitos del Capítulo 19.

**9.2.1.2.** Las propiedades de diseño para el acero de armadura deben cumplir con los requisitos del Capítulo 20.

**9.2.1.3.** El material, dimensionamiento y detallado de insertos embebidos en el hormigón deben cumplir con el artículo 20.6.

### 9.2.2. Conexión a otros elementos

**9.2.2.1.** Para el hormigón construido en obra, los nudos viga-columna y losa-columna deben cumplir con los requisitos del Capítulo 15.

**9.2.2.2.** Para hormigón prefabricado, las conexiones deben cumplir con los requisitos de transferencia de fuerzas del artículo 16.2.

### 9.2.3. Estabilidad

**9.2.3.1.** Cuando una viga no se encuentra arriostrada lateralmente de manera continua, se deben cumplir con (a) y (b):

(a) La separación entre los arriostramientos laterales no debe exceder 50 veces el menor ancho del ala o cara de compresión.

(b) La separación entre los arriostramientos laterales debe tener en cuenta los efectos de cargas excéntricas.

> **Comentario C 9.2.3.1.** Ensayos (Hansell and Winter 1959; Sant and Bletzacker 1961) han demostrado que las vigas de hormigón armado sin arriostramientos laterales, aun cuando sean muy altas y delgadas, no fallan prematuramente por pandeo lateral, siempre y cuando las vigas se carguen sin excentricidad lateral que cause torsión.
>
> Las vigas sin arriostramientos laterales con frecuencia se cargan excéntricamente o con una ligera inclinación. Las tensiones y las deformaciones producidas por estas cargas son perjudiciales en vigas delgadas y altas con distancia apreciable entre arriostramientos laterales. Pueden necesitarse arriostramientos laterales con separaciones menores de 50b debido a estas condiciones de carga.

**9.2.3.2.** En vigas pretensadas, debe considerarse la posibilidad de pandeo de almas y alas delgadas. Si hay contacto intermitente entre la armadura de pretensado y una vaina de mayor tamaño de la necesaria, debe considerarse la posibilidad de que ocurra pandeo del elemento entre puntos de contacto.

> **Comentario C 9.2.3.2.** En elementos postesados donde la armadura pretensada está intermitentemente en contacto con una vaina de mayor tamaño de la necesaria, el elemento se puede pandear debido a la fuerza axial de pretensado, ya que el elemento puede desplazarse lateralmente mientras que la armadura pretensada no lo hace. Si la armadura pretensada está en contacto continuo con el elemento que está siendo pretensado, o si es parte de un cordón no adherido en el cual el tamaño de la envoltura no es mucho mayor que la armadura de pretensado, no es posible que la fuerza de pretensado haga fallar el elemento por pandeo.

### 9.2.4. Sistema de vigas T

**9.2.4.1.** En la construcción de vigas T, el ala y el alma de hormigón deben construirse monolíticamente o deben estar efectivamente unidas entre sí de acuerdo con el artículo 16.4.

> **Comentario C 9.2.4.1.** Para sistemas monolíticos o totalmente compuestos, las vigas incluyen porciones de losa actuando como alas.

**9.2.4.2.** El ancho efectivo del ala debe cumplir con el artículo 6.3.2.

**9.2.4.3.** En las alas de vigas T donde la armadura principal a flexión de la losa es paralela al eje longitudinal de la viga, la armadura de las alas perpendicular al eje longitudinal de la viga debe cumplir con el artículo 7.5.2.3.

> **Comentario C 9.2.4.3.** Ver artículo C 7.5.2.3.

**9.2.4.4.** Para el diseño a torsión de acuerdo con 22.7, el ancho sobresaliente del ala utilizado para calcular A_{cp}, A_g y p_{cp} debe cumplir con (a) y (b):

(a) El ancho sobresaliente del ala debe incluir la parte de la losa que está situada a cada lado de la viga hasta una distancia igual a la proyección de la viga por encima y por debajo de la losa, la que sea mayor, pero no debe ser mayor que cuatro veces el espesor de la losa.

(b) El ancho sobresaliente del ala puede despreciarse cuando el parámetro A_{cp}^2 / p_{cp} para las secciones macizas o A_g^2 / p_{cp} para las secciones huecas, calculado para una viga con alas, es menor al calculado para la misma viga ignorando las alas.

> **Comentario C 9.2.4.4.** La Figura C 9.2.4.4 muestra dos ejemplos de la parte de losa que debe ser considerada en el diseño a torsión.
>
> **Figura C 9.2.4.4. Ejemplos de la parte de losa que debe incluirse en el diseño para torsión.**
>
> ![](../figuras/fig-C9.2.4.4.jpg)
>
> *Descripción de la figura:* (arriba) viga interior: la porción de losa incluida tiene un ancho total $b_w + 2h_b \le b_w + 8h_f$, donde $h_b$ es la proyección de la viga por debajo de la losa y $h_f$ el espesor de la losa. (abajo) viga de borde: la losa incluida se extiende a un solo lado una distancia $h_b \le 4h_f$.

## 9.3. Límites de diseño

### 9.3.1. Altura mínima de la viga

**9.3.1.1.** Para las vigas no pretensadas que no soporten ni estén ligadas a cerramientos u otro tipo de elementos susceptibles de dañarse debido a flechas grandes, la altura total de la viga, h, no debe ser menor que los límites dados en la Tabla 9.3.1.1, a menos que se cumplan los límites de las flechas calculadas del artículo 9.3.2.

**Tabla 9.3.1.1. Altura mínima de vigas no pretensadas**

| Condición de apoyo | Altura mínima, $h$ ⁽¹⁾ |
|---|---|
| Simplemente apoyada | $\ell/16$ |
| Con un extremo continuo | $\ell/18{,}5$ |
| Ambos extremos continuos | $\ell/21$ |
| En voladizo | $\ell/8$ |

⁽¹⁾ Los valores son aplicables al hormigón de peso normal y f_y = 420 MPa. Para otros casos, la altura mínima h debe modificarse de acuerdo con los artículos 9.3.1.1.1 a 9.3.1.1.3, según corresponda.

> **Comentario C 9.3.1.1.** Para la aplicación de estos requisitos a vigas de hormigón compuestas ver artículo C 9.3.2.2.

**9.3.1.1.1.** Para f_y distinto de 420 MPa, los valores de la Tabla 9.3.1.1 deben multiplicarse por $\left(0{,}4 + \dfrac{f_y}{700}\right)$.

> **Comentario C 9.3.1.1.1.** La modificación según f_y es aproximada. No obstante, debería conducir a resultados conservadores para las cuantías típicas de armadura y valores de f_y entre 220 y 500 MPa.

**9.3.1.1.2.** Para vigas no pretensadas construidas con hormigón liviano con densidad w_c dentro del intervalo entre 1400 y 2000 kg/m^3, los valores de la Tabla 9.3.1.1 deben multiplicarse por el mayor entre (a) y (b):

(a) 1,65 – 0,0003 w_c (b) 1,09

> **Comentario C 9.3.1.1.2.** La modificación propuesta para el hormigón liviano se basa en los resultados y comentarios que se detallan en el ACI 213R.

**9.3.1.1.3.** Para vigas compuestas no pretensadas construidas con una combinación de hormigón liviano y hormigón de peso normal, apuntaladas durante su construcción y donde el hormigón liviano se encuentra en compresión, se debe aplicar el modificador del artículo 9.3.1.1.2.

**9.3.1.2.** Se puede incluir el espesor de la capa de terminación de hormigón en la altura h siempre y cuando se construya monolíticamente con la viga o cuando la capa de terminación se diseñe como compuesto con la viga, de acuerdo con el artículo 16.4.

### 9.3.2. Límites de las flechas calculadas

**9.3.2.1.** Para las vigas no pretensadas que no cumplen con el artículo 9.3.1 y para vigas pretensadas, las flechas inmediatas y a largo plazo se deben calcular de acuerdo con 24.2 y no deben exceder los límites del artículo 24.2.2.

**9.3.2.2.** Para vigas de hormigón compuestas no pretensadas que cumplen con el artículo 9.3.1, no se necesita calcular las flechas que ocurren después de que el elemento se vuelve compuesto. Las flechas que ocurren antes que el elemento se vuelva compuesto deben calcularse, excepto si la altura del elemento antes de la acción compuesta también cumple con el artículo 9.3.1.

> **Comentario C 9.3.2.2.** Los límites de la Tabla 9.3.1.1 se aplican a toda la altura de las vigas compuestas no pretensadas apuntaladas durante la construcción cuando, después de retirar los apoyos temporales el peso propio es resistido por toda la sección compuesta. En construcción no apuntalada, la altura de la viga bajo estudio depende de si la flecha se considera antes o después de lograr una acción compuesta efectiva.
>
> Se deberían considerar las flechas adicionales, debidas a fluencia lenta y contracción excesivas, generadas por cargarlas prematuramente. Esto es especialmente importante a edades tempranas cuando el contenido de humedad es alto y la resistencia es baja.
>
> La transferencia del corte horizontal por adherencia directa es importante cuando se deben evitar las flechas excesivas por deslizamiento. Las llaves de corte son un medio para transferir el corte, pero no actúan hasta que el deslizamiento ocurre.

### 9.3.3. Límite de la deformación específica de la armadura en vigas no pretensadas

**9.3.3.1.** Las vigas no pretensadas, con P_u ≤ 0,10f'_cA_g, deben ser controladas por tracción de acuerdo con la Tabla 21.2.2.

> **Comentario C 9.3.3.1.** El efecto de esta limitación es restringir la cuantía de armadura en vigas no pretensadas para mitigar el comportamiento frágil a flexión en caso de ocurrir una sobrecarga. Esta limitación no aplica a vigas pretensadas. Con anterioridad, se especificaba una deformación específica mínima de 0,004 para elementos a flexión no pretensados. Posteriormente, este límite se revisó para exigir que la sección sea controlada por tracción.

### 9.3.4. Límites de las tensiones en vigas pretensadas

**9.3.4.1.** Las vigas pretensadas se deben clasificar como Clases U, T o C de acuerdo con el artículo 24.5.2.

**9.3.4.2.** Las tensiones en las vigas pretensadas inmediatamente después de transferencia y bajo cargas de servicio no deben exceder las tensiones admisibles de los artículos 24.5.3 y 24.5.4.

## 9.4. Resistencia requerida

### 9.4.1. Generalidades

**9.4.1.1.** La resistencia requerida se debe calcular de acuerdo con las combinaciones de mayoración de carga del Capítulo 5.

**9.4.1.2.** La resistencia requerida se debe calcular de acuerdo con los procedimientos de análisis del Capítulo 6.

**9.4.1.3.** Para vigas pretensadas, los efectos de las reacciones inducidas por el pretensado deben tenerse en cuenta de acuerdo con el artículo 5.3.11.

### 9.4.2. Momento mayorado

**9.4.2.1.** En vigas construidas integralmente con sus apoyos, se puede calcular M_u en los apoyos en la cara de estos.

### 9.4.3. Corte mayorado

**9.4.3.1.** En vigas construidas integralmente con sus apoyos, V_u puede calcularse en la cara del apoyo.

**9.4.3.2.** Las secciones ubicadas entre la cara de apoyo y una sección crítica localizada a d de la cara del apoyo en vigas no pretensadas y a h/2 de la cara del apoyo en vigas pretensadas, se pueden diseñar para el V_u en la sección crítica si se cumplen todas las condiciones de (a) hasta (c):

(a) La reacción del apoyo en dirección del corte aplicado introduce compresión en la zona extrema de la viga.

(b) Las cargas se aplican sobre, o cerca, de la cara superior de la viga.

(c) No se aplica ninguna carga concentrada entre la cara del apoyo y la sección crítica.

> **Comentario C 9.4.3.2.** La fisura inclinada más cercana al apoyo de la viga en la Figura C 9.4.3.2a se extiende hacia arriba desde la cara del apoyo y alcanza la zona de compresión a una distancia de aproximadamente d medida desde la cara del apoyo. Si las cargas se aplican en la parte superior de la viga, los estribos que atraviesan esta fisura solo deben resistir el esfuerzo de corte debido a las cargas que actúan más allá de d (cuerpo libre a la derecha en la Figura C 9.4.3.2a). Las cargas aplicadas a la viga entre la cara del apoyo y el punto a una distancia d medida desde la cara se transfieren directamente al apoyo por compresión en el alma en la zona localizada por encima de la fisura. Consecuentemente, el Reglamento permite que se diseñe para la fuerza máxima de corte mayorado V_u a una distancia d del apoyo para vigas no pretensadas, y a una distancia h/2 para vigas pretensadas.
>
> En la Figura C 9.4.3.2b se muestran cargas que actúan cerca de la cara inferior de la viga. En este caso, la sección crítica está en la cara del apoyo. Las cargas que actúan cerca del apoyo deberían transferirse a través de la fisura inclinada que se extiende hacia arriba desde la cara del apoyo. El esfuerzo de corte que actúa en la sección crítica debería incluir todas las cargas aplicadas por debajo de la fisura inclinada potencial.
>
> Las condiciones típicas de apoyo donde se puede utilizar el esfuerzo de corte a una distancia d del apoyo incluyen:
>
> (a) Vigas sostenidas por un apoyo en la base de la viga, tales como la que se muestra en la Figura C 9.4.3.2(c).
>
> (b) Vigas unidas monolíticamente a columnas, como se muestra en la Figura C 9.4.3.2(d).
>
> Las condiciones típicas de apoyo donde la sección crítica se localiza en la cara de apoyo incluyen:
>
> (a) Vigas unidas a un elemento de apoyo en tracción, tales como se ilustra en la Figura C 9.4.3.2(e). También debería calcularse el corte dentro de la conexión y colocarse armadura especial en las esquinas.
>
> (b) Vigas en las cuales las cargas no están aplicadas sobre o cerca de la cara superior del elemento como se comentó previamente e ilustró en la Figura C 9.4.3.2b.
>
> (c) Vigas cargadas de tal manera que el corte en las secciones entre el apoyo y una distancia d difieren radicalmente del corte a una distancia d. Esto se presenta comúnmente en ménsulas y en vigas en las cuales hay una carga concentrada cerca del apoyo, tal como se muestra en la Figura C 9.4.3.2(f).
>
> **Figura C 9.4.3.2a. Diagramas de cuerpo libre del extremo de la viga.**
>
> **Figura C 9.4.3.2b. Ubicación de la sección crítica de corte en una viga cargada cerca de su cara inferior.**
>
> **Figura C 9.4.3.2 (c), (d), (e) y (f). Condiciones típicas del apoyo para localizar el esfuerzo de corte mayorado $V_u$.**
>
> ![](../figuras/fig-C9.4.3.2.jpg)
>
> *Descripción de las figuras:* (a) extremo de viga apoyado (reacción $R$): la sección crítica se ubica a una distancia $d$ de la cara del apoyo; el diagrama de cuerpo libre muestra la fuerza de compresión $C$, la de tracción $T$, la contribución de los estribos $\sum A_v f_{yt}$ que cruzan la fisura inclinada, y $V$, $M$ en la sección. (b) viga cargada cerca de su cara inferior (repisa de la viga): la sección crítica se ubica en la cara del apoyo. (c) viga apoyada sobre una columna con carga aplicada en la cara superior: $V_u$ a distancia $d$ de la cara del apoyo. (d) vigas que llegan a una columna interior: $V_u$ a distancia $d$ de cada cara. (e) viga colgada de un elemento traccionado: $V_u$ en la cara del apoyo. (f) viga con una carga concentrada aplicada dentro de la distancia $d$ desde la cara del apoyo: $V_u$ en la cara del apoyo.

### 9.4.4. Torsión mayorada

**9.4.4.1.** A menos que se determine por medio de un análisis más exacto, se permite tomar las cargas torsionales provenientes de una losa como uniformemente distribuidas a lo largo de la viga.

**9.4.4.2.** En vigas construidas monolíticamente con sus apoyos, se permite calcular T_u en la cara de apoyo.

**9.4.4.3.** Las secciones ubicadas entre la cara de apoyo y una sección crítica ubicada a d de la cara del apoyo en vigas no pretensadas, y a h/2 de la cara del apoyo en vigas pretensadas, se pueden diseñar para T_u en esa sección crítica a menos que ocurra un momento torsor concentrado dentro de esa distancia. En tal caso, la sección crítica de diseño debe ser la cara del apoyo.

> **Comentario C 9.4.4.3.** Es frecuente el caso de vigas que se unan a un lado de vigas principales cerca del apoyo de éstas. En este caso, un esfuerzo de corte y un momento torsor concentrados son aplicados a la viga principal.

**9.4.4.4.** Se permite reducir T_u de acuerdo con el artículo 22.7.3.

## 9.5. Resistencia de cálculo

### 9.5.1. Generalidades

**9.5.1.1.** Para cada combinación de mayoración de carga aplicable, la resistencia de cálculo en todas las secciones debe cumplir con φS_n ≥ U incluyendo de (a) hasta (d). Debe tenerse en cuenta la interacción entre los efectos de las cargas.

(a) φM_n ≥ M_u

(b) φV_n ≥ V_u

(c) φT_n ≥ T_u

(d) φP_n ≥ P_u

> **Comentario C 9.5.1.1.** Las condiciones de diseño del artículo 9.5.1.1(a) hasta (d) indican las fuerzas y momentos típicos que deben considerarse. No obstante, el requisito general φS_n ≥ U indica que todas las fuerzas y momentos que sean relevantes para una estructura dada deben tenerse en cuenta.

**9.5.1.2.** El valor de φ debe ser el dado en el artículo 21.2.

### 9.5.2. Momento

**9.5.2.1.** Cuando P_u < 0,10f'_cA_g, se debe calcular M_n de acuerdo con el artículo 22.3.

**9.5.2.2.** Cuando P_u ≥ 0,10f'_cA_g, se debe calcular M_n de acuerdo con el artículo 22.4.

> **Comentario C 9.5.2.2.** En las vigas que resistan fuerzas axiales significativas se requiere considerar los efectos combinados de fuerzas axiales y momentos. No es necesario que estas vigas cumplan con los requisitos del Capítulo 10, pero deben cumplir con los requisitos adicionales para estribos cerrados o zunchos en espiral definidos en la Tabla 22.4.2.1. Para vigas esbeltas con cargas axiales significativas, se deberían considerar los efectos de la esbeltez, como se requiere para las columnas en el artículo 6.2.5.

**9.5.2.3.** En las vigas pretensadas, los cordones externos se deben considerar como cordones no adheridos a los efectos de calcular la resistencia a flexión, a menos que los cordones externos estén efectivamente adheridos a la sección de hormigón en toda su longitud.

### 9.5.3. Corte

**9.5.3.1.** V_n debe calcularse de acuerdo con el artículo 22.5.

**9.5.3.2.** En vigas de hormigón compuestas, la resistencia a corte horizontal V_{nh} debe calcularse de acuerdo con el artículo 16.4.

### 9.5.4. Torsión

**9.5.4.1.** Si T_u < φT_{th}, donde T_{th} está dado en el artículo 22.7, se pueden despreciar los efectos de la torsión. En este caso no es necesario cumplir con los requisitos para armadura mínima del artículo 9.6.4 ni los requisitos de armado de los artículos 9.7.5 y 9.7.6.3.

**9.5.4.2.** T_n debe calcularse de acuerdo con el artículo 22.7.

**9.5.4.3.** La armadura longitudinal y transversal requerida por torsión debe agregarse a la necesaria para V_u, M_u y P_u que actúan en combinación con la torsión.

> **Comentario C 9.5.4.3.** Los requisitos de armadura para torsión y armadura para corte se suman y se deben colocar estribos, como mínimo en la cantidad total requerida. Dado que el área de armadura A_v para corte se define en términos de todas las ramas de un estribo dado, mientras que el área de armadura. A_t para torsión se define en términos de una sola rama, la suma del área de armadura transversal se realiza de la siguiente manera:
>
> $$ \text{Total}\left(\frac{A_{v+t}}{s}\right) = \frac{A_v}{s} + 2\,\frac{A_t}{s} \tag{C 9.5.4.3} $$
>
> Si un grupo de estribos tiene más de dos ramas para corte, sólo las ramas adyacentes a los costados de la viga se incluyen en la suma, dado que las ramas interiores no son efectivas para resistir torsión.
>
> La armadura longitudinal requerida para torsión se suma en cada sección a la armadura requerida para la flexión que actúa simultáneamente con la torsión. La armadura longitudinal se determina entonces para esta suma, pero no debería ser menor que la cantidad requerida para el momento flexor máximo en esa sección si éste excede el momento que actúa simultáneamente con la torsión. Si el momento flexor máximo se produce en una sección, por ejemplo, en el centro de la luz, mientras que la torsión máxima se produce en otra, tal como el apoyo, el acero longitudinal total requerido puede ser menor que el obtenido sumando el máximo acero por flexión más el máximo acero para torsión. En tal caso, el acero longitudinal requerido se evalúa en varias ubicaciones.

**9.5.4.4.** En vigas pretensadas, el área total de la armadura longitudinal, A_s y A_{ps}, en cada sección, debe ser la diseñada para resistir el momento M_u en dicha sección más una fuerza concéntrica longitudinal adicional de tracción igual a A_ℓ f_y calculada en base al valor de T_u en esa sección.

> **Comentario C 9.5.4.4.** La torsión produce una fuerza axial de tracción en la armadura longitudinal equilibrada por la fuerza en los puntales diagonales a compresión del hormigón. En vigas no pretensadas, la fuerza de tracción debe ser resistida por la armadura longitudinal que tiene una resistencia axial a tracción de A_ℓ f_y. Esta armadura es adicional a la armadura por flexión requerida y se distribuye uniformemente dentro y alrededor del perímetro de la armadura transversal cerrada de manera que la resultante A_ℓ f_y actúe a lo largo del eje del elemento.
>
> En una viga pretensada, se puede seguir el mismo procedimiento (colocar barras adicionales de armadura con una resistencia A_ℓ f_y), o utilizando la sobre resistencia aportada por el acero de pretensado para resistir parte de la fuerza axial A_ℓ f_y. La tensión en el acero pretensado para el estado de resistencia nominal está en el intervalo entre f_{se} y f_{ps}. Una parte de la fuerza A_ℓ f_y puede ser resistida por la fuerza A_{ps} Δf_{pt} en la armadura de pretensado. La tensión requerida para resistir el momento de flexión puede calcularse como M_u / (φ0,9d_pA_{ps}). Para cordones pretesados, la tensión que puede ser desarrollada cerca del extremo libre del cordón puede calcularse usando el procedimiento ilustrado en la Figura C 25.4.8.3.

**9.5.4.5.** Se permite reducir el área de armadura longitudinal para torsión en la zona de compresión en una cantidad igual a M_u / (0,9d f_y), cuando M_u ocurre en esa sección simultáneamente con T_u, pero el área de armadura longitudinal no debe ser menos que el mínimo requerido por el artículo 9.6.4.

> **Comentario C 9.5.4.5.** La tracción longitudinal debida a torsión se compensa en parte por la compresión en la zona de compresión por flexión, permitiendo una reducción en el acero longitudinal para torsión requerido en la zona de compresión.

**9.5.4.6.** Para secciones macizas, con una relación, h / b_t ≥ 3, se puede utilizar otro procedimiento de diseño alternativo, siempre y cuando su aplicabilidad se haya demostrado por análisis y concordancia con resultados de ensayos de alcance apropiado. No hay necesidad de cumplir los requisitos de armadura mínima del artículo 9.6.4, pero sí se deben cumplir los requisitos de armado de los artículos 9.7.5 y 9.7.6.3.

> **Comentario C 9.5.4.6.** Un ejemplo de una alternativa de diseño que cumple con este requisito se encuentra en Zia and Hsu (2004), que ha sido extensa y exitosamente usada en el diseño de vigas dintel prefabricadas pretensadas con h / b_t ≥ 3 y con estribos cerrados. La séptima edición del PCI Design Handbook (PCI MNL-120) describe el procedimiento de Zia and Hsu (2004). Este procedimiento fue verificado experimentalmente por medio de los ensayos descritos en Klein (1986).

**9.5.4.7.** Para las secciones macizas prefabricadas con una relación h / b_t ≥ 4,5, se puede utilizar otro procedimiento de diseño alternativo y armadura abierta en el alma, siempre y cuando la aplicabilidad del procedimiento y armadura se hayan demostrado por análisis y concordancia con resultados de ensayos experimentales de alcance apropiado. No hay necesidad de cumplir los requisitos de armadura mínima del artículo 9.6.4 ni los requisitos de armado de los artículos 9.7.5 y 9.7.6.3.

> **Comentario C 9.5.4.7.** El programa experimental descrito por Lucier et al. (2011a) demuestra que armadura del alma abierta apropiadamente detallada es una alternativa efectiva y segura en lugar de los estribos cerrados tradicionalmente utilizados en vigas dintel prefabricadas con h / b_t ≥ 4,5. Lucier et al. (2011b) presentan un procedimiento de diseño que cumple con los requisitos de la presente sección para vigas dintel esbeltas y describen los límites bajo las cuales el procedimiento es aplicable.

## 9.6. Límites de la armadura

### 9.6.1. Armadura mínima para flexión en vigas no pretensadas

**9.6.1.1.** Se debe colocar un área mínima de armadura para flexión A_{s,min} en toda sección donde el análisis requiera armadura a tracción.

> **Comentario C 9.6.1.1.** Este requisito tiene la intención de que la resistencia a flexión exceda la resistencia de fisuración con un margen apropiado. El objetivo es producir una viga que sea capaz de sostener la carga después del comienzo de la fisuración por flexión, con fisuración y flechas visibles, de modo que adviertan de una posible sobrecarga. Las vigas con menor cuantía de armadura pueden sufrir fallas repentinas al comienzo de la fisuración por flexión.
>
> En la práctica, este requisito controla solamente el diseño de la armadura para aquellas vigas que, por razones arquitectónicas u otras, tienen sección transversal mayor a la requerida por las consideraciones de resistencia. Cuando la cuantía de armadura en tracción es pequeña, el momento resistente calculado como sección de hormigón armado, usando un análisis de sección fisurada, resulta menor que el correspondiente al de una sección de hormigón simple, calculada a partir de su módulo de rotura. La falla en este caso puede ocurrir con la primera fisuración y ser repentina y sin advertencia. Para evitar dicha falla, se requiere una cantidad mínima de armadura de tracción, tanto en las regiones de momento positivo como negativo.

**9.6.1.2.** A_{s,min} debe ser mayor que (a) y (b), excepto en lo dispuesto en el artículo 9.6.1.3. Para una viga estáticamente determinada con el ala en tracción, el valor de b_w debe tomarse como el menor entre b_f y 2b_w. El valor de f_y debe limitarse a un máximo de 500 MPa.

0,25√f'c (a) bw d fy

1,4 (b)_{fy} bw d

> **Comentario C 9.6.1.2.** Cuando el ala de una sección está en tracción, la cantidad de armadura a tracción necesaria para lograr que la resistencia de la sección de hormigón armado sea igual a la de una sección no armada, es alrededor del doble de la correspondiente en una sección rectangular o de la correspondiente en una sección con alas con el ala en compresión. Una mayor cantidad de armadura de tracción mínima es necesaria particularmente en voladizos y otros elementos estáticamente determinados donde no exista la posibilidad de redistribuir los momentos.

**9.6.1.3.** Si el acero A_s colocado en todas las secciones es como mínimo mayor en un tercio que el A_s requerido por el análisis, no es necesario cumplir con los requisitos de los artículos 9.6.1.1 y 9.6.1.2.

### 9.6.2. Armadura mínima para flexión en vigas pretensadas

**9.6.2.1.** En vigas con armadura pretensada adherida, la cantidad total de A_s y A_{ps} debe ser la adecuada para resistir una carga mayorada por lo menos 1,2 veces la carga de fisuración, calculada con el f_r definido en el artículo 19.2.3.

> **Comentario C 9.6.2.1.** Por razones similares, se requiere una cantidad mínima de armadura para flexión como en vigas no pretensadas, tal como se comenta en el artículo C 9.6.1.1.
>
> La falla abrupta a flexión que se produce inmediatamente después de la fisuración no ocurre cuando la armadura pretensada no está adherida (ACI 423R); por lo tanto, este requisito no se aplica a los elementos con cordones no adheridos.

**9.6.2.2.** En vigas con resistencia de cálculo tanto a flexión como a corte de al menos el doble de la resistencia requerida, se permite omitir el cumplimiento del artículo 9.6.2.1.

**9.6.2.3.** En vigas con cordones no adheridos, el área mínima de armadura longitudinal conformada A_{s,min} debe ser:

$$ A_{s,min} = 0,004A_{ct} \tag{9.6.2.3} $$

donde A_{ct} es el área de la parte de la sección transversal localizada entre la cara de tracción en flexión y el centro de gravedad de la sección bruta.

> **Comentario C 9.6.2.3.** El Reglamento requiere una armadura conformada adherida mínima en vigas pretensadas con cordones no adheridos para garantizar un comportamiento a flexión al nivel de resistencia última de la viga y no un comportamiento como arco atirantado, y para limitar el ancho y separación de las fisuras al nivel de cargas de servicio cuando las tensiones de tracción en el hormigón exceden el módulo de ruptura. La colocación de una armadura adherida mínima ayuda a garantizar un comportamiento apropiado en todas las etapas de carga. La cantidad mínima de armadura adherida se basa en investígaciones donde se comparó el comportamiento de vigas postesadas con armadura adherida y no adherida (Mattock et al., 1971). El área de armadura adherida mínima requerida por la ecuación (9.6.2.3) es independiente de la tensión f_y de la armadura.

### 9.6.3. Armadura mínima de corte

**9.6.3.1.** En vigas no pretensadas debe colocarse un área mínima de armadura para corte, A_{v,min}, en todas las secciones donde V_u > φ λ 0,085√f'_c b_w d excepto en los casos dados en la Tabla 9.6.3.1. Para los casos de la tabla, se debe colocar al menos A_{v,min} cuando V_u > φV_c.

**Tabla 9.6.3.1. Casos donde no se requiere $A_{v,min}$ si $V_u \le \phi V_c$**

| Tipo de viga | Condiciones |
|---|---|
| De poca altura | $h \le 250$ mm |
| Integrales con la losa | $h \le$ que el mayor entre $2{,}5t_f$ ó $0{,}5b_w$, y $h \le 600$ mm |
| Construidas con hormigón de peso normal reforzado con fibras de acero, de acuerdo con los artículos 26.4.1.6.1, 26.4.2.2(i) y 26.12, y con $f'_c \le 40$ MPa | $h \le 600$ mm y $V_u \le \phi\,0{,}17\sqrt{f'_c}\,b_w d$ |
| Viguetas en una dirección | De acuerdo con 9.8 |

> **Comentario C 9.6.3.1.** La armadura de corte restringe el crecimiento de fisuras inclinadas y, por consiguiente, aumenta la ductilidad de la viga y advierte sobre peligro de falla. Por el contrario, en un alma sin armadura, la formación de la fisuración inclinada puede conducir directamente a una falla sin advertencia. Esta armadura es muy importante si un elemento es sometido a una fuerza de tracción imprevista o a una sobrecarga.
>
> La excepción para vigas construidas usando hormigón reforzado con fibras de acero intenta dar una alternativa de diseño para la armadura de corte, como se define en el artículo 22.5.8.5, para vigas con armadura longitudinal a flexión en las cuales V_u no excede de φ 0,17√f'_c b_w d. El Capítulo 26 da información y requisitos de diseño que deben incluirse en los documentos de construcción cuando el hormigón reforzado con fibras es utilizado para este propósito. Vigas de hormigón reforzado con fibras de acero con ganchos o plegadas en las cantidades requeridas en el artículo 26.4.2.2(i), han demostradas a través de ensayos de laboratorio tener una resistencia al corte mayor que $0{,}29\sqrt{f'_c}\,b_w d$ (Parra-Montesinos, 2006). No existen datos para el uso de fibras de acero como armadura de corte en elementos de hormigón expuestos a cloruros provenientes de sales descongelantes, sal, agua salada, agua de mar o salpicaduras de esas fuentes. Por lo tanto, cuando se usen fibras de acero como armadura a corte en ambientes corrosivos, debería considerarse protección contra la corrosión.
>
> Las viguetas están excluidas de los requisitos mínimos para la armadura de corte tal como se indica porque existe la posibilidad de que la carga sea compartida entre las zonas débiles y fuertes.
>
> Aún cuando V_u sea menor que φ λ 0,085√f'_c b_w d, es recomendable el empleo de alguna armadura del alma en toda alma delgada de elementos postesados tales como viguetas, losas reticulares, vigas y vigas T, como armadura contra esfuerzos de tracción en el alma resultantes de desviaciones locales en el perfil de diseño del cordón y como soporte para mantener los cordones dentro del perfil de diseño durante la construcción. Cuando no se aportan suficientes soportes, pueden resultar desviaciones locales durante la colocación del hormigón respecto al perfil uniforme parabólico del cordón supuesto en el diseño. En estos casos, las desviaciones de los cordones tienden a enderezarse cuando se tensionan. Este proceso puede imponer grandes tensiones de tracción en el alma y puede desarrollarse fisuración severa cuando no se coloca armadura en el alma. Las curvaturas no intencionales de los cordones, y las tensiones de tracción resultantes en el alma, pueden minimizarse sujetando firmemente los cordones a los estribos que estén rígidamente sostenidos en su sitio por otros elementos de la armadura. La separación máxima recomendada de los estribos, utilizados para este fin, no debe exceder 1,5h ó 1,2 m, lo que sea menor. Si es aplicable, los requisitos de la armadura para corte de los artículos 9.6.3 y 9.7.6.2.2 requerirán separaciones menores de los estribos.
>
> Para cargas repetitivas en vigas, debería tenerse en cuenta en el diseño la posibilidad de que se formen fisuras inclinadas debidas a la tracción diagonal bajo tensiones mucho menores que bajo cargas estáticas. En estos casos, es prudente utilizar por lo menos la armadura mínima para corte dada por el artículo 9.6.3.4, aún en el caso en que los ensayos y cálculos basados en cargas estáticas muestren que no se requiere armadura para corte.

**9.6.3.2.** Para vigas pretensadas, debe colocarse un área mínima de armadura de corte, A_{v,min} en todas las secciones donde V_u > 0,5φV_c exceptuando los casos dados en la Tabla 9.6.3.1. Para estos casos, por lo menos A_{v,min} debe colocarse donde V_u > φV_c.

> **Comentario C 9.6.3.2.** Ver artículo C 9.6.3.1.

**9.6.3.3.** Se permite ignorar los artículos 9.6.3.1 y 9.6.3.2 si se demuestra por medio de ensayos que pueden alcanzarse los valore de M_n y V_n requeridos. Dichos ensayos deben simular los efectos de asentamientos diferenciales, fluencia lenta, contracción, y variación de temperatura, con base en una evaluación realista de la ocurrencia de dichos efectos en condiciones de servicio.

> **Comentario C 9.6.3.3.** Cuando se ensaya una viga para demostrar que sus resistencias a corte y flexión son adecuadas, se conocen las verdaderas dimensiones de la viga y las resistencias de los materiales. Por lo tanto, las resistencias de ensayo se consideran las resistencias nominales V_n y M_n. Considerando estas resistencias como nominales se asegura que, si las resistencias reales de los materiales son menores que las especificadas, o que, si las dimensiones del elemento son diferentes, de manera que conduzcan a una reducción de resistencia, se mantiene un margen satisfactorio de seguridad debido al factor de reducción de resistencia, φ.

**9.6.3.4.** Cuando se requiera armadura para corte y el artículo 9.5.4.1 permita que los efectos de torsión sean despreciados, A_{v,min} debe cumplir con la Tabla 9.6.3.4.

**Tabla 9.6.3.4. $A_{v,min}$ requerido**

| Tipo de viga | | $A_{v,min}/s$ | |
|---|---|---|---|
| No pretensadas y pretensadas con $A_{ps} f_{se} < 0{,}4(A_{ps} f_{pu} + A_s f_y)$ | El mayor de: | $0{,}062\sqrt{f'_c}\,\dfrac{b_w}{f_{yt}}$ | (a) |
| | | $0{,}35\,\dfrac{b_w}{f_{yt}}$ | (b) |
| Pretensadas con $A_{ps} f_{se} \ge 0{,}4(A_{ps} f_{pu} + A_s f_y)$ | El menor de: el mayor de (c) y (d), y (e) | $0{,}062\sqrt{f'_c}\,\dfrac{b_w}{f_{yt}}$ | (c) |
| | | $0{,}35\,\dfrac{b_w}{f_{yt}}$ | (d) |
| | | $\dfrac{A_{ps} f_{pu}}{80\,f_{yt}\,d}\sqrt{\dfrac{d}{b_w}}$ | (e) |

> **Comentario C 9.6.3.4.** Ensayos (Roller and Russell, 1990) han indicado la necesidad de incrementar el área mínima de armadura a corte en la medida que la resistencia del hormigón aumenta para evitar las fallas repentinas de corte cuando se producen fisuras inclinadas. Por lo tanto, las expresiones (a) y (c) de la Tabla 9.6.3.4 llevan a un incremento gradual del área mínima de la armadura transversal en la medida que la resistencia del hormigón aumenta. Las expresiones (b) y (d) de la Tabla 9.6.3.4 conducen a un área mínima de armadura transversal independiente de la resistencia del hormigón y controlan para resistencias del hormigón menores a 30 MPa.
>
> Ensayos (Olesen et al., 1967) de vigas pretensadas con una armadura mínima en el alma basada en el artículo 9.6.3.4 han indicado que la menor área A_v de las obtenidas por medio de las expresiones (c) y (e) es suficiente para desarrollar un comportamiento dúctil. La ecuación (e) se trata en (Olesen et al., 1967).

### 9.6.4. Armadura mínima para torsión

**9.6.4.1.** Debe colocarse un área mínima de armadura para torsión en todas las secciones donde T_u ≥ φT_{th} de acuerdo con el artículo 22.7.

**9.6.4.2.** Cuando se requiere armadura de torsión, la armadura transversal mínima (A_v + 2A_t)_{min} / s debe ser la mayor de (a) y (b).

(a) $0{,}062\sqrt{f'_c}\,\dfrac{b_w}{f_{yt}}$

(b) $0{,}35\,\dfrac{b_w}{f_{yt}}$

> **Comentario C 9.6.4.2.** Deben notarse las diferencias en la definición de A_v y A_t. A_v es el área de dos ramas de un estribo cerrado mientras que A_t es el área de una sola rama de un estribo cerrado. Cuando un grupo de estribos tiene más de dos ramas, sólo se consideran las ramas adyacentes a los lados de la viga, como se indica en el artículo C 9.5.4.3.
>
> Ensayos (Roller and Russell, 1990) de vigas de hormigón de alta resistencia indican la necesidad de incrementar el área mínima de armadura para corte con el fin de evitar fallas por corte cuando se presenta fisuración inclinada. Aunque existe un número limitado de ensayos de vigas con hormigón de alta resistencia sometidas a torsión, la ecuación para el área mínima de estribos cerrados transversales se ha hecho congruente con los cálculos requeridos para la armadura mínima para corte.

**9.6.4.3.** Cuando se requiere armadura de torsión, la armadura longitudinal mínima A_{ℓ,min} debe ser la menor entre (a) y (b).

(a) $\dfrac{0{,}42\sqrt{f'_c}\,A_{cp}}{f_y} - \left(\dfrac{A_t}{s}\right) p_h\,\dfrac{f_{yt}}{f_y}$

(b) $\dfrac{0{,}42\sqrt{f'_c}\,A_{cp}}{f_y} - \left(\dfrac{0{,}175\,b_w}{f_{yt}}\right) p_h\,\dfrac{f_{yt}}{f_y}$

> **Comentario C 9.6.4.3.** En vigas sometidas a corte y torsión combinados, el momento de fisuración torsional decrece con el corte aplicado, lo que lleva a una reducción en la armadura a torsión requerida para prevenir una falla frágil inmediatamente después de la fisuración. Vigas de hormigón armado ensayadas a torsión pura con una armadura para torsión menor del 1 % en volumen fallaron cuando se alcanzó la fisuración torsional (MacGregor and Ghoneim, 1995). La ecuación (9.6.4.3(a)) se basa en una relación 2:1 entre la tensión de torsión y la tensión de corte, lo cual conduce a una relación volumétrica de aproximadamente 0,5 % (Hsu, 1968). Ensayos de vigas de hormigón pretensado demostraron que se requiere una cantidad similar de armadura longitudinal.

## 9.7. Detallado de la armadura

### 9.7.1. Generalidades

**9.7.1.1.** El recubrimiento de hormigón de la armadura debe cumplir con el artículo 20.5.1.

**9.7.1.2.** Las longitudes de anclaje de la armadura conformada y de pretensado deben calcularse de acuerdo con el artículo 25.4.

**9.7.1.3.** Los empalmes de la armadura conformada deben cumplir con el artículo 25.5.

**9.7.1.4.** A lo largo de las longitudes de anclaje y de empalme por yuxtaposición de las barras longitudinales con f_y > 500 MPa, debe colocarse armadura transversal de tal manera que K_{tr} no sea menor que 0,5d_b.

**9.7.1.5.** Los paquetes de barras deben cumplir con el artículo 25.6.

### 9.7.2. Separación de la armadura

**9.7.2.1.** La separación mínima s debe cumplir con el artículo 25.2.

**9.7.2.2.** En vigas no pretensadas y en vigas pretensadas Clase C, la separación de la armadura longitudinal adherida más cercana a la cara en tracción no debe ser mayor al valor s requerido en EL artículo 24.3.

**9.7.2.3.** En vigas no pretensadas y en vigas pretensadas Clase C, con h mayor de 900 mm, debe colocarse una armadura superficial longitudinal uniformemente distribuida en ambas caras laterales de la viga dentro de una longitud h/2 medida desde la cara en tracción. La separación de la armadura superficial no debe ser mayor del valor s indicado en el artículo 24.3.2, donde c_c es el recubrimiento libre medido desde la superficie de la armadura superficial a la cara lateral. Se puede incluir la armadura superficial en el cálculo de la resistencia únicamente si se hace un análisis de compatibilidad de deformaciones.

> **Comentario C 9.7.2.3.** En vigas relativamente altas debería colocarse armadura longitudinal cerca de las caras verticales en la zona de tracción con el fin de controlar la fisuración en el alma (Frantz and Breen, 1980; Frosch, 2002) como se aprecia en la Figura C 9.7.2.3. Si no se coloca esta armadura auxiliar, el ancho de las fisuras en el alma puede exceder el ancho de las fisuras a la altura de la armadura de tracción por flexión.
>
> No se especifica el diámetro de la armadura superficial; las investigaciones han demostrado que la separación, más que el tamaño de las barras, es de primordial importancia (Frosch, 2002). Típicamente se colocan barras desde 10 mm hasta 16 mm de diámetro, o malla electrosoldada con un área mínima de 210 mm^2 por m de altura.
>
> **Figura C 9.7.2.3. Armadura superficial para vigas y viguetas con $h > 900$ mm.**
>
> ![](../figuras/fig-C9.7.2.3.jpg)
>
> *Descripción de la figura:* secciones de viga de altura $h$ con armadura en tracción por flexión positiva (abajo) y por flexión negativa (arriba). La armadura superficial se distribuye en ambas caras laterales en una altura $h/2$ medida desde la armadura en tracción, con separación $s$.

### 9.7.3. Armadura a flexión en vigas no pretensadas

**9.7.3.1.** La fuerza a tracción o compresión calculada en la armadura en cada sección de la viga debe ser anclada hacia cada lado de dicha sección.

**9.7.3.2.** Las secciones críticas para el anclaje de la armadura son los puntos donde se presentan solicitaciones máximas y los puntos dentro del vano donde la armadura a tracción doblada o finalizada ya no es necesaria para resistir flexión.

> **Comentario C 9.7.3.2.** Anteriormente, una de las secciones críticas se definía dónde termina o se dobla la armadura adyacente. Posteriormente, esta sección crítica se redefinió “donde la armadura a tracción doblada o finalizada ya no es necesaria para resistir flexión”.
>
> En la Figura C 9.7.3.2, las secciones críticas para una viga continua típica se indican con una “c” en los puntos de solicitación máxima o una “x” donde la armadura a tracción doblada o finalizada ya no es necesaria para resistir flexión. Para carga uniforme, la armadura positiva que se extiende dentro del apoyo es probable que esté controlada por los requisitos del artículo 9.7.3.8.1 ó el artículo 9.7.3.8.3 y no por consideraciones de la longitud de anclaje medida a partir del punto de momento máximo o del punto de terminación de las barras.
>
> **Figura C 9.7.3.2. Longitud de anclaje de la armadura por flexión en una viga continua típica.**
>
> ![](../figuras/fig-C9.7.3.2.jpg)
>
> *Descripción de la figura:* diagrama de momentos de una viga continua junto al apoyo, con puntos de inflexión (P.I.), resistencia a momento de las barras $a$ (positivas) y $b$ (negativas) y puntos $x$ donde las barras dejan de ser necesarias y $c$ de máxima tensión. Requisitos indicados: las barras se extienden más allá del punto donde ya no son necesarias una longitud ≥ ($d$ ó $12d_b$); longitud ≥ $\ell_d$ desde el punto de máxima tensión ($c$); las barras negativas $b$ se extienden más allá del punto de inflexión ≥ ($d$, $12d_b$ ó $\ell_n/16$); empotramiento de las barras $a$ ≥ $\ell_d$ desde el punto $c$; en el apoyo, las barras $a$ se anclan según el artículo 25.4.2.1 ó 9.7.3.8, ó $\ell_{dc}$ cuando las barras inferiores se usan como armadura de compresión; el diámetro de las barras $a$ está limitado por el artículo 9.7.3.8.3 en el punto de inflexión.

**9.7.3.3.** La armadura se debe extender más allá del punto en el que ya no es necesaria para resistir flexión, en una longitud igual al mayor entre d y 12d_b, excepto en los apoyos de vigas simplemente apoyadas y en los extremos libres de voladizos.

> **Comentario C 9.7.3.3.** Los diagramas de momentos que generalmente se utilizan en el cálculo son aproximados; pueden producirse algunas desviaciones en la ubicación de los momentos máximos debido a cambios en las cargas, asentamientos de los apoyos, cargas laterales u otras causas. Una fisura de tracción diagonal en un elemento a flexión sin estribos puede cambiar la ubicación de la tensión de tracción calculada, aproximadamente una longitud d, hacia un punto de momento igual a cero. Cuando se colocan estribos, este efecto es menos severo, aunque en cierta medida sigue estando presente.
>
> Para tener en cuenta las variaciones en la ubicación de los momentos máximos, el Reglamento requiere la extensión de la armadura en una longitud d ó 12d_b más allá del punto donde se calcula que ya no se requiere para resistir la flexión, excepto en los casos mencionados. En la Figura C 9.7.3.2 se ilustran los puntos de terminación de las barras para cumplir con este requisito. Cuando se usan barras de diferentes diámetros, la prolongación debería hacerse de acuerdo con el diámetro de la barra que se esté terminando.

**9.7.3.4.** La armadura continua en tracción por flexión debe tener una longitud embebida no menor que ℓ_d más allá del punto en donde la armadura doblada o finalizada ya no se requiere para resistir la flexión.

> **Comentario C 9.7.3.4.** Donde se terminan barras adyacentes en zonas en tracción se presentan picos en las tensiones en las barras restantes. En la Figura C 9.7.3.2 se usa la letra “x” para indicar los puntos donde la armadura de tracción terminada ya no es necesaria para resistir flexión. Si las barras fueran terminadas en esta ubicación (la ubicación requerida de la terminación está más allá de la ubicación “x”, según el artículo 9.7.3.3), las tensiones máximas en las barras continuas alcanzarían f_y en el punto “x”, lo cual requiere una prolongación ℓ_d completa como se indica.

**9.7.3.5.** La armadura en tracción por flexión no debe terminarse en una zona de tracción, a menos que se cumpla con (a), (b) o (c).

(a) V_u ≤ (2/3)φV_n en el punto de terminación;

(b) Para barras de 32 mm de diámetro y menores, cuando la armadura que continúa aporta el doble del área requerida por flexión en el punto de terminación y V_u ≤ (3/4)φV_n;

(c) Se coloca un área de estribos o estribos cerrados de confinamiento que excede lo requerido para corte y torsión a lo largo de cada barra que termina en una longitud medida a partir del punto de terminación de la armadura igual a (3/4)d. El área en exceso de estribos o estribos cerrados de confinamiento debe ser al menos 0,41b_ws/f_{yt}. La separación s no debe exceder d/(8β_b).

> **Comentario C 9.7.3.5.** Se han informado evidencias de reducción de la resistencia a corte y de pérdida de ductilidad cuando se terminan las barras en una zona en tracción, como se muestra en la Figura C 9.7.3.2. Como resultado, el Reglamento no permite que la armadura por flexión termine en zonas de tracción, a menos que se cumplan ciertas condiciones adicionales. En zonas de tracción, las fisuras por flexión tienden a abrirse a niveles bajos de carga donde se termina cualquier armadura. Si la tensión en la armadura que continúa y la resistencia al corte se aproximan ambos a sus valores límites, las fisuras de tracción diagonal tienden a desarrollarse prematuramente a partir de las fisuras de flexión. Es poco probable que las fisuras diagonales se formen en donde la tensión al corte es baja (ver artículo 9.7.3.5(a)) o donde la tensión de la armadura a flexión es baja (artículo 9.7.3.5(b)). Las fisuras diagonales se pueden restringir disminuyendo la separación de los estribos (artículo 9.7.3.5(c)). Estos requisitos no se aplican a empalmes en tracción, los cuales están cubiertos por el artículo 25.5.

**9.7.3.6.** Se debe aportar un anclaje adecuado para la armadura en tracción en donde la tensión en la armadura no es directamente proporcional al momento, como ocurre en vigas inclinadas, escalonadas o de sección variable, o en elementos en los cuales la armadura de tracción no es paralela a la cara de compresión.

**9.7.3.7.** Se permite anclar la armadura de tracción doblándola dentro del alma para anclarla o hacerla continua con la armadura de la cara opuesta de la viga.

> **Comentario C 9.7.3.7.** Una barra doblada hacia la cara opuesta de la viga y continuada allí puede ser considerada efectiva para cumplir con el artículo 9.7.3.3 hasta el punto donde la barra cruza la media altura del elemento.

#### 9.7.3.8. Terminación de la armadura

**9.7.3.8.1.** En los apoyos simples, por lo menos un tercio de la armadura máxima para momentos positivos se debe prolongar a lo largo de la cara inferior de la viga dentro del apoyo por lo menos 150 mm, excepto en vigas prefabricadas, en las cuales esta armadura debe extenderse al menos hasta el centro de la longitud del apoyo.

> **Comentario C 9.7.3.8.1.** Se requiere que la armadura para momento positivo se prolongue dentro del apoyo, con el fin de tener en cuenta cambios en los momentos debidos a variaciones en la carga, asentamiento de los apoyos y cargas laterales. Esto también aumenta la integridad estructural.
>
> Para vigas prefabricadas, se deberían considerar las tolerancias y el recubrimiento de la armadura para evitar apoyarlas sobre hormigón simple donde la armadura se ha discontinuado.

**9.7.3.8.2.** En otros apoyos, por lo menos un cuarto de la armadura máxima para momento positivo se debe prolongar a lo largo de la cara inferior de la viga por lo menos 150 mm dentro del apoyo, y si la viga forma parte del sistema principal de resistencia a cargas laterales, debe anclarse para desarrollar f_y en la cara del apoyo.

> **Comentario C 9.7.3.8.2.** Para vigas que sean parte del sistema de resistencia ante cargas laterales, se requiere el anclaje de la armadura para momento positivo para suministrar ductilidad en el caso de una reversión de momentos.

**9.7.3.8.3.** En los apoyos simples y en los puntos de inflexión, el diámetro d_b de la armadura en tracción que resiste momentos positivos debe limitarse de manera que ℓ_d para esa armadura cumpla con (a) o (b). Cuando la armadura termina más allá del centro del apoyo con un gancho estándar o un anclaje mecánico equivalente al menos a un gancho estándar, no es necesario cumplir con (a) o (b).

(a) ℓ_d ≤ (1,3M_n / V_u + ℓ_a)

cuando los extremos de la armadura estén confinados por una reacción de compresión.

(b) ℓ_d ≤ (M_n / V_u + ℓ_a)

cuando los extremos de la armadura no estén confinados por una reacción de compresión.

M_n se calcula suponiendo que toda la armadura de la sección está sometida a f_y y V_u se calcula en la sección. En el apoyo, ℓ_a es la longitud embebida más allá del centro del apoyo. En el punto de inflexión, ℓ_a es la longitud embebida más allá del punto de inflexión y está limitada al mayor valor entre d y 12d_b.

> **Comentario C 9.7.3.8.3.** El diámetro de la armadura para momentos positivos se debe limitar para asegurar que las barras se anclen en una distancia lo suficientemente corta de modo que la capacidad del momento positivo sea mayor que el momento aplicado en toda la longitud de la viga. Como se aprecia en la Figura C 9.7.3.8.3(a), la pendiente del diagrama del momento es V_u mientras que la pendiente de anclaje del momento es M_n / ℓ_d, donde M_n es la resistencia nominal a flexión de la sección transversal. Al dimensionar la armadura de modo que la pendiente de capacidad M_n / ℓ_d iguale o exceda la pendiente de demanda, V_u, se garantiza el anclaje adecuado. Por lo tanto, M_n / V_u representa la longitud de anclaje disponible. En condiciones de apoyo favorables, se permite un 30 % de aumento para M_n / V_u cuando los extremos de la armadura estén confinados por una reacción de compresión.
>
> La aplicación de este requisito se encuentra ilustrada en la Figura C 9.7.3.8.3(b) para apoyos simples y en la Figura C 9.7.3.8.3(c) para los puntos de inflexión. Por ejemplo, en el apoyo simple de una viga, el diámetro de la barra que se coloque será satisfactorio si ℓ_d, calculado de acuerdo con el artículo 25.4.2, no excede 1,3M_n / V_u + ℓ_a.
>
> El valor de ℓ_a que debe usarse en los puntos de inflexión está limitado por la altura efectiva del elemento d, o a 12 diámetros de la barra (12d_b), el que sea mayor. La limitación ℓ_a se incluye porque no existen datos de ensayos que demuestren que una longitud larga de anclaje en el extremo sea completamente efectiva para desarrollar una barra donde hay una distancia corta entre un punto de inflexión y un punto de tensión máximo.
>
> **Figura C 9.7.3.8.3. Determinación del diámetro máximo de la barra de acuerdo con el artículo 9.7.3.8.3.**
>
> ![](../figuras/fig-C9.7.3.8.3.jpg)
>
> *Descripción de la figura:* (a) diagrama de $M_u$ positivo y de $V_u$: la pendiente de capacidad $(M_n/\ell_d)$ debe ser ≥ a la pendiente de demanda $(V_u)$, es decir $\ell_d \le M_n/V_u$, donde $M_n$ es el de la armadura que continúa dentro del apoyo. (b) $\ell_d$ máximo en un apoyo simple: $\ell_d \le 1{,}3M_n/V_u + \ell_a$, siendo $\ell_a$ el anclaje final más allá del centro del apoyo; nota: el factor 1,3 solo es aplicable si la reacción confina los extremos de la armadura. (c) $\ell_d$ máximo para barras "a" en el punto de inflexión: $\ell_d \le M_n/V_u + \ell_a$, con la longitud de empotramiento efectivo $\ell_a$ limitada a $d$ ó $12d_b$.

**9.7.3.8.4.** Por lo menos un tercio de la armadura para resistir momento negativo en el apoyo debe tener una longitud embebida más allá del punto de inflexión de al menos el mayor de d, 12d_b y ℓ_n/16.

### 9.7.4. Armadura a flexión en vigas pretensadas

**9.7.4.1.** Los cordones externos deben conectarse al elemento de hormigón de manera tal que se mantenga la excentricidad especificada entre los cordones y el centro de gravedad del hormigón para todo el intervalo de flechas previstas del elemento.

> **Comentario C 9.7.4.1.** Los cordones externos son a menudo acoplados al elemento de hormigón en varios puntos entre los anclajes, tales como a media luz, o a los cuartos o los tercios de ésta, para lograr efectos de balanceo de cargas, alineamiento de cordones o para solucionar problemas de vibración de los cordones. Debería prestarse atención a los efectos causados por el cambio en el trazado del cordón en relación con el centro de gravedad del hormigón a medida que el elemento se deforma bajo los efectos del postesado y de las cargas aplicadas.

**9.7.4.2.** Cuando se coloca armadura no pretensada para cumplir con requisitos de resistencia a flexión, se deben cumplir los requisitos del artículo 9.7.3.

> **Comentario C 9.7.4.2.** La armadura no pretensada debe estar convenientemente anclada para que se desarrollen las fuerzas de las cargas mayoradas. Los requisitos del artículo 9.7.3 garantizan que la armadura adherida, que se requiere para la resistencia a flexión bajo cargas mayoradas, esté anclada de manera adecuada para desarrollar las fuerzas de tracción o de compresión.

#### 9.7.4.3. Terminación de la armadura pretensada

**9.7.4.3.1.** Las zonas de anclajes postesados se deben dimensionar y detallar según el artículo 25.9.

**9.7.4.3.2.** Los anclajes y conectores de postesado se deben dimensionar y detallar de acuerdo con el artículo 25.8.

#### 9.7.4.4. Terminación de la armadura conformada en vigas con cordones no adheridos

**9.7.4.4.1.** La longitud de la armadura conformada requerida en el artículo 9.6.2.3 debe cumplir con (a) y (b).

(a) En regiones de momento positivo, la longitud de la armadura debe ser al menos ℓ_n/3 y estar centrada en esa zona.

(b) En regiones de momento negativo, la armadura debe prolongarse al menos ℓ_n/6 a cada lado de la cara de apoyo.

> **Comentario C 9.7.4.4.1.** Se aplican las longitudes mínimas para la armadura adherida requeridas en el artículo 9.6.2.3. Investigaciones (Odello and Mehta, 1967) sobre vanos continuos demuestran que estas longitudes mínimas aportan un comportamiento adecuado bajo cargas de servicio y cargas mayoradas.

### 9.7.5. Armadura longitudinal a torsión

**9.7.5.1.** Cuando se requiera armadura de torsión, la armadura longitudinal para torsión debe estar distribuida a lo largo del perímetro de estribos cerrados que cumplan con el artículo 25.7.1.6, o estribos cerrados de confinamiento con una separación máxima de 300 mm. La armadura longitudinal debe estar dentro de los estribos o estribos cerrados de confinamiento y debe colocarse al menos una barra longitudinal o cordón en cada esquina.

> **Comentario C 9.7.5.1.** La armadura longitudinal es necesaria para resistir la suma de las fuerzas de tracción longitudinales debidas a la torsión. Dado que la fuerza actúa a lo largo del eje baricéntrico de la sección, el centro de gravedad de la armadura longitudinal adicional para torsión debería coincidir aproximadamente con el centro de gravedad de la sección. El Reglamento logra esto al requerir que la armadura longitudinal para torsión sea distribuida alrededor del perímetro de los estribos cerrados. Se requieren barras longitudinales o cordones en cada esquina del estribo para aportar anclaje a las ramas del estribo. Se ha encontrado que las barras en las esquinas son efectivas para desarrollar la resistencia torsional y controlar las fisuras.

**9.7.5.2.** Las barras longitudinales para torsión deben tener un diámetro de al menos 0,042 veces la separación de la armadura transversal, pero no menos de 10 mm.

**9.7.5.3.** La armadura longitudinal para torsión debe extenderse en una longitud de al menos (b_t + d) más allá del punto en que se requiera por análisis.

> **Comentario C 9.7.5.3.** La distancia (b_t + d), más allá del punto requerido teóricamente para la armadura torsional, es mayor que la usada para la armadura de corte y flexión debido a que las fisuras por tracción diagonal debidas a la torsión se desarrollan con un patrón helicoidal. La misma longitud se requiere en el artículo 9.7.6.3.2 para la armadura transversal para torsión.

**9.7.5.4.** La armadura longitudinal de torsión se debe anclar en la cara del apoyo de ambos extremos de la viga.

> **Comentario C 9.7.5.4.** La armadura longitudinal de torsión requerida en el apoyo debería anclarse adecuadamente dentro de él. Se debería disponer suficiente longitud embebida más allá de la cara interna del apoyo para anclar la fuerza de tracción de las barras o cordones. Para barras, esto puede requerir el uso de ganchos o barras en forma de U yuxtapuestas con la armadura horizontal de torsión.

### 9.7.6. Armadura transversal

#### 9.7.6.1. Generalidades

**9.7.6.1.1.** La armadura transversal debe colocarse de acuerdo con esta sección. Debe cumplirse con los requisitos más restrictivos.

**9.7.6.1.2.** Los detalles para la armadura transversal deben cumplir con el artículo 25.7.

#### 9.7.6.2. Corte

**9.7.6.2.1.** Cuando se requiera, la armadura de corte debe consistir de estribos, estribos cerrados de confinamiento o barras longitudinales dobladas.

> **Comentario C 9.7.6.2.1.** Si una viga de hormigón armado es construida monolíticamente con una viga que le da apoyo e intersecta una o ambas caras de la viga que le da apoyo, la superficie inferior de la viga que da apoyo puede estar expuesta a una falla prematura a menos que se coloque armadura transversal adicional, comúnmente llamada armadura de suspensión (Mattock and Shen, 1992). La armadura de suspensión (Figura C 9.7.6.2.1) colocada adicionalmente al resto de la armadura transversal, se coloca para transferir el corte del extremo de la viga apoyada. Se consideran como armaduras verticales efectivas aquellas que son cortadas por una fisura a 45º que, en el encuentro de las dos vigas, pasa a h_2 / 4 del fondo de la viga que apea (ver Figura C 9.7.6.2.1). En el caso de la Figura C 9.7.6.2.1 sólo una de las ramas de la armadura adicional puede considerarse efectiva. Las investigaciones indican que, si se verifica una de las siguientes dos condiciones, no se necesita armadura de suspensión:
>
> 1) h_2 ≤ h_1 / 2 2) V_{u2} ≤ 0,25√f'c b_{w2} d
>
> En caso contrario, el área de armadura de suspensión, A_i, debería determinarse a partir de la siguiente expresión:
>
> [1 - (h_b h_1 ⁄ )] V_{u2} A_i ≥ φ f_{yt}
>
> El estribado debería disponerse sobre la viga de apeo en una longitud igual a: (b_{w2} + h_2 / 2 + 2 h_b)
>
> **Figura C 9.7.6.2.1. Armadura de suspensión para transferencia de corte.**
>
> ![](../figuras/fig-C9.7.6.2.1.jpg)
>
> *Descripción de la figura:* viga que apea (altura $h_2$, ancho $b_{w2}$) apoyada sobre una viga de apeo (altura $h_1$), con $h_b$ = diferencia de alturas en la parte inferior. La armadura de suspensión (estribos adicionales de la viga de apeo) se ubica en una zona limitada por líneas a 45° que parten desde $h_2/4$ por encima del fondo de la viga que apea; no se muestran otras armaduras de alma.

**9.7.6.2.2.** La separación máxima de ramas de la armadura de corte a lo largo de la longitud del elemento y a través del ancho del elemento debe cumplir con la Tabla 9.7.6.2.2.

**Tabla 9.7.6.2.2. Separación máxima para las ramas de la armadura de corte**

| $V_s$ requerido | | Viga no pretensada: a lo largo de la longitud | Viga no pretensada: a través del ancho | Viga pretensada: a lo largo de la longitud | Viga pretensada: a través del ancho |
|---|---|---|---|---|---|
| $\le 0{,}33\sqrt{f'_c}\,b_w d$ | El menor de: | $d/2$ | $d$ | $3h/4$ | $3h/2$ |
| | | 400 mm | 400 mm | 400 mm | 400 mm |
| $> 0{,}33\sqrt{f'_c}\,b_w d$ | El menor de: | $d/4$ | $d/2$ | $3h/8$ | $3h/4$ |
| | | 200 mm | 200 mm | 200 mm | 200 mm |

($s$ máximo, en mm.)

> **Comentario C 9.7.6.2.2.** Una separación reducida de los estribos a través del ancho de la viga asegura una transferencia más uniforme de la compresión diagonal del alma de la viga, mejorando su capacidad al corte. Ensayos de laboratorio de elementos anchos con separación grande entre las ramas de la armadura de corte a través del ancho del elemento indican que la capacidad al corte nominal no siempre se logra (Leonhardt and Walther, 1964; Anderson and Ramírez, 1989; Lubell, 2009). La intención de estos requisitos es que se coloquen múltiples ramas de estribo a través del ancho en vigas anchas y losas en una dirección que requieran estribos.

**9.7.6.2.3.** Tanto los estribos inclinados como la armadura longitudinal doblada para actuar como armadura de corte deben estar espaciados de manera tal que cada línea a 45º que se extienda d/2 hacia la reacción desde la mitad de la altura del elemento, hasta la armadura longitudinal de tracción, debe estar cruzada por lo menos por una línea de armadura de corte.

**9.7.6.2.4.** Las barras longitudinales dobladas para trabajar como armadura de corte, si se extienden dentro de una zona de tracción, deben ser continuas con la armadura longitudinal, y si se extienden dentro de una zona de compresión, deben anclarse d/2 más allá de la mitad de la altura del elemento.

#### 9.7.6.3. Torsión

**9.7.6.3.1.** Cuando se requiera, la armadura transversal para torsión debe consistir de estribos cerrados que cumplan con el artículo 25.7.1.6, o estribos cerrados de confinamiento.

> **Comentario C 9.7.6.3.1.** Se requieren estribos cerrados debido a que la fisuración inclinada causada por torsión puede producirse en todas las caras del elemento.
>
> En el caso de secciones sujetas principalmente a torsión, el recubrimiento de hormigón sobre los estribos se descascara con momentos torsionales altos (Mitchell and Collins, 1976). Esto vuelve a los estribos empalmados por yuxtaposición inefectivos, conduciendo a una falla prematura por torsión (Behera and Rajagopalan, 1969). Por lo tanto, no deberían usarse estribos cerrados hechos con un par de estribos en U empalmados por yuxtaposición entre sí.

**9.7.6.3.2.** La armadura transversal para torsión debe disponerse en una longitud de al menos (b_t + d) más allá del punto en que se requiera por análisis.

> **Comentario C 9.7.6.3.2.** La longitud (b_t + d), más allá del punto requerido para la armadura torsional, es mayor que la usada para la armadura de corte y flexión debido a que las fisuras por tracción diagonal debidas a la torsión se desarrollan en un patrón helicoidal. En el artículo 9.7.5.3 se requiere la misma distancia para la armadura longitudinal de torsión.

**9.7.6.3.3.** La separación de la armadura transversal para torsión no debe exceder el menor valor entre p_h /8 y 300 mm.

> **Comentario C 9.7.6.3.3.** La separación de los estribos transversales para torsión se limita para asegurar el desarrollo de la resistencia torsional de la viga, prevenir la excesiva pérdida de rigidez torsional después de la fisuración, y controlar los anchos de fisura. Para una sección transversal cuadrada la limitación p_h /8 requiere estribos a una distancia aproximada de d/2, lo cual es congruente con el artículo 9.7.6.2.

**9.7.6.3.4.** En secciones huecas, la distancia desde el eje de la armadura transversal para torsión hasta la cara interior de la pared de la sección hueca debe ser al menos 0,5A_{oh} / p_h.

> **Comentario C 9.7.6.3.4.** La armadura transversal a torsión, en una sección hueca, debería estar localizada en la mitad exterior del espesor de la pared efectiva para torsión y el espesor de la pared puede tomarse como A_{oh} / p_h.

#### 9.7.6.4. Arriostramiento lateral de la armadura de compresión

**9.7.6.4.1.** Debe colocarse armadura transversal a lo largo de toda la distancia donde se requiera armadura longitudinal a compresión. Se debe aportar arriostramiento lateral a la armadura longitudinal de compresión mediante el uso de estribos cerrados o estribos cerrados de confinamiento de acuerdo con los artículos 9.7.6.4.2 hasta 9.7.6.4.4.

> **Comentario C 9.7.6.4.1.** La armadura a compresión en vigas debería estar rodeada por armadura transversal para inhibir su pandeo.

**9.7.6.4.2.** El diámetro de la armadura transversal debe ser al menos el indicado en la Tabla 9.7.6.4.2. Se permite el uso de malla electrosoldada con un área equivalente.

**Tabla 9.7.6.4.2. Diámetros mínimos $d_{be}$ de los estribos de la armadura de compresión**

| Barras longitudinales, $d_b$ | Diámetros mínimos de los estribos, $d_{be}$ (mm) |
|---|---|
| $d_b \le 16$ mm | 6 |
| 16 mm < $d_b \le 25$ mm | 8 |
| 25 mm < $d_b \le 32$ mm | 10 |
| $d_b > 32$ mm, paquetes de barras | 12 |

Se podrá utilizar alambre conformado o malla soldada de alambre con un área equivalente.

**9.7.6.4.3.** La separación de la armadura transversal no debe exceder al menor de (a) hasta (c):

(a) 16d_b de barra longitudinal

(b) 48d_{be} de barra o alambre transversal,

(c) La menor dimensión de la viga.

**9.7.6.4.4.** La armadura longitudinal a compresión debe disponerse de tal forma que cada barra longitudinal de esquina y barra alterna tenga arriostramiento lateral aportado por la esquina de un estribo con un ángulo interior no mayor de 135º, y ninguna barra longitudinal debe estar separada a más de 15d_{be} o 150 mm libres a cada lado de esa barra arriostrada lateralmente, medidos a lo largo de la armadura transversal.

### 9.7.7. Armadura de integridad estructural de vigas construidas in situ

> **Comentario C 9.7.7.** Armadura de integridad estructural de vigas construidas in situ. La experiencia ha demostrado que la integridad total de una estructura puede mejorarse substancialmente haciendo cambios menores en los detalles de la armadura y las conexiones. La intención de esta sección del Reglamento es mejorar la redundancia y la ductilidad en las estructuras de modo que, en el caso de presentarse un daño a un elemento de apoyo importante o un evento de carga anormal, el daño resultante no se extienda y la estructura tenga una mayor probabilidad de mantener su estabilidad general.
>
> Cuando se daña un apoyo y la armadura superior continua sobre el apoyo no dispone de estribos que la confinen, ésta tiende a desprenderse del hormigón y no aporta la acción de catenaria necesaria para generar un efecto de puente sobre el apoyo dañado. La acción de catenaria puede lograrse haciendo que parte de la armadura inferior sea continua.
>
> Si la altura de una viga continua cambia en el apoyo, la armadura inferior en el elemento más alto debería terminar en el apoyo con un gancho estándar o ser una barra con cabeza, y la armadura inferior del elemento más bajo debería extenderse y anclarse completamente en el elemento más alto.

**9.7.7.1.** En las vigas localizadas a lo largo del perímetro de la estructura, se debe cumplir con (a) hasta (c) para efectos de la armadura de integridad estructural:

(a) Al menos un cuarto de la armadura de tracción para momento positivo debe ser continua.

(b) Al menos un sexto de la armadura de tracción requerida para momento negativo en el apoyo, pero no menos de dos barras, debe ser continua.

(c) La armadura longitudinal de integridad debe estar rodeada por estribos cerrados que cumplan con el artículo 25.7.1.6, o estribos cerrados de confinamiento a lo largo de la luz libre de la viga.

> **Comentario C 9.7.7.1.** El requerimiento de armadura continua arriba y abajo en la sección de las vigas del perímetro o de las vigas dintel, provee una vinculación continua alrededor de la estructura. No es la intención requerir un encadenado a tracción con armadura continua del mismo diámetro alrededor de toda la estructura, sino más bien requerir que la mitad de la armadura superior que cumple el requisito de extenderse más allá del punto de inflexión, de acuerdo con el artículo 9.7.3.8.4, se extienda aún más y además se empalme en, o cerca al centro de la luz como lo requiere el artículo 9.7.7.5. De igual manera, la armadura en la parte inferior de la sección, que según el artículo 9.7.3.8.2 debe extenderse dentro del apoyo, debería continuarse o empalmarse con la armadura inferior del vano adyacente. En apoyos no continuos, la armadura longitudinal se ancla como lo requiere el artículo 9.7.7.4.
>
> La Figura C 9.7.7.1 muestra un ejemplo de un estribo de dos piezas que cumple con los requisitos de los artículos 9.7.7.1(c) y 9.7.7.2(b). El gancho superior de 90º está ubicado del lado de la losa donde está mejor confinado. Los pares de estribos en forma de U yuxtapuestos uno sobre el otro, como se define en el artículo 25.7.1.7, no están permitidos en vigas perimetrales o en vigas dintel. En caso de producirse daño al recubrimiento lateral de hormigón, la armadura longitudinal superior puede tender a desgarrarse hacia afuera del hormigón y no estaría adecuadamente contenida por el empalme por yuxtaposición del estribo, ahora sin la acción del recubrimiento. Por lo tanto, la armadura longitudinal superior puede no aportar la acción de catenaria necesaria para servir de puente sobre una región dañada. Además, los estribos en U yuxtapuestos no son efectivos para momentos torsionales altos como se describe en el artículo C 9.7.6.3.1.
>
> **Figura C 9.7.7.1. Ejemplo de estribo de dos piezas que cumple con los requisitos de los artículos 9.7.7.1(c) y 9.7.7.2(b).**
>
> ![](../figuras/fig-C9.7.7.1.jpg)
>
> *Descripción de la figura:* estribo formado por un estribo en U con ganchos de 135° alrededor de las barras longitudinales inferiores y un gancho superior (pieza de cierre) que abraza las barras longitudinales superiores.

**9.7.7.2.** En vigas distintas a las del perímetro, la armadura para la integridad estructural debe cumplir con (a) o (b):

(a) Al menos un cuarto de la armadura máxima para momento positivo, pero no menos de dos barras o cordones, deben ser continuos.

(b) La armadura longitudinal debe estar rodeada por estribos cerrados, que cumplan con el artículo 25.7.1.6, o estribos cerrados de confinamiento, a lo largo de la luz libre de la viga.

> **Comentario C 9.7.7.2.** En apoyos discontinuos, la armadura longitudinal se ancla según el artículo 9.7.7.4.
>
> La Figura C 9.7.7.1 muestra un ejemplo de un estribo de dos piezas que cumple con los requisitos del artículo 9.7.7.2(b).

**9.7.7.3.** La armadura longitudinal de integridad estructural debe pasar a través de la región delimitada por la armadura longitudinal de la columna.

> **Comentario C 9.7.7.3.** En el caso de tabiques que den soporte vertical, la armadura longitudinal debería pasar a través o ser anclada en el tabique.

**9.7.7.4.** La armadura longitudinal para integridad estructural en los apoyos no continuos debe anclarse para alcanzar f_y en la cara del apoyo.

**9.7.7.5.** Cuando se requieran empalmes de la armadura longitudinal de integridad estructural, la armadura debe empalmarse de acuerdo con (a) y (b).

(a) La armadura para momento positivo debe ser empalmada en el apoyo, o cerca de él.

(b) La armadura para momento negativo debe ser empalmada en la mitad de la luz, o cerca de ésta.

**9.7.7.6.** Los empalmes deben ser empalmes mecánicos o soldados de acuerdo con el artículo 25.5.7, o empalmes a tracción por yuxtaposición Clase B de acuerdo con el artículo 25.5.2.

## 9.8. Sistemas de viguetas en una dirección no pretensadas

### 9.8.1. Generalidades

> **Comentario C 9.8.1.** Generalidades. Las limitaciones empíricas de tamaño y de separación para la construcción con viguetas no pretensadas se basan en el comportamiento satisfactorio utilizando sistemas de encofrado estándar para viguetas observado en el pasado. Para construcción con viguetas pretensadas, esta sección puede ser usada como una guía.

**9.8.1.1.** La construcción con viguetas no pretensadas consiste en una combinación monolítica de nervaduras regularmente espaciadas y una losa colocada en la parte superior que actúa en una dirección.

**9.8.1.2.** El ancho de las nervaduras no debe ser menor de 100 mm en toda su altura.

**9.8.1.3.** La altura total de las nervaduras no debe ser mayor de 3,5 veces su ancho mínimo.

**9.8.1.4.** La separación libre entre las nervaduras no debe exceder de 750 mm.

> **Comentario C 9.8.1.4.** Se requiere un límite en la separación máxima de las nervaduras debido a que se permiten mayores resistencias al corte y un recubrimiento menor de hormigón en estos elementos repetitivos, relativamente pequeños.

**9.8.1.5.** Se permite que V_c se tome como 1,1 veces el valor calculado de acuerdo con el artículo 22.5.

> **Comentario C 9.8.1.5.** Este incremento en la resistencia al corte se justifica por: 1) el comportamiento satisfactorio de construcciones con losas nervuradas calculadas con resistencias más altas al corte especificadas en Reglamentos anteriores, las cuales permitían tensiones de corte comparables, y 2) la redistribución de sobrecargas locales a las viguetas adyacentes.

**9.8.1.6.** Para integridad estructural, al menos una barra de la parte inferior en cada vigueta debe ser continua y debe anclarse para alcanzar f_y en la cara de los apoyos.

**9.8.1.7.** La losa debe tener una armadura perpendicular a las viguetas que cumpla lo requerido por flexión, considerando concentraciones de carga

en caso de que las hubiera, pero no menor a la armadura de contracción y temperatura indicada en el artículo 24.4.

**9.8.1.8.** Las losas nervuradas en una dirección que no cumplan con las limitaciones del artículo 9.8.1.1 hasta 9.8.1.4, deben diseñarse como losas y vigas.

### 9.8.2. Sistemas de viguetas con rellenos estructurales

**9.8.2.1.** Cuando se empleen aligeramientos permanentes fabricados con materiales cerámicos u hormigón, con una resistencia unitaria a la compresión al menos igual al f'_c de las viguetas, se debe cumplir con los artículos 9.8.2.1.1 y 9.8.2.1.2.

**9.8.2.1.1.** El espesor de la losa de hormigón sobre los aligeramientos permanentes no debe ser menor a 1/12 de la distancia libre entre viguetas, ni menor que 40 mm.

**9.8.2.1.2.** Se puede incluir la pared vertical del elemento de aligeramiento que está en contacto con la vigueta en los cálculos de resistencia al corte y momento negativo. Ninguna otra parte del aligeramiento puede incluirse en los cálculos de resistencia.

### 9.8.3. Sistemas de viguetas con otros rellenos

**9.8.3.1.** Cuando se utilicen aligeramientos que no cumplan con el artículo 9.8.2.1 o se utilicen encofrados removibles, el espesor de la losa debe ser por lo menos el mayor de 1/12 de la distancia libre entre las nervaduras y 50 mm.

## 9.9. Vigas de gran altura

### 9.9.1. Generalidades

**9.9.1.1.** Las vigas de gran altura son elementos que están cargados en una cara y apoyados en la cara opuesta de tal manera que elementos con un comportamiento como bielas comprimidas pueda trasmitir las cargas a los apoyos y cumplen con (a) o (b):

(a) La luz libre no excede cuatro veces la altura total del elemento, h.

(b) Existen cargas concentradas dentro de una distancia igual a 2h de la cara del apoyo.

> **Comentario C 9.9.1.1.** El comportamiento de las vigas de gran altura se analiza en Schlaich et al. (1987), Rogowsky and MacGregor (1986), Marti (1985), and Crist (1966). Para una viga de gran altura que soporta cargas gravitacionales, estos requisitos aplican si las cargas son aplicadas en la cara superior de la viga y la viga está apoyada en su cara inferior. Cuando las cargas son aplicadas a los costados o en la cara inferior del elemento, se debería usar el método puntal-tensor, como se definen en el Capítulo 23, para diseñar la armadura de modo que transfiera internamente las cargas hacia la parte superior de la viga y las distribuya a los apoyos adyacentes.

**9.9.1.2.** Las vigas de gran altura deben diseñarse teniendo en cuenta la distribución no lineal de las deformaciones unitarias horizontales sobre la altura de la viga.

> **Comentario C 9.9.1.2.** El Reglamento no contiene requisitos detallados para calcular vigas de gran altura para resistir flexión, excepto que debería considerarse una distribución de deformación específica no lineal. En Chow et al. (1953), Portland Cement Association (1946), and Park and Paulay (1975), se dan guías para el diseño de vigas de gran altura.

**9.9.1.3.** Los requisitos del artículo 9.9.1.2 pueden cumplirse utilizando el método puntal-tensor de acuerdo con el Capítulo 23.

### 9.9.2. Limites dimensionales

**9.9.2.1.** Con excepción de lo permitido en el artículo 23.4.4, las dimensiones de las vigas de gran altura deben seleccionarse de tal manera que cumplan con:

$$ V_u \le \phi\,0{,}83\sqrt{f'_c}\,b_w d \tag{9.9.2.1} $$

> **Comentario C 9.9.2.1.** Se impone un límite dimensional para controlar la fisuración bajo cargas de servicio y para resguardo contra fallas por compresión diagonal en las vigas de gran altura.

### 9.9.3. Límites de la armadura

**9.9.3.1.** La armadura distribuida a lo largo de las caras laterales de vigas de gran altura debe ser al menos lo requerido en (a) y (b):

(a) El área de armadura distribuida perpendicular al eje longitudinal de la viga, A_v, debe ser al menos 0,0025b_ws, donde s es la separación de la armadura transversal distribuida.

(b) El área de armadura distribuida paralela al eje longitudinal de la viga, A_{vh}, debe ser al menos 0,0025b_ws_2 donde s_2 es la separación de la armadura longitudinal distribuida.

> **Comentario C 9.9.3.1.** Se deben usar los requisitos para las armaduras mínimas del artículo 9.9.3. independientemente de la metodología de diseño, ya que tienen la intención de controlar el ancho y la propagación de las fisuras inclinadas. Ensayos (Rogowsky and MacGregor, 1986; Marti, 1985; Crist, 1966) han demostrado que la armadura vertical para corte, perpendicular al eje longitudinal del elemento, es más efectiva para la resistencia al corte que la armadura para corte horizontal, paralelo al eje longitudinal del elemento, en una viga de gran altura, pero la armadura mínima especificada es la misma en ambas direcciones para controlar el crecimiento y ancho de fisuras diagonales.

**9.9.3.2.** El área mínima de armadura a flexión en tracción, A_{s,min}, debe determinarse de acuerdo con el artículo 9.6.1.

### 9.9.4. Detallado de la armadura

**9.9.4.1.** El recubrimiento de hormigón debe cumplir con el artículo 20.5.1.

**9.9.4.2.** La separación mínima de la armadura longitudinal debe cumplir con el artículo 25.2.

**9.9.4.3.** La separación de la armadura distribuida requerida en el artículo 9.9.3.1 no debe exceder el menor de d/5 y 300 mm.

**9.9.4.4.** El anclaje de la armadura en tracción debe tener en cuenta que la distribución de tensiones en la armadura no es directamente proporcional al momento flexor.

> **Comentario C 9.9.4.4.** En vigas de gran altura, la tensión en la armadura longitudinal es más uniforme a lo largo de la viga que en una viga o región que no es alta. En las vigas de gran altura, las altas tensiones de la armadura, normalmente focalizadas en la región central de una viga típica, pueden prolongarse hacia los apoyos. Por lo tanto, los extremos de la armadura longitudinal pueden requerir anclaje en la forma de ganchos estándar, barras con cabeza, u otro anclaje mecánico en los apoyos.

**9.9.4.5.** En apoyos simples, la armadura de momento positivo en tracción debe anclarse para alcanzar f_y en la cara del apoyo. Si una viga de gran altura se diseña de acuerdo con el Capítulo 23, la armadura de momento positivo en tracción debe anclarse de acuerdo con el artículo 23.8.2 y 23.8.3.

> **Comentario C 9.9.4.5.** El uso del método puntal-tensor para el diseño de vigas de gran altura indica que las fuerzas de tracción de la armadura correspondiente al tensor en la cara inferior deben estar ancladas en la cara del apoyo. Debido a esto, la armadura correspondiente al tensor debería ser continua o anclarse en la cara del apoyo (Rogowsky and MacGregor, 1986).

**9.9.4.6.** En apoyos interiores debe cumplirse con (a) y (b):

(a) La armadura de momento negativo en tracción debe ser continua con la de los vanos adyacentes.

(b) La armadura de momento positivo en tracción debe ser continua o empalmarse con la de los vanos adyacentes.
