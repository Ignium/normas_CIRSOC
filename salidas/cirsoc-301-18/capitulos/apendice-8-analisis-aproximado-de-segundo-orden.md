# Apéndice 8. Análisis aproximado de segundo orden

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 321–324; del PDF de Comentarios: 297–303.*

Este Apéndice presenta como alternativa a un análisis de segundo orden riguroso, un procedimiento para considerar los efectos de segundo orden en las estructuras, mediante la amplificación de las resistencias requeridas resultantes de un análisis de primer orden.

Su contenido se organiza de la siguiente manera:

- 8.1. Limitaciones

- 8.2. Procedimientos de cálculo

## 8.1. Limitaciones

El uso de este método está limitado a estructuras que soportan las cargas gravitacionales primariamente a través de columnas, tabiques o pórticos todos nominalmente verticales con la excepción que se permite el uso del procedimiento especificado para determinar los efectos P- δ para cualquier miembro individual comprimido.

Se limita la aplicación del método a las estructuras donde el factor amplificador B_2 de cualquiera de sus pisos y en cualquier dirección de traslación sea menor o igual que 1,5.

> **Comentario C 8.1.** Limitaciones. Dado que los factores de amplificación resultan de un análisis elástico y el análisis de primer orden se realiza con las rigideces axiles y de flexión, grandes desplazamientos laterales pueden generar deformaciones inelásticas que aumenten los efectos de segundo orden más allá de los resultantes de la aplicación del método definido en el Apéndice 8.
>
> Por ello se establece como límite de aplicabilidad del método una relación de 1,5 entre los máximos desplazamientos laterales de segundo y de primer orden generado por las acciones mayoradas. Esta relación está dada en cada piso por el factor de amplificación B_2.

## 8.2. Procedimiento de cálculo

La resistencias requeridas de segundo orden a flexión, M_u, y a compresión axil, P_u, de todos los miembros deberá ser determinada mediante las siguientes expresiones:

$$ M_u = B_1\,M_{nt} + B_2\,M_{lt} \tag{8.1} $$

$$ P_u = P_{nt} + B_2\,P_{lt} \tag{8.2} $$

siendo:

B_1 el factor amplificador que considera los efectos P- δ, determinados para cada miembro solicitado a compresión y a flexión y para cada dirección de flexión, y calculado según la Sección 8.2.1. de este Apéndice. Para miembros no solicitados a compresión se debe adoptar B_1 = 1,0.

B_2 el factor amplificador que considera los efectos P- Δ, determinado para cada piso de la estructura y para cada dirección de traslación lateral, y calculado según la Sección 8.2.2. de este Apéndice.

M_u la resistencia requerida a flexión de segundo orden, en kNm.

M_{nt} la resistencia requerida a flexión del miembro, obtenida por análisis de primer orden y suponiendo que no haya desplazamiento lateral de la estructura, en kNm.

M_{lt} la resistencia requerida a flexión del miembro, obtenida por análisis de primer orden como resultado del desplazamiento lateral de la estructura, en kNm.

P_u la resistencia requerida a compresión de segundo orden, en kN.

P_{nt} la resistencia requerida a compresión axil del miembro, obtenida por análisis de primer orden cuando en la estructura no hay desplazamiento lateral, en kN.

P_{lt} la resistencia requerida a compresión axil del miembro, obtenida por análisis de primer orden, originada solamente por el desplazamiento lateral de la estructura, en kN.

Las expresiones (8.1) y (8.2) se deben aplicar a todos los miembros de todas las estructuras.

El factor B_1 distinto de la unidad, se debe aplicar solamente a los momentos flectores de las vigas-columnas. El factor B_2 se debe aplicar a los momentos flectores y fuerzas axiles de todos los componentes de sistemas resistentes a fuerzas laterales (columnas, vigas, riostras, y tabiques).

Las diferencias entre los momentos amplificados por los factores B_1 y B_2 y los momentos de primer orden en los extremos de las columnas, deberán ser distribuidas entre las vigas que concurran al nudo en función de su rigidez a flexión relativa, de manera de respetar el equilibrio del nudo. Si dicha distribución resultara compleja no se podrá utilizar el método aproximado de amplificación de momentos de primer orden, debiendo considerarse el efecto de las deformaciones por medio de un análisis elástico de segundo orden.

Las uniones se deberán proyectar para resistir los momentos amplificados.

