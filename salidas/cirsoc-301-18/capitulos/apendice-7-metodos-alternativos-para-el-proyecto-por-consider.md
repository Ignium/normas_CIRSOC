# Apéndice 7. Métodos alternativos para el proyecto por consideraciones de estabilidad y resistencia

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 311–320; del PDF de Comentarios: 281–295.*

En este Apéndice se presentan métodos alternativos al método de análisis directo para el proyecto por consideraciones de estabilidad y resistencia definido en el Capítulo C de este Reglamento.

Los métodos alternativos incluidos en este Apéndice son: Método de la longitud efectiva y Método de análisis de primer orden.

Su contenido está organizado de la siguiente manera:

- 7.1. Especificaciones generales para la estabilidad de la estructura

- 7.2. Método de la longitud efectiva (MLE)

- 7.3. Método de análisis de primer orden (MAPO)

> **Comentario general del Apéndice 7.**
>
> En el Apéndice 7 se dan las especificaciones para el Proyecto por Estabilidad y Resistencia por el método de la longitud efectiva y por el método de análisis de primer orden. Ellos son métodos alternativos al Método de Análisis Directo especificado en el Capítulo C.
>
> Los métodos especificados en el Apéndice 7 utilizan en el análisis la geometría nominal de la estructura y las rigideces elásticas nominales de sus miembros (Ei y Ea). Por ello los límites para la relación de desplazamientos relativos de segundo y de primer orden (Δ_{2º}/ Δ_{1º}) especificados en el Capítulo C y en el Apéndice 7 son diferentes. Para el método de análisis directo, el límite de 1,7 para ciertos requerimientos está basado en la utilización de una rigidez reducida (Ei* y Ea*). Para el metodo de la longitud efectiva y para el método de análisis de primer orden, el equivalente límite de 1,5 está basado en el uso de las rigideces sin reducciones (Ei y Ea).

## 7.1. Especificaciones generales para la estabilidad de la estructura

Se deberá asegurar la estabilidad global y la resistencia de la estructura como la de todos y cada uno de sus elementos componentes. La estructura además deberá tener suficiente rigidez lateral que limite los desplazamientos laterales. La estabilidad y rigidez pueden ser provistas por:

(a) La rigidez lateral propia del plano, la que puede ser provista por alguna de las siguientes posibilidades:

• Triangulaciones, diagonalizaciones, arriostramientos en K, X, Y, u otros sistemas de arriostramiento para pórticos arriostrados en el plano.

• Rigidez de las uniones entre las barras.

• Columnas en voladizo empotradas en la base.

(b) La rigidez lateral de planos paralelos al considerado, vinculados al mismo por un sistema horizontal de arriostramiento. Dichos planos pueden ser:

• Pórticos arriostrados en su plano.

• Pórticos de nudos rígidos.

• Tabiques de hormigón armado o mampostería, núcleos, o similares.

Los efectos de las acciones sobre la estructura y sus elementos componentes se determinarán por análisis estructural. Con los efectos así determinados, se realizarán las verificaciones de estados límite últimos y de servicio.

Todos los efectos dependientes de las cargas deberán ser determinados con las combinaciones de acciones mayoradas definidas en la Sección B.2..

Como alternativa al metodo de análisis directo especificado en las Secciones C.1.1., C.2. y C.3., se permite el proyecto de estructuras por estabilidad y resistencia ya sea con el método de la longitud efectiva especificacado en la Sección 7.2. o con el método de análisis de primer orden especificado en la Sección 7.3., con las limitaciones especificadas en cada caso en dichas Secciones.

## 7.2. Método de la longitud efectiva (MLE)

