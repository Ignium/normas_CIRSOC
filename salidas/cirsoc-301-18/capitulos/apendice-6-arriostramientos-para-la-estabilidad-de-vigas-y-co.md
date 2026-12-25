# Apéndice 6. Arriostramientos para la estabilidad de vigas y columnas

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 303–309; del PDF de Comentarios: 269–279.*

Este Apéndice especifica la resistencia y la rigidez mínimas necesarias para garantizar un punto de arriostramiento en una columna, una viga, una viga-columna y un pórtico.

Su contenido está organizado de la siguiente manera:

- 6.1. Especificaciones generales

- 6.2. Arriostramientos de columnas

- 6.3. Arriostramiento de vigas

- 6.4. Arriostramiento de viga-columna

- 6.5. Arriostramiento de pórticos

## 6.1. Especificaciones generales

Estas especificaciones definen las mínimas resistencia y rigidez de las riostras necesarias para asegurar la resistencia de diseño del elemento estructural arriostrado.

Una columna arriostrada en puntos extremos e intermedios con las especificaciones de la Sección 6.2. de este Apéndice, puede ser proyectada con una longitud L entre puntos arriostrados y con un factor de longitud efectiva k = 1. Las vigas con puntos de arriostramiento intermedios que satisfagan las especificaciones de la Sección 6.3. de este Apéndice podrán proyectarse basadas en la longitud lateralmente no arriostrada L_b igual a la distancia entre puntos intermedios.

Cuando el arriostramiento sea perpendicular al elemento estructural que arriostra se deberán emplear directamente las expresiones de las Secciones 6.2 y 6.3. Para arriostramientos inclinados o diagonales la Resistencia Requerida de la riostra (fuerza o momento) y la rigidez (fuerza por unidad de desplazamiento o momento por unidad de rotación) deberá ser corregida por el ángulo de inclinación. La evaluación de la rigidez suministrada por la riostra incluirá sus propiedades seccionales y geométricas como así también los efectos de las uniones y detalles de anclaje.

Se consideran dos tipos generales de sistemas de arriostramiento: relativo y nodal para columnas y para vigas con arriostramiento lateral. Para vigas con arriostramiento torsional se especifican los sistemas de arriostramiento nodal y continuo. El arriostramiento relativo controla el movimiento del punto arriostrado respecto de los puntos arriostrados adyacentes.

El arriostramiento nodal controla el movimiento del punto arriostrado sin la directa interacción con los puntos arriostrados adyacentes. Un sistema de arriostramiento continuo consiste en arriostramientos que están unidos al miembro en toda su longitud. Sin embargo sistemas de arriostramiento nodal con un espaciamiento regular pueden ser modelados como un arriostramiento continuo.

La resistencia de diseño y la rigidez suministradas por el sistema de arriostramiento (riostras y uniones) será mayor o igual que la resistencia y rigidez requeridas respectivamente, a menos que el análisis indique que se justifiquen menores valores.

Los requerimientos de esta Sección pueden ser reemplazados por un análisis de segundo orden que incluya un desplazamiento inicial fuera del plano de la estructura o una deformación inicial fuera de la posición recta de los miembros para obtener la resistencia y rigidez necesaria del arriostramiento.

