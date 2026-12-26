# 1.1. Método de análisis

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas 7–19.*

**[1.4., R.II.]**

Si bien son de aplicación los métodos generales de análisis especificados en el Capítulo 14 de la Parte I “CONSTRUCCIONES EN GENERAL”, resulta necesario introducir algunas modificaciones en el análisis modal espectral para su aplicación al diseño por capacidad.

Originalmente el diseño por capacidad fue desarrollado para aplicarlo con el método estático. Como en este caso las solicitaciones en la estructura están en equilibrio, es lícito amplificar los momentos en las columnas en proporción al factor de sobrerresistencia de las vigas, φ_b^o, en los ejes de los nudos. Es claro que los momentos derivados de las fuerzas estáticas equivalentes se utilizan como valores de referencia.

**[1.4.2., R.II.]** Las solicitaciones obtenidas con el análisis modal espectral, para cada modo de vibración, están en equilibrio. Sin embargo, no lo están las solicitaciones que provienen de la superposición modal. La envolvente obtenida, representa solicitaciones que pueden ocurrir en diferentes instantes de tiempo. Por lo tanto, estas solicitaciones combinadas no están en equilibrio y no pueden utilizarse como valores de referencia.

Teniendo en cuenta que el análisis estático representa, en forma aproximada, la contribución del primer modo de vibración, es lógico utilizar los valores reales correspondientes a ese modo, como valores de referencia.

El método de análisis empleado en este ejemplo, en función de los comentarios anteriores es el estático.

#### 1.1.1. Análisis sísmico estático del edificio

**[Cap. 14, R.I.]**

##### 1.1.1.a. Introducción

Según las características de regularidad en planta y elevación de la estructura resistente de las construcciones, el Reglamento INPRES-CIRSOC 103 prescribe métodos de análisis basados en el criterio de sustituir la acción sísmica por un sistema de fuerzas estáticas considerado equivalente a dicha acción. En el capítulo 14 de la Parte I se especifican el procedimiento y los límites de aplicación del método estático para construcciones en general.

##### 1.1.1.b. Límites de aplicación del método estático

**[14.1.6., R.I.]**

Debido a que el método estático es un procedimiento aproximado que se basa fundamentalmente en la forma modal asociada al primer modo de vibración de la estructura, el Reglamento establece, en su artículo 14.1.6. (R.I.), limitaciones para su aplicación, controlando de tal manera la influencia de los modos superiores de vibración en la respuesta estructural a la excitación sísmica.

Dichas restricciones consisten principalmente en acotar la altura total del edificio en función de la zona sísmica de emplazamiento y del grupo al que aquel pertenece según su destino y funciones, y en limitar el periodo fundamental T_o a un valor no mayor que tres veces el periodo T_2 de fin de plafón del espectro de diseño correspondiente.

Por otra parte, el Reglamento limita la aplicación del método estático a estructuras que posean regularidad en la distribución de masas y rigideces tanto en planta como en elevación.

Se transcribe a continuación la Tabla 12 de la PARTE I, relativa a las limitaciones de altura de los edificios para la aplicación del método estático:

| Zona sísmica | Construcción según destino y funciones: Grupo A_o | Construcción según destino y funciones: Grupo A | Construcción según destino y funciones: Grupo B |
|---|---|---|---|
| 4 y 3 | 12 m | 30 m | 40 m |
| 2 y 1 | 16 m | 40 m | 55 m |

La estructura sismorresistente del edificio del ejemplo posee regularidad de masas y rigideces tanto en planta como en elevación, siendo la altura total de 32,50 m. El grupo al que pertenece la construcción según destino y funciones es “B”, por lo que es totalmente lícito realizar el análisis sísmico mediante el Método Estático.

##### 1.1.1.c. Evaluación de las fuerzas sísmicas laterales

**[14.1.1, R.I.]**

##### 1.1.1.c.1. Cargas gravitatorias a considerar

**[Cap. 9, R.I.]**