> **Comentario C 7.2.** Método de la longitud efectiva (MLE). El concepto de longitud efectiva permite asimilar el comportamiento frente al pandeo de una barra comprimida de un pórtico de longitud real L con cualquier condición de vínculo, al de una barra biarticulada equivalente de una longitud kL sometida a carga axil. Además puede ser usado en métodos de estimación del efecto de interacción entre un pórtico y cada una de sus columnas. Si bien el concepto es totalmente válido para estructuras ideales, su instrumentación práctica en las estructuras reales implica suponer el cumplimiento de varias hipótesis de condiciones ideales, que serán mencionadas más adelante.
>
> Las especificaciones de esta Sección junto al uso, en ciertos casos, de longitudes efectivas (kL) de columnas mayores que las longitudes reales para determinar las resistencias nominales a compresión axil, consideran los efectos de desplomes iniciales y la eventual reducción de rigidez en los miembros por inelasticidad. Para el análisis estructural no se requieren reducciones en las rigideces.
>
> La longitud efectiva, kL, para el pandeo de la columna, basada en la teoría de estabilidad elástica (o eventualmente inelástica), o alternativamente la equivalente carga de pandeo elástico F_e =(π^2 E I / (kL)^2) es utilizada para determinar la resistencia nominal a compresión axil P_n de la columna. Ello mediante una curva de pandeo empírica que toma en cuenta las imperfecciones geométricas (deformación inicial) y la fluencia no uniforme por efecto de las tensiones residuales. Esta resistencia nominal a compresión axil, con su respectivo factor de resistencia, se combina con la resistencia de diseño a flexión y las resistencias requeridas de segundo orden a compresión axil (P_u) y a flexión (M_u) en las expresiones de interacción para viga-columna.
>
> Determinación del Factor de Longitud Efectiva k
>
> Para el análisis de la resistencia de una columna comprimida axilmente se pueden presentar dos situaciones de efectos opuestos.
>
> En un pórtico de nudos rígidos lateralmente desplazable, cuando se aplica la carga suficiente para que la columna pandee, la longitud efectiva de pandeo supera la longitud real de la columna (Figura C-7.2.1a). Si el mismo pórtico estuviera arriostrado, lo que convierte sus nudos en indesplazables, la longitud efectiva será menor que la longitud real de la columna en razón de la restricción al giro que introduce en la cabeza la rigidez de la viga (Figura C-7.2.1b). Así el factor k, relación entre longitud efectiva y real de la columna, puede ser mayor o menor que 1, según que el pórtico sea o no desplazable.
>
> **Figura C-7.2.1. Longitud efectiva de pandeo de columnas.**
>
> ![](../figuras/fig-C-7.2.1.jpg)
>
> *Descripción de la figura:* pórtico con columnas de altura $L$ articuladas en la base. (a) Desplazable: la longitud efectiva $kL$ es mayor que $L$. (b) Indesplazable: $kL$ es menor que $L$.
>
> (a) Pórticos arriostrados (nudos no desplazables)
>
> Los pórticos arriostrados son comúnmente idealizados como sistemas de reticulados verticales en voladizo, con sus nudos articulados, ignorando los momentos flectores secundarios en sus barras. El factor de longitud efectiva de las barras componentes es normalmente tomado como k = 1,0, a menos que un valor menor sea justificado mediante análisis estructural y el proyecto de sus miembros y sus uniones sea consistente con esa hipótesis. Si los nudos se consideran en el análisis como nudos rígidos, los momentos flectores resultantes deberán ser considerados en el proyecto de los miembros y sus uniones.
>
> Si se considera k < 1,0 para la determinación de P_n en un miembro de un pórtico arriostrado, también deberán ser considerados los requerimientos adicionales para la estabilidad del sistema de arriostramiento y la influencia de los momentos de segundo orden en las vigas rígidamente unidas a las columnas. Las especificaciones del Apéndice 6 para los sistemas de arriostramiento no consideran los requerimientos adicionales resultantes de considerar k <1,0 en los miembros comprimidos de pórticos arriostrados. Generalmente será necesario un análisis elástico de segundo orden para la determinación de los momentos de segundo orden en las vigas rígidamente unidas a los miembros comprimidos proyectados con k < 1,0. Por ello es recomendable proyectar los miembros comprimidos de pórticos arriostrados con k = 1,0, excepto en situaciones especiales donde se justifique realizar los cálculos adicionales mencionados.
>
> (b) Pórticos no arriostrados (nudos desplazables)
>
> La estabilidad de los pórticos no arriostrados depende fundamentalmente de la rigidez a flexión de las vigas y columnas unidas. Puede ser necesario considerar la reducción de rigidez debida a las deformaciones por corte cuando las luces sean pequeñas y/o los miembros tengan mucha altura o los miembros sean de alma abierta.
>
> Cuando se emplee el método de la longitud efectiva, el proyecto de toda viga-columna de un pórtico no arriostrado se deberá basar en una longitud efectiva kL mayor que la longitud real L, salvo cuando se satisfacen condiciones específicas basadas en una gran rigidez estructural. Cuando la relación (Δ_{2º orden}/ Δ_{1º orden}) (o equivalentemente B_2) sea menor o igual que 1,1, se podrán proyectar las columnas con k = 1,0. Esta simplificación para estructuras rígidas produce un error máximo del 6% en la verificación de la resistencia de las vigacolumnas realizada con las especificaciones del Capítulo H (White y Hajjar, 1997a). Si la relación de desplazamientos de segundo y de primer orden resulta mayor que 1,1 se deberá calcular con k >1,0.
>
> Una gran cantidad de métodos han sido sugeridos para el cálculo de k. (Kavanagh, 1962; Le Messurier, 1977; Comité ASCE de tareas sobre longitud efectiva, 1997; White y Hajjar, 1997b). Los métodos van desde una simple idealización de una única columna como se indica en la Tabla C-7.1, hasta complejas soluciones de pandeo para pórticos y condiciones de carga específicos. En algunos tipos de pórticos los factores k son estimados o calculados en forma sencilla y resultan una herramienta conveniente para el proyecto por estabilidad y resistencia. En otros tipos de estructuras, la determinación de valores confiables de k se deberá determinar mediante tediosos procedimientos manuales y en esos casos, resulta más conveniente analizar la estabilidad y resistencia del sistema con el método de análisis directo.
>
> • En la Tabla C-7.1 se dan valores teóricos de k para seis condiciones ideales, con nudos perfectamente articulados y/o empotrados.
>
> Además se indican valores de proyecto de k, recomendados por el S.S.R.C. (Structural Stability Research Council), para ser utilizados cuando las condiciones reales de vínculo de la columna se aproximan a las teóricas ideales indicadas en la Tabla. En general los valores recomendados son mayores que sus equivalentes teóricos en razón de que raramente se pueden ejecutar nudos totalmente rígidos.
>
> La columna del pórtico de la Figura C-7.2.1a se podría asimilar al caso f indicado en la Tabla C-7.1 pero valen las siguientes consideraciones. Si la rigidez de la viga (en general la rigidez combinada de las vigas que concurren al nudo) no es suficientemente grande con respecto a la de la columna, no se alcanzará a enderezar la deformada de la columna en su extremo superior (condición teórica) por lo que el factor k será mayor que 2. O sea la mayor o menor cercanía a la condición teórica supuesta en el extremo superior depende de la rigidez relativa de la o las vigas que concurren al nudo con respecto a la de la columna.
>
> Por otra parte se debe examinar la condición real de giro del extremo inferior. Se ha demostrado, (Galambos,1988) que en los casos en que las bases son proyectadas para trasmitir sólo cargas verticales, existe una restricción importante al giro cuando la placa de apoyo es anclada de manera tradicional. En ese caso, y cumpliéndose la condición teórica en el extremo superior se puede tomar conservadoramente k = 1,5. El Proyectista Estructural deberá pues evaluar las condiciones reales de los extremos para adoptar de la Tabla C-C.2.1 en cada situación, el caso que pueda representar más exactamente el comportamiento de la columna analizada.
>
> **Tabla C-7.1. Valores de K para columnas**
>
> ![](../figuras/tab-C-7.1.jpg)
>
> | | (a) | (b) | (c) | (d) | (e) | (f) |
> |---|---|---|---|---|---|---|
> | Vínculo superior | Rotación y Traslación impedida | Rotación libre y Traslación impedida | Rotación impedida y Traslación libre | Rotación libre y Traslación impedida | Rotación libre y Traslación libre | Rotación impedida y Traslación libre |
> | Vínculo inferior | Rotación y Traslación impedida | Rotación y Traslación impedida | Rotación y Traslación impedida | Rotación libre y Traslación impedida | Rotación y Traslación impedida | Rotación libre y Traslación impedida |
> | Valores teóricos de K | 0,5 | 0,7 | 1,0 | 1,0 | 2,0 | 2,0 |
> | Valores recomendados de proyecto para condiciones reales | 0,65 | 0,80 | 1,2 | 1,0 | 2,10 | 2,0 |
>
> *Descripción de la figura:* esquema de los seis casos de columna con su forma de pandeo en línea de puntos, y la leyenda de los símbolos de vínculo.
>
> • Otro método disponible para determinar k es el uso de nomogramas como los de la Figura C-7.2.2 que proporcionan un método rápido para la determinación de los valores adecuados de k. El nomograma (a) es para pórticos arriostrados y el (b) para pórticos no arriostrados.
>
> El nomograma (a) para pórticos arriostrados está basado en la siguiente expresión:
>
> $$ \frac{G_A G_B}{4}(\pi/k)^2 + \left(\frac{G_A + G_B}{2}\right)\left(1 - \frac{\pi/k}{\operatorname{tg}(\pi/k)}\right) + \frac{2\operatorname{tg}(\pi/2k)}{(\pi/k)} - 1 = 0 \tag{C-7.1} $$
>
> El nomograma (b) para pórticos desplazables está basado en la siguiente expresión:
>
> $$ \frac{G_A G_B\,(\pi/k)^2 - 36}{6\,(G_A + G_B)} - \frac{(\pi/k)}{\tan(\pi/k)} = 0 \tag{C-7.2} $$
>
> donde con carácter general:
>
> $$ G = \frac{\sum (E_c I_c/L_c)}{\sum (E_g I_g/L_g)} = \frac{\sum (EI/L)_c}{\sum (EI/L)_g} \tag{C-7.3} $$
>
> siendo:
>
> A y B los subíndices que hacen referencia a los nudos extremos de la columna considerada.
>
> ∑ la sumatoria de todos las barras rígidamente unidas al nudo y contenidas en el plano de pandeo de la columna considerado.
>
> E_c el módulo de elasticidad del material de la columna;
>
> I_c el momento de inercia de la columna y L_c la longitud no arriostrada de la columna.
>
> E_g el módulo de elasticidad del material de la viga;
>
> I_g el momento de inercia de la viga y L_g la longitud no arriostrada de la viga u otra barras de restricción. I_c e I_g los valores deben ser calculados con respecto a los ejes perpendiculares al plano de pandeo considerado.
>
> Para los extremos articulados, G es teóricamente infinito, pero a menos que se materialice efectivamente la articulación con un pasador totalmente libre de fricción se tomará G = 10 para el Proyecto práctico.
>
> Si la columna está rígidamente unida a una base adecuadamente proyectada (o sea teóricamente empotrada) se puede tomar prácticamente G = 1. Valores menores sólo se podrán utilizar si se justifica mediante análisis.
>
> - Esquema de deformación supuesto:
>
> ![](../figuras/fig-p625C4.jpg)
>
> *Descripción de la figura:* (sin título en el original) deformada de pandeo de pórticos indesplazables, con la viga en curvatura simple, y desplazables, con la viga en curvatura doble y punto de inflexión a $L_g/2$.
>
> **Figura C-7.2.2. Nomogramas para k en columnas de pórticos.**
>
> ![](../figuras/fig-C-7.2.2.jpg)
>
> *Descripción de la figura:* dos nomogramas con las escalas $G_A$, $K$ y $G_B$; $K$ se lee en la recta que une $G_A$ con $G_B$. (a) Desplazamiento lateral impedido: $K$ de 0,5 a 1,0. (b) Desplazamiento lateral permitido: $K$ de 1,0 a 20,0 e infinito.
>
> *Nota de transcripción:* para obtener $k$ sin leer el gráfico, resolver la expresión (C-7.1) en pórticos arriostrados, nomograma (a), o la (C-7.2) en pórticos desplazables, nomograma (b).
>
> Los nomogramas son válidos para diferentes materiales cuando se utilice la rigidez efectiva EI apropiada.
>
> Sin embargo se debe hacer notar que estos nomogramas han sido confeccionados en base a hipótesis ideales que la mayoría de las veces no se cumplen en la estructura real (Galambos,1988; ASCE Task Comitee on Effective Length, 1997).
>
> Estas hipótesis son las siguientes:
>
> 1) Comportamiento del material totalmente elástico (E = constante). 2) Todas las barras tienen su sección transversal constante en toda su longitud. 3) Todos los nudos son rígidos. 4) Para pórticos no desplazables las rotaciones en los extremos opuestos de las vigas son de igual magnitud y producen una flexión de la viga con simple curvatura. 5) Para pórticos desplazables las rotaciones en los extremos opuestos de las vigas son de igual magnitud y producen una flexión de la viga con doble curvatura. 6) Los parámetros de rigidez L P (EI) de todas las columnas son iguales. 7) La restricción al giro del nudo se distribuye entre la columna superior e inferior del mismo en proporción al EI/ L de las dos columnas. 8) Todas las columnas pandean simultáneamente. 9) No existen en las vigas fuerzas de compresión importantes.
>
> Cuando las condiciones reales difieran de las hipótesis supuestas, la utilización del nomograma en la forma dada en la Figura C-7.2.2 puede llevar a valores de k incorrectos, por lo que el Proyectista Estructural deberá evaluar adecuadamente la condición real de la estructura para el uso de los nomogramas, realizando las correcciones que fueran necesarias.
>
> Correcciones sobre valores obtenidos del nomograma
>
> (1) Corrección por inelasticidad
>
> En ambos nomogramas para calcular G_A y G_B se reemplazará (E_c I_c) por τ_b(E_c I_c) para todas las columnas, (τ_b según expresiones C.2.2a y C.2.2b, Capítulo C).
>
> (2) Corrección por giros extremos de vigas, no iguales
>
> • En pórticos no desplazables cuando el extremo mas alejado de la viga está articulado se multiplicará (EI/L)_g por 1,5. Cuando el extremo más alejado de la viga está empotrado se multiplicará (EI/L)_g por 2.
>
> • En pórticos desplazables cuando el extremo más alejado de la viga está articulado, se multiplicará (EI/L)_g por 0,5.
>
> • En pórticos desplazables se puede obtener un valor mas preciso de G a partir de los momentos extremos de la viga, cuando el punto de inflexión frente a cargas laterales no se produce en la mitad de la viga.
>
> El valor correcto de L_g será L’_g = L_g.[ 2 - M_F / M_N] donde M_F es el momento en el extremo mas alejado de la viga y M_N es el momento en el extremo mas cercano. Cuando M_F / M_N > 2, L’_g se hace negativo, lo cual, aunque real (giro en sentido contrario), dará valores negativos de G. Estos están fuera del campo del ábaco, pero pueden usarse esos valores negativos en la expresión de la sumatoria de la expresión C-7.3.
>
> (3) Corrección por vigas con cargas axiles significatívas
>
> Una fuerza axil de compresión en la viga reduce su rigidez, lo que tiene un efecto adverso en el factor k de la columna (ver hipótesis 9). Para considerar el efecto de una compresión axil en una viga se modifica el parámetro de rigidez de la viga (E.I / L)_g en la expresión (C-7.3) multiplicándolo por el factor:
>
> $$ \left[1 - \frac{Q}{Q_{cr}}\right] \tag{C-7.4} $$
>
> siendo:
>
> Q la fuerza axil de compresión en la viga, en kN.
>
> Q_{cr} la carga de pandeo elástico de la viga en el plano con k = 1, en kN.
>
> Las fuerzas axiles de tracción en las vigas pueden ignorarse para la determinación de G.
>
> (4) Corrección por flexibilidad de las uniones
>
> Cuando la unión viga-columna analizada sea una articulación (US), esa viga no podrá ser considerada en el término Σ (E.I / L)_g para calcular G. Solamente las uniones tipo TR podrán ser usadas directamente en la determinación de G (hipótesis 3). Se pueden utilizar las uniones tipo PR con una determinada respuesta momento-rotación pero el término (E.I / L)_g de cada viga deberá ser ajustado por la flexibilidad de la unión. El ASCE Task Comitee on Effective Length (1997) provee una detallada discusión de la estabilidad de pórticos con uniones PR semirígidas. Estas uniones no podrán ser consideradas como uniones rígidas (TR) cuando aseguran la estabilidad del pórtico. En los Comentarios del Capítulo B se encuentra información adicional sobre las uniones semirígidas PR.
>
> (c) Sistemas estructurales mixtos
>
> Cuando se utilicen sistemas estructurales mixtos, todos los sistemas deberán ser incluidos en el análisis estructural. Se deberá tener en cuenta las variaciones de rigidez en los tabiques de hormigón o muros de mampostería según sea el grado de fisuración posible. Ello se deberá considerar tanto para las combinaciones de acciones para los estados límite de servicio como para las combinaciones de acciones para los estados límite últimos.
>
> Es prudente que el Proyectista Estructural considere un rango de rigideces posibles, así como los procesos de retracción, fluencia lenta y secuencia de carga de la estructura de manera de dejar cubiertos los posibles comportamientos y permita dotar de la resistencia y rigidez suficiente a todos los elementos de unión entre los distintos sistemas.
>
> Para la determinación de las resistencias de diseño, los elementos comprimidos de pórticos de nudos desplazables serán proyectados con los factores de longitud efectiva que correspondan a esos pórticos. Otros miembros comprimidos pueden ser proyectados adoptando k = 1,0.
>
> (d) Determinación del factor de longitud efectiva k_2 considerando el pandeo no simultáneo de las columnas del piso y la influencia de las columnas del piso que no aportan rigidez lateral.
>
> La inestabilidad lateral de un pórtico no arriostrado (a nudos desplazables) es un fenómeno de piso (o nivel) que involucra a la suma de las resistencias a desplazamiento lateral de cada columna del piso y a la suma de las cargas axiles gravitatorias mayoradas de todas las columnas del piso. Si cada columna del piso (o nivel) es dimensionada para soportar sus propias carga axil P y momento P.Δ, entonces todas las columnas pandearán simultáneamente (hipótesis 8). En esta condición no hay interacción entre las columnas del piso; la inestabilidad lateral de la columna y la del pórtico ocurrirá al mismo tiempo. Sin embargo, en la mayoría de los casos no se dan esas condiciones y los sistemas reales deben redistribuir los efectos P- Δ, pues no puede ocurrir que una columna aislada pandee lateralmente sin que todas las columnas del piso también pandeen. Esa redistribución de la Σ (PΔ) entre las columnas del piso (o nivel) se realiza en función de la rigidez a desplazamiento lateral de las mismas y se puede realizar con diafragmas de piso o vigas reticuladas de arriostramiento.
>
> En pórticos desplazables pueden ser utilizadas columnas que no tengan prácticamente rigidez flexional en el plano considerado, o con sus extremos supuestos articulados (Figura C- 7.2.3). La presencia de estas columnas (que podemos llamar columnas sin rigidez lateral) produce en el pórtico un efecto desestabilizante producto de sus cargas axiles y de su falta de rigidez lateral. Este efecto deberá ser considerado en su influencia sobre las otras columnas del pórtico que proveen resistencia frente a fuerzas horizontales. Las columnas sin rigidez lateral podrán ser dimensionadas con un k = 1 para el plano del pórtico. Una columna puede no tener rigidez en un plano y aportar rigidez para un pórtico en el plano normal.
>
> Similarmente existe la citada interacción entre las columnas del piso y la redistribución de los efectos P-Δ cuando hay columnas cargadas por debajo de su resistencia de diseño a pandeo y otras con cargas cercanas o iguales a sus resistencias de diseño a pandeo, o sea columnas que no pandean simultáneamente. En ese caso las columnas más cargadas del piso transfieren parte de sus momentos PΔ a las menos cargadas.
>
> **Figura C-7.2.3. Pórticos desplazables con columnas sin rigidez lateral.**
>
> ![](../figuras/fig-C-7.2.3.jpg)
>
> *Descripción de la figura:* pórtico de cuatro vanos con columnas C1 a C5 cargadas. C1 y C5 están empotradas en la base y unidas rígidamente a la viga; C2, C3 y C4 están dibujadas con articulaciones en los dos extremos. Rótulos: «C2, C4: columnas sin rigidez»; «C1, C3, C5: columnas que aportan rigidez» [sic].
>
> *Nota de transcripción:* el rótulo cuenta a C3 entre las columnas que aportan rigidez, pero el dibujo la muestra biarticulada, igual que C2 y C4.
>
> Ambos efectos (pandeo no simultáneo y presencia de columnas que no aportan rigidez lateral) pueden ser tomados en cuenta a través del factor de longitud efectiva. Se designa por k_2 al factor que considera ambos efectos.
>
> • Determinación de k_2
>
> Se consideran dos métodos para evaluar la estabilidad de piso (o nivel) de un pórtico y determinar el factor de longitud efectiva k_2. Ellos son el método de la rigidez de piso (LeMessurier, 1976 y 1977) y el método del pandeo de piso (Yura, 1971). Adicionalmente se plantea también un enfoque simplificado propuesto por Le Messurier.
>
> El valor de k_2 determinado por la expresión (C-7.5) o la expresión (C-7.8) puede ser usado directamente en las expresiones del Capítulo E.
>
> Es importante hacer notar que no es conveniente utilizar el valor de k_2 resultante de estas expresiones para calcular el modo de pandeo del piso como la suma de los [π^2 E I / (kL)^2] de las columnas del piso que aportan rigidez lateral. Además, es de hacer notar que el valor de P_n para cada columna, calculado con el k_2 determinado por ambos métodos citados, no puede ser tomado mayor que el valor de P_n determinado con el factor de longitud efectiva correspondiente al pandeo de la columna como perteneciente al pórtico supuesto como indesplazable.
>
> (a) Método de la Rigidez de Piso
>
> El factor de longitud efectiva k_2 para una columna que aporta rigidez lateral se define por la siguiente expresión:
>
> $$ k_2 = \sqrt{\frac{\sum P_u}{(0{,}85 + 0{,}15\,R_L)\,P_u}\left(\frac{\pi^2 E\,I}{10\,L^2}\right)\left(\frac{\Delta_{oH}}{L\,\sum H}\right)} \ge \sqrt{\frac{\pi^2 E\,I}{10\,L^2}\left(\frac{\Delta_{oH}}{1{,}7\,H\,L}\right)} \tag{C-7.5} $$
>
> siendo:
>
> Σ P_u la suma de las resistencias axiles requeridas de todas las columnas de un piso aporten o no rigidez lateral, en kN.
>
> P_u la resistencia axil requerida de la columna que aporta rigidez lateral analizada, en kN.
>
> E el módulo de elasticidad longitudinal del acero = 200.000 MPa.
>
> Δ_{oH} el desplazamiento lateral relativo del piso considerado, en cm.
>
> Σ H la suma de todas las fuerzas horizontales que producen Δ_{oH} (esfuerzo de corte del piso), en kN.
>
> I el momento de inercia de la columna que aporta rigidez lateral analizada, en cm^4.
>
> L la altura del piso, en cm.
>
> H el esfuerzo de corte en la columna que aporta rigidez lateral analizada debido a las fuerzas horizontales que producen Δ_{oH}, en kN.
>
> R_L la relación entre la resistencia axil requerida de las columnas que no aportan rigidez lateral y la suma de las resistencias axiles requeridas de todas las columnas de un piso (ΣP_{u sin rig.lateral} / Σ P_u).
>
> Es de hacer notar que la expresión (C-7.5) es aplicable sólo para el caso en que todas las columnas del piso tengan la misma altura.
>
> Con la aplicación del primer miembro de la desigualdad (C-7.5) algunas columnas que tengan una pequeña contribución a la rigidez lateral del piso, podrán tener un k_2 menor que 1,0. El límite establecido por el lado derecho de la desigualdad es un valor mínimo que considera la interacción entre el pandeo del pórtico en el modo desplazable y en el modo indesplazable (Comité ASCE de Tareas sobre Longitud Efectiva, 1997; White y Hajjar, 1997a).
>
> El propósito de R_L es considerar la influencia del efecto P-δ en la rigidez lateral de las columnas del piso.
>
> La inecuación (C-7.5) puede ser reescrita para obtener la carga de pandeo elástico de la columna analizada, P_{e2}, como se muestra a continuación:
>
> $$ P_{e2} = \left(\frac{L\,\sum H}{\Delta_{oH}}\right)\frac{P_u}{\sum P_u}\,(0{,}85 + 0{,}15\,R_L) \le 1{,}7\,H\,L/\Delta_{oH} \tag{C-7.6} $$
>
> La carga crítica elástica de la columna, P_{e2}, calculada con el miembro izquierdo de la inecuación (C-7.6) puede ser mayor que la carga crítica elástica de la columna con k=1 (P_e = π^2E I / 10L^2) pero no puede ser mayor que el límite indicado en el miembro derecho.
>
> El criterio de rigidez de entrepiso es la base para el cálculo de B_2 (factor de amplificación por efectos P-Δ) determinado en el Apéndice 8 para pisos con columnas todas de la misma altura. En la expresión (8.7) del Apéndice 8, la carga de pandeo del piso se expresa en términos de la relación (desplazamiento relativo Δ_{oH} - altura del piso L) obtenida a partir de un análisis de primer orden realizado sobre la estructura sometida a cargas laterales.
>
> Para realizar un Anteproyecto puede ser fijado como criterio de proyecto un valor máximo para la relación indicada (desplazamiento relativo-altura del piso).
>
> El método de la rigidez de piso centra la atención del Proyectista Estructural en la condición fundamental para la estabilidad de un pórtico, que es proveer una adecuada rigidez global de piso en relación con la carga gravitatoria total ΣP_u actuante en el piso. La rigidez elástica del piso queda expresada por Σ H / (Δ_{oH} / L).
>
> (b) Método del Pandeo de Piso
>
> El factor de longitud efectiva k_2 para una columna que aporta rigidez lateral se define por medio de la siguiente expresión:
>
> $$ k_2 = \sqrt{\frac{\dfrac{\pi^2 E\,I}{10\,L^2}}{P_u}\left(\frac{\sum P_u}{\sum \dfrac{\pi^2 E\,I}{10\,(k_{n2} L)^2}}\right)} \ge \sqrt{\frac{5}{8}}\;k_{n2} \tag{C-7.8} $$
>
> siendo:
>
> Σ P_u la suma de las resistencias axiles requeridas de todas las columnas de un piso, aporten o no rigidez lateral, en kN.
>
> P_u la resistencia axil requerida de la columna que aporta rigidez lateral analizada, en kN.
>
> E el módulo de elasticidad longitudinal del acero = 200.000 MPa.
>
> I el momento de inercia de la columna que aporta rigidez lateral analizada, en cm^4.
>
> L la altura de la columna analizada, en cm.
>
> k_{n2} el valor de k para la columna analizada determinado por el nomograma para desplazamiento lateral permitido de la Figura C-7.2.2, con las correcciones por inelasticidad, por giros extremos de vigas no iguales, por vigas con cargas axiles significativas y por flexibilidad de las uniones, la que sea aplicable.
>
> Es de hacer notar que la expresión (C-7.8) puede ser utilizado en el caso en que las columnas del piso tengan distinta altura.
>
> El valor de k_2 obtenido por el miembro izquierdo de la inecuación (C-7.8) puede resultar menor que 1,0. El límite determinado por el miembro derecho es un valor mínimo de k_2 que considera la interacción entre pandeo del pórtico en modo desplazable y en modo indesplazable. (Comité ASCE de Tareas sobre Longitud Efectiva, 1997; White y Hajjar, 1997a; Geschwindner, 1992; AISC-SSRC, 2003).
>
> La inecuación (C-7.8) puede ser reescrita para obtener la carga de pandeo elástico de la columna analizada P_{e2} como:
>
> $$ P_{e2} = \left(\frac{P_u}{\sum P_u}\right)\sum\left(\frac{\pi^2 E\,I}{10\,(k_{n2} L)^2}\right) \le 1{,}6\,\frac{\pi^2 E\,I}{10\,(k_{n2} L)^2} \tag{C-7.9} $$
>
> La carga crítica elástica de la columna P_{e2}, calculada con el miembro izquierdo de la inecuación (C-7-9) puede ser mayor que la carga crítica elástica de la columna con k=1 (P_e = π^2E I / 10 L^2) pero no puede ser mayor que el límite indicado en el miembro derecho.
>
> (c) Método de Le Messurier
>
> Otra expresión simple para determinar k_2 (Le Messurier, 1995) basada sólo en los momentos en los extremos de la columna analizada es la siguiente:
>
> $$ k_2 = \left[1 + \left(1 - \frac{M_1}{M_2}\right)^4\right]\sqrt{1 + \frac{5}{6}\,\frac{\sum P_{u\ sin\ rig\ lateral}}{\sum P_{u\ con\ rig.\ lateral}}} \tag{C-7.10} $$
>
> siendo:
>
> M_1 el menor momento en el extremo de la columna determinado por análisis de primer orden cuando la estructura esté sometida a cargas laterales, en kNm.
>
> M_2 mayor momento en el extremo de la columna determinado por análisis de primer orden cuando la estructura esté sometida a cargas laterales, en kNm.
>
> Σ P_{u sin rig. lateral} la sumatoria de las resistencias requeridas de todas las columnas sin rigidez lateral, en kNm.
>
> Σ P_{u con rig. lateral} la sumatoria de las resistencias requeridas de todas las columnas que aportan rigidez lateral, en kNm.
>
> La inelasticidad de la columna ya está considerada en la expresión. El error en la determinación de P_n, del lado de la inseguridad, que se comenta con la utilización de la expresión (C-7.10) es inferior al 3% siempre que se satisfaga la siguiente condición:
>
> $$ \left(\frac{\sum P_{y\ con\ rig.\ lateral}}{L\,\sum H/\Delta_{0H}}\right)\left(\frac{\sum P_u}{\sum P_{u\ con\ rig.\ lateral}}\right) \le 0{,}45 \tag{C-7.11} $$
>
> siendo:
>
> $\sum P_{y\ con\ rig.\ lateral}$ la sumatoria de las resistencias nominales a compresión por fluencia de las columnas que aportan rigidez lateral, en kN.
>
> $\sum P_{u\ con\ rig.\ lateral}$ la sumatoria de las resistencias requeridas a compresión de las columnas que aportan rigidez lateral, en kN.
>
> Σ P_u la sumatoria de las resistencias requeridas de todas las columnas, en kN.
>
> Consideraciones relativas al cálculo y uso del Factor k
>
> El Proyecto de columnas mediante el uso del factor de longitud efectiva k puede resultar tesioso y confuso en el caso de estructuras de edificios complejas que contengan columnas sin rigidez lateral y/o sistemas mixtos de pórticos, sobre todo en los casos en que la inelasticidad de columnas deba ser considerada. La complejidad de la tarea y la posible confusión puede ser evitada usando el Método de Análisis Directo especificado en el Capítulo C, en el cual las P_n se determinan usando k = 1,0. Ello también ocurre con el uso del Método de Análisis de primer orden especificado en el Apéndice 7, Sección 7.3.
>
> Es de considerar también, que en ciertas circunstancias, donde la relación (Δ_{2ºorden} / Δ_{1º} _{orden}), o equivalentemente B_2, sea suficientemente baja (menor o igual a 1,1), puede tomarse el factor de longitud efectiva k = 1,0 según se especifica en la Sección 7.2.3(2).
>
> Comparación entre el Método de la Longitud Efectiva y el Método de Análisis Directo
>
> La Figura C-C.2.5(a) de los Comentarios al Capítulo C, muestra la gráfica de la expresión de interacción para un proyecto por el método de la longitud efectiva. El punto de intersección con el eje vertical P_{dkL} (resistencia de diseño a compresión axil) se determina usando una longitud efectiva de pandeo kL. En la misma Figura se muestra la gráfica de interacción con la resistencia de diseño determinada con la resistencia a fluencia φP_y. Para perfiles laminados W esa curva de interacción para viga-columna en el plano, es una estimación razonable del estado de fuerzas internas asociados a la plastificación completa de la sección transversal.
>
> Para un miembro típico, la curva P-M obtenida con un análisis de segundo orden plástico (con posibilidad de propagación de la plastificación), se designa en el gráfico como “respuesta real”, e indica la máxima fuerza axil P_u que el miembro puede soportar antes del comienzo de la inestabilidad.
>
> También en la Figura se muestra la curva P-M obtenida con un análisis elástico de segundo orden usando la geometría nominal y la rigidez elástica nominal, tal como se hace en el método de la longitud efectiva. La curva de “respuesta real” presenta momentos mayores que la curva P-M antedicha debido al efecto combinado de la redistribución por fluencia y las imperfecciones iniciales, lo cual no se contempla en el análisis elástico de segundo orden.
>
> Con el método de la longitud efectiva, la intersección de la curva de análisis elástico de segundo orden con la curva de interacción P_{dkL}- φM_p determina la resistencia del miembro (P_d y M_d). El gráfico de la Figura C-C.2.5(a) muestra que el método está calibrado para entregar una combinación de resistencia axil y a flexión, consistente con la “respuesta real”.
>
> Para columnas esbeltas, en el método de la longitud efectiva, es crítico el cálculo del factor de longitud efectiva k (y P_{dkL}) para lograr una solución precisa en el proyecto de la columna.
>
> Una consecuencia del método es que subestima los momentos internos reales producidos por las cargas mayoradas (ver la Figura C-C.2.5(a), curva “respuesta real” con curva elástica de segundo orden). Esto no tiene consecuencia en la verificación de la resistencia de la viga-columna en el plano, pues P_{dkL} reduce la resistencia efectiva en la proporción correcta.
>
> Sin embargo, el momento reducido respecto del real puede afectar el proyecto de las vigas y las uniones que son las que aportan la restricción rotacional a la columna. Esta diferencia es importante cuando los momentos calculados sean pequeños y las cargas axiles grandes, lo cual genera momentos P-Δ inducidos por el desplome de la columna, que pueden ser significativos.
>
> La diferencia importante entre el método de análisis directo y el método de la longitud efectiva es que el primero usa una rigidez reducida para el análisis y k = 1,0 para la verificación de resistencia de la viga-columna, mientras que el segundo emplea la rigidez nominal para el análisis y el k resultante de un análisis de pandeo por desplazamiento lateral para la verificación de resistencia de la viga-columna.
>
> El método de análisis directo puede ser más sensible a la precisión de los resultados del análisis elástico de segundo orden, a partir del hecho de que una rigidez reducida incrementa los efectos de segundo orden. Sin embargo, esa diferencia es importante sólo para altos niveles de amplificación lateral y para tales niveles la determinación del factor k tiene similar grado de confiabilidad.
>
> • La exigencia de que las resistencias requeridas, determinadas por la aplicación del método, no sean inferiores a las determinadas por análisis de primer orden de la estructura sometida a las cargas mayoradas y sin considerar las imperfecciones iniciales, tiene el mismo fundamento indicado en los Comentarios del Capítulo C, Sección C-C.2.

