# 1.1. Método de análisis

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «P.I.» es la Parte I-1991 y «R.P.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Tabiques en Voladizo de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (mayo 2008), páginas 8–25.*

**[1.4., R.P.II.]**

Se aplican los métodos generales de análisis sísmicos especificados en el Capítulo 14 de la Parte I “Construcciones en General”, aunque con algunas modificaciones para su aplicación al diseño por capacidad Originalmente el diseño por capacidad fue desarrollado para aplicarlo con el método estático. Como en este caso las solicitaciones en la estructura están en equilibrio, es lícito utilizar las derivadas del método de las fuerzas estáticas equivalentes como valores de referencia.

**[1.4.2., R.P.II.]** Por otro lado, si bien las solicitaciones obtenidas con el análisis modal espectral, para cada modo de vibración, están en equilibrio; no sucede lo mismo para la superposición modal, donde la envolvente obtenida representa solicitaciones que pueden ocurrir en diferentes instantes de tiempo. Es decir, que dichas solicitaciones no están en equilibrio y por consiguiente no pueden tomarse como valores de referencia.

Se utilizan así los valores reales del primer modo de vibración como valores de referencia, considerando que el análisis estático representa aproximadamente, la contribución de dicho modo.

Teniendo en cuenta todo lo antes mencionado, se utilizará como método de análisis sísmico el “MÉTODO ESTÁTICO”.

#### 1.1.1. Análisis sísmico estático del edificio

**[Cap. 14, P.I.]**

##### 1.1.1. a. Introducción

Tomando en cuenta la regularidad en planta y elevación que presenta el edificio, se aplicará el método de las “Fuerzas estáticas equivalentes”.

Se presentan a continuación los requerimientos que fueron respetados para dicha aplicación, y que especifica el Capítulo 14 de la Parte I del Reglamento INPRES-CIRSOC 103.

##### 1.1.1. b. Límites de aplicación del método estático

**[14.1.6., P.I.]**

Como el método estático es un método que se basa fundamentalmente en la forma modal asociada al primer modo de vibración de la estructura, el Reglamento limita su aplicación a estructuras en las cuales pueda considerarse despreciable la influencia de los modos superiores de vibración en la respuesta a la excitación sísmica.

Tales restricciones son:

- Acotar la altura del edificio en función a la zona sísmica en que se encuentra emplazado, y al Grupo al cual pertenece de acuerdo al destino y funciones.

- Limitar el periodo fundamental (T_o) a un valor no mayor a tres veces el periodo del fin del plafón del espectro de diseño correspondiente (T_2)
- Lograr regularidad en la distribución de masas y rigideces tanto en planta como en elevación.

Tabla 12 (Parte I) – Limitación de altura en edificios para la aplicación del método estático. Construcción según destino y funciones

| Zona Sísmica | Grupo A_o | Grupo A | Grupo B |
|---|---|---|---|
| 4 y 3 | 12 m | 30 m | 40 m |
| 2 y 1 | 16 m | 40 m | 55 m |

La estructura sismorresistente del edificio en estudio cumple con los tres requisitos básicos para hacer lícita la aplicación del método estático, a saber:

- Presenta regularidad en la distribución de masas y rigideces tanto en planta como elevación.
- La altura total del edificio (ubicado en zona sísmica IV y perteneciente al Grupo “B”) es de 32,5 m.
- El Periodo fundamental de vibración de la estructura está dentro de los límites establecidos, como se determina a continuación.

##### 1.1.1. c. Evaluación de fuerzas sísmicas laterales

**[14.1.1., P.I.]**

##### 1.1.1. c.1. Cargas gravitatorias a considerar

**[Cap. 9, P.I.]**

Para evaluar las fuerzas sísmicas laterales, las cargas gravitatorias se reemplazan por un sistema de cargas concentradas aplicadas en los niveles correspondientes a los entrepisos y techo de la construcción.

Dicha carga concentrada (W_k), se obtiene sumando a las cargas correspondientes al nivel (peso propio de vigas, losas, aislaciones, contrapiso, etc., más una fracción de la sobrecarga de servicio), el peso propio de los elementos estructurales y no estructurales que se encuentren comprendidos entre dos planos horizontales ubicados a la mitad de la altura de los dos pisos contiguos al nivel “k” considerado.

**[9.1., P.I.]** La carga gravitatoria (W_k), correspondiente al nivel k, se obtiene con la siguiente expresión:

W_k = G_k + ηL_k

donde:  
G_k: Carga gravitatoria permanente.  
L_k: Sobrecargas de servicio según el Reglamento CIRSOC 101.  
(η): Factor de participación de la sobrecarga, cuyos valores mínimos figuran en la tabla 6 (P. I.)

Los pesos de los apéndices del último nivel (tanques, equipamiento, etc.) podrán suponerse integrados al mismo, siempre y cuando su peso no supere el 25 % del peso de dicho nivel. Si no se cumple lo anterior, se deberá considerar un nivel adicional.

