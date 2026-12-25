# Capítulo 6. Método estático

*Reglamento INPRES-CIRSOC 103 Parte I-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 65–72; del PDF de Comentarios: 45–50.*

## 6.0. Simbología

A_B superficie de la planta.

A_{wi} sección transversal del tabique i.

C coeficiente sísmico de diseño.

C_a parámetro característico del espectro de diseño.

C_d coeficiente de amplificación de deformaciones.

C_u coeficiente para límite superior del periodo calculado.

C_r coeficiente para la determinación del periodo fundamental aproximado.

C_w coeficiente para la determinación del periodo fundamental aproximado.

F_i fuerza sísmica en la masa rotacional i.

F_k fuerza sísmica en la masa o nivel k.

F_n fuerza sísmica en la masa o nivel n.

F_v fuerza sísmica vertical hacia abajo.

F_{vup} fuerza sísmica vertical hacia arriba.

H altura total de la construcción desde el nivel de referencia, en metros.

I_{mi} momento de inercia de la masa i alrededor del eje horizontal de rotación.

L_{wi} largo del tabique i.

M_{ci} momento de la cupla de eje horizontal aplicada en el centro de gravedad de la masa i.

M_{tak} momento torsor accidental en el nivel k.

N_v factor por cercanía de fallas sismogénicas.

R factor de reducción global.

S_a ordenada espectral para el Estado Límite Último.

T período fundamental de la construcción.

T_2 período característico del espectro.

T_a período fundamental aproximado.

V_o esfuerzo de corte en la base de la construcción.

W carga gravitatoria total de la construcción sobre el nivel de referencia.

W_i carga gravitatoria supuesta concentrada en la masa o nivel i.

W_k carga gravitatoria supuesta concentrada en la masa o nivel k.

W_n carga gravitatoria supuesta concentrada en la masa o nivel n.

a_s aceleración efectiva del suelo correspondiente a cada zona sísmica.

d_e desplazamiento para las acciones sísmicas de diseño (acciones elásticas reducidas por el factor de reducción R).

d_u desplazamiento último de la construcción.

d_{ubk} desplazamiento horizontal último del nivel k, medido en el borde más desfavorable de la construcción.

d_{ubk-1} desplazamiento horizontal último del nivel k-1, medido en el borde más desfavorable de la construcción.

e_{ak} excentricidad accidental del nivel k.

g aceleración de la gravedad.

h_i altura de la masa o nivel i medida desde el nivel de referencia.

h_k altura de la masa o nivel k medida desde el nivel de referencia.

h_n altura de la masa o nivel n medida desde el nivel de referencia.

h_{sk} altura del nivel o piso k.

h_{wi} altura del tabique i.

n número de pisos o masas; número de tabiques de la construcción que aportan resistencia a fuerzas laterales en la dirección de estudio.

r_i radio de giro de la masa i con relación al eje horizontal que pasa por el centro de gravedad de la masa y es perpendicular a la dirección analizada.

x coeficiente para calcular el período fundamental aproximado.

∆_{sk} diferencia entre desplazamientos horizontales correspondiente a cabeza y pie del nivel k, medidos en el borde más desfavorable de la construcción.

δ_{si} desplazamiento absoluto de la masa i.

γ_r factor de riesgo.

θ_i rotación de la masa i.

θ_{sk} distorsión horizontal de piso del nivel k.

## 6.1. Acciones sísmicas

La acción sísmica se considera equivalente a la acción de un sistema de fuerzas, paralelo a la dirección analizada y aplicada en los centros de las masas que conforman el modelo estructural. La resultante de ese sistema y la distribución de fuerzas se determinan según lo establecido en este capítulo.