### 7.2.1. Limitaciones

El uso del método de la longitud efectiva estará limitado a los casos que satisfagan las siguientes condiciones:

(1) La estructura soporta las cargas gravitacionales primariamente a través de columnas, tabiques o pórticos todos nominalmente verticales.

(2) La relación, en todos los pisos, entre los máximos desplazamientos de segundo orden y de primer orden determinados por las combinaciones de acciones mayoradas, sea menor o igual a 1,5.

La relación, en un piso, entre los desplazamientos de segundo orden y de primer orden puede tomarse igual al factor de amplificacion de momentos de primer orden B_2 determinado con las especificaciones del Apéndice 8.

### 7.2.2. Determinación de las resistencias requeridas

(a) General

Para el proyecto de la estructura por el método de la longitud efectiva, las resistencias requeridas (solicitaciones de sección y reacciones de vínculo) de los elementos componentes serán determinadas por análisis estructural según lo especificado en esta Sección.

Las resistencias requeridas de los elementos estructurales y sus uniones no serán inferiores a las determinadas por análisis de primer orden de la estructura sometida a las acciones mayoradas, y sin considerar las imperfecciones iniciales.

(1) En estructuras isostáticas las resistencias requeridas de los elementos componentes se deberán obtener usando las leyes y expresiones de la estática.