**[1.3., R.P.II.]** Empleando un factor de participación de sobrecarga de η = 0,5; los valores resultantes de W_k para los diferentes niveles del edificio son los siguientes:

![](figuras/fig-p010-1.jpg)

*Descripción de la figura:* esquema en elevación del edificio con las cargas W1 a W10 concentradas en los niveles 1 a 10. Alturas de piso desde la base: 4,5 m; 3,2 m; 3,2 m; 3,2 m; 3,1 m; 3,1 m; 3,1 m; 3,1 m; 3 m y 3 m. Cotas rotuladas (mm): 4500, 7700, 10900, 14100, 17200, 20300, 23400, 27500 [sic], 30500 [sic] y 32500.

*Nota de transcripción:* según las alturas de piso y la planilla, las cotas de los niveles 8 y 9 son 26,5 m y 29,5 m; la figura del original dice 27500 y 30500.

| Nivel | W_k [KN] | H_k [m] |
|---|---|---|
| 10 | 6370 | 32,5 |
| 9 | 6750 | 29,5 |
| 8 | 6750 | 26,5 |
| 7 | 7100 | 23,4 |
| 6 | 7100 | 20,3 |
| 5 | 7150 | 17,2 |
| 4 | 7150 | 14,1 |
| 3 | 7600 | 10,9 |
| 2 | 7600 | 7,7 |
| 1 | 8200 | 4,5 |
| W total | 71770 |  |

##### 1.1.1. c.2. Periodo fundamental de vibración de la estructura

**[12.2.1., P.I.]**

El periodo fundamental de vibración de una estructura es una característica dinámica propia de la misma, y es el periodo del primer modo de vibración libre o modo fundamental de vibración, en la dirección de análisis considerada.

Para estimar este periodo fundamental, el Reglamento permite aplicar fórmulas aproximadas de la dinámica estructural, suponiendo una discretización de las masas, aplicadas en forma concentrada a nivel de entrepisos y techo. Además admite adoptar valores del periodo fundamental obtenidos por medio de mediciones realizadas en construcciones con características similares, o mediante fórmulas empíricas **[12.2.3., P.I.]**.

**[12.2.2., P.I.]** En general, para edificios que pueden considerarse como empotrados en su base, el Reglamento establece la siguiente fórmula:

$$ T = 2\pi \sqrt{\dfrac{\sum_{i=1}^{n} W_i\, u_i^2}{g \sum_{i=1}^{n} \bar{F}_i\, u_i}} \qquad \text{(I)} $$

donde:  
W_i: Carga gravitatoria que se supone concentrada en el nivel i.  
g: Aceleración de la gravedad.

u_i: Desplazamiento estático del nivel (i) provocado por el sistema de fuerzas horizontales normalizadas F̄_i actuando simultáneamente en los (n) niveles del edificio.  
Las fuerzas, F̄_i expresadas en las mismas unidades que las cargas W_i, se determinan con la siguiente expresión:

$$ \bar{F}_i = \dfrac{W_i h_i}{\sum_{i=1}^{n} W_i h_i} $$

Siendo h_i la altura desde el nivel basal hasta el nivel (i).

Para edificios como el del ejemplo, que presenta regularidad en planta y elevación, el Reglamento considera suficientemente aproximada la siguiente expresión:

$$ T_0 = 2\pi \sqrt{\dfrac{W_n u_n}{g \bar{F}_n}} \qquad \text{(II)} $$

donde:

W_n; u_n; F̄_n tienen para el nivel (n), el mismo significado anteriormente definido para el nivel (i).

En forma alternativa, el Reglamento permite utilizar para la determinación del periodo fundamental T_o, la siguiente fórmula empírica.

$$ T_{oe} = \dfrac{h_n}{100} \sqrt{\dfrac{30}{l} + \dfrac{2}{1 + 30d}} \qquad \text{(III)} $$

donde:  
h_n: Altura total del edificio, medida en metros, desde el nivel de base hasta el último piso típico;  
L: Longitud de la planta tipo, según la dirección de análisis considerada, expresada en metros;  
d: Densidad de muros, resultante del cociente entre la sección horizontal de los muros dispuestos según la dirección de análisis considerada y el área total de la planta tipo donde deberán considerarse sólo aquellos muros que están rígidamente vinculados a la estructura principal y que se prolonguen a lo largo de la altura total del edificio (h_n).

Para este ejemplo, se utilizó la expresión (I). Las planillas siguientes permiten obtener valores del periodo fundamental de vibración para cada una de las dos direcciones de análisis consideradas en el edificio, es decir:

**Dirección X**