> **Comentario C 6.1.** Acciones sísmicas. El método estático es adecuado para muchas estructuras regulares, dentro de las definiciones del Capítulo 2. Sin embargo el proyectista puede aplicar métodos de análisis más refinados en esos casos. Es inadecuado para:
>
> 1) Estructuras con distribuciones irregulares de masas o rigideces, cuando la distribución de fuerzas dadas por las expresiones [6.11] o [6.12] y [6.13] pueden dar resultados erróneos.
>
> 2) Estructuras regulares o irregulares en las que los movimientos laterales en cada dirección y el movimiento torsional están fuertemente acoplados. Esto puede advertirse cuando para acciones aplicadas en una dirección se producen desplazamientos comparables en ambas direcciones, sea en el centro de masas o en los bordes.
>
> 3) Estructuras con distribuciones irregulares de resistencia, que pueden llevar a concentraciones excesivas de demandas de ductilidad.
>
> En estos casos se debe corregir la estructura o aplicar un método de análisis más riguroso.
>
> Muchas estructuras edilicias irregulares pueden ser todavía analizadas con el método estático si se verifica que la distribución de corte en altura es razonablemente aproximada a la que proporcionan las expresiones [6.11] o [6.12] y [6.13]. El procedimiento es el siguiente:
>
> Paso 1: Calcular la distribución de fuerzas en altura de acuerdo con 6.2.4.1.
>
> Paso 2: Con estas fuerzas se predimensiona la estructura y se calculan los desplazamientos de cada nivel, d_i.
>
> Paso 3: Reemplazar h_i, h_k o h_n en las expresiones [6.11] o [6.12] y [6.13] por d_i, d_k o d_n, según corresponda y obtener la nueva distribución de fuerzas.
>
> Paso 4: Si en cualquier nivel el corte resultante del paso 3 difiere más del 30% del que se computó en el paso 1 el edificio debería ser analizado por los métodos del Capítulo 7. Si la diferencia es menor se puede analizar el edificio con los valores obtenidos del paso 3.
>
> En cualquier caso el procedimiento a seguir debería ser:
>
> a) Predimensionar el sistema estructural elegido y establecer un mecanismo de colapso,
>
> b) Aplicar las acciones definidas en 6.2. y 6.3. y analizar la estructura (Cap. 8),
>
> c) Verificar las deformaciones elásticas de la estructura (según 6.4.),
>
> d) Verificar dimensiones de los distintos componentes, con la redistribución permitida,
>
> e) Controlar la excentricidad. Si no se cumplen las condiciones, corregir las dimensiones de los componentes o el diseño global de la estructura.
>
> Es obvio que el predimensionado debe tomar en cuenta la futura verificación de la regularidad estructural (tablas 2.3. y 2.4.), también resulta obvio que el proceso es iterativo.
>
> En estructuras edilicias altas el método estático tiende a valores exagerados de los momentos de vuelco y consecuentemente de las reacciones verticales debidas a la acción sísmica. En esos edificios los métodos del Capítulo 7 pueden proporcionar valores más realistas y demandar menos a las fundaciones sin desmedro de la seguridad.

## 6.2. Acciones horizontales

> **Comentario C 6.2.** Acciones horizontales. El proyectista debe considerar que el sistema de fuerzas equivalentes tiene por objeto dotar a la construcción de la resistencia mínima requerida para limitar los daños a niveles aceptables. Sin embargo sólo el estudio del mecanismo de colapso permite garantizar que los daños se ajusten a las previsiones. El estudio requerido es cualitativo antes que cuantitativo. Se trata de comparar demandas con suministros de resistencia, con el objeto de establecer los puntos en los que la estructura plastificará y evitar la aparición de componentes o modos de rotura frágiles. La aplicación de los principios del diseño por capacidad garantiza ese objetivo y permite un trabajo más “automático” pero no pone en evidencia errores de diseño que el estudio comentado permite advertir.

### 6.2.1. Esfuerzo de corte en la base

$$ V_o = C \cdot W \tag{6.1} $$

$$ W = \Sigma_{i=1}^{n}\, W_i \tag{6.2} $$

> **Comentario C 6.2.1.** Esfuerzo de corte en la base. El coeficiente sísmico C de la expresión 6.1 se expresa en unidades de g, es decir que es un factor adimensional que representa una fracción de la aceleración de la gravedad para aplicar al peso W de la construcción y obtener la fuerza horizontal total, esto es el corte en la base. El peso W es el peso de la construcción que probablemente esté presente durante el terremoto de diseño y se determina según el Cap. 3.