> **Comentario C 6.1.** Especificaciones generales. Winter (1958,1960) desarrolló el concepto de un doble requerimiento para el proyecto de arriostramientos, el cual involucra criterios de resistencia y rigidez. Las especificaciones del Apéndice 6 del Reglamento, están basadas en este enfoque (para mayor detalle, ver Ziemian, 2010) y se consideran dos tipos generales de sistemas de arriostramiento, relativo y nodal, tal como se muestra en la Figura C-6.1.
>
> En general las especificaciones de este Apéndice son las mismas incluidas en la Sección C.3 del Capítulo C del Reglamento CIRSOC 301-2005.
>
> Un sistema de arriostramiento relativo de columna (tales como sistemas diagonales o paredes de corte) es aquel que se une en dos puntos a lo largo de la longitud de la columna. La distancia entre estas posiciones es la longitud no arriostrada L, para la cual se puede usar k = 1,0.
>
> El sistema de arriostramiento relativo indicado en la Figura C-6.1(a) está formado por la diagonal y el montante, y controla el movimiento de un extremo de la longitud no arriostrada (A) con respecto al otro extremo (B). Las fuerzas en estos elementos del arriostramiento, están equilibradas por las fuerzas en vigas y columnas del pórtico arriostrado. Tanto la diagonal como el montante contribuyen a la resistencia y rigidez del sistema de arriostramiento relativo. Sin embargo, cuando el montante sea una viga de piso, su rigidez será grande comparada con la de la diagonal, por lo que será la diagonal la que controlará la resistencia y rigidez del sistema de arriostramiento relativo.
>
> El sistema de arriostramiento nodal de columna únicamente controla el movimiento del punto arriostrado sin interacción directa con los puntos arriostrados adyacentes. Por lo tanto para definir una longitud no arriostrada tendrá que existir un punto adicional arriostrado adyacente, tal como se muestra en la Figura C-6.1(b). Las dos riostras nodales de la columna en C y D, que están unidas a un contrafuerte rígido, definen la longitud no arriostrada L para la cual se puede usar k = 1,0. Las fuerzas en estos elementos del arriostramiento serán equilibradas por otros elementos estructurales que no son parte del pórtico arriostrado.
>
> **Figura C-6.1. Tipos de sistemas de arriostramiento**
>
> ![](../figuras/fig-C-6.1.jpg)
>
> *Descripción de la figura:* arriostramiento de columnas, con $k = 1{,}0$: (a) relativo, con montantes y diagonales que controlan el movimiento de un punto (A) respecto del adyacente (B), y (b) nodal, con riostras a un contrafuerte rígido que controlan cada punto (C, D) por separado. Arriostramiento de vigas: (c) relativo, con diagonales, y nodal, con riostra a un soporte rígido; (d) arriostramiento de torsión, con pórtico transversal (nodal). $L_b$ es la distancia entre puntos arriostrados.
>
> Según se muestra en la Figura C-6.1(c), un sistema de arriostramiento relativo para una viga, consiste comúnmente en un sistema con diagonales. Un sistema de arriostramiento nodal para una viga consiste comúnmente en un vínculo a un soporte externo o a un pórtico transversal entre dos vigas adyacentes. El pórtico transversal impide el giro (y no el desplazamiento lateral) de las vigas únicamente en la sección de la viga donde se une al pórtico. Con la restricción lateral y rotacional provista por los apoyos extremos de la viga, la longitud lateralmente arriostrada L_b es la distancia del apoyo al punto arriostrado.
>
> Similarmente, para una riostra lateral nodal unida en la mitad de la luz al ala superior de las vigas y a un soporte rígido, se supone que no existirá movimiento lateral en la ubicación de las columnas.
>
> Los requerimientos para las riostras de columnas, especificados en esta Sección, permiten que la columna arriostrada potencialmente alcance su máxima resistencia de diseño para una longitud no arriostrada igual a la distancia entre puntos arriostrados, para un factor de longitud efectiva k = 1,0. Esto no es lo mismo que la carga de pandeo para el modo no desplazable tal como se ilustra en la Figura C-6.2 para una viga en voladizo con un arriostramiento de rigidez variable en su extremo libre. La rigidez crítica será: 1,0 P_e / L, correspondiente a k = 1,0. Es necesaria una riostra con 5 veces esa rigidez para alcanzar el 95% de la carga límite correspondiente a k = 0,7. Teóricamente se necesita una riostra de rigidez infinita para alcanzar la carga límite correspondiente al límite de pandeo del modo no desplazable. Los arriostramientos requeridos para alcanzar una capacidad de rotación especificada o un límite de ductilidad, están fuera de los alcances de estas especificaciones.
>
> La inelasticidad de las barras no tienen efecto significativo sobre los requerimientos para las riostras (Yura, 1995).
>
> Las especificaciones para la rigidez requerida del arriostramiento β_{br}, dadas en las Secciones 6.2 y 6.3 del Apéndice 6 del Reglamento, para columnas y vigas respectivamente, han sido fijadas como el doble de la rigidez crítica y todas ellas tienen un φ = 0,75.
>
> **Figura C-6.2. Viga en voladizo arriostrada en su extremo libre.**
>
> ![](../figuras/fig-C-6.2.jpg)
>
> *Descripción de la figura:* $P_{cr}/P_e$ en función de $\beta L/P_e$ para una barra empotrada en la base con un resorte de rigidez $\beta$ en el extremo. Para $\beta L/P_e = 1$ se alcanza $k = 1{,}0$ (diseño de riostra); por debajo, $k > 1$. Al crecer la rigidez la curva tiende a 2, el caso no desplazable con $k = 0{,}7$.
>
> La resistencia requerida para las riostras, P_{br}, es una función del desplazamiento inicial del extremo de la columna fuera del plano Δ_o y de la rigidez de la riostra β. El factor φ no incide en la determinación de la resistencia requerida de la riostra; dicho factor se debe aplicar cuando las especificaciones de otros Capítulos del Reglamento se utilicen para proyectar los miembros y uniones que deben resistir esas fuerzas.
>
> En la Figura C-6.3 se muestra, para un sistema de arriostramiento relativo, la relación entre la carga de la columna, la rigidez del arriostramiento y el desplazamiento lateral. Para una columna perfectamente a plomo, si la rigidez del arriostramiento β es igual a la rigidez crítica, P se acerca a la carga de Euler P_e a medida que aumenta la deformación lateral.
>
> Desafortunadamente los grandes desplazamientos producen grandes fuerzas en los arriostramientos, por lo que a efectos del Proyecto Estructural, Δ debe permanecer pequeño.
>
> **Figura C-6.3. Efectos del desplazamiento inicial fuera del plano.**
>
> ![](../figuras/fig-C-6.3.jpg)
>
> *Descripción de la figura:* (a) $P/P_e$ en función de $\Delta_T/\Delta_0$ y (b) $P/P_e$ en función de la fuerza en la riostra $P_{br}$, en % de $P$, para rigideces $\beta_i$, $2\beta_i$ y $3\beta_i$ y desplazamiento inicial $\Delta_0 = 0{,}002\,L$. Con $\beta = \beta_i$ el desplazamiento y la fuerza crecen sin límite al acercarse a $P_e$. Con $2\beta_i$ resulta $\Delta = \Delta_0$ y una fuerza en la riostra de $0{,}4\,\%\,P_e$.
>
> Para el sistema de arriostramiento relativo representado en la Figura C-6.3, tomando β_{br}=2 β_i y un Δ_0 = L/500 resulta P_{br} = 0,4%P_e.
>
> L es la distancia entre puntos arriostrados y Δ_0 es el desplazamiento desde la posición recta de unión entre los puntos arriostrados, el cual puede ser causado por fuerzas laterales, tolerancias de montaje, acortamiento de columnas, etc. No incluye las deformaciones axiles de las riostras causadas por las cargas gravitatorias. (Ver la Figura C-6.4).
>
> Tal como se indica en el Capítulo C, el uso de Δ_0 = L/500 se basa en el hecho que es el máximo desplome permitido por el Reglamento. En forma similar, para el arriostramiento torsional de vigas, se supone un ángulo de distorsión inicial θ_0 = L/(500 h_0), siendo h_0 la distancia entre los centros de gravedad de las alas del miembro. Para otros valores de Δ_o y θ_o se modificarán en forma directamente proporcional las resistencias requeridas P_{br} y M_{br}. Para casos en que sea improbable que todas las columnas de un piso salgan fuera del plano en la misma dirección, Chen y Tong (1994) recomiendan un valor promedio $\Delta_o = 0{,}002\,L/\sqrt{n_o}$ para utilizar en los casos donde n_o columnas, cada una con un Δ_o, son estabilizadas por un sistema de arriostramiento. El uso de este Δ_o reducido sería apropiado cuando se combinen las fuerzas debidas a la estabilización con las fuerzas originadas por acciones de viento o sismo.
>
> **Figura C-6.4. Definiciones.**
>
> ![](../figuras/fig-C-6.4.jpg)
>
> *Descripción de la figura:* columna de altura $L$ entre dos riostras, con el desplazamiento inicial $\Delta_0$ y el desplazamiento total $\Delta + \Delta_0$.
>
> Si la rigidez provista por la riostra β_{act} es diferente de la requerida β_{br}, entonces la fuerza en la riostra (P_{br}) o el momento en la riostra (M_{br}) deberá ser multiplicado por el siguiente factor:
>
> $$ \frac{1}{2 - \dfrac{\beta_{br}}{\beta_{act}}} \tag{C-6.1} $$
>
> Las uniones de las riostras, si ellas son flexibles o pueden deslizar, deberán ser consideradas en la evaluación de la rigidez del sistema de arriostramiento de la siguiente manera:
>
> $$ \frac{1}{\beta_{act}} = \frac{1}{\beta_{conn}} + \frac{1}{\beta_{br}} \tag{C-6.2} $$
>
> La rigidez del sistema de arriostramiento resultante β_{act} es menor que el valor más pequeño entre la rigidez de la unión β_{conn} y la rigidez de la riostra β_{br}. En uniones con agujeros normales no será necesario considerar el deslizamiento excepto que se usen pocos bulones.
>
> Cuando se evalúe el arriostramiento de filas de columnas o vigas, se deberán considerar los efectos de la acumulación de fuerzas de arriostramiento a lo largo de la longitud de la riostra que produzcan diferentes desplazamientos para cada ubicación de viga o columna. En general se podrán minimizar las fuerzas de arriostramiento aumentando el número de vanos arriostrados y utilizando riostras rígidas.