En vigas reticuladas resueltas por análisis elástico, los momentos flectores requeridos, (M_u), en las barras comprimidas sometidas a flexión y en las uniones de las barras si correspondiere, podrán ser obtenidos por el método aproximado de amplificación de momentos de primer orden con B_2 = 0.

> **Comentario C 8.2.** Procedimiento de cálculo. La Sección C.2.1(3) establece que el análisis global de la estructura se debe realizar con un método de análisis de segundo orden que considere los efectos (P - δ) y (P - Δ). Como alternativa a un análisis riguroso de segundo orden se permite la amplificación de las fuerzas y momentos resultantes de un análisis de primer orden mediante el método aproximado de amplificación de fuerzas y momentos de primer orden especificado en este Apéndice.
>
> La aproximación principal de este método se fundamenta en que los efectos (P - δ) y (P - Δ) son evaluados por separado a través de los factores B_1 y B_2 respectivamente, considerando la influencia de los efectos (P - δ) en la respuesta global de la estructura (lo que tiene influencia en los efectos (P - Δ)) en forma indirecta a través del factor R_M.
>
> En miembros que tengan un efecto significativo en la respuesta global de la estructura cuando B_1 > 1,2, se recomienda realizar un análisis elástico riguroso de segundo orden para determinar en forma precisa las resistencias requeridas.
>
> El método consiste en la aplicación de factores de amplificación a las fuerzas y momentos requeridos resultantes de un análisis elástico de primer orden, con lo que se obtiene una estimación de las fuerzas y momentos requeridos de segundo orden.
>
> Las resistencias requeridas de segundo orden obtenidas mediante análisis separados para cada acción actuante sobre la estructura no pueden ser combinadas mediante superposición de efectos, pues el análisis de segundo orden es un efecto no lineal basado en la totalidad de las fuerzas axiles actuantes sobre la estructura. Por ello es necesario realizar un análisis para cada una de las combinaciones de acciones que se deban analizar para el proyecto. Sin embargo en el procedimiento de análisis elástico de primer orden, especificado en el Apéndice 8, las resistencias requeridas de primer orden obtenidas antes de la amplificación pueden ser combinadas mediante la superposición de efectos para obtener las resistencias requeridas totales para cada combinación de acciones.
>
> En un caso general, un miembro puede tener fuerzas y momentos de primer orden no asociados con los desplazamientos laterales (P_{nt} y M_{nt}), los que serán amplificados con B_1, y fuerzas y momentos de primer orden producidos por las fuerzas que provocan los desplazamientos laterales (P_{lt} y M_{lt}), que serán amplificados con B_2.( ver la Figura C-8.1).
>
> **Figura C-8.1. Descomposición de momentos flectores.**
>
> ![](../figuras/fig-C-8.1.jpg)
>
> *Descripción de la figura:* pórtico con carga distribuida $q$ y fuerza horizontal $P$ descompuesto en dos: el mismo pórtico con el desplazamiento lateral impedido, cuya reacción es $R_{fict.}$ y cuyos momentos son $M_{nt}$, y el pórtico desplazable cargado con $-R_{fict.}$, cuyos momentos son $M_{lt}$.
>
> En miembros de estructuras de nudos desplazables se pueden producir momentos de primer orden de ambos tipos aunque sólo existan cargas gravitatorias. Esto ocurre si la estructura y/o las cargas no son simétricas. Los P_{nt} y M_{nt} son las fuerzas y momentos resultantes en el miembro cuando se impide el desplazamiento lateral mediante vínculos ficticios. Los momentos y fuerzas resultantes en el miembro, al cargar la estructura con las acciones contrarias a las reacciones de dichos vínculos ficticios, son las fuerzas P_{lt} y momentos M_{lt}. La suma algebraica dada por las expresiones 8.1 y 8.2 del Apéndice 8 del Reglamento, amplificando momentos y fuerzas por B_1 y B_2, da un valor aproximado de los momentos y fuerzas de segundo orden del miembro.
>
> En el caso general, un miembro puede tener efectos de primer orden no asociados a desplazamientos laterales, los que serán amplificados por B_1, y efectos de primer orden asociados a desplazamientos laterales del piso, los que serán amplificados por B_2. El factor B_1 estima los efectos (P - δ) que producen los momentos en miembros comprimidos cuando no hay desplazamiento lateral de sus extremos. El factor B_2 estima los efectos (P - Δ) en las fuerzas (P_{lt}) y momentos (M_{lt}) de todos los miembros del piso que forman parte del sistema resistente a fuerzas horizontales (vigas, columnas, tabiques y riostras diagonales). Su cálculo se debe realizar para el piso completo. Amplifica a ambos momentos extremos de los elementos estructurales del piso que aportan rigidez lateral.
>
> Los efectos citados se muestran gráficamente en la Figura C-C.2.1 y en la Figura C-8.2.
>
> Cuando se proyecten edificios aporticados a partir de un valor Δ_{oh} / L predeterminado, el factor B_2 puede ser la base para el predimensionado de las barras comprimidas.
>
> También, en algunas categorías de edificios, se pueden fijar desplazamientos laterales límites a fin de que el efecto de los momentos adicionales de segundo orden sea poco significativo, aunque imponer dichos límites no es suficiente para despreciar totalmente los efectos de segundo orden. Es conservador aplicar el factor B_2 a la suma de los momentos correspondientes al pórtico indesplazable y al desplazable.(M_{nt} + M_{lt}).
>
> **Figura C-8.2. Amplificación de momentos.**
>
> ![](../figuras/fig-C-8.2.jpg)
>
> *Descripción de la figura:* (a) pórtico indesplazable: los momentos de primer orden $M_1$ se amplifican a $B_1 M_1$. (b) Pórtico desplazable de dos pisos con fuerzas $H_1$ y $H_2$: los momentos $M_1$, $M_2$ y $M_3$ se amplifican a $B_2 M_1$, $B_2 M_2$ y $B_2 M_3$, y la viga equilibra la suma $\Sigma B_2 M_i$. Línea de trazos: momento de primer orden; línea llena: momento $M_u$.
>
> Los momentos amplificados (por B_1 y/o B_2) de los extremos de las barras comprimidas deberán satisfacer el equilibrio del nudo.
>
> El factor B_2 no presenta dificultad al respecto pues se aplica a todos los miembros. El factor B_1 en cambio, se aplica solamente a los miembros comprimidos. Los momentos de segundo orden en los miembros unidos al comprimido pueden ser obtenidos con la amplificación de los momentos de primer orden en aquellos, por el valor de B_1 del miembro comprimido, usando el mayor valor de B_1 si existieran dos o más miembros comprimidos concurriendo al nudo.
>
> Alternativamente la diferencia entre los momentos amplificados usando solo B_1 y los momentos de primer orden en el miembro (o miembros) comprimido será distribuida entre los otros miembros unidos en el nudo al miembro (o miembros) comprimido. Esa distribución se hará en función de la rigidez relativa de los otros miembros no comprimidos que concurren al nudo.
>
> Si las diferencias son pequeñas, pueden ser ignoradas, quedando dicha valoración a juicio del Proyectista Estructural. Si la distribución de las diferencias de momento resultara compleja será necesario realizar un análisis elástico de segundo orden riguroso.
>
> Las uniones serán proyectadas para resistir los momentos amplificados, (ver la Figura C-8.2).