A los efectos de evaluar las fuerzas sísmicas laterales, las cargas gravitatorias de la construcción, constituidas por las cargas permanentes y una fracción de las sobrecargas de servicio (R.I.-Cap.9), se reemplazan por un sistema de cargas concentradas aplicadas en los niveles correspondientes a los entrepisos y techo de la construcción. Es decir, la carga gravitatoria W_k, que se supone concentrada en un nivel genérico k de la construcción, se obtiene sumando a las cargas correspondientes a dicho nivel (peso propio de vigas, losas, pisos, contrapisos, capas aislantes, cielorrasos, etc., y la fracción correspondiente de las sobrecargas de servicio), el peso propio de los elementos. estructurales y no estructurales (muros, tabiques, columnas, etc.) que resulten comprendidos dentro del sector determinado por dos planos horizontales ubicados a la mitad de la altura de los dos pisos contiguos al nivel k considerado.

**[9.1., R.I.]** La carga gravitatoria que se supone concentrada en un nivel genérico k de la construcción se obtiene mediante la siguiente expresión:

$$ W_k = G_k + \eta L_k $$

donde G_k es la carga gravitatoria permanente, L_k las sobrecargas de servicio establecidas en el Reglamento CIRSOC 101 - 2005 y η es la fracción de las sobrecargas de servicio a considerar, cuyos valores mínimos se obtienen de la Tabla 6 (R.I.).

Los pesos de los apéndices y salientes del último nivel, a los fines del análisis global de la construcción deberán suponerse integrados a dicho nivel, siempre que su peso no supere el 25% de la carga gravitatoria correspondiente a ese nivel. De lo contrario, la construcción deberá considerarse con un nivel superior adicional.

**[1.3., R.II.]** Los valores de las cargas gravitatorias W_k de los diferentes niveles del edificio, empleando un coeficiente de participación de la sobrecarga de servicio η = 0,50, son los que se indican en la planilla siguiente:

![](figuras/fig-p009-2.jpg)

*Descripción de la figura:* esquema en elevación del edificio de 10 niveles con la carga W_k de cada nivel. La franja que corresponde a cada nivel llega hasta la mitad de los pisos contiguos. A la derecha, las cotas de los niveles en mm: 4500, 7700, 10900, 14100, 17200, 20300, 23400, 26500, 29500 y 32500.

| Nivel | W_k [kN] | h_k [m] |
|---|---|---|
| 10 | 5900 | 32,50 |
| 9 | 6600 | 29,50 |
| 8 | 6600 | 26,50 |
| 7 | 6650 | 23,40 |
| 6 | 6700 | 20,30 |
| 5 | 6700 | 17,20 |
| 4 | 6750 | 14,10 |
| 3 | 6800 | 10,90 |
| 2 | 6800 | 7,70 |
| 1 | 7200 | 4,50 |

##### 1.1.1.c.2. Periodo fundamental de vibración de la estructura

**[12.2.1., R.I.]**

El periodo fundamental de una estructura en la dirección de análisis considerada es el periodo que corresponde al primer modo o modo fundamental de vibración libre de aquella. Dicho periodo es una característica dinámica propia de la estructura.

Para estimar el periodo fundamental de vibración de un edificio, el Reglamento permite utilizar fórmulas aproximadas de la dinámica estructural, para cuyo uso admite que la discretización de masas se realice suponiéndolas concentradas en los niveles de entrepisos y techo. Además, permite adoptar valores del periodo fundamental obtenidos mediante mediciones realizadas en construcciones con características estructurales similares; o bien mediante fórmulas empíricas.

**[12.2.2., R.I.]** En general, para edificios que puedan suponerse empotrados en su base, el Reglamento establece la siguiente expresión:

$$ T = 2\pi \sqrt{ \dfrac{\sum_{i=1}^{n} W_i\, u_i^2}{g \sum_{i=1}^{n} \bar{F}_i\, u_i} } \qquad \text{(I)} $$