En estructuras hiperestáticas las resistencias requeridas de los elementos componentes se deberán obtener por análisis global elástico. El mismo se basará en la hipótesis de que el diagrama tensión-deformación del acero es lineal, sea cual fuere el nivel de tensión. Esta hipótesis podrá ser mantenida, tanto para análisis elástico de primer orden como de segundo orden, aún cuando la resistencia de la sección transversal esté basada en la resistencia plástica.

(2) El análisis deberá considerar las deformaciones por flexión, corte y fuerza axil de los miembros componentes y cualquier deformación de otro componente o unión que pueda contribuir a los desplazamientos de la estructura. se utilizará para el análisis la rigidez nominal de los componentes de acero estructural que contribuyan a la estabilidad de la estructura (EI y EA).

(3) El análisis global deberá ser de segundo orden considerando los efectos P-Δ y P-δ.

Si se utilizan programas computacionales se deberá verificar que los mismos sean capaces de realizar un análisis riguroso de segundo orden o sea consideren los efectos P-Δ y P-δ en la respuesta de la estructura.

Se permite no considerar el efecto P-δ en la respuesta de la estructura cuando se satisfacen las siguientes condiciones:

(a) La estructura soporta cargas gravitatorias principalmente a través de columnas nominalmente verticales, tabiques o pórticos arriostrados o no arriostrados nominalmente verticales