### 8.2.1. Factor amplificador B_1 por efectos P - δ

El factor amplificador B_1 para cada miembro solicitado a compresión y para cada dirección de flexión se determinará mediante la siguiente expresión:

$$ B_1 = \frac{C_m}{\left[1 - \dfrac{P_u}{P_{e1}}\right]} \ge 1 \tag{8.3} $$

siendo:

C_m el coeficiente basado en un análisis elástico de primer orden suponiendo que el pórtico como conjunto no se traslada lateralmente. Se determinará de la siguiente manera:

(a) Para miembros comprimidos, que en el plano de flexión no estén sometidos a cargas transversales entre sus apoyos:

$$ C_m = 0{,}6 - 0{,}4\,(M_1/M_2) \tag{8.4} $$

donde (M_1 / M_2) es la relación entre los valores absolutos de los momentos flectores de primer orden menor y mayor respectivamente, en los extremos de la porción no arriostrada del miembro, y en el plano de flexión considerado. (M_1/ M_2) es positivo cuando el miembro está deformado con doble curvatura, y negativo cuando está deformado con simple curvatura.

(b) Para miembros comprimidos, que en el plano de flexión estén sometidos a cargas transversales entre sus apoyos, el valor de C_m será determinado por análisis estructural o se adoptará conservadoramente en todos los casos C_m = 1,0.