donde W_i es la carga gravitatoria que se supone concentrada en el nivel i, g la aceleración de la gravedad, u_i el desplazamiento estático del nivel i provocado por el sistema de fuerzas horizontales normalizadas F̄_i actuando simultáneamente en los n niveles del edificio.

Las fuerzas, F̄_i expresadas en la misma unidad que las W_i, se determinan mediante la siguiente expresión:

$$ \bar{F}_i = \dfrac{W_i h_i}{\sum_{i=1}^{n} W_i h_i} $$

siendo h_i la altura desde el nivel basal hasta el nivel i.

Para el caso de edificios estructuralmente regulares en elevación, es decir que posean una planta típica, el Reglamento considera suficientemente aproximada la siguiente expresión:

$$ T_o = 2\pi \sqrt{ \dfrac{W_n u_n}{g \bar{F}_n} } \qquad \text{(II)} $$

donde W_n; u_n y F̄_n tienen, para el nivel n, los mismos significados descriptos anteriormente para el nivel i.

**[12.2.3., R.I.]** Por otra parte, en forma alternativa, el Reglamento permite utilizar, para la determinación del periodo fundamental T_o, la siguiente expresión empírica:

$$ T_{oe} = \dfrac{h_n}{100} \sqrt{ \dfrac{30}{l} + \dfrac{2}{1 + 30d} } \qquad \text{(III)} $$

donde h_n, expresada en m, es la altura total del edificio medida desde el nivel basal hasta el último nivel típico, l la longitud, expresada en m, de la planta tipo según la dirección analizada y d la densidad de muros, la cual se obtiene como cociente entre la sección horizontal de los muros dispuestos según la dirección analizada y el área de la planta tipo. Deben considerarse sólo aquellos muros que están rígidamente vinculados a la estructura principal y que se prolonguen a lo largo de la altura total h_n del edificio.

Para este ejemplo, se utilizó la expresión (I). Las planillas siguientes permiten obtener los valores del periodo fundamental de vibración para cada una de las dos direcciones principales de análisis del edificio, es decir:

**Dirección Y**

| Nivel | W_i [KN] | h_i [m] | F̄_i [KN] | u_i [m] | W_i u_i^2 [KNm^2] | F̄_i u_i [KNm] |
|---|---|---|---|---|---|---|
| 10 | 5900 | 32,50 | 0,157 | 8,0000E-06 | 3,7760E-07 | 1,2550E-06 |
| 9 | 6600 | 29,50 | 0,159 | 7,0000E-06 | 3,2340E-07 | 1,1151E-06 |
| 8 | 6600 | 26,50 | 0,143 | 7,0000E-06 | 3,2340E-07 | 1,0017E-06 |
| 7 | 6650 | 23,40 | 0,127 | 6,0000E-06 | 2,3940E-07 | 7,6388E-07 |
| 6 | 6700 | 20,30 | 0,111 | 5,0000E-06 | 1,6750E-07 | 5,5639E-07 |
| 5 | 6700 | 17,20 | 0,094 | 4,0000E-06 | 1,0720E-07 | 3,7714E-07 |
| 4 | 6750 | 14,10 | 0,078 | 3,0000E-06 | 6,0750E-08 | 2,3360E-07 |
| 3 | 6800 | 10,90 | 0,061 | 3,0000E-06 | 6,1200E-08 | 1,8192E-07 |
| 2 | 6800 | 7,70 | 0,043 | 2,0000E-06 | 2,7200E-08 | 8,5677E-08 |
| 1 | 7200 | 4,50 | 0,027 | 0,0000E+00 | 0,0000E+00 | 0,0000E+00 |
| Suma | – | ∑ W_i h_i = 1222265 | – | – | 1,6877E-06 | 5,5704E-06 |

T_0 = 1,10 seg

**Dirección X**