## 6.2. Arriostramiento de columnas

Una columna individual podrá ser arriostrada en puntos intermedios a lo largo de su longitud por sistemas de arriostramiento relativo o nodal. Se supone que las riostras nodales están igualmente espaciadas a lo largo de la columna.

> **Comentario C 6.2.** Arriostramiento de columnas. Para sistemas nodales de arriostramiento de columnas, la rigidez crítica será una función del número de riostras intermedias (Winter, 1958 y 1960).
>
> Para una riostra intermedia se deberá adoptar β_i = 2 P / L_b y para muchas riostras β_i = 4 P / L_b.
>
> La relación entre la rigidez crítica y el número de riostras n puede ser considerada aproximadamente (Yura, 1995) con la siguiente expresión:
>
> $$ \beta_i = \left(4 - \frac{2}{n}\right)\frac{P_u}{L_b} \tag{C-6.3} $$
>
> En el caso más severo (muchas riostras) se debe adoptar para la rigidez requerida de la riostra
>
> β_{br} = 2 β_i = 2x 4P / L_b
>
> La rigidez requerida de la riostra dada por la expresión (6.4) del Apéndice 6 del Reglamento, puede ser reducida por el siguiente factor para tomar en cuenta el número real de riostras.
>
> $$ \left(\frac{2n - 1}{n}\right) \tag{C-6.4} $$
>
> En la expresión (6.4), la longitud no arriostrada L_b se debe tomar igual a la longitud L_q que permite que la columna alcance una resistencia de diseño igual a P_u. Cuando la distancia real entre puntos arriostrados sea menor que L_q la resistencia requerida calculada puede resultar totalmente conservadora puesto que en las expresiones la rigidez es inversamente proporcional a L_b. En esos casos L_b puede ser remplazada por L_q. Esta sustitución también puede ser realizada en las expresiones (6.8) y (6.9) para arriostramiento nodal en vigas.
>
> Por ejemplo un perfil W12x53 de acero A36 con P_u = 1780 kN puede tener una longitud no arriostrada máxima de 430 cm (L_q). Si la distancia real entre riostras es de 240 cm, entonces se puede usar L_b = 430 cm en la expresión (6.4) para determinar la rigidez requerida de la riostra.
>
> El uso de L_q en la expresión (6.4) da una estimación razonable para la rigidez necesaria del arriostramiento. Sin embargo, la solución puede ser aún conservadora. Se puede mejorar la precisión tratando el sistema como un sistema de arriostramiento continuo (Lutz y Fisher, 1985; Ziemian, 2010).
>
> Del modelo rígido de Winter se deriva una resistencia requerida en la riostra igual al 0,8% de P_u, la cual toma en cuenta sólo los efectos del desplazamiento lateral. Para considerar la fuerza adicional debida a la curvatura de la barra se deberá incrementar la resistencia requerida teórica hasta el 1% de P_u.