### 6.2.2. Coeficiente sísmico de diseño

Se determina por las expresiones:

$$ C = 2{,}5\,C_a\,\gamma_r / R \qquad \text{para } T \le T_2 \tag{6.3} $$

$$ C = S_a\,\gamma_r / R \qquad \text{para } T \ge T_2 \tag{6.4} $$

$$ C \ge 0{,}8\,a_s\,N_v / R \qquad \text{para zonas sísmicas 3 y 4} \tag{6.5} $$

$$ C \ge 0{,}11\,C_a\,\gamma_r \qquad \text{para zonas sísmicas 0, 1 y 2} \tag{6.6} $$

> **Comentario C 6.2.2.** Coeficiente sísmico de diseño. El coeficiente sísmico C es función del destino, del período, de la sismicidad o zona sísmica y del comportamiento último de la construcción.

### 6.2.3. Período fundamental de vibración de la estructura

El periodo a considerar para la determinación del coeficiente sísmico es el período traslacional en la dirección considerada.

Este periodo se determinará considerando las propiedades de la estructura en la dirección que se examina y aplicando los procedimientos de la dinámica estructural o alternativamente de acuerdo con 6.2.3.1 y 6.2.3.2 para el caso de edificios regulares o con irregularidad media.

La modelación para el análisis reflejará en forma adecuada la distribución de masas y rigideces. Se supondrá que la estructura funciona en el campo elástico lineal.

Las características del suelo de fundación a utilizar serán compatibles con los niveles de deformación asociados al terremoto de diseño y tendrán en consideración el estado tensional inducido por las acciones gravitatorias simultáneas.

Las características de los distintos materiales serán las establecidas por los Reglamentos correspondientes para acciones de corta duración. En construcciones de hormigón o de mampostería se adoptarán las características de las secciones fisuradas, de acuerdo con las Partes II y III de este Reglamento.

Independientemente del valor calculado, el período a utilizar en el análisis estructural no excederá:

$$ T \le C_u\,T_a \tag{6.7} $$

dónde C_u se establece en la Tabla 6.1. y T_a se determinará según los artículos 6.2.3.1 y 6.2.3.2.

**Tabla 6.1. Coeficiente para el límite superior del periodo de cálculo**

| a_s | C_u |
|---|---|
| ≥ 0,35 | 1,40 |
| 0,25 | 1,45 |
| 0,15 | 1,60 |
| ≤ 0,08 | 1,70 |

Pueden interpolarse valores intermedios.

> **Comentario C 6.2.3.** Período fundamental de vibración de la estructura. El período fundamental es el dato de partida para determinar el coeficiente sísmico. En general las construcciones de más de tres niveles tienen períodos que exceden el valor T_1, por lo que, al aumentar el período el coeficiente sísmico disminuye. En consecuencia la evaluación del período debe ser conservadora, o sea que se debe utilizar un límite inferior para su valor. El período fundamental aproximado T_a proporcionado por [6.8] o [6.9] y el límite establecido por la expresión [6.7] tienen por objeto evitar errores gruesos de análisis por un lado y estructuras demasiado flexibles por otro. Las expresiones [6.8] y [6.9] provienen del análisis de la respuesta de muchos edificios para sismos intensos, principalmente de EEUU.
>
> En general para la determinación del período es deseable utilizar los procedimientos de la dinámica estructural, particularmente cuando los programas actuales permiten hacerlo rápidamente. Sin embargo se llama la atención sobre la interferencia de componentes “no estructurales” con la deformación de la estructura, que pueden aumentar su rigidez y disminuir el período teórico. Por lo tanto el modelo estructural debería tener en cuenta esas circunstancias.
>
> Es admisible el empleo de las fórmulas aproximadas de la Dinámica Estructural:
>
> a). Para estructuras en general:
>
> En el caso de estructuras sobre base fija, y en las que pueden suponerse las masas concentradas en niveles, el período fundamental de vibración T podrá obtenerse mediante la expresión siguiente:
>
> $$ T = 2\pi \sqrt{\frac{\sum_{i=1}^{n} W_i\,u_i^2}{g \sum_{i=1}^{n} F_i\,u_i}} \tag{C 6.1} $$
>
> $$ F_i = \frac{W_i\,h_i}{\sum_{i=1}^{n} W_i\,h_i} \tag{C 6.2} $$
>
> Donde u_i es el desplazamiento del nivel i para el conjunto de fuerzas horizontales F_i.
>
> b). Edificios regulares de n niveles:
>
> Se considera suficiente aproximación:
>
> $$ T = 2\pi \sqrt{\frac{W_n\,h_n}{g\,F_n}} \tag{C 6.3} $$
>
> Donde F_n está dada por la expresión [C 6.2] para el último nivel.