| Nivel | W_i [KN] | h_i [m] | F̄_i [KN] | u_i [m] | W_i u_i^2 [KNm^2] | F̄_i u_i [KNm] |
|---|---|---|---|---|---|---|
| 10 | 5900 | 32,50 | 0,157 | 8,0000E-06 | 3,7760E-07 | 1,2550E-06 |
| 9 | 6600 | 29,50 | 0,159 | 8,0000E-06 | 4,2240E-07 | 1,2744E-06 |
| 8 | 6600 | 26,50 | 0,143 | 7,0000E-06 | 3,2340E-07 | 1,0017E-06 |
| 7 | 6650 | 23,40 | 0,127 | 6,0000E-06 | 2,3940E-07 | 7,6388E-07 |
| 6 | 6700 | 20,30 | 0,111 | 5,0000E-06 | 1,6750E-07 | 5,5639E-07 |
| 5 | 6700 | 17,20 | 0,094 | 5,0000E-06 | 1,6750E-07 | 4,7142E-07 |
| 4 | 6750 | 14,10 | 0,078 | 4,0000E-06 | 1,0800E-07 | 3,1147E-07 |
| 3 | 6800 | 10,90 | 0,061 | 3,0000E-06 | 6,1200E-08 | 1,8192E-07 |
| 2 | 6800 | 7,70 | 0,043 | 2,0000E-06 | 2,7200E-08 | 8,5677E-08 |
| 1 | 7200 | 4,50 | 0,027 | 1,0000E-06 | 7,2000E-09 | 2,6508E-08 |
| Suma | – | ∑ W_i h_i = 1222265 | – | – | 1,9014E-06 | 5,9283E-06 |

T_0 = 1,14 seg

Mediante el uso del programa STAAD III, se obtuvieron los desplazamientos u_i en cada nivel del edificio, resultantes de la aplicación del estado de cargas laterales F̄_i en cada una de las direcciones principales de análisis.

**[12.2.4., R.I.]** Para tener en cuenta la influencia de los modos superiores de vibración, el Reglamento establece que para el análisis de edificios según el Método Estático, en la determinación del coeficiente sísmico no se podrán tomar valores del periodo fundamental mayores que  
1,25T_{oe} en las zonas sísmicas 4 y 3, ni mayores que 1,50T_{oe} en las zonas restantes.

Los valores de los periodos propios T_{oe}, en cada una de las direcciones principales del edificio teniendo en cuenta lo expresado anteriormente resultaron:

$$ T_{oex} = 0{,}58\ seg \Rightarrow 1{,}25\, T_{oex} = 0{,}73\ seg $$

$$ T_{oey} = 0{,}56\ seg \Rightarrow 1{,}25\, T_{oey} = 0{,}70\ seg $$

Los valores de los periodos T_{oex} y T_{oey} se obtuvieron empleando la expresión (III).

Para la determinación de los coeficientes sísmicos en cada una de las direcciones principales del edificio, se empleará T_{ox} = 0,73seg y T_{oy} = 0,70seg.

##### 1.1.1.c.3. Ductilidad global de la estructura

**[8.2., R.I.]**

La estructura resistente de los edificios sujetos a la acción sísmica estará conformada por planos verticales sismorresistentes vinculados horizontalmente mediante diafragmas rígidos y resistentes a fuerzas contenidas en su plano, constituidos por las losas de entrepisos y techo. Dichos planos verticales pueden estar conformados por diferentes tipologías estructurales, siendo las de uso más frecuente:

\* Pórticos sismorresistentes de hormigón armado.

\* Tabiques sismorresistentes de hormigón armado, en voladizo o acoplados.

\* Pórticos sismorresistentes de hormigón armado rigidizados con mampostería.

\* Muros de mampostería encadenada, constituidos por paneles de ladrillos cerámicos macizos o huecos, o bloques huecos de hormigón, confinados perimetralmente por vigas y columnas de hormigón armado.

Otras tipologías estructurales que suelen utilizarse son: pórticos de acero, pórticos de acero u hormigón armado rigidizados mediante diagonales y muros de mampostería reforzada con armadura distribuida.

El valor de la ductilidad global μ, se obtiene en función de la posibilidad que la mayor parte de la estructura participe uniformemente en la disipación de energía mediante deformaciones anelásticas, evitando se produzcan deformaciones plásticas en zonas localizadas, es decir, que la estructura posea una distribución lo más uniforme posible de resistencia y rigidez en elevación.