P_u la resistencia requerida a compresión axil del miembro analizado, en kN.

P_{e1} la resistencia nominal a pandeo elástico del miembro en el plano de flexión considerado, suponiendo que no hay desplazamiento lateral de los nudos (pórtico arriostrado), en kN.

$$ P_{e1} = \frac{\pi^2\,E\,I^*}{(k_1 L)^2}\,(10)^{-1} \tag{8.5} $$

siendo:

EI* la rigidez a flexión del miembro utilizada en el análisis.(=0,8τ_b EI cuando se utilice el método de análisis directo; = EI cuando se utilicen los métodos de longitud efectiva o de análisis de primer orden), en MPa cm^4.

E el módulo de elasticidad longitudinal del acero = 200 000 MPa.

I el momento de inercia del miembro en el plano de flexión, en cm^4.

L la longitud no arriostrada del miembro, en cm.

k_1 el factor de longitud efectiva en el plano de flexión, determinado con la hipótesis de que no hay desplazamiento lateral de los extremos del miembro (nudos indesplazables). Se deberá adoptar k_1 = 1,0, a menos que un análisis justifique un valor menor.

• Se permite adoptar para P_u en la expresión (8.3) el valor de primer orden P_u = P_{nt} + P_{lt}

> **Comentario C 8.2.1.** Factor Amplificador B_1 por efectos P - δ. La expresión (8.4) conjuntamente con la expresión (8.3) se utilizan para determinar aproximadamente los máximos momentos de segundo orden en miembros comprimidos sin desplazamiento relativo entre sus nudos y sin cargas transversales aplicadas en el tramo. La Figura C-8.3 compara la expresión aproximada para C_m dada por la expresión (8.4) con la solución teórica exacta para vigas-columnas sometidas a momentos en sus extremos (Chen y Lui, 1987). Esta Figura muestra los valores aproximados y analíticos de C_m en función de la relación entre los momentos extremos M_1/M_2 para algunos niveles de P/P_e (P_e = P_{e1} con k =1).
>
> **Figura C-8.3. Factor $C_m$ para momentos equivalentes de vigas-columnas solicitadas por momentos en los extremos.**
>
> ![](../figuras/fig-C-8.3.jpg)
>
> *Descripción de la figura:* coeficiente de amplificación de momentos en función de $M_1/M_2$, de −1 (curvatura simple) a 1 (curvatura doble), para $P = \rho P_e$ con $\rho$ = 0,2; 0,4; 0,6 y 0,8. Se comparan la solución analítica y la aproximada, una recta que baja de 1 para −1 a alrededor de 0,25 para 1.
>
> La Figura C.8.4 muestra las soluciones analíticas y aproximadas correspondientes para la relación entre el momento elástico máximo de segundo orden en el miembro M_u y el nivel de carga axil P/P_e para varios valores de a relación de momentos M_1 / M_2.
>
> Para vigas-columnas con cargas transversales entre sus apoyos, el momento de segundo orden puede ser determinado aproximadamente para miembros simplemente apoyados con el valor de C_m dado por la siguiente expresión:
>
> $$ C_m = 1 + \Psi\,(P_u/P_{e1}) \tag{C-8.1} $$
>
> siendo:
>
> $$ \Psi = \frac{\pi^2 \cdot \delta_0 \cdot E \cdot I}{M_0 \cdot L^2} - 1 \quad \text{(en unidades compatibles)} $$
>
> δ_0 la deformación máxima debida a la carga transversal.
>
> M_o el momento requerido máximo de primer orden debido a la carga transversal.
>
> **Figura C-8.4. Momentos de Segundo Orden máximos para vigas columnas solicitadas por momentos en los extremos.**
>
> ![](../figuras/fig-C-8.4.jpg)
>
> *Descripción de la figura:* $P_u/P_e$ en función de $M_{max}/M_2$, de 1,0 a 5,0, para distintas relaciones de momentos extremos (rótulos 0,8; 0,5; 0; 0,5 y 0,8). Línea llena: solución analítica. Línea de trazos: $\dfrac{0{,}6 - 0{,}4\,(M_1/M_2)}{1 - \dfrac{P_u}{P_e}}$ (el original rotula $M_1/M_1$ [sic]).
>
> Para extremos restringidos, en la Tabla C-8.1, se presentan algunos casos límite junto a dos casos de vigas-columnas simplemente apoyadas (Iwankiw, 1984).
>
> Estos valores de C_m deben ser siempre aplicados para el máximo momento en el miembro. Para el caso de extremos restringidos, los valores de B_1 son más precisos si en el cálculo de P_{e1} se utiliza k <1 correspondiente a las condiciones de vínculo reales del miembro.
>
> En lugar de usar las expresiones anteriores se aplica conservadoramente C_m = 1 en todos los miembros cargados transversalmente. Se demuestra que el uso de C_m= 0,85 para miembros con extremos restringidos utilizado en el Reglamento CIRSOC 301-2005, puede resultar en algunos casos en una significativa subestimación de las solicitaciones requeridas. Por ello se adopta C_m=1 como una simple y conservadora aproximación para todos los casos.
>
> El factor C_m se aplica sobre el momento máximo M_2. Es de hacer notar que la expresión supone los extremos de la barra articulados por lo que no incrementa los momentos de apoyo. Esto en general no es real en las barras de los pórticos, por lo que en los extremos con alguna restricción hay un incremento en los momentos extremos. Para cubrir esta situación se puede tomar el momento amplificado como actuante en cualquier punto de la barra. Esta condición resulta excesivamente conservadora cuando los momentos extremos generan doble curvatura o son muy distintos cuando generan simple curvatura (M_1 < 0,5 M_2). En este último caso se puede suponer conservadoramente que el momento amplificado se dará en el tramo o en el extremo correspondiente a M_2.
>
> En pórticos arriostrados y no arriostrados, la resistencia nominal a compresión axil P_n es controlada por la esbeltez máxima independientemente del plano de flexión, sea este mono o biaxil. La Sección H.1-3 da un método alternativo para perfiles laminados con el fin de controlar la resistencia de una viga-columna, lo que permite separar la verificación en el plano de la verificación fuera del plano en aquellos casos en que la flexión en el plano sea dominante. Sin embargo el valor de P_{e1} expresado mediante la expresión (8.5) debe ser calculado usando siempre la esbeltez en el plano de flexión. Por ello, cuando en una viga-columna la flexión ocurre solo alrededor del eje respecto del cual la esbeltez es menor, puede ser necesario utilizar dos esbelteces en la verificación de resistencia con los valores amplificados obtenidos del análisis de primer orden.
>
> **Tabla C-8.1. Factores de Amplificación $\psi$ y $C_m$**
>
> ![](../figuras/tab-C-8.1.jpg)
>
> | Caso | $\psi$ | $C_m$ |
> |---|---|---|
> | Apoyos simples en los dos extremos, carga uniforme | 0 | 1,0 |
> | Un extremo empotrado y el otro simplemente apoyado, carga uniforme | - 0,4 | $1 - 0{,}4\,\dfrac{P_u}{P_{e1}}$ |
> | Los dos extremos empotrados, carga uniforme | -0,4 | $1 - 0{,}4\,\dfrac{P_u}{P_{e1}}$ |
> | Apoyos simples en los dos extremos, carga concentrada en el centro | - 0,2 | $1 - 0{,}2\,\dfrac{P_u}{P_{e1}}$ |
> | Un extremo empotrado y el otro simplemente apoyado, carga concentrada en el centro (L/2) | - 0,3 | $1 - 0{,}3\,\dfrac{P_u}{P_{e1}}$ |
> | Los dos extremos empotrados, carga concentrada en el centro | - 0,2 | $1 - 0{,}2\,\dfrac{P_u}{P_{e1}}$ |
>
> *Descripción de la figura:* esquema de los seis casos; todos llevan carga axil de compresión $P_u$.