#### 6.2.3.1. Período fundamental aproximado (procedimiento general)

El período fundamental aproximado T, en segundos, será determinado según la siguiente a expresión:

$$ T_a = C_r\,(H)^x \tag{6.8} $$

Los valores de C_r y x se obtienen de la Tabla 6.2.

#### 6.2.3.2. Periodo fundamental aproximado (edificios regulares con muros o tabiques)

Para mampostería y tabiques de hormigón armado en construcciones regulares o con irregularidad baja o media:

$$ T_a = \frac{0{,}0062}{\sqrt{C_w}}\,H \tag{6.9} $$

dónde:

$$ C_w = \frac{100}{A_B} \sum_{i=1}^{n} \left(\frac{H}{h_{wi}}\right)^{2} \frac{A_{wi}}{\left[1 + 0{,}83\left(\dfrac{h_{wi}}{L_{wi}}\right)^{2}\right]} \tag{6.10} $$

**Tabla 6.2. Valores de C_r y x para la determinación del periodo fundamental aproximado**

| Tipo estructural | C_r | x |
|---|---|---|
| Sistemas tipo pórtico de acero que resisten el 100% del corte basal requerido sin incorporación de componentes que restrinjan deformaciones (p. ej. mampostería, diagonales). | 0,0724 | 0,80 |
| Sistemas tipo pórtico de hormigón armado que resisten el 100% del corte basal sin incorporación de componentes que restrinjan deformaciones (p. ej. mampostería, diagonales). | 0,0466 | 0,90 |
| Sistemas tipo pórticos de acero con diagonales excéntricas o diagonales de pandeo restringido. | 0,0731 | 0,75 |
| Otros sistemas estructurales | 0,0488 | 0,75 |

### 6.2.4. Distribución de acciones sísmicas

Las fuerzas sísmicas se distribuirán entre los elementos resistentes de acuerdo a lo establecido en el Capítulo 8.

> **Comentario C 6.2.4.** Distribución de acciones sísmicas. Es práctica habitual hablar de la distribución horizontal, entendiendo por tal la distribución de las fuerzas aplicadas en los centros de gravedad de las distintas masas que componen la construcción entre los planos o elementos resistentes. Este concepto proviene principalmente de épocas en las que los únicos métodos eran manuales y el análisis debía realizarse para cada plano vertical individualmente. Los métodos actuales, que permiten el análisis espacial de la estructura en forma directa, no requieren otra consideración que aplicar las fuerzas en los centros de gravedad de las masas.
>
> Sin embargo en estructuras para edificios de hasta tres niveles es posible aplicar la distribución del corte “por niveles” suponiendo que las rigideces se estimen razonablemente. Para ese propósito se debe considerar que la rigidez del elemento e en el nivel i está dada por:
>
> $$ R_{ei} = \frac{1}{d_{ei}} \tag{C 6.4} $$
>
> Siendo d_{ei} la deformación del elemento en el nivel i para una fuerza unitaria.

#### 6.2.4.1. Distribución en altura

La fuerza sísmica horizontal F_k aplicada en el baricentro de la carga gravitatoria W_k ubicada en el nivel k, se determinará mediante la siguiente expresión:

$$ F_k = \frac{W_k\,h_k\,V_o}{\sum_{i=1}^{n} W_i\,h_i} \tag{6.11} $$