| Nivel | W_i [KN] | h_i [m] | F̄_i [KN] | Dirección X-X: u_i [m] | Dirección X-X: W_i u_i^2 [KNm^2] | Dirección X-X: F̄_i u_i [KNm] | T_o [seg] |
|---|---|---|---|---|---|---|---|
| 10 | 6370 | 32,5 | 0,159575 | 0,0000047 | 1,40713E-07 | 7,50004E-07 | 0,82 |
| 9 | 6750 | 29,5 | 0,153486 | 0,0000041 | 1,13468E-07 | 6,29292E-07 | 0,82 |
| 8 | 6750 | 26,5 | 0,137877 | 0,0000034 | 7,803E-08 | 4,68783E-07 | 0,82 |
| 7 | 7100 | 23,4 | 0,128061 | 0,0000028 | 5,5664E-08 | 3,58571E-07 | 0,82 |
| 6 | 7100 | 20,3 | 0,111096 | 0,0000022 | 3,4364E-08 | 2,44411E-07 | 0,82 |
| 5 | 7150 | 17,2 | 0,094793 | 0,0000017 | 2,06635E-08 | 1,61148E-07 | 0,82 |
| 4 | 7150 | 14,1 | 0,077708 | 0,0000012 | 1,0296E-08 | 9,32501E-08 | 0,82 |
| 3 | 7600 | 10,9 | 0,063853 | 0,0000007 | 3,724E-09 | 4,46973E-08 | 0,82 |
| 2 | 7600 | 7,7 | 0,045107 | 0,0000004 | 1,216E-09 | 1,80429E-08 | 0,82 |
| 1 | 8200 | 4,5 | 0,028443 | 0,0000001 | 8,2E-11 | 2,84426E-09 | 0,82 |
| ΣW_i h_i | 1297350 |  |  |  | 4,5822E-07 | 2,77104E-06 | 0,82 |

**Dirección Y**

| Nivel | W_i [KN] | h_i [m] | F̄_i [KN] | Dirección Y-Y: u_i [m] | Dirección Y-Y: W_i u_i^2 [KNm^2] | Dirección Y-Y: F̄_i u_i [KNm] | T_o [seg] |
|---|---|---|---|---|---|---|---|
| 10 | 6370 | 32,5 | 0,159575 | 0,0000025 | 3,98125E-08 | 3,98938E-07 | 0,59 |
| 9 | 6750 | 29,5 | 0,153486 | 0,0000021 | 2,97675E-08 | 3,2232E-07 | 0,59 |
| 8 | 6750 | 26,5 | 0,137877 | 0,0000018 | 2,187E-08 | 2,48179E-07 | 0,59 |
| 7 | 7100 | 23,4 | 0,128061 | 0,0000015 | 1,5975E-08 | 1,92092E-07 | 0,59 |
| 6 | 7100 | 20,3 | 0,111096 | 0,0000012 | 1,0224E-08 | 1,33315E-07 | 0,59 |
| 5 | 7150 | 17,2 | 0,094793 | 0,0000009 | 5,7915E-09 | 8,53139E-08 | 0,59 |
| 4 | 7150 | 14,1 | 0,077708 | 0,0000006 | 2,574E-09 | 4,6625E-08 | 0,59 |
| 3 | 7600 | 10,9 | 0,063853 | 0,0000004 | 1,216E-09 | 2,55413E-08 | 0,59 |
| 2 | 7600 | 7,7 | 0,045107 | 0,0000002 | 3,04E-10 | 9,02147E-09 | 0,59 |
| 1 | 8200 | 4,5 | 0,028443 | 0,0000001 | 8,2E-11 | 2,84426E-09 | 0,59 |
| ΣW_i h_i | 1297350 |  |  |  | 1,27617E-07 | 1,46419E-06 | 0,59 |

Utilizando el programa **ETABS 8.1.3** no lineal, se obtuvieron los desplazamientos u_i aplicando las fuerzas normalizadas F̄_i en cada una de las direcciones analizadas.

Cabe aclarar que para lograr modelar adecuadamente el comportamiento de la estructura, estos desplazamientos, al igual que los valores de los periodos de vibración que posteriormente se presentan, fueron determinados a partir de la “sección efectiva” de los elementos que conforman la estructura del edificio.

Por otro lado, se presentan los periodos determinados mediante el programa, para los tres primeros modos de vibración. Como puede observarse éstos son muy similares a los obtenidos con las fórmulas de la dinámica estructural.

| Modo | Dirección | Periodo (seg) |
|---|---|---|
| 1 | X | 0,816 |
| 2 | Y | 0,595 |
| 3 | comb. | 0,531 |

**[12.2.4., P.I.]** Con el objeto de tomar en cuenta la influencia de los modos superiores de vibración, el Reglamento establece que en edificios analizados mediante el Método Estático, los valores del periodo fundamental a aplicar en la determinación del coeficiente sísmico, no podrán ser mayores que 1,25 T_{oe} en las zonas sísmicas 3 y 4; ni mayores que 1,5 T_{oe} en las restantes.

Los valores de periodos obtenidos mediante la fórmula empírica para cada una de las dos direcciones principales de análisis resultan:

**Características geométricas del edificio:**

H_n = 32,5m (Altura total)

L_x = 24,5m (Longitud según la dirección X)

L_y = 31,0m (Longitud según la dirección Y)