### 8.2.2. Factor amplificador B_2 por efectos P - Δ

El factor amplificador B_2 para cada piso y en cada dirección de traslación se determinará de la siguiente forma:

(a) Para pisos en que todos los elementos estructurales tengan la misma altura L

$$ B_2 = \frac{1}{1 - \dfrac{\Sigma P_u}{P_{eT}}} \ge 1 \tag{8.6} $$

siendo:

Σ P_u la suma de las resistencias axiles requeridas de todos los elementos del piso resultantes de las combinaciones de acciones mayoradas, incluyendo las de las columnas que no aportan rigidez lateral, en kN.

P_{eT} la resistencia nominal a pandeo elástico del piso en la dirección de traslación considerada, determinada por análisis del pandeo por desplazamiento lateral o con la siguiente expresión, en kN.

$$ P_{eT} = R_M\,\frac{L\,\Sigma H}{\Delta_{oH}} \tag{8.7} $$

$$ R_M = 1 - 0{,}15\,(\Sigma P_{mf}/\Sigma P_u) \tag{8.8} $$

L la altura del piso, en cm.

Σ H el esfuerzo de corte del piso en la dirección de traslación considerada, debido a las cargas laterales que producen el desplazamiento Δ_{oH}, en kN.

Δ_{oH} el desplazamiento lateral relativo del piso de primer orden en la dirección de traslación considerada, debido a las cargas laterales. Se determinará utilizando la rigidez axil y la flexión usada en el análisis (cuando se utilice el método de análisis directo se utilizará la rigidez reducida dada en la Sección C.2.3.). Cuando Δ_{oH} varíe en el área en planta de la estructura, se podrá tomar el promedio de los desplazamientos ponderado por la carga vertical o alternativamente el máximo desplazamiento lateral, en cm.