Cuando el período fundamental T, sin el límite dado por la expresión [6.7], resulte mayor que 2T_2, la distribución en altura se realizará mediante las siguientes expresiones:

para masas intermedias:

$$ F_k = \frac{0{,}9\,W_k\,h_k\,V_o}{\sum_{i=1}^{n} W_i\,h_i} \tag{6.12} $$

para la última masa:

$$ F_n = \frac{0{,}9\,W_n\,h_n\,V_o}{\sum_{i=1}^{n} W_i\,h_i} + 0{,}1\,V_o \tag{6.13} $$

> **Comentario C 6.2.4.1.** Distribución en altura. La expresión [6.11] implica que el primer modo de vibración es dominante en la respuesta de la estructura, ya que en estructuras poco flexibles la deformada se aparta poco de la ley lineal. Las expresiones [6.12] y [6.13] toman en cuenta la influencia del segundo modo de vibración en estructuras relativamente flexibles. Se supone que las estructuras que satisfacen las condiciones de regularidad establecidas para la aplicación del Cap. 6 permiten aplicar estas distribuciones con suficiente confianza. Sin embargo el proyectista debería tomar en cuenta irregularidades en la deformación vertical que pudieran indicar un comportamiento distinto.

#### 6.2.4.2. Torsión accidental

A la torsión inherente se le deberá adicionar un momento torsor accidental M_{tak} que se determinará en cada nivel con la siguiente expresión:

$$ M_{tak} = F_k\,e_{ak} \tag{6.14} $$

**Tabla 6.3. Excentricidad Accidental**

| Irregularidad torsional (Ver Tabla 2.3.) | Excentricidad accidental e_{ak} |
|---|---|
| Estructura torsionalmente regular o con irregularidad torsional baja | 0 (cero) |
| Estructura con irregularidad torsional media | +/– 5% de la longitud de la planta en el nivel k, perpendicular a la dirección de aplicación de las fuerzas. |
| Estructura con irregularidad torsional extrema | +/– 10% de la longitud de la planta en el nivel k perpendicular a la dirección de aplicación de las fuerzas. Ver 8.3.1.1. |

> **Comentario C 6.2.4.2.** Torsión accidental. Los efectos torsionales se manifiestan en estructuras cuyos diafragmas tienen rigidez suficiente como para distribuir acciones en su plano. En construcciones con diafragmas muy flexibles o sin ellos no hay efectos torsionales, pero entonces las fuerzas horizontales deben asignarse “por áreas de influencia” a cada elemento resistente. El detalle de la aplicación de estos procedimientos está en el Capítulo 8.
>
> Los efectos torsionales en las construcciones se deben a varias causas: la excentricidad entre el centro de masas y el “centro de rigidez” (excentricidad inherente), los movimientos torsionales del suelo, las variaciones inevitables de rigideces y masas por diferencias entre las dimensiones teóricas y las reales, la distribución de cargas móviles diferente de la supuesta. Además el efecto torsional dinámico es mayor que el efecto puramente estático, de lo que se sigue que la excentricidad inherente no es suficiente para cuantificar el efecto torsional aún en estructuras “teóricamente perfectas”; hay una llamada “amplificación dinámica de la excentricidad”.
>
> En consecuencia en reglamentos anteriores se representó el efecto torsional en cada masa o nivel por el par resultante del producto entre la fuerza sísmica aplicada en el nivel por la excentricidad de cálculo. Esta excentricidad de cálculo estaba dada por la excentricidad inherente multiplicada por un factor de amplificación más la excentricidad accidental. Este planteo es simple para su aplicación con métodos manuales o semi manuales. Sin embargo tiene varias objeciones.
>
> Por un lado el concepto de “centro de rigidez” sólo es unívoco en estructuras con una sola masa o nivel, ya que en estructuras de muchos niveles, salvo el caso de pórticos con vigas muy rígidas comparadas con las columnas, las deformaciones de los diferentes niveles están acopladas y por lo tanto no puede hablarse de “rigidez de piso”, mucho menos de un “centro de rigidez” de cada piso. Por otro lado cuando la estructura plastifica interesa más la posición de la resultante de resistencias que la de las rigideces y el efecto de amplificación dinámica no puede explicarse con un factor aplicado a la excentricidad inherente elástica.
>
> Finalmente el procedimiento hasta ahora utilizado requiere la determinación de un “centro de rigidez”, que en algunos reglamentos se prefirió denominar “centro de giro”, considerando tal el punto indesplazable de cada nivel al aplicar cuplas unitarias de igual sentido en todos ellos. Esta determinación queda oculta en muchos programas de análisis estructural y por lo tanto implica un engorro adicional para el proyectista, sin que por ello se mejore la seguridad de la construcción. Varios autores, en particular Paulay, han objetado la aplicación de este procedimiento, que sólo incrementa resistencias sin lograr el objetivo fundamental de limitar deformaciones y daños.
>
> En consecuencia en esta versión del reglamento se ha preferido insistir en la necesidad de diseñar estructuras bien configuradas: con la menor excentricidad inherente posible y con buenas rigidez y resistencia torsional. Además se reconoce que al requerir que la fuerza se aplique en el centro de masa y que la estructura se analice como estructura espacial ya queda implícita la excentricidad inherente en el análisis. En cuanto a la excentricidad accidental se consideró conveniente clasificar a las estructuras por su regularidad torsional y premiar a las que tienen menos torsión inherente, así como en las zonas sísmicas 3 y 4 se requiere el rediseño de estructuras con torsión excesiva.
>
> En el análisis la fuerza deberá considerarse aplicada en un punto distante del centro de masa el valor de la excentricidad accidental en cada sentido y para cada dirección de análisis, lo que equivale a aplicar un par de intensidad igual a la fuerza multiplicada por la excentricidad accidental.