### 6.2.1. Sistema de arriostramiento relativo

La resistencia requerida de la riostra (kN) será:

$$ P_{br} = 0{,}004\,P_u \tag{6.1} $$

La rigidez requerida de la riostra (kN/cm) será:

$$ \beta_{br} = \frac{2\,P_u}{\phi\,L_b} \tag{6.2} $$

siendo:

φ = 0,75

P_u la resistencia axil requerida a compresión de la columna, en kN.

L_b la distancia entre riostras, en cm.

### 6.2.2. Sistema de arriostramiento nodal

La resistencia requerida de la riostra (kN) será:

$$ P_{br} = 0{,}01\,P_u \tag{6.3} $$

La rigidez requerida de la riostra (kN/cm) será:

$$ \beta_{br} = \frac{8\,P_u}{\phi\,L_b} \tag{6.4} $$

siendo:

φ = 0,75

Cuando la distancia real entre puntos arriostrados sea menor que L_q, siendo L_q la máxima longitud efectiva kL para la carga axil requerida de la columna P_u, entonces se permite, en las expresiones (6.2) y (6.4), tomar L_b igual a L_q.

## 6.3. Arriostramiento de vigas

Los arriostramientos de vigas deben evitar el desplazamiento relativo entre las alas superior e inferior, o sea, el giro de la sección. La estabilidad lateral de vigas deberá ser provista por arriostramientos laterales, arriostramientos para torsión o combinación de ambos. En miembros sometidos a flexión con doble curvatura el punto de inflexión no será considerado un punto arriostrado, a menos que se haya ubicado una riostra en esa posición.

> **Comentario C 6.3.** Arriostramiento de vigas. El sistema de arriostramiento de vigas debe prevenir el giro de la sección y no el desplazamiento lateral. Tanto un sistema de arriostramiento lateral (por ejemplo puntos del ala comprimida unidos a una viga soporte) como un sistema de arriostramiento torsional (por ejemplo un pórtico transversal o un diafragma rígido entre vigas adyacentes) pueden controlar efectivamente el giro. Sistemas de arriostramiento lateral que son unidos cerca del centro de gravedad de la sección de la viga no son efectivos.
>
> Para vigas con doble curvatura el punto de inflexión no puede ser considerado un punto arriostrado porque el giro puede ocurrir cerca de ese punto (Galambos 1998). Una riostra lateral en un ala cerca del punto de inflexión tampoco es efectiva. En los casos de doble curvatura la riostra lateral cercana al punto de inflexión deberá ser unida a ambas alas para prevenir el giro, o se deberá usar un sistema de arriostramiento torsional. Los requerimientos para las riostras de vigas se basan en las recomendaciones de Yura (1993).