(b) No más de un tercio de la carga gravitatoria de la estructura es soportada por columnas que son parte de pórticos rígidos (pórticos no arriostrados o a nudos desplazables) en la dirección de traslación considerada.

Es necesario considerar los efectos P-δ en la evaluación de todos los elementos individuales sometidos a compresión y a flexión por cargas transversales entre sus apoyos, cuando los mismos incrementen las resistencias requeridas.

Para considerar el efecto P-δ en la evaluación de miembros individuales puede aplicarse el factor B_1 definido en el Apéndice 8 de este Reglamento.

Como una alternativa a un análisis de segundo orden más riguroso, se permite el uso del método aproximado de amplificación de momentos de primer orden definido en el Apéndice 8.

(4) El análisis de segundo orden deberá ser realizado con las combinaciones de acciones mayoradas. Se deben considerar todas las cargas tanto gravitacionales como otras cargas aplicadas que puedan influir en la estabilidad de la estructura. En las cargas se deben incluir las que actúan sobre las columnas u otros elementos que no aportan rigidez lateral al sistema estructural.

(5) El análisis deberá incluir la consideración de las imperfecciones iniciales de acuerdo con las especificaciones de la Sección C.2.2(b), o sea con la inclusión de cargas ficticias aplicadas en el modelo de la estructura con la geometría nominal inicial.