## 6.3. Acciones sísmicas verticales en componentes

Adicionalmente a las acciones sísmicas verticales establecidas en 3.5.2, se considerarán acciones sísmicas verticales en componentes sensibles a vibraciones verticales tales como:

a) Voladizos, balcones y aleros,

b) Vigas de hormigón pretensado con luces superiores a 10m y esbelteces geométricas (L/h) superiores a 20. Losas de hormigón pretensado con luz superior a 8m y esbeltez geométrica superior a 30. Estructuras que apean columnas o similares.

c) Estructuras sensibles a acciones verticales, estructuras con salientes o similares no incluidas en a) o en b) con período de vibración vertical comprendido entre 0,2 y 1,2 seg.

Las fuerzas hacia abajo, se evaluarán según la expresión 6.15 y no se superpondrán con E_v.

$$ F_v = C_a\,\gamma_r\,W_i \tag{6.15} $$

Además se diseñarán para resistir una fuerza vertical hacia arriba no inferior a:

$$ F_{vup} = -\,C_a\,W_i \tag{6.16} $$

## 6.4. Deformaciones

Las deformaciones (θ_{sk}) se determinan a partir de los desplazamientos últimos de la construcción (d_u), obtenidos de los desplazamientos para las acciones sísmicas de diseño (d_e), multiplicados por el factor de amplificación de deformaciones C_d y divididos por el factor de riesgo (γ_r). Los desplazamientos de diseño (d_e) provienen del análisis estructural con los espectros elásticos reducidos por el factor de reducción R determinado según el capítulo 5.

$$ d_u = C_d\,d_e / \gamma_r \tag{6.17} $$

> **Comentario C 6.4.** Deformaciones. Debido a las características de cada uno de los métodos de evaluación de la acción sísmica se plantea el procedimiento de verificación de las deformaciones en cada uno de los métodos.

### 6.4.1. Determinación de la distorsión horizontal de piso

La distorsión horizontal de piso θ_{sk} provocada por la excitación sísmica se define como:

$$ \theta_{sk} = (d_{ubk} - d_{ubk-1})/h_{sk} = \Delta_{sk}/h_{sk} \tag{6.18} $$

La distorsión se evaluará considerando el desplazamiento del borde más desfavorable de la construcción. Para el cálculo de las deformaciones se permitirá utilizar el periodo de la construcción sin considerar el límite que impone la expresión [6.7].

### 6.4.2. Control de deformaciones