Σ P_{mf} la sumatoria de las resistencias axiles requeridas de las columnas del piso que sean parte de pórticos no arriostrados (a nudos desplazables) en la dirección de traslación considerada y aporten rigidez lateral. (= 0 si solo existen pórticos arriostrados), en kN.

Σ H y Δ_{oH} pueden basarse en cualquier sistema de cargas laterales que proporcione un valor representativo de la rigidez lateral (Σ H / Δ_{oH}).

(b) Para estructuras en que la rigidez lateral sea provista solo por pórticos no arriostrados y en las que las columnas tengan distinta altura L:

$$ B_2 = \frac{1}{1 - \dfrac{\sum P_u}{\sum P_{e2}}} \tag{8.9} $$

siendo:

Σ P_u la suma de las resistencias axiles requeridas de todos los elementos del piso resultantes de las combinaciones de acciones mayoradas, incluyendo las de las columnas que no aportan rigidez lateral, en kN.

$$ \Sigma P_{e2} = \Sigma\,\frac{\pi^2\,E\,I_i^*}{(k_2 L_i)^2}\,(10)^{-1} \quad \text{en kN} \tag{8.10} $$

La sumatoria se extenderá solo a las columnas que aporten rigidez lateral.

EI_i* la rigidez a flexión del miembro utilizada en el análisis.( =0,8τ_b EI cuando se utilice el método de análisis directo; = EI cuando se usen los métodos de longitud efectiva o de análisis de primer orden), en MPa cm^4.

E el módulo de elasticidad longitudinal del acero = 200000 MPa.

I_i el momento de inercia del miembro i en el plano de flexión, en cm^4.

L_i la longitud no arriostrada del miembro i, en cm.

k_2 el factor de longitud efectiva en el plano de flexión, determinado con la hipótesis de nudos desplazables. Para su determinación no se considerará el efecto de las columnas con distinta rigidez o sin rigidez lateral y el efecto de pandeo no simultáneo.