Se permite aplicar la carga ficticia N_i sólo en aquellas combinaciones de acciones mayoradas que incluyan solamente cargas gravitatorias, no siendo necesario hacerlo en aquellas combinaciones de acciones que incluyan cargas laterales.

(b) Estructuras trianguladas

Para el análisis estructural de estructuras trianguladas, tales como vigas reticuladas o planos de contraviento o rigidización triangulados, se deberán satisfacer las especificaciones aplicables de la Sección 7.2.2(a). Se deberá considerar si aquellas son interiormente isostáticas o hiperestáticas según la rigidez de los nudos y la esbeltez relativa de las barras que la componen. La hipótesis de barras articuladas en sus extremos, comúnmente utilizada para el análisis estructural de estas estructuras, debe ser consistente con la capacidad de giro de las secciones extremas de las barras de la estructura proyectada.

### 7.2.3. Determinación de las resistencias de diseño

Las resistencias de diseño de los miembros de la estructura y sus uniones serán determinadas con las especificaciones de los Capítulos D, E, F, G, H, y J según corresponda.

El factor de longitud efectiva k de miembros sometidos a compresión será determinado de la siguiente forma:

(1) En sistemas de pórticos arriostrados (nudos no desplazables), sistemas de tabiques de corte, sistemas de reticulados y otros sistemas estructurales cuya estabilidad lateral y resistencia a las cargas laterales no recae en la rigidez a flexión de las columnas y en la unión rígida de vigas y columnas, el factor de longitud efectiva k para barras comprimidas se deberá tomar k = 1,0, a menos que un análisis estructural demuestre que se puede adoptar un valor menor.

En pórticos arrriostrados de varios pisos, el sistema vertical de arriostramiento deberá ser resuelto por análisis estructural.

Dicho sistema vertical deberá asegurar que la estructura no pandee y que mantenga su estabilidad lateral incluso frente a los efectos de vuelco producidos por los desplazamientos laterales, cuando en aquella actúan las acciones mayoradas dadas en la Sección B.2..

El sistema vertical de arriostramiento para pórticos arriostrados de varios pisos, puede ser considerado como actuando en conjunto con tabiques exteriores o interiores, losas de piso y cubiertas de techo siempre que las mismas estén adecuadamente unidas a los pórticos.

Para el análisis del pandeo y la estabilidad lateral de los pórticos arriostrados, las columnas, vigas, vigas armadas y barras diagonales que formen parte de un plano del sistema vertical de arriostramiento pueden ser consideradas como integrantes de una viga reticulada en voladizo con nudos articulados. La deformación axil de todas las barras del sistema vertical de arriostramiento deberá ser incluida en el análisis de la estabilidad lateral.