**[8.3., R.I.]** El Reglamento, en su artículo 8.3. (R.I.), establece valores de la ductilidad global μ, determinados teniendo en cuenta las propiedades de las diferentes tipologías estructurales y las características de los materiales que las constituyen.

En función del grado de regularidad estructural en elevación, el Reglamento, en su artículo 8.2., establece diferentes casos que permiten obtener el valor de la ductilidad global μ, de la estructura.

**[2.1.2., R.II.]** Para este ejemplo, los valores del factor de ductilidad global μ, para cada una de las direcciones principales de análisis se adoptaron igual a 6 (2.1.2., R.II.), máxima ductilidad global permitida, considerando que el material y las características de la estructura del edificio son sumamente regulares tanto en planta como en elevación, siendo el tipo de deformación muy similar en ambas direcciones.

##### 1.1.1.c.4. Determinación del coeficiente sísmico de diseño

**[14.1.1.2., R.I.]**

El coeficiente sísmico de diseño C, correspondiente a la dirección de análisis considerada, se determina mediante la siguiente expresión:

$$ C = \dfrac{S_a\, \gamma_d}{R} $$

donde S_a es la pseudoaceleración elástica horizontal expresada como una fracción de la aceleración de la gravedad, la cual se determina según el artículo 7.2 (R.I.), γ_d es el factor de riesgo que se adopta de acuerdo con el artículo 5.2 (R.I.) y R es el factor de reducción por disipación de energía, cuyo valor se obtiene teniendo en cuenta lo prescripto en el artículo 8.1 (R.I.).

**[14.1.6.c), R.I.]** La siguiente planilla resume los valores de los coeficientes sísmicos obtenidos en cada una de las dos direcciones principales de análisis:

| Valor | Dirección X – X | Dirección Y – Y |
|---|---|---|
| T_o [seg] | 0,73 | 0,70 |
| T_1 [seg] | 0,3 | 0,3 |
| T_2 [seg] | 0,6 | 0,6 |
| γ | 1 | 1 |
| μ | 6 | 6 |
| b | 1,05 | 1,05 |
| S_a | 0,92 | 0,95 |
| R | 6 | 6 |
| **C** | **0,15** | **0,16** |

T_{oex} = 0,58 seg; T_{ox} = 1,25 T_{oex}; T_{oey} = 0,56 seg; T_{oy} = 1,25 T_{oey}

Por lo tanto, para el ejemplo los valores de los coeficientes sísmicos en cada dirección resultaron 0,15 y 0,16 para la dirección X e Y, respectivamente.

##### 1.1.1.c.5. Fuerzas sísmicas horizontales

**[14.1.1., R.I.]**

**[11.2., R.I.]** El artículo 11.2 (R.I.) establece que las estructuras se analizan considerando las acciones sísmicas horizontales actuando en forma independiente según dos direcciones ortogonales, las cuales se adoptarán de acuerdo con lo prescripto en el artículo 11.5.(R.I.).

Para determinar el sistema de fuerzas horizontales equivalente a la acción sísmica en la dirección de análisis considerada, es necesario determinar previamente la fuerza sísmica horizontal resultante o esfuerzo de corte en la base de la construcción, a partir del cual se obtienen las fuerzas sísmicas componentes del sistema. Estas fuerzas se suponen concentradas a nivel de los entrepisos y techo de la construcción, donde se asumieron aplicadas las cargas gravitatorias W_i.

##### 1.1.1.c.6. Esfuerzo de corte en la base de la construcción

**[14.1.1.1., R.I.]**

El esfuerzo de corte V_o en la base de la construcción, actuante según cada dirección de análisis, se obtiene mediante la siguiente expresión:

$$ V_o = C\, W $$

donde C es el coeficiente sísmico de diseño correspondiente a la dirección analizada y  
W la carga gravitatoria total sobre el nivel de base de la construcción, la cual se determina sumando las cargas gravitatorias W_i, es decir:

$$ W = \sum_{i=1}^{n} W_i $$

Para el ejemplo, los valores de V_o en cada una de las direcciones principales del edificio resultaron:

W = (5900 + 6600 + 6600 + 6650 + 6700 + 6700 + 6750 + 6800 + 6800 + 7200)kN

W = 66700kN

$$ V_{ox} = C_x\, W = 0{,}15333 \times 66700\ kN = 10227\ kN $$

$$ V_{oy} = C_y\, W = 0{,}15833 \times 66700\ kN = 10561\ kN $$

##### 1.1.1.c.7. Distribución en altura del esfuerzo de corte en la base

**[14.1.1.3., R.I.]**

El esfuerzo de corte en la base o fuerza sísmica horizontal resultante V_o que actúa sobre el edificio según la dirección de análisis considerada se distribuye en función de la altura, obteniéndose así un sistema de fuerzas horizontales que se considera equivalente a la acción sísmica. Estas fuerzas se aplican en los puntos en que se han supuesto concentradas las cargas gravitatorias, es decir a nivel de los entrepisos y techo del edificio.

La fuerza horizontal F_k correspondiente al nivel genérico k de la construcción se determina según la siguiente expresión:

$$ F_k = \dfrac{W_k h_k}{\sum_{i=1}^{n} W_i h_i}\, V_o $$

donde W_k y W_i son las cargas gravitatorias correspondientes a los niveles k e i respectivamente, h_k y h_i las alturas de dichos niveles medidas desde el nivel basal y V_o el esfuerzo de corte en la base, actuante según la dirección de análisis.

**[14.1.1.4., R.I.]** Una vez determinadas las fuerzas sísmicas horizontales F_k, se puede obtener el esfuerzo de corte traslacional V_k en el nivel genérico k mediante la siguiente expresión:

$$ V_k = \sum_{i=k}^{n} F_i $$

En la planilla siguiente se realiza la distribución en altura del esfuerzo de corte en la base para cada una de las direcciones principales de análisis, obteniéndose las fuerzas sísmicas y los cortes sísmicos en cada nivel del edificio del ejemplo.

![](figuras/fig-p016-2.jpg)

**MODELACIÓN DEL EDIFICIO**

*Descripción de la figura:* a la izquierda, «Fuerzas sísmicas»: elevación del edificio con las fuerzas horizontales F_1 a F_{10}, crecientes hacia arriba, y las cargas W_1 a W_{10} de cada nivel. A la derecha, «Diagrama de esfuerzos de corte»: escalonado, desde V_{10} en el piso superior hasta V_1 = V_0 en la base.

**Cargas gravitatorias – Fuerzas sísmicas – Esfuerzos de corte sísmicos**

| Nivel | W_k [KN] | h_k [m] | Dirección X–X: F_{kx} [KN] | Dirección X–X: V_{kx} [KN] | Dirección Y–Y: F_{ky} [KN] | Dirección Y–Y: V_{ky} [KN] |
|---|---|---|---|---|---|---|
| 10 | 5900 | 32,50 | 1604 | 1604 | 1657 | 1657 |
| 9 | 6600 | 29,50 | 1629 | 3234 | 1682 | 3339 |
| 8 | 6600 | 26,50 | 1463 | 4697 | 1511 | 4850 |
| 7 | 6650 | 23,40 | 1302 | 5999 | 1345 | 6195 |
| 6 | 6700 | 20,30 | 1138 | 7137 | 1175 | 7370 |
| 5 | 6700 | 17,20 | 964 | 8102 | 996 | 8366 |
| 4 | 6750 | 14,10 | 796 | 8898 | 822 | 9188 |
| 3 | 6800 | 10,90 | 620 | 9518 | 640 | 9828 |
| 2 | 6800 | 7,70 | 438 | 9956 | 452 | 10281 |
| 1 | 7200 | 4,50 | 271 | 10227 | 280 | 10561 |