### 6.3.1. Arriostramiento lateral

El arriostramiento lateral deberá ser unido cerca del ala comprimida, excepto en los siguientes casos:

(1) Para el extremo libre de una viga en voladizo, donde la riostra extrema deberá ser unida cerca del ala superior (en tracción).

(2) Para vigas sometidas a flexión con doble curvatura a lo largo de la longitud arriostrada, el arriostramiento lateral deberá ser unido a ambas alas en el punto arriostrado cercano al punto de inflexión.

> **Comentario C 6.3.1.** Arriostramiento lateral. Para arriostramiento lateral los siguientes requerimientos de rigidez se derivan de la siguiente aproximación de Winter:
>
> $$ \beta_{br} = 2\,N_i\,(C_b\,P_f)\,C_t\,C_d/\phi\,L_b \tag{C-6.5} $$
>
> siendo:
>
> N_i 1,0 para arriostramiento relativo. ( 4 – 2 / n) para arriostramiento nodal.
>
> n el número de riostras intermedias.
>
> P_f la fuerza de compresión en el ala de la viga, en kN. P_f = π^2 E I_{yc} (10)^{-1} / L_b^2
>
> I_{yc} el momento de inercia del ala comprimida con respecto al eje de pandeo fuera del plano, en cm^4.
>
> L_b la distancia entre riostras, en cm.
>
> C_b el factor de modificación por diagrama de momentos según Capítulo F.
>
> C_t = 1,0 para cargas en centro de gravedad de la sección.
>
> = 1 + (1,2 / n) para carga en el ala superior.
>
> C_d el factor de doble curvatura. (compresión en ambas alas).
>
> = 1 + (M_S / M_L)^2
>
> M_S el menor momento que causa compresión en cada ala, en kN.m.
>
> M_L el mayor momento que causa compresión en cada ala, en kN.m.
>
> El factor C_d varía entre 1,0 y 2,0 y debe ser aplicado sólo para riostras cercanas al punto de inflexión. El término (2 N_i.C_t) se puede considerar conservadoramente como 10 para cualquier número de riostras nodales y 4 para arriostramientos relativos. (C_b.P_f) puede ser tomado aproximadamente como (M_u.10^2 / h). Con ello se simplifica la expresión (C-6.5) para los requerimientos de rigidez, quedando como resultado las expresiones (C-6.6) y (C-6.8). La expresión (C-6.5) puede ser usada en lugar de las expresiones (C-6.6) y (C-6.8).
>
> El requerimiento de resistencia para la riostra en sistemas relativos se expresa de la siguiente manera:
>
> $$ P_{br} = 0{,}004\,M_u\,C_t\,C_d\,(10)^{-2}/h_o \tag{C-6.6a} $$
>
> y para sistemas nodales:
>
> $$ P_{br} = 0{,}01\,M_u\,C_t\,C_d\,(10)^{-2}/h_o \tag{C-6.6b} $$
>
> *Nota de transcripción:* en (C-6.6a) y (C-6.6b) el original escribe el factor de unidades $(10)^{-2}$. En las expresiones (6.5) y (6.7) del Reglamento es $(10)^2$, que es el que corresponde con $M_u$ en kNm y $h_o$ en cm.
>
> Las expresiones anteriores se basan en la hipótesis de un desplazamiento lateral inicial del ala comprimida de 0,002 L_b. Los requerimientos de resistencia de la riostra de las expresiones (6.5) y (6.7) se derivan de las expresiones (C-6.6a) y (C-6.6b) con la hipótesis de que está cargada el ala superior (C_t = 2). Las expresiones (C-6.6a) y (C-6.6b) se pueden usar en lugar de las expresiones (6.5) y (6.7) respectivamente.

#### 6.3.1(a). Sistema de arriostramiento relativo

La resistencia requerida de la riostra (kN) será:

$$ P_{br} = 0{,}008\,M_u\,C_d\,(10)^2/h_o \tag{6.5} $$

La rigidez requerida de la riostra (kN/cm) será:

$$ \beta_{br} = \frac{4\,M_u\,C_d\,(10)^2}{\phi\,L_b\,h_o} \tag{6.6} $$

siendo:

φ = 0,75

M_u la resistencia requerida a flexión de la viga, en kNm.

h_o la distancia entre centros de gravedad de las alas, en cm.

C_d = 1,0 para flexión con simple curvatura; C_d =2,0 para doble curvatura; C_d = 2 sólo es aplicable para riostras cercanas al punto de inflexión.

L_b la distancia entre riostras, en cm.

#### 6.3.1(b). Sistema de arriostramiento nodal

La resistencia requerida de la riostra (kN) será:

$$ P_{br} = 0{,}02\,M_u\,C_d\,(10)^2/h_o \tag{6.7} $$

La rigidez requerida de la riostra (kN/cm) será:

$$ \beta_{br} = \frac{10\,M_u\,C_d\,(10)^2}{\phi\,L_b\,h_o} \tag{6.8} $$

siendo:

φ = 0,75

Cuando la distancia real entre puntos arriostrados sea menor que L_q, siendo L_q la máxima distancia no arriostrada para desarrollar M_u, entonces se podrá utilizar en las expresiones (6.6) y (6.8) el valor L_b igual a L_q.

### 6.3.2. Arriostramientos para torsión

El arriostramiento torsional puede ser nodal o continuo a lo largo de la longitud de la viga.

El arriostramiento puede ser unido en cualquier ubicación de la sección transversal y no necesita ser unido cerca del ala comprimida. La unión entre el arriostramiento torsional y la viga deberá ser apta para soportar el momento requerido dado más adelante en esta Sección.

El arriostramiento para torsión puede ser proporcionado por una viga, un pórtico transversal o un diafragma unidos al miembro por una unión que trasmita momento.

> **Comentario C 6.3.2.** Arriostramiento para torsión. Los sistemas de arriostramiento torsional pueden estar unidos en forma continua a lo largo de la longitud de la viga (por ejemplo pisos de sección compuesta o losas) o unidos puntualmente en forma discreta a lo largo de la longitud de la viga (por ejemplo pórticos transversales, Figura C-6.1(d)). Un sistema de arriostramiento para torsión unido al ala traccionada es tan efectivo como uno unido al medio de la altura de la viga o al ala comprimida. Aunque la respuesta de la viga sea indiferente a la ubicación de la riostra, dicha posición en la sección transversal tendrá efecto en la rigidez de la riostra. Por ejemplo, un arriostramiento torsional unido al ala inferior generalmente tenderá a flexarse con curvatura simple (por ejemplo con una rigidez a flexión de 2EI/L, basada en las propiedades de la riostra).En cambio un arriostramiento torsional unido al ala superior generalmente tenderá a flexarse con doble curvatura(por ejemplo, con una rigidez a flexión de 6EI/L, basada en las propiedades de la riostra).
>
> Se pueden utilizar uniones semirígidas siempre que su rigidez sea considerada en la evaluación de la rigidez torsional de la riostra.
>
> Los requerimientos de los arriostramientos para torsión están basados en la resistencia a pandeo de una viga con un arriostramiento torsional continuo a lo largo de su longitud lo que fue desarrollado por Taylor y Ojalvo (1966) y modificado por Yura (2001) para tomar en cuenta la distorsión de la sección transversal.
>
> $$ M_u \le M_{cr} = \sqrt{(C_{bu}\,M_o)^2 + \frac{C_b^2\,E\,I_y\,\bar{\beta}_T}{2\,C_{tt}}} \quad \text{(en unidades compatibles)} \tag{C-6.7} $$
>
> siendo:
>
> (C_{bu}. M_o) es la resistencia a pandeo de la viga sin arriostramiento torsional.
>
> C_{bu} = 1,2 cuando está cargada el ala superior y C_{bu} = 1,0 cuando la carga está en el centro de gravedad de la sección.
>
> $\bar{\beta}_T = n\,\beta_T/L$ la rigidez del arriostramiento torsional continuo por unidad de longitud o su equivalente cuando hay n riostras nodales a lo largo de la longitud L, cada una con una rigidez β_T.
>
> El valor 2 toma en cuenta el desplazamiento inicial fuera del plano. Despreciando el término de pandeo de la viga no arriostrada se tiene una estimación conservadora de la rigidez requerida del arriostramiento para torsión (expresión (6.11) en unidades del Reglamento).
>
> Los requerimientos de resistencia para los arriostramientos solicitados a torsión fueron desarrollados sobre la base de suponer una deformación angular inicial de θ = 0,002 (L_b/h_0) donde h_0 es la altura de la viga. Cuando la riostra suministra al menos 2 veces la rigidez ideal, resulta en el arriostramiento un momento M_{br} =β_T θ_0. Usando la expresión (6.11)(en unidades compatibles y sin φ) la resistencia requerida para el arriostramiento torsional resulta:
>
> $$ M_{br} = \beta_T\,\theta_0 = \left(\frac{2{,}4\,L\,M_u^2}{n\,E\,I_y\,C_b^2}\right)\left(\frac{L_b}{500\,h_0}\right) \tag{C-6.8} $$
>
> Para obtener la expresión (6.9) se simplificó la expresión anterior de la siguiente manera:
>
> $$ M_{br} = \left(\frac{2{,}4\,L\,M_u^2}{n\,E\,I_y\,C_b^2}\right)\left(\frac{L_b}{500\,h_0}\right)\left(\frac{\pi^2 L_b^2}{\pi^2 L_b^2}\right) = \left(\frac{2{,}4\,\pi^2\,L\,M_u^2}{500\,n\,C_b\,L_b}\right)\left(\frac{M_u}{h_0}\right)\left(\frac{L_b^2}{C_b\,\pi^2\,E\,I_y}\right) \quad \text{[sic]} \tag{C-6.9} $$
>
> *Nota de transcripción:* en el segundo miembro el original deja $M_u^2$ en el primer paréntesis y además $M_u$ en el segundo. Para que las dos formas sean iguales, en el primer paréntesis corresponde $M_u$.
>
> El término (M_u / h_0) puede ser tomado aproximadamente como la fuerza en el ala P_f.
>
> El término (L_b^2 /C_bπ^2E I_y) puede representarse por la inversa del doble de la resistencia a pandeo del ala (1/2P_f). Reemplazando términos y dando valor a las constantes resulta la expresión (6.9) del Apéndice 6 del Reglamento:
>
> $$ M_{br} = \left(\frac{0{,}024\,M_u\,L}{n\,C_b\,L_b}\right) \tag{C-6.10} $$
>
> Las expresiones (6.9) y (6.12) dan los requerimientos de resistencia y rigidez para vigas doblemente simétricas. Para secciones con simetría simple estas expresiones generalmente son conservadoras. Una mejor estimación del requerimiento de resistencia para arriostramiento torsional para esas secciones se puede obtener reemplazando en la expresión (C-6.8) I_y por I_{eff} dado por la expresión siguiente:
>
> $$ I_{eff} = I_{yc} + \left(\frac{t}{c}\right) I_{yt} \tag{C-6.11} $$
>
> siendo:
>
> t la distancia del eje neutro a la fibra extrema traccionada, en cm.
>
> c la distancia del eje neutro a la fibra extrema comprimida, en cm.
>
> I_{yc}, I_{yt} los momentos de inercia de las alas comprimida y traccionada, respectivamente, con respecto a un eje que pase por el alma, en cm^4.
>
> Una buena estimación del requerimiento de rigidez para arriostramientos torsionales formados por una viga doble Te de simetría simple, se puede obtener usando la expresión (6.11) del Apéndice 6 del Reglamento pero reemplazando I_y por I_{eff} dado por la expresión (C-6.11).
>
> El término β_{sec} en las expresiones (6.10), (6.12) y (6.13) considera la distorsión de la sección transversal. Un rigidizador de alma en el punto de arriostramiento reduce la distorsión de la sección transversal y mejora la efectividad del arriostramiento para torsión.
>
> Cuando un pórtico transversal se une cerca de ambas alas o un diafragma tiene aproximadamente la altura de la viga, entonces la distorsión del alma es insignificante y β_{sec} tiende a infinito. La rigidez requerida por el arriostramiento β_{Tb}, dada por la expresión (6.10) se obtiene resolviendo la siguiente ecuación que representa la rigidez del sistema de arriostramiento incluyendo los efectos de la distorsión:
>
> $$ \frac{1}{\beta_T} = \frac{1}{\beta_{Tb}} + \frac{1}{\beta_{sec}} \tag{C-6.12} $$
>
> Los cordones paralelos de vigas reticuladas, cuando ambos cordones se extienden hasta el final del vano y están unidos a soportes, pueden ser tratados como vigas. En las expresiones (6.5) a (6.9) M_u se puede considerar como el producto de la máxima fuerza de compresión en el cordón por la altura de la viga reticulada y así determinar los requerimientos de rigidez y resistencia del arriostramiento. No es necesario considerar los efectos de la distorsión de la sección transversal β_{sec} cuando se usan para arriostrar pórticos transversales de altura igual a la altura total de la viga. Cuando alguno de los cordones no se extienda hasta el extremo del vano se deberá controlar el giro cerca de los extremos del vano con el uso de pórticos transversales o amarras.