(2) En sistemas de pórticos no arriostrados (a nudos desplazables) u otros sistemas estructurales cuya estabilidad lateral depende de la rigidez a flexión de las columnas y de la rigidez a flexión de la unión rígida de vigas y columnas, el factor de longitud efectiva k o la tensión crítica elástica F_e para barras comprimidas que aportan rigidez lateral y resistencia a cargas laterales, será determinado por análisis de pandeo lateral de la estructura.

Los efectos desestabilizantes de columnas sometidas a cargas gravitatorias que por estar biarticuladas al pórtico no aportan rigidez lateral, deberán ser incluidos en el dimensionamiento de las columnas del pórtico que aportan rigidez lateral al mismo. Para las columnas que no aportan rigidez lateral se tomará k = 1,0.

Se podrá realizar la corrección por inelasticidad de la rigidez de las columnas del pórtico.

En el análisis de la resistencia requerida en pórticos no arriostrados de varios pisos se deberán incluir los efectos de la inestabilidad del pórtico y de la deformación axil de sus columnas, cuando actúen las acciones mayoradas dadas en la Sección B.2..

• Excepción: Si en todos los pisos la relación entre los desplazamientos máximos de segundo orden y de primer orden determinados con las combinaciones de acciones mayoradas es igual o menor a 1,1, se permite usar k = 1,0 para el proyecto de todas las columnas.

• Métodos para determinar el factor de longitud efectiva k en elementos de pórticos arriostrados y no arriostrados se incluyen en los Comentarios al Apéndice 7.

• Los elementos del sistema horizontal de arriostramiento, cuya finalidad sea definir las longitudes no arriostradas de los miembros, deberán tener suficiente rigidez y resistencia para controlar los movimientos de aquellos en los puntos arriostrados. Serán proyectados para resistir los efectos producidos por las cargas mayoradas que actúen sobre los pórticos arriostrados y los efectos resultantes de la estabilización de los pórticos que arriostran.

Métodos para satisfacer los requisitos de los arriostramientos son dados en el Apéndice 6.

Las especificaciones del Apéndice 6 no son aplicables a los arriostramientos que estén incluidos como parte del sistema estructural resistente en el análisis global de la estructura.

(3) En estructuras trianguladas:

(a) En estructuras trianguladas interiormente hiperestáticas (barras no articuladas) el factor de longitud efectiva k, para el pandeo en el plano del reticulado, será determinado según lo establecido en (1) para pórticos arriostrados (de nudos indesplazables) o en (2) para pórticos no arriostrados (de nudos desplazables) según corresponda.

El factor de longitud efectiva k, para el pandeo fuera del plano del reticulado, se determinará según lo especificado en (3)(b) para estructuras trianguladas interiormente isostáticas.

(b) En estructuras trianguladas interiormente isostáticas (barras articuladas en sus extremos) el factor de longitud efectiva k para el pandeo fuera del plano del reticulado, se determinará de la siguiente manera:

• cordones y diagonales extremas de vigas trapeciales:

k = L_1 / L

siendo:

L_1 la distancia entre puntos no desplazables lateralmente por efecto del sistema de arriostramiento lateral, en cm.

L la longitud real de la barra. (distancia entre nudos), en cm.

Se deberá prestar especial atención cuando por los efectos de alguna combinación de carga, resulten comprimidos los cordones inferiores de vigas reticuladas.

En cordones continuos con distinta carga axil en sus tramos, si los nudos extremos son indesplazables lateralmente en ambas direcciones (ver Figura 7.2.1.):

k = 0,75 + 0,25 P_2 / P_1 con P_1 > P_2 (en valor absoluto)

**Figura 7.2.1. Cordones con distinta carga axil.**

![](../figuras/fig-7.2.1.jpg)

*Descripción de la figura:* vista y planta de una viga reticulada. El cordón comprimido entre los nudos indesplazables A y B, separados $L$, tiene dos tramos iguales con esfuerzos $P_1(-)$ y $P_2(-)$, con $P_1 > P_2$. En planta, la viga de arriostramiento sujeta el cordón solo en A y B.

• diagonales y montantes:

- Si los nudos extremos no se pueden desplazar lateralmente: k = 1 - En montantes continuos con distinta carga axil en sus tramos, si los nudos extremos son indesplazables en ambas direcciones (ver Figura 7.2.2.):

k = 0,75 + 0,25 P_2 / P_1 con P_1 > P_2 (en valor absoluto)

**Figura 7.2.2. Montantes con distinta carga axil.**

![](../figuras/fig-7.2.2.jpg)

*Descripción de la figura:* reticulado con diagonales en K. El montante entre los nudos indesplazables A y B, de longitud $L$, tiene dos mitades con esfuerzos de compresión $P_1(-)$ y $P_2(-)$, con $P_1 > P_2$.

- En diagonales comprimidas, con nudos extremos indesplazables y unidas en su centro a una diagonal traccionada (ver Figura 7.2.3.).

$$ k = \sqrt{1 - 0{,}75 \cdot P_t/P_c} \ge 0{,}5 $$

**Figura 7.2.3. Diagonal comprimida unida a diagonal traccionada.**

![](../figuras/fig-7.2.3.jpg)

*Descripción de la figura:* dos diagonales cruzadas, una comprimida, $P_c(-)$, de longitud $L$ entre los nudos A y B, y otra traccionada, $P_t(+)$. A y B son nudos indesplazables.

• En cordones, diagonales y montantes con un nudo extremo apoyado elásticamente en sentido perpendicular al plano el reticulado, o que forman parte de un semipórtico transversal al plano del reticulado y cuya estabilidad depende de su rigidez a flexión, k se determinará por análisis estructural.

(c) En estructuras trianguladas interiormente isostáticas (barras articuladas en sus extremos), el factor de longitud efectiva k para el pandeo en el plano del reticulado, se determinará según lo indicado en la Figura 7.2.4..

**Figura 7.2.4. Factor de longitud efectiva k para pandeo en el plano del reticulado.**

![](../figuras/fig-7.2.4.jpg)

*Descripción de la figura:* esquema de cada caso con la barra considerada; los valores están en la tabla.

| Caso | Elemento considerado | $k$ |
|---|---|---|
| 1 | Cordón | 1,00 |
| 2 | Diagonal extrema en vigas trapeciales | 1,00 |
| 3 | Montante o diagonal en general excepto de solo angular | 0,90 ⁽¹⁾ ⁽²⁾ |
| 3 | Barra de un solo angular | 1,00 ⁽³⁾ |
| 4 | Diagonal comprimida unida en su centro a una diagonal traccionada | 0,50 |

$L$ es la longitud entre nudos: del tramo de cordón (caso 1), de la diagonal extrema (caso 2), de la diagonal $L_d$ o del montante $L_m$ (caso 3) y de la diagonal completa (caso 4).

Observaciones:

⁽¹⁾ Para uniones abulonadas se deben colocar como mínimo dos bulones. Si la unión tiene sólo un bulón se tomará k = 1,00.

⁽²⁾ En casos particulares, y en función de la restricción de las uniones (por ejemplo ciertos casos de barras de tubos de sección circular o rectangular con uniones rígidas), se podrá tomar un valor menor para k, pero nunca menor que 0,75, y siempre que se justifique por análisis estructural el valor adoptado.

⁽³⁾ Para barras de angular único unido a la chapa de nudo por una cara con dos bulones como mínimo, ó dos cordones de soldadura longitudinales, ver la Sección E.5. para despreciar el efecto de la excentricidad y considerar sólo la fuerza axil. Si la unión se realiza con un solo bulón se deberá considerar el momento debido a la excentricidad junto con la fuerza axil para el dimensionado de la barra, y se deberá adoptar k = 1,00.

## 7.3. Método de análisis de primer orden