∑ W_k × h_k = 1222265; V_{ox} = 10227 KN; V_{oy} = 10561 KN

##### 1.1.1.c.8. Distribución del esfuerzo de corte entre los elementos resistentes verticales de cada piso

El esfuerzo de corte que actúa según la dirección de análisis considerada, en un nivel genérico del edificio, se supone aplicado en el entrepiso correspondiente asumido como un diafragma rígido en su plano. Como consecuencia, el diafragma sufre movimientos de traslación y rotación, los cuales provocan deformaciones y consecuentemente esfuerzos en los elementos verticales sismorresistentes a el vinculados. Estos esfuerzos son proporcionales a las rigideces relativas de dichos elementos verticales.

**[14.1.1.7., R.I.]** Para evaluar los efectos rotacionales o torsionales, el Reglamento establece en el artículo 14.1.1.7.2. (R.I.) tres casos en función del grado de asimetría en planta y de la combinación de tipologías estructurales del edificio. Para dichos casos es aplicable el análisis sísmico estático.

Debe tenerse presente que el Reglamento, en su artículo 11.2. (R.I.) establece que las estructuras se analizarán considerando las acciones sísmicas horizontales actuando en forma independiente según dos direcciones ortogonales. Además, en el artículo 11.4. (R.I.), establece en función de la regularidad estructural en planta y elevación del edificio, con relación a la simultaneidad de efectos de las acciones sísmicas horizontales, que deberán considerarse para el diseño los valores más desfavorables que resulten de combinar los efectos de las cargas gravitatorias, la totalidad de la acción sísmica según una dirección de análisis y, cuando corresponda, un porcentaje de la misma según la dirección ortogonal. Es decir, en general:

Gravitatoria ± Sismo Dirección 1 ± α% Sismo Dirección 2

Gravitatoria ± Sismo Dirección 2 ± α% Sismo Dirección 1

Considerando las características del edificio del ejemplo en cuanto a su regularidad en planta y elevación, y teniendo en cuenta que la tipología estructural en ambas direcciones principales del edificio es aporticada (pórticos sismorresistentes de hormigón armado), la simultaneidad de los efectos de las acciones sísmicas horizontales que se han considerando son:

Gravitatoria ± Sismo Dirección 1

Gravitatoria ± Sismo Dirección 2

##### 1.1.1.d. Control de deformaciones

**[Cap. 13., R.I.]**

Con el propósito de evitar daños a los denominados elementos no estructurales, asegurar las condiciones de estabilidad y resistencia de las estructuras sometidas a la acción sísmica y además, tener en cuenta el efecto de martilleo entre construcciones adyacentes, resulta necesario controlar las deformaciones laterales de las estructuras. A tal fin, el Reglamento prescribe en el Capítulo 13 (R.I.) valores límites de las distorsiones horizontales de piso, proporciona una forma aproximada de tener en cuenta los efectos P-Delta y establece como dimensionar las separaciones y juntas sísmicas.

##### 1.1.1.d.1. Control de la distorsión horizontal de piso

**[13.1., R.I.]**

La distorsión horizontal de piso θ_{sk} originada por la excitación sísmica se define como el cociente entre la deformación horizontal relativa δ_{sk} entre dos niveles consecutivos y la distancia h_{sk} que los separa, es decir:

$$ \theta_{sk} = \dfrac{\delta_k - \delta_{k-1}}{h_{sk}} = \dfrac{\Delta_{sk}}{h_{sk}} $$

donde δ_k, δ_{k−1} son los desplazamientos horizontales totales correspondientes a los niveles superior a inferior del piso considerado, respectivamente.

Los desplazamientos se obtienen multiplicando por la ductilidad global μ, los valores de los desplazamientos obtenidos considerando la acción de las fuerzas sísmicas reducidas por la capacidad de disipación de energía de la estructura.