#### 6.3.2(a). Sistema de arriostramiento nodal

La resistencia requerida a momento del arriostramiento (kNm) será:

$$ M_{br} = \frac{0{,}024\,M_u\,L}{n\,C_b\,L_b} \tag{6.9} $$

La rigidez requerida (kNm/radián) del pórtico transversal o diafragma de arriostramiento será:

$$ \beta_{Tb} = \frac{\beta_T}{\left(1 - \dfrac{\beta_T}{\beta_{sec}}\right)} \tag{6.10} $$

donde:

$$ \beta_T = \frac{24\,L\,M_u^2}{\phi\,n\,E\,I_y\,C_b^2}\,(10)^2 \tag{6.11} $$

$$ \beta_{sec} = \frac{0{,}33\,E}{h_o}\left(\frac{1{,}5\,h_o\,t_w^3}{12} + \frac{t_s\,b_s^3}{12}\right)(10)^{-2} \tag{6.12} $$

siendo:

φ = 0,75

L la longitud de la viga arriostrada, en cm.

n el número de puntos arriostrados nodalmente dentro de la longitud de la viga.

E el módulo de elasticidad longitudinal del acero = 200 000 MPa.

I_y el momento de inercia de la sección transversal de la viga con respecto al eje de pandeo fuera del plano, en cm^4.