d_x = 0,0214 (Densidad de muros: Superficie de muros en dirección X, con respecto a la superficie cubierta de la planta

d_y = 0,0326 (Densidad de muros: Superficie de muros en dirección Y, con respecto a la superficie cubierta de la planta

T_{0ex} = 0,508 seg ⇒ 1,25 × T_{0ex} = 0,63 seg

T_{0ex} [sic: T_{0ey}] = 0,457 seg ⇒ 1,25 × T_{0ex} = 0,57 seg

##### 1.1.1. c.3. Ductilidad global de la estructura

**[8.2., P.I.]**

En zonas sísmicas, la estructura resistente de los edificios se configura mediante planos verticales sismorresistentes vinculados entre sí por medio de diafragmas rígidos, entendiéndose como tal, a losas capaces de resistir fuerzas contenidas en su plano, con deformaciones relativamente bajas respecto de las de los planos verticales antes mencionados.

Estos planos verticales pueden estar conformados por diferentes tipologías estructurales, siendo las más usadas:

- Pórticos sismorresistentes de hormigón armado.
- Tabiques sismorresistentes de hormigón armado, en voladizo o acoplados.
- Pórticos sismorresistentes de hormigón armado rigidizados con mampostería.
- Muros de mampostería encadenados con vigas y columnas de hormigón armado.

El valor de la ductilidad global μ, se determina suponiendo que la estructura participe uniformemente en la disipación de energía mediante deformaciones inelásticas, evitando las deformaciones plásticas localizadas. Esto se logra distribuyendo lo más uniformemente posible la resistencia y rigidez del edificio tanto en planta como en elevación.

**[8.3., P.I.]** El Reglamento establece los valores de ductilidad global μ, para distintas tipologías estructurales, diferente calidad de materiales, y en función del grado de regularidad estructural en elevación.

**[2.1.2., R.P.II.]** Para este ejemplo, el valor de la ductilidad global μ, adoptado para cada una de las dos direcciones de análisis es μ = 4 (correspondiente a sistemas de tabiques sismorresistentes de hormigón armado, con regularidad en planta y elevación).

##### 1.1.1. c.4. Determinación del coeficiente sísmico de diseño

**[14.1.1.2., P.I.]**

El coeficiente sísmico "C_s" correspondiente a la dirección de análisis considerada, se determina con la siguiente expresión:

$$ C_s = \dfrac{S_a\, \gamma_d}{R} $$

donde:  
S_a: Pseudoaceleración elástica horizontal expresada como una fracción de la aceleración de la gravedad, determinada según el artículo 7.2 (P. I.)  
γ_d: Factor de riesgo que se adopta de acuerdo al artículo 5.2 (P. I.)  
R: Factor de reducción por disipación de energía, cuyo valor se determina considerando los lineamientos del artículo 8.1 (P. I.).

**[14.1.6.c), P.I.]** Se presentan a continuación los coeficientes obtenidos para las dos direcciones de análisis consideradas:

| Parámetro | Dirección X-X | Dirección Y-Y |
|---|---|---|
| T_o [seg] | 0,63 | 0,57 |
| T_1 [seg] | 0,30 | 0,30 |
| T_2 [seg] | 0,60 | 0,60 |
| γ_d | 1,00 | 1,00 |
| μ | 4,00 | 4,00 |
| b | 1,05 | 1,05 |
| S_a | 1,02 | 1,05 |
| R | 4,00 | 4,00 |
| C | 0,25 | 0,26 |

##### 1.1.1. c.5. Fuerzas sísmicas horizontales

**[14.1.1., P.I.]**

El artículo 11.2 (P.I.) establece que las estructuras se analizan considerando que las acciones sísmicas actúan en forma independiente según dos direcciones ortogonales, las cuales se adoptan de acuerdo con lo que prescribe el artículo 11.5 (P. I.).

Se determina el corte basal de la construcción, a partir del cual se obtienen las fuerzas que componen el sistema equivalente a la acción sísmica en la dirección de análisis considerada. Estas fuerzas se suponen concentradas a nivel de los entrepisos y techo de la construcción, donde se asumieron aplicadas las cargas gravitatorias W_i.

##### 1.1.1. c.6. Esfuerzo de corte en la base de la construcción

**[14.1.1.1., P.I.]**

El esfuerzo de corte en la base de la construcción, actuante según cada una de las direcciones de análisis considerada, se determina con la siguiente expresión:

V_o = CW

donde:

C: Coeficiente sísmico de diseño según la dirección de análisis considerada.  
W: Carga gravitatoria total, en el nivel de base de la construcción.

$$ W = \sum_{i=1}^{n} W_i $$

Los valores de V_o obtenidos, para cada una de las direcciones, resultan:

W = (6370 + 6750 + 6750 + 7100 + 7100 + 7150 + 7150 + 7600 + 7600 + 8200) KN

W = 71770 KN

V_{ox} = C_x W = 0.25 × 71770 KN = 17943 KN

V_{ox} [sic: V_{oy}] = C_y W = 0.26 × 71770 KN = 18660 KN

##### 1.1.1. c.7. Distribución en altura del esfuerzo de corte en la base

**[14.1.1.3., P.I.]**

El esfuerzo de corte V_o antes calculado, se distribuye en función de la altura del edificio, para obtener el sistema de fuerzas horizontales, concentradas a nivel de entrepisos y techo, equivalentes a la acción sísmica.

El valor de la fuerza horizontal F_k correspondiente al nivel genérico k de la construcción surge de la siguiente expresión:

$$ F_k = \dfrac{W_k h_k}{\sum_{i=1}^{n} W_i h_i}\, V_o $$

donde:  
W_k y W_i: cargas gravitatorias correspondientes a los niveles (k) e (i) respectivamente.  
h_k y h_i: altura de dichos niveles, medidas a partir de la base.  
V_o: Esfuerzo de corte en la base, según la dirección considerada.

**[14.1.1.4., P.I.]** Determinadas las fuerzas sísmicas horizontales F_k, se puede obtener el esfuerzo de corte trasnacional V_k, en el nivel genérico k mediante la siguiente expresión:

$$ V_k = \sum_{i=k}^{n} F_i $$

**Cargas gravitatorias – Fuerzas sísmicas – Esfuerzos de corte sísmicos**

| Nivel | W_k [KN] | h_k [KN] [sic] | X-X: V_{ox} [KN] | X-X: F_{kx} [KN] | X-X: V_{kx} [KN] | Y-Y: V_{oy} [KN] | Y-Y: F_{ky} [KN] | Y-Y: V_{ky} [KN] |
|---|---|---|---|---|---|---|---|---|
| 10 | 6370 | 32,5 | 17943 | 2863 | 2863 | 18660 | 2978 | 2978 |
| 9 | 6750 | 29,5 | 17943 | 2754 | 5617 | 18660 | 2864 | 5842 |
| 8 | 6750 | 26,5 | 17943 | 2474 | 8091 | 18660 | 2573 | 8415 |
| 7 | 7100 | 23,4 | 17943 | 2298 | 10389 | 18660 | 2390 | 10804 |
| 6 | 7100 | 20,3 | 17943 | 1993 | 12382 | 18660 | 2073 | 12877 |
| 5 | 7150 | 17,2 | 17943 | 1701 | 14083 | 18660 | 1769 | 14646 |
| 4 | 7150 | 14,1 | 17943 | 1394 | 15478 | 18660 | 1450 | 16096 |
| 3 | 7600 | 10,9 | 17943 | 1146 | 16623 | 18660 | 1192 | 17288 |
| 2 | 7600 | 7,7 | 17943 | 809 | 17433 | 18660 | 842 | 18129 |
| 1 | 8200 | 4,5 | 17943 | 510 | 17943 | 18660 | 531 | 18660 |

Total W_k × h_k = 1297350

*Nota de transcripción:* el encabezado de h_k dice «[KN]» en el original; los valores son alturas en metros.

![](figuras/fig-p018-2.jpg)

*Descripción de la figura:* esquema en elevación del edificio con las cargas W1 a W10 y las fuerzas sísmicas horizontales F1 a F10 aplicadas en los niveles 1 a 10, crecientes hacia arriba. Tiene las mismas alturas de piso y cotas que la figura del punto 1.1.1. c.1, con las mismas diferencias en los niveles 8 (27500) y 9 (30500).

![](figuras/fig-p018-3.jpg)

*Descripción de la figura:* diagrama escalonado de esfuerzos de corte por piso, desde V10 en el último nivel hasta V1 = V0 en la base.

**Fuerzas sísmicas** (primera figura) – **Diagrama de esfuerzos de corte** (segunda figura)  
**MODELACIÓN DEL EDIFICIO**

A continuación se presentan los valores de corte sísmico por nivel, obtenidos mediante la aplicación del programa ETABS 8.1.3. De la comparación, se observa la gran precisión que puede lograrse con un procedimiento de sencilla aplicación como lo es el “Método Estático”.

| Nivel | Carga | V_X [KN] | V_Y [KN] |
|---|---|---|---|
| 10 | FX | -2961,18 | 0 |
| 10 | FY | 0 | -3079,62 |
| 9 | FX | -5658 | 0 |
| 9 | FY | 0 | -5884,16 |
| 8 | FX | -8090,69 | 0 |
| 8 | FY | 0 | -8414,47 |
| 7 | FX | -10395,35 | 0 |
| 7 | FY | 0 | -10811,33 |
| 6 | FX | -12524,1 | 0 |
| 6 | FY | 0 | -13025,22 |
| 5 | FX | -14327,76 | 0 |
| 5 | FY | 0 | -14901,03 |
| 4 | FX | -15814,71 | 0 |
| 4 | FY | 0 | -16447,46 |
| 3 | FX | -17045,09 | 0 |
| 3 | FY | 0 | -17727,05 |
| 2 | FX | -17967,43 | 0 |
| 2 | FY | 0 | -18686,28 |
| 1 | FX | -18553,77 | 0 |
| 1 | FY | 0 | -19296,06 |

**Cortes sísmicos según el programa ETABS 8.1.3**

##### 1.1.1. c.8. Distribución del esfuerzo de corte entre los elementos resistentes (verticales) de cada piso

Como ya se mencionó, el esfuerzo de corte actuante según cada una de las direcciones de análisis considerada, en un nivel genérico del edificio, se supone aplicado como una carga concentrada en el entrepiso correspondiente, asumido como diafragma rígido en su plano.

Dicho diafragma tendrá movimientos de traslación y rotación, que provocarán deformaciones y en consecuencia esfuerzos, en los elementos verticales sismorresistentes vinculados a él.

El esfuerzo que cada uno de estos elementos absorberá, está en función de las rigideces relativas de los mismos.

**[14.1.1.7., P.I.]** En función del grado de asimetría en planta y de la configuración estructural del edificio, el Reglamento establece, en su artículo 14.1.1.7.2 (P. I.), la forma de evaluar los efectos rotacionales y define tres casos para los cuales es aplicable el método de análisis estático.

Con un criterio similar, es decir, en función de la regularidad de la estructura en planta y elevación, establece la forma de considerar la acción sísmica horizontal actuante según cada una de las dos direcciones de análisis. Según el caso deberá considerarse para el diseño, el valor más desfavorable que resulte de combinar los efectos de las cargas gravitatorias, la totalidad de la acción sísmica según una de las direcciones, y un porcentaje de la acción sísmica según la dirección ortogonal a la anterior, cuando corresponda.

En general:  
Gravitatoria ± Sismo en dirección 1 ± α % Sismo en dirección 2  
Gravitatoria ± Sismo en dirección 2 ± α % Sismo en dirección 1

En particular, para el edificio en estudio, considerando la gran regularidad tanto en planta como en elevación, y teniendo en cuenta que la tipología estructural es la misma según las dos direcciones de análisis (tabiques sismorresistentes de hormigón armado en voladizo), la simultaneidad de los efectos de la acción sísmica que se considera es la siguiente:  
Gravitatoria ± Sismo en dirección 1  
Gravitatoria ± Sismo en dirección 2

Para el ejemplo, como todos los tabiques, según cada una de las dos direcciones de análisis, poseen la misma geometría (igual longitud y espesor en cada nivel), tendrán también idéntica rigidez, y por consiguiente el corte traslacional actuante en cada uno de ellos será simplemente el corte total actuante en cada nivel de la estructura dividido en el número de tabiques.

| Nivel | Dirección X: cantidad de tabiques | Dirección X: V_{kx} [KN] | Dirección Y: cantidad de tabiques | Dirección Y: V_{ky} [KN] |
|---|---|---|---|---|
| 10 | 6 | 477,2 | 8 | 372,2 |
| 9 | 6 | 936,2 | 8 | 730,2 |
| 8 | 6 | 1348,5 | 8 | 1051,8 |
| 7 | 6 | 1731,5 | 8 | 1350,5 |
| 6 | 6 | 2063,7 | 8 | 1609,6 |
| 5 | 6 | 2347,2 | 8 | 1830,8 |
| 4 | 6 | 2579,6 | 8 | 2012,0 |
| 3 | 6 | 2770,5 | 8 | 2160,9 |
| 2 | 6 | 2905,4 | 8 | 2266,2 |
| 1 | 6 | 2990,5 | 8 | 2332,5 |

**Corte por tabique y por nivel**

A la vez, con el objeto de tener en cuenta una distribución no uniforme de cargas o de resistencia de los elementos, se considera para todas las estructuras, una excentricidad accidental adicional a la excentricidad propia.

El valor del momento torsor generado por dicha excentricidad es:

M_{tk} = (1,5 e_1 + 0,10 l)V_k

M_{tk} = (e_1 … 0,10 l)V_k *(en el original falta el signo entre los dos términos)*

donde:  
M_{tk}: Momento torsor en el nivel k;

V_k: Esfuerzo de corte en el nivel k;  
e_1: Distancia entre el C. S. del nivel k y la línea de acción del esfuerzo de corte medida perpendicularmente a la dirección considerada;  
l: Máxima dimensión en planta medida perpendicularmente a la dirección de V_k

Se tomarán los valores más desfavorables para las solicitaciones de los planos verticales sismorresistentes.

El corte debido al efecto de torsión sísmica en cada tabique de la planta, puede determinarse mediante la siguiente expresión:

$$ Q_{tor\,i} = M_{tor\,i}\, \dfrac{K_i\, d_i}{\sum K_i\, d_i^2} $$

donde:  
K: Rigidez del elemento (según la dirección analizada)  
d: Distancia entre el baricentro del elemento y el (CR) “centro de rigidez”, medida perpendicularmente a la dirección analizada  
∑: Sumatoria (deberá realizarse considerando los elementos que trabajan en las dos direcciones)

| Corte tr, V_{kx} [KN] | Corte tr, V_{ky} [KN] | Excent, x [m] | Excent, y [m] | Mtkx por piso (+-) [KNm] | Mtky por piso (+-) [KNm] | Corte rotacional por tabique: Tab, s/x (T1,T2,T5,T6) | Corte rotacional por tabique: Tab, s/y (T1,T2,T7,T8) | Corte rotacional por tabique: Tab, s/y (T3,T4,T5,T6) |
|---|---|---|---|---|---|---|---|---|
| 2863 | 2978 | 3,10 | 2,45 | 8876 | 7295 | 143 | 144 | 26 |
| 5617 | 5842 | 3,10 | 2,45 | 17413 | 14312 | 281 | 283 | 52 |
| 8091 | 8415 | 3,10 | 2,45 | 25083 | 20616 | 405 | 407 | 75 |
| 10389 | 10804 | 3,10 | 2,45 | 32206 | 26470 | 519 | 523 | 96 |
| 12382 | 12877 | 3,10 | 2,45 | 38385 | 31549 | 619 | 623 | 114 |
| 14083 | 14646 | 3,10 | 2,45 | 43658 | 35883 | 704 | 708 | 130 |
| 15478 | 16096 | 3,10 | 2,45 | 47980 | 39435 | 774 | 779 | 143 |
| 16623 | 17288 | 3,10 | 2,45 | 51532 | 42355 | 831 | 836 | 154 |
| 17433 | 18129 | 3,10 | 2,45 | 54041 | 44417 | 872 | 877 | 161 |
| 17943 | 18660 | 3,10 | 2,45 | 55623 | 45717 | 897 | 903 | 166 |

Las filas van del nivel 10 (primera) al nivel 1 (última), como en las demás planillas; el original no las numera.

**Distribución del corte en planta (Método aproximado)**

En la siguiente tabla se presentan los valores de corte trasnacional, rotacional y total para los tabiques T1X y T5Y, que son los elegidos para aplicar todos los conceptos del diseño por capacidad y las prescripciones reglamentarias correspondientes.

| Piso | Corte traslacional: V_{kx} [KN] | Corte traslacional: V_{ky} [KN] | Corte rotacional: P1X [KN] | Corte rotacional: P5Y [KN] | Corte/tab: P1X [KN] | Corte/tab: P5Y [KN] | Fuerza/tab: P1X [KN] | Fuerza/tab: P5Y [KN] |
|---|---|---|---|---|---|---|---|---|
| 10 | 477,2 | 372,2 | 143,2 | 26,5 | 620,4 | 398,7 | 620,4 | 398,7 |
| 9 | 936,2 | 730,2 | 280,9 | 51,9 | 1217,1 | 782,1 | 596,7 | 383,5 |
| 8 | 1348,5 | 1051,8 | 404,6 | 74,8 | 1753,1 | 1126,6 | 536,0 | 344,5 |
| 7 | 1731,5 | 1350,5 | 519,4 | 96,0 | 2250,9 | 1446,5 | 497,9 | 319,9 |
| 6 | 2063,7 | 1609,6 | 619,1 | 114,4 | 2682,8 | 1724,0 | 431,9 | 277,5 |
| 5 | 2347,2 | 1830,8 | 704,2 | 130,1 | 3051,4 | 1960,9 | 368,5 | 236,8 |
| 4 | 2579,6 | 2012,0 | 773,9 | 143,0 | 3353,5 | 2155,0 | 302,1 | 194,1 |
| 3 | 2770,5 | 2160,9 | 831,2 | 153,6 | 3601,7 | 2314,5 | 248,2 | 159,5 |
| 2 | 2905,4 | 2266,2 | 871,6 | 161,1 | 3777,1 | 2427,2 | 175,4 | 112,7 |
| 1 | 2990,5 | 2332,5 | 897,1 | 165,8 | 3887,6 | 2498,3 | 110,6 | 71,1 |
| Suma |  |  |  |  |  |  | 3887,6 | 2498,3 |

**Composición de corte traslacional y rotacional por tabique**

##### 1.1.1. d. Control de deformaciones

**[Cap. 13., P.I.]**

Fundamentalmente en edificios de cierta altura, como el del ejemplo, es muy probable que ante un sismo de mediana intensidad, la mayor cantidad de pérdidas materiales se produzca por daños en elementos no estructurales.

El control de dicho efecto, se realiza limitando las deformaciones laterales de la estructura, esto ayuda a asegurar las condiciones de estabilidad y resistencia del edificio, y a tomar en cuenta el efecto de martilleo entre edificios adyacentes.

Para tal fin, el Reglamento prescribe en el Capítulo 13 (P. I.) los valores límites de las distorsiones horizontales de piso, proporciona una forma aproximada de tener en cuenta los efectos P-Delta y establece cómo dimensionar las separaciones y juntas sísmicas.

##### 1.1.1. d.1. Control de la distorsión lateral de piso

**[13.1., P.I.]**

La distorsión lateral de piso θ_{sk}, es el cociente entre la deformación horizontal relativa entre dos niveles consecutivos ∆_{sk} y la altura que los separa h_{sk}.

$$ \theta_{sk} = \dfrac{\delta_k - \delta_{k-1}}{h_{sk}} = \dfrac{\Delta_{sk}}{h_{sk}} $$

donde:

δ_k, δ_{k−1}: Desplazamientos horizontales totales correspondientes al nivel superior e inferior del piso considerado.

Los desplazamientos elásticos se obtienen multiplicando por la ductilidad μ, los valores de desplazamientos obtenidos considerando la acción sísmica reducida por la capacidad de disipación de energía de la estructura.

El Reglamento fija los valores límites máximos de la distorsión lateral de piso en función de tres parámetros:

- El Grupo dentro del cual se ha encuadrado a la construcción. (P.I.,5.1)
- Condición de Dañabilidad (D) de los elementos no estructurales: cuando se encuentran directamente vinculados a la estructura, de manera que pueden ser dañados por las deformaciones impuestas por ésta.
- Condición de NO Dañabilidad (ND) de los elementos no estructurales: cuando se encuentran desvinculados de la estructura resistente, de manera que no sufran daños por las deformaciones impuestas por ésta.

**[13.1.1., P.I.]** Los valores límites que a continuación se presentan, se han adoptado tomando como referencia los valores de las acciones sísmicas correspondientes al terremoto destructivo de diseño, quedando implícitamente cubiertas las condiciones de servicio de la construcción.

**Valores máximos de distorsión lateral de piso**

| Condición | Grupo de la construcción: A_o | Grupo de la construcción: A | Grupo de la construcción: B |
|---|---|---|---|
| Dañabilidad (D) | 0,010 | 0,011 | 0,014 |
| No Dañabilidad (ND) | 0,010 | 0,015 | 0,019 |

Para el edificio del ejemplo, se presentan a continuación los valores de la distorsión lateral por piso, según las dos direcciones de análisis consideradas, determinados a partir de los desplazamientos δ_k obtenidos con el programa ETABS 8.1.3, aplicando el peine de fuerzas F_k:

**Dirección X**

| Nivel | h_{sk} [cm] | δ_{sk} [cm] | μ | Δ_{sk} = δ_k − δ_{k−1} | θ_{sk} |
|---|---|---|---|---|---|
| 10 | 300 | 8,89 | 4 | 4,76 | 0,0159 |
| 9 | 300 | 7,70 | 4 | 4,72 | 0,0157 |
| 8 | 300 | 6,52 | 4 | 4,36 | 0,0145 |
| 7 | 310 | 5,43 | 4 | 4,84 | 0,0156 |
| 6 | 310 | 4,22 | 4 | 4,20 | 0,0135 |
| 5 | 310 | 3,17 | 4 | 3,80 | 0,0123 |
| 4 | 320 | 2,22 | 4 | 3,28 | 0,0103 |
| 3 | 320 | 1,40 | 4 | 2,60 | 0,0081 |
| 2 | 320 | 0,75 | 4 | 1,88 | 0,0059 |
| 1 | 450 | 0,28 | 4 | 1,12 | 0,0025 |

*Nota de transcripción:* los valores de Δ_{sk} ya incluyen la multiplicación por la ductilidad μ = 4, aunque el encabezado del original no la indique.

**Dirección Y**

| Nivel | h_{sk} [cm] | δ_{sk} [cm] | μ | Δ_{sk} = δ_k − δ_{k−1} | θ_{sk} |
|---|---|---|---|---|---|
| 10 | 300 | 4,67 | 4 | 2,44 | 0,0081 |
| 9 | 300 | 4,06 | 4 | 2,48 | 0,0083 |
| 8 | 300 | 3,44 | 4 | 2,48 | 0,0083 |
| 7 | 310 | 2,82 | 4 | 2,32 | 0,0075 |
| 6 | 310 | 2,24 | 4 | 2,24 | 0,0072 |
| 5 | 310 | 1,68 | 4 | 2,00 | 0,0065 |
| 4 | 320 | 1,18 | 4 | 1,72 | 0,0054 |
| 3 | 320 | 0,75 | 4 | 1,36 | 0,0043 |
| 2 | 320 | 0,41 | 4 | 1,00 | 0,0031 |

*Nota de transcripción:* la planilla del original no incluye el nivel 1 en la dirección Y.

![](figuras/fig-p025-2.jpg)

*Descripción de la figura:* pórtico esquemático de 10 niveles y, a su derecha, la deformada lateral con los desplazamientos δ1 a δ10, crecientes con la altura.

**ESQUEMA DEL EDIFICIO**

Puede notarse que las distorsiones de piso están en todos los casos por debajo de las máximas que limita el Reglamento. Esto constituye otra de las ventajas de este tipo de configuración estructural, considerando el mejor comportamiento de los elementos no estructurales, fundamentalmente para ciertos destinos de las construcciones.