> **Comentario C 7.3.** Método de análisis de primer orden. En esta Sección se presenta un método para el proyecto de pórticos mediante un análisis elástico de primer orden y adoptando k = 1,0 como factor de longitud efectiva. Ello, siempre que se satisfagan las limitaciones especificadas en la Sección 7.3.1 del Apéndice 7.
>
> Este método se deriva del método de análisis directo a partir de una manipulación matemática (Kuchebecker y otros, 2004). Las fuerzas y momentos de segundo orden son determinadas directamente como parte del análisis de primer orden. Ello se basa en una deseada relación máxima de desplazamiento lateral relativo (Δ / L) y en las siguientes hipótesis:
>
> (1) El factor de Amplificación por desplazamiento lateral (Δ_{2º orden} / Δ_{1º orden}) (o B_2) se supone igual a 1,5.
>
> (2) Se supone un desplome inicial de la estructura (Δ_o/L) = 1/500, pero este desplome inicial no es necesario que sea considerado en el cálculo de Δ.
>
> El análisis de primer orden se deberá realizar utilizando la rigidez nominal (sin reducción). La reducción de rigidez será computada solamente dentro del cálculo de los factores de amplificación.
>
> La amplificación de los momentos requeridos de primer orden en las vigas columnas, en la hipótesis de pórtico no desplazable, se considera aplicando el factor de amplificación B_1 (especificado en la Sección 8.2.1, del Apéndice 8) conservadoramente a los momentos de todos los miembros. En los numerosos casos de vigas-columnas sin cargas transversales entre apoyos, en el plano de flexión, resulta B_1= 1,0.
>
> La deseada relación máxima de desplazamiento relativo referida al desplazamiento bajo la acción de las cargas mayoradas, puede ser supuesta al comenzar el Proyecto Estructural para determinar la carga lateral adicional N_i. Mientras no se supere esa relación de desplazamiento relativo para cualquier nivel de carga, el Proyecto será conservador.
>
> Kuchebecker y sus colaboradores (2004) presentan un formato general para el método propuesto. Con las hipótesis anteriores se puede demostrar que si B_2 ≤ 1,5 y τ_b = 1,0 la carga lateral adicional requerida que se debe aplicar con las otras cargas laterales actuantes, en un análisis de primer orden de la estructura y usando la rigidez nominal, puede se determinar mediante la siguiente expresión:
>
> $$ N_i = \left(\frac{B_2}{1 - 0{,}2\,B_2}\right)\frac{\Delta}{L}\,Y_i \ge \left(\frac{B_2}{1 - 0{,}2\,B_2}\right) 0{,}002\,Y_i \tag{C-7.12} $$
>
> las variables han sido definidas en el Capítulo C, en el Apéndice 7 y en el Apéndice 8 del Reglamento.
>
> Si B_2 (basado en la rigidez nominal) se fija en el límite recomendado de 1,5 resulta:
>
> $$ N_i = 2{,}1\,(\Delta/L)\,Y_i \ge 0{,}0042\,Y_i \tag{C-7.13} $$
>
> La carga lateral adicional dada por la (C-7.13) es la especificada en el Apéndice 7, Sección 7.3.2. El valor mínimo de N_i = 0,0042 Y_i resulta de suponer una mínima relación de desplazamiento relativo de primer orden debido a cualquier causa de (Δ/L) = L/500.

### 7.3.1. Limitaciones

El uso del método de análisis de primer orden estará limitado a los casos que satisfagan las siguientes condiciones:

(1) La estructura soportará las cargas gravitacionales primariamente a través de columnas, tabiques o pórticos todos nominalmente verticales

(2) La relación, en todos los pisos, entre los máximos desplazamientos de segundo orden y del primer orden determinados por las combinaciones de acciones mayoradas, será menor o igual que 1,5.

La relación, en un piso, entre los desplazamientos de segundo orden y de primer orden podrá adoptarse igual al factor de amplificacion de momentos de primer orden B_2 determinado con las especificaciones del Apéndice 8..

(3) La resistencia requerida a compresión axil de todos los miembros, cuyas rigideces a flexión contribuyan a la estabilidad lateral de la estructura, deberá satisfacer la siguiente limitación:

$$ P_u \le 0{,}5\,P_y \tag{7.1} $$

siendo:

P_u la resistencia requerida a compresión axil, en kN.

P_y la resistenca axil nominal de fluencia, en kN.

### 7.3.2. Determinación de las resistencias requeridas

Las resistencias requeridas de todos los miembros componentes serán determinadas por un análisis de primer orden con los requerimientos adicionales (1) y (2) especificados a continuación. El análisis deberá considerar los deformaciones de flexión, de corte y axil de los miembros y todas las deformaciones que contribuyan al desplazamiento de la estructura.

Se utilizará para el análisis la rigidez nominal de los componentes de acero estructural que contribuyan a la estabilidad de la estructura (EI y EA).

(1) Todas las combinaciones de carga deberán incluir una carga lateral adicional N_i aplicada en cada nivel de la estructura en combinación con las otras cargas:

$$ N_i = 2{,}1\,(\Delta/L)\,Y_i \ge 0{,}0042\,Y_i \tag{7.2} $$

siendo:

Y_i la carga gravitatoria aplicada en el i-ésimo nivel para las combinaciones de cargas mayoradas, en kN.

Δ / L la máxima relación entre Δ y L entre todos los pisos de la estructura.

Δ el desplazamiento relativo de piso de primer orden debido a las combinaciones de carga mayoradas. Cuando existan desplazamientos relativos distintos en el área en planta de la estructura se podrá adoptar el promedio ponderado de ellos en proporción a la carga gravitatoria o alternativamente el máximo desplazamiento relativo, en cm.

L la altura de piso correspondiente al Δ analizado, en cm.

Las cargas ficticias en cada nivel deberán ser distribuidas entre los elementos estructurales de cada nivel, de manera proporcional a la distribución de las cargas gravitatorias aplicadas en el nivel. Las cargas ficticias deberán ser aplicadas en la dirección y en el sentido que produzca el mayor efecto desestabilizante. En la mayoría de las estructuras de edificios ello implica:

(a) para combinaciones de acciones que no incluyen cargas laterales, aplicar las cargas ficticias en dos direcciones no coincidentes y en ambos sentidos. La dirección y el sentido deben ser los mismos en todos los niveles.

(b) para combinaciones de acciones que incluyan cargas laterales considerar las cargas ficticias en la dirección y el sentido de la resultante de todas las cargas laterales actuantes en la combinación de acciones considerada.

(2) La amplificación de los momentos requeridos de primer orden de las vigas columnas en la hipótesis de pórtico no desplazable será considerada aplicando el factor B_1 especificado en el Apéndice 8 a los momentos flectores de todas las columnas del piso.

Las resistencias requeridas de los elementos estructurales y sus uniones no serán inferiores a las determinadas por análisis de primer orden de la estructura sometida a las acciones mayoradas, y sin considerar las cargas laterales adicionales.

### 7.3.3. Determinación de las resistencias de diseño

Las resistencias de diseño de los miembros de la estructura y sus uniones serán determinadas con las especificaciones de los Capítulos D, E, F, G, H, y J según corresponda.

El factor de longitud efectiva k de miembros sometidos a compresión será tomado k = 1.

Los elementos del sistema horizontal de arriostramiento cuya finalidad es definir las longitudes no arriostradas de los miembros, deberán tener suficiente rigidez y resistencia para controlar los movimientos de aquellos en los puntos arriostrados. Serán proyectados para resistir los efectos producidos por las cargas mayoradas que actúen sobre los pórticos arriostrados y los efectos resultantes de la estabilización de los pórticos que arriostran.

En el Apéndice 6 se especifican los métodos para satisfacer los requisitos de los arriostramientos. Las especificaciones del Apéndice 6 no son aplicables a los arriostramientos que estén incluidos como parte del sistema estructural resistente en el análisis global de la estructura.