C_b el factor de modificación definido en el Capítulo F.

t_w espesor del alma de la viga, en cm.

t_s el espesor del rigidizador de alma, en cm.

b_s el ancho del rigidizador para rigidizadores de un solo lado. (usar el doble del ancho del rigidizador individual para pares de rigidizadores), en cm.

β_T la rigidez del arriostramiento excluida la distorsión del alma, en kNm/radián.

β_{sec} la rigidez distorsional del alma, incluído el efecto de rigidizadores transversales del alma, cualquiera sean ellos, en kNm/radián.

Si β_{sec} < β_T, la expresión (6.10) da valores negativos, lo cual indica que el sistema de arriostramiento torsional de la viga puede no ser efectivo debido a una inadecuada rigidez distorsional del alma.

Cuando sea necesario, el rigidizador del alma se extenderá en toda su altura y se deberá unir al ala si el arriostramiento torsional también está unido al ala. Alternativamente se permitirá que el extremo del rigidizador termine a una distancia de 4 t_w desde cada ala de la viga que no esté directamente unida al arriostramiento torsional.

Cuando la distancia real entre puntos no arriostrados sea menor que L_q, siendo L_q la máxima distancia no arriostrada para desarrollar M_u, se podrá utilizar en la expresión (6.9) L_b igual a L_q.

#### 6.3.2(b). Sistema de arriostramiento torsional continuo

Para arriostramientos continuos se usarán las expresiones (6.9), y (6.10) con las siguientes modificaciones:

(1) (L / n) = 1;

(2) L_b será tomada igual a la máxima longitud no arriostrada permitida para la viga basada en la resistencia requerida a flexión M_u.

(3) La rigidez distorsional para un alma no rigidizada (kNm/m radián) será:

$$ \beta_{sec} = \frac{0{,}33\,E\,t_w^3}{12\,h_o} \tag{6.13} $$

## 6.4. Arriostramiento de viga-columna

Para el arriostramiento de una viga-columna, la resistencia y rigidez requeridas para fuerza axil se determinarán con las especificaciones de la Sección 6.2., y la resistencia y rigidez requeridas para flexión serán determinadas con las especificaciones de la Sección 6.3..

El valor determinado será una combinación de lo siguiente:

(a) Cuando se utilice un arriostramiento lateral relativo, la resistencia requerida será tomada como la suma de los valores determinados con las expresiones (6.1) y (6.5), y la rigidez requerida se tomará como la suma de los valores determinados con las expresiones (6.2) y (6.6).

(b) Cuando se utilice un arriostramiento lateral nodal, la resistencia requerida será tomada como la suma de los valores determinados con las expresiones (6.3) y (6.7), y la rigidez requerida se tomará como la suma de los valores determinados con las expresiones (6.4) y (6.8). En las expresiones (6.4) y (6.8), L_b para la viga-columna será tomado como la longitud no arriostrada real y no se considerará lo especificado en las Secciones 6.2.2. y 6.3.1(b) que señalan que L_b no necesita considerarse menor que la máxima longitud efectiva permitida basada en P_u y M_u.

(c) Cuando un arriostramiento torsional sea proporcionado para flexión, combinado con un arriostramiento relativo o nodal para fuerza axil, la resistencia y rigidez requeridas serán combinadas o distribuidas de manera que sean consistentes con la resistencia provista por el detalle (o detalles) reales del arriostramiento.

> **Comentario C 6.4.** Arriostramiento de viga-columna. La sección sobre arriostramientos de viga-columna se incluye en la Especificación base AISC-2010. Los requerimientos de arriostramiento para columnas y para vigas son superpuestos para llegar a los requerimientos para viga-columna. Este enfoque tiende a ser conservador y puede ser deseable en algunos casos realizar un análisis racional más preciso.

## 6.5. Arriostramiento de pórticos

En pórticos arriostrados cuya estabilidad lateral sea provista por sistemas reticulados, tabiques de hormigón armado o mampostería, u otros medios equivalentes, la fuerza de corte requerida (kN) por piso o panel arriostrado será:

$$ P_{br} = 0{,}004\,\Sigma P_u \tag{6.14} $$

La rigidez lateral requerida (kN/cm) por piso o panel será:

$$ \beta_{br} = \frac{2\,\Sigma P_u}{\phi\,L} \tag{6.15} $$

siendo:

φ = 0,75

Σ P_u la sumatoria de las resistencias axiles requeridas de las columnas del piso o panel soportado por el arriostramiento, debidas a acciones mayoradas, en kN.

L la altura del piso o espaciamiento de paneles, en cm.

Estos requerimientos para la estabilidad del piso serán combinados con las fuerzas laterales y los requerimientos de desplazamiento lateral debidos a otras causas, tales como acciones de viento o sísmicas.