El Reglamento establece los valores límites máximos de la distorsión horizontal de piso en función del Grupo (5.1., R.I.) en que se encuadre la construcción y de las condiciones de dañabilidad (D) o no dañabilidad (ND) de los elementos denominados no estructurales, según estos se encuentren vinculados directamente a la estructura resistente, o bien vinculados en forma indirecta, de manera que no resulten dañados por las deformaciones impuestas por aquella. Los valores límites se han adoptado teniendo en cuenta los niveles de las acciones sísmicas correspondientes al terremoto destructivo de diseño. Este control cubre, en forma implícita, las condiciones de servicio de la construcción, evitando tener que recurrir a verificaciones adicionales para sismos de menor periodo de ocurrencia.

**[13.1.1., R.I.]** Los valores límites máximos de la distorsión horizontal de piso θ_{sk}, fijados por el Reglamento en su artículo 13.1.1. (R.I.) son:

| Condición de | Grupo de la construcción: A_o | Grupo de la construcción: A | Grupo de la construcción: B |
|---|---|---|---|
| Dañabilidad (D) | 0,010 | 0,011 | 0,014 |
| No Dañabilidad (ND) | 0,010 | 0,015 | 0,019 |

Los valores de las distorsiones de piso para cada nivel del edificio del ejemplo, en cada una de las direcciones principales de análisis resultaron:

![](figuras/fig-p019-2.jpg)

*Descripción de la figura:* a la derecha de cada planilla, «Esquema Edificio»: elevación de los 10 niveles y, al lado, el diagrama de «Deformaciones» con los desplazamientos δ_1 a δ_{10}, crecientes hacia arriba.

**Dirección Y**

| Nivel | h_{sk} [cm] | δ_k [cm] | Δ_{sk} = δ_k − δ_{k−1} [cm] | μ | θ_{sk} |
|---|---|---|---|---|---|
| 10 | 300 | 8,60 | 0,40 | 6 | 0,0080 |
| 9 | 300 | 8,20 | 0,70 | 6 | 0,0140 |
| 8 | 300 | 7,50 | 0,80 | 6 | 0,0160 |
| 7 | 310 | 6,70 | 0,80 | 6 | 0,0155 |
| 6 | 310 | 5,90 | 0,90 | 6 | 0,0174 |
| 5 | 310 | 5,00 | 0,90 | 6 | 0,0174 |
| 4 | 320 | 4,10 | 1,00 | 6 | 0,0188 |
| 3 | 320 | 3,10 | 0,90 | 6 | 0,0169 |
| 2 | 320 | 2,20 | 1,00 | 6 | 0,0188 |
| 1 | 450 | 1,20 | 1,20 | 6 | 0,0160 |

**Dirección X**

| Nivel | h_{sk} [cm] | δ_k [cm] | Δ_{sk} = δ_k − δ_{k−1} [cm] | μ | θ_{sk} |
|---|---|---|---|---|---|
| 10 | 300 | 8,80 | 0,40 | 6 | 0,0080 |
| 9 | 300 | 8,40 | 0,60 | 6 | 0,0120 |
| 8 | 300 | 7,80 | 0,90 | 6 | 0,0180 |
| 7 | 310 | 6,90 | 0,80 | 6 | 0,0155 |
| 6 | 310 | 6,10 | 1,00 | 6 | 0,0194 |
| 5 | 310 | 5,10 | 0,90 | 6 | 0,0174 |
| 4 | 320 | 4,20 | 1,00 | 6 | 0,0188 |
| 3 | 320 | 3,20 | 1,00 | 6 | 0,0188 |
| 2 | 320 | 2,20 | 0,90 | 6 | 0,0169 |
| 1 | 450 | 1,30 | 1,30 | 6 | 0,0173 |

*Nota de transcripción:* θ_{sk} = μ Δ_{sk}/h_{sk}: los desplazamientos δ_k de estas planillas todavía no están multiplicados por la ductilidad. En la dirección X, el nivel 6 da 0,0194, apenas por encima del límite de 0,019.

*Descripción de la figura:* junto a cada planilla, un esquema del edificio con los desplazamientos δ_1 a δ_{10} de los niveles.