> **Comentario C 8.2.2.** Factor Amplificador B_2 por efectos P - Δ. Se plantean dos expresiones para determinar el factor amplificador B_2.
>
> (a) La expresión (8.6) se basa en la resistencia nominal a pandeo elástico del piso P_{eT} basada en la rigidez lateral del piso, determinada a partir de un análisis de primer orden y que es válida para todos los pisos donde los elementos estructurales que aportan rigidez lateral tienen la misma altura L.
>
> (b) La expresión (8.9) se basa en la resistencia a pandeo lateral de la totalidad de las columnas individuales que aportan rigidez lateral al piso Σ P_{e2}. Esta expresión es aplicable en estructuras en que la rigidez lateral es provista solo por pórticos no arriostrados y en las que las columnas tengan distinta altura L. La utilización de esta expresión tiene pues una aplicación más limitada. Además presenta la dificultad involucrada en la determinación correcta del factor de longitud efectiva k_2 para cada columna que aporta rigidez lateral.
>
> Para la expresión dada en (a) al determinar B_2 y los efectos de segundo orden en el sistema resistente a cargas laterales es importante que Δ_{oH} incluya no solo el desplazamiento relativo del piso en el plano, sino también cualquier desplazamiento adicional en el diafragma de piso o de techo, o en el sistema de arriostramiento horizontal, que pueda aumentar el efecto de volcamiento producido por las columnas o columnas sin rigidez lateral que están unidas al sistema horizontal de arriostramiento. Se debe considerar el máximo desplazamiento o el desplazamiento promedio ponderado por la carga gravitatoria de las columnas.
>
> La suma de fuerzas horizontales H incluye a todas las aplicadas en el piso y en los pisos superiores o sea es el esfuerzo de corte en el piso considerado.
>
> Σ P_u comprende las resistencias axiles requeridas de todos los elementos del piso incluyendo las columnas que no aporten rigidez lateral.
>
> Si B_2, para cada dirección de traslación no varía significativamente para los distintos pisos del edificio, será conveniente usar el máximo valor para todos los pisos y cada dirección, lo que origina dos únicos valores de B_2, uno en cada dirección, para el edificio completo.
>
> Si B_2 varía significativamente entre dos pisos se deberá usar el mayor valor para las vigas de los pisos.
>
> El valor R_M en la expresión (8.7) considera la influencia de los efectos P - δ sobre la amplificación del desplazamiento lateral. R_M puede ser tomado como R_M = 0,85 como cota inferior para pisos que incluyan pórticos rígidos (no arriostrados) (Le Messurier, 1977), R_M = 1,0 si no existen pórticos rígidos en el piso. La expresión (8.8) puede ser usada para una mayor precisión entre esos valores extremos.
>
> Para la expresión dada en (b), para determinar P_{e2} de cada columna que aporta rigidez lateral, se deberá utilizar el factor de longitud efectiva correspondiente al plano de flexión y al modo desplazable incluyendo, si correspondiera, los efectos de inelasticidad o de giros extremos de vigas no iguales. No se deberán incluir los efectos de diferencias de rigidez de las columnas del piso y de pandeo no simultáneo de columnas.
>
> Resumen. Aplicación de los Factores de Amplificación B_1 y B_2
>
> Existe un solo valor de B_2 para cada piso y dirección de desplazamiento lateral. Se pueden designar como B_{2x} y B_{2y} para las dos direcciones globales. B_{2x} se debe aplicar a todas las fuerzas axiles, de corte y a los momentos producidos por la traslación del piso en la dirección x. Si las cargas gravitatorias no producen traslación lateral del piso (por simetría de cargas y rigideces) B_{2x} se aplica solo sobre las cargas axiles y momentos producidos por las cargas laterales en la dirección x. Similarmente B_{2y} será aplicable en la dirección y.
>
> B_{2x} y B_{2y} están asociados a la dirección de traslado del piso pero no tienen relación con la dirección de pandeo de un miembro individual. Luego, si la carga lateral o la traslación en dirección x produce una flexión biaxil (M_x y M_y) en el miembro individual, B_{2x} deberá ser aplicado tanto a M_x como a M_y.
>
> Existe un valor de B_1 para cada miembro solicitado a compresión y flexión y en cada dirección de flexión del miembro. Se pueden designar como B_{1x} y B_{1y}. El factor B_{1x} se debe aplicar al momento alrededor del eje x del miembro, independientemente de cual es la carga que haya causado dicho momento. Similarmente B_{1y} se deberá aplicar al momento alrededor de y, sin consideración de cual haya sido la carga que cause dicho momento.
>
> En lo referente a la aplicación de la expresión (8.1) en cada miembro se puede comentar lo siguiente:
>
> a) Si B_1 = 1 se deberán sumar los momentos amplificados de una misma sección.
>
> b) Si B_1 > 1 se deberá analizar la situación particular tomando en cuenta lo expresado sobre el cálculo de B_1 y si los M_{nt} son originados o no por cargas transversales en el tramo. En casos dudosos conservadoramente se deberá sumar el mayor M_{nt} de la barra amplificado por B_1, al mayor M_{lt} de la barra amplificado por B_2, para obtener el M_u de la barra sometida a flexocompresión, que será dimensionada según el Capítulo H.
>
> En general, cuando no se trata de pórticos rectangulares más o menos regulares, la aplicación del método aproximado de amplificación de momentos de primer orden puede generar incertidumbres o solicitaciones deficitarias, por lo que en esos casos es conveniente realizar un análisis elástico de segundo orden riguroso.