La distorsión horizontal de piso máxima calculada según 6.4.1. no excederá los valores límites indicados en la Tabla 6.4 de acuerdo al grupo de construcción a que pertenece la estructura y de las condiciones siguientes:

Condición D: existen elementos no estructurales que pueden ser dañados por las deformaciones impuestas por la estructura.

Condición ND: cuando los elementos no estructurales están vinculados a la estructura de forma que no sufran daños por las deformaciones de ésta.

**Tabla 6.4. Valores límite de la distorsión horizontal de piso θ_{sk}**

| Condición | Grupo A_o o A | Grupo B |
|---|---|---|
| D | 0,01 | 0,015 |
| ND | 0,015 | 0,025 |

La verificación de la distorsión horizontal de piso no será exigible en estructuras del grupo C.

## 6.5. Partes de la construcción y componentes no estructurales

El análisis de estabilidad, resistencia, anclajes y conexiones de los componentes considerados como partes de la construcción o no estructurales se efectuará de acuerdo con lo indicado en el Capítulo 10.

## 6.6. Influencia de rotaciones de masas alrededor de ejes horizontales

Cuando las masas tengan inercia rotacional significativa y se produzcan en ellas rotaciones alrededor de ejes horizontales como consecuencia de las deformaciones de la estructura, se debe considerar la influencia de los grados de libertad rotacionales. Es el caso de estructuras “tipo péndulo invertido”, en las que la masa está concentrada en el extremo de un soporte y puede tener dimensiones considerables. Por ejemplo: tanques hongo, torres antena con equipos pesados en la cima, tanques sobre un soporte único.

> **Comentario C 6.6.** Influencia de rotaciones de masas alrededor de ejes horizontales. En estas estructuras la traslación está acompañada por un giro importante del extremo del soporte y si la masa tiene una inercia rotacional importante, como es frecuente en los casos mencionados en 6.6., la acción sobre la construcción aumenta significativamente.

### 6.6.1. Casos de consideración obligatoria

Es obligatorio considerar dicha influencia si, aplicando las fuerzas estáticas definidas en 6.1, se cumple que:

$$ \Sigma_{i=1}^{n}\, I_{mi}\,\theta_i^2 > 0{,}1\, \Sigma_{i=1}^{n}\, W_i\,\delta_{si}^2 / g \tag{6.19} $$

> **Comentario C 6.6.1.** Casos de consideración obligatoria. La expresión [6.19] pone un límite en función de comparar la energía asociada a las rotaciones con la energía asociada a las traslaciones cuando se aplican a las masas las fuerzas estáticas equivalentes (sin incluir el efecto adicional de las cuplas sobre las masas).

### 6.6.2. Evaluación estática de la influencia rotacional

Si el sistema tiene hasta dos masas se puede realizar un análisis estático. Para tomar en cuenta la influencia de la rotación se aplicará una cupla de eje horizontal en cada masa con el mismo sentido que el giro de la masa, determinada por la siguiente expresión:

$$ M_{ci} = 1{,}5\,F_i\,r_i^2\,\theta_i / \delta_{si} \tag{6.20} $$

En todo otro caso se debe realizar un análisis dinámico, en cuyo modelo se incluirán los grados de libertad rotacionales que correspondan.

> **Comentario C 6.6.2.** Evaluación estática de la influencia rotacional. La expresión [6.20] proporciona un método simplificado para tomar en cuenta la influencia de la rotación. Si el sistema tiene más de dos masas no hay modo de simplificar el análisis y el análisis dinámico es inevitable.
>
> El método simplificado propuesto es iterativo, es decir que sólo pueden calcularse las translaciones y rotaciones a partir de las fuerzas y luego calcular los momentos. Conocidos éstos se repetiría el ciclo. Sin embargo y dadas las simplificaciones del método es suficiente calcular los momentos en el primer ciclo y aplicarlos a la verificación de la seguridad estructural.

## 6.7. Limitaciones de aplicación del método estático

La aplicación del método estático se limita en función de la altura de la construcción y las condiciones de regularidad en planta y altura de acuerdo a lo especificado en 2.7.2.
