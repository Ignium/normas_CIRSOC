# 13. Modelos de bielas

> **Atención: edición 2005.** Estos ejemplos aplican el CIRSOC 201-**2005** (basado en ACI 318-02), reemplazado por el CIRSOC 201-25. Los números de artículo citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplos de Aplicación del CIRSOC 201-2005 (agosto 2005), páginas 207–238.*

### 13.1. Generalidades

Los modelos de bielas fueron utilizados desde los comienzos de la Teoría del Hormigón Armado (Ritter – Mörsch) para el estudio del corte y de la torsión. Si bien su uso podría generalizarse a cualquier sector de una estructura de hormigón armado, el Apéndice A del CIRSOC 201-2005 los indica especialmente para el análisis de los sectores de una estructura en los que no se verifique la hipótesis de mantenimiento de las secciones planas. Estos sectores reciben el nombre de Regiones “D”. Históricamente las actualmente denominadas Regiones “D” (vigas de gran altura, ménsulas cortas, nudos de pórticos, etc.) eran abordadas a través de expresiones empíricas que tenían como principal desventaja el estar desarrolladas para geometrías y cargas muy específicas por lo que no podía generalizarse su uso.

### 13.2. Pasos propuestos en el Apéndice A del CIRSOC 201-2005

#### 13.2.1. Definir y aislar cada una de las Regiones “D”

El primer paso de este método de análisis consiste en la identificación de aquellas zonas de la estructura en las que no pueda suponerse válido el mantenimiento de las secciones planas y por lo tanto no sean de aplicación las expresiones de dimensionamiento que da el cuerpo principal del Reglamento. A estas zonas la bibliografía internacional las denomina Regiones “D” (por “disturbed”, perturbadas) en contraposición con las zonas restantes a las que las denomina Regiones “B” (por Bernoulli[^1]).

Las perturbaciones que dan lugar a la aparición de regiones “D” pueden tener básicamente dos orígenes: discontinuidades en la función carga (p.e. cargas concentradas provenientes de reacciones o anclajes de pretensado) y discontinuidades geométricas (p.e. nudos de pórticos o pasajes de tuberías por el alma de vigas).

Identificados los motivos que generan la aparición de regiones “D” (discontinuidades de cargas o de geometría) restaría cuantificar la extensión de dichas zonas. Schlaich [Referencia (3)] propone determinar dicha extensión por aplicación del principio de Saint Venant con ciertos procedimientos de superposición sobre los que no nos extenderemos. El resultado práctico de dicha aplicación a estructuras de barras conduce a que las regiones “D” se extiendan una longitud aproximadamente igual a la mayor dimensión de la sección transversal de la pieza medida a partir de la discontinuidad. En la Figura 13.2.1 se ven algunas aplicaciones de este criterio práctico a piezas con diferentes secciones transversales, condiciones de carga y relaciones altura–luz.

Los textos clásicos de hormigón armado suelen decir que una viga simplemente apoyada de un tramo se considera como “de gran altura” cuando su luz es menor que dos veces su altura total. Esta caracterización se hace a través de una cualidad geométrica sin tener en consideración el tipo de cargas actuantes. Como puede apreciarse en la Figura 13.2.1 la consideración anterior es válida para carga uniforme pero no lo es para una carga puntual.  
El término “viga de gran altura” o “ménsula corta” debe indicar entonces que se está tratando con un elemento en el que no puede suponerse que las secciones se mantienen planas y que, por lo tanto, requiere de un tratamiento especial.

**Figura 13.2.1**

![](figuras/fig-p208-1.jpg)

*Descripción de la figura:* extensión de las regiones «D» (rayadas) y «B» en distintas piezas. Cada región «D» se extiende, a partir de la discontinuidad, una longitud igual a la mayor dimensión de la sección transversal.

Sección transversal rectangular:

- Viga con carga uniforme, L = 4 h: D de longitud h en cada apoyo y B en el centro. Con L = 2 h, toda la viga es D.
- Viga con carga concentrada en el centro, L = 4 h: toda la viga es D.
- Pared o columna sobre dos apoyos con carga uniforme, h = 2L: D en la altura L inferior y B en la superior. Con carga concentrada, h = 3L: D en los extremos y B en el tramo central, cada uno de altura L.
- Cambio de altura de h_1 a h_2: D de longitud h_1 del lado de menor altura y h_2 del lado de mayor altura.
- Ménsula corta en una columna de lado h: D en la altura de la ménsula más h por encima y por debajo.
- Nudo de pórtico: D en el nudo más h_1 en el dintel y h_2 en la columna.
- Carga concentrada en una viga continua: D de longitud total 2h.
- Hueco en el alma: D en el hueco más h a cada lado.
- Unión de columna y zapata: D en la zapata más h (lado de la columna) por encima.

Sección transversal «T» (con ancho de placa mayor que la altura): con carga concentrada y L = 4 b, las zonas D miden b en cada apoyo y 2 b bajo la carga, donde b es el ancho de la placa; toda la viga es D.

No identificar que en una zona no se mantienen las secciones planas puede introducir no solamente errores en la cuantificación de las armaduras sino también en su ubicación.

#### 13.2.2. Determinar los esfuerzos resultantes que actúan sobre los bordes o fronteras de cada una de las Regiones “D”

Sobre una región “D” pueden actuar tres tipos de esfuerzos “externos”:

**a) Acciones exteriores propiamente dichas (por ejemplo cargas concentradas)**

Estas acciones son datos del problema.

**b) Reacciones exteriores**

Usualmente las reacciones se obtienen mediante un cálculo ordinario de la estructura prescindiendo de la existencia o no de las diferentes regiones.

**c) Esfuerzos provenientes de las regiones “B” linderas**

El cuerpo principal del Reglamento permite calcular la resistencia y la ubicación de las resultantes internas de estas regiones.

#### 13.2.3. Seleccionar el modelo de reticulado (bielas)

Este es indudablemente el paso más complicado del método y el que requiere de mayor conocimiento y entrenamiento.

##### 13.2.3.1. Requerimientos básicos

El trabajo con modelos de bielas es básicamente una aplicación del Teorema del Límite Inferior del Cálculo Plástico por lo que estos modelos deben verificar:

**a) Equilibrio**

Los modelos pueden ser isostáticos relativos (cadenas cinemáticas que son estables para el estado de cargas en estudio), isostáticos o hiperestáticos. Para facilitar su resolución, aún cuando la estructura sea hiperestática en su conjunto se tiende a la utilización de modelos isostáticos.

**b) Resistencia**

Una vez determinados los esfuerzos en los diferentes elementos los mismos son verificados para asegurar que se satisfaga la condición resistente en todos ellos.

**c) Compatibilidad**

El trazado del modelo debería seguir en lo posible el flujo de tensiones interno de la pieza de modo que no se requiera una redistribución interna de esfuerzos que supere a la ductilidad disponible o bien que genere un cuadro de fisuración inaceptable. Es un criterio aceptado que lo anterior se logra ubicando los puntales y tensores alineados en forma aproximada con las resultantes internas de los flujos de tensiones de tracción y compresión que surgen de un cálculo elástico. Este criterio debería aplicarse con mayor rigidez cuanto más solicitada se encuentre la región en estudio.

Los nodos se ubican en las zonas en que los esfuerzos internos experimentan cambios bruscos de dirección.

Dado que en muchos casos no se contará con un plexo de isostáticas correspondiente al problema en estudio, el CIRSOC 201-2005, artículos A.2.4 y A.2.5, indica algunas cuestiones de carácter general que tienden a garantizar en forma indirecta la compatibilidad:

- Los tensores pueden cruzar a los puntales
- Los puntales no pueden cruzarse entre sí aunque pueden encontrarse en los nodos.
- El ángulo entre el eje de cualquier puntal y el eje de cualquier tensor que concurran a un mismo nudo no debe ser nunca menor que 25º.

Como puede verse, las condiciones a) y b) se verifican en forma explícita y la condición c) se verificará sólo si el modelo ha sido adecuadamente adoptado lo cual no siempre resulta evidente.

##### 13.2.3.2. Los modelos y la falta de unicidad

Las figuras 13.2.3.2.1.a) a d) muestran una viga y tres posibles modelos representativos de su comportamiento. La pregunta evidente es: cual de ellos elegir?

**Figura 13.2.3.2.1**

![](figuras/fig-p210-1.jpg)

*Descripción de la figura:* viga de gran altura con carga uniforme superior y tres modelos de bielas posibles. a) Trayectorias de las tensiones principales. b) Modelo trapecial con puntal horizontal a media altura y tensor inferior. c) Modelo con tensores inclinados desde media altura de los bordes hasta un tensor inferior más corto. d) Modelo trapecial con el puntal horizontal cerca del borde superior y tensor inferior. Puntales en línea de trazos y tensores en línea llena.

Schlaich indica que dado que las estructuras reales tienden a resistir las acciones con el menor trabajo de deformación posible, entre varios modelos posibles habría que elegir el que produzca el menor trabajo interno de deformación.

Dado que los puntales de hormigón son muy rígidos aportan poco al trabajo interno por lo que, si los esfuerzos entre los diferentes tensores fueran del mismo orden podría decirse que el modelo más adecuado será el que presente menor longitud total de tensores. En caso contrario será el que presente el menor valor de la sumatoria aplicada a todos los tensores del producto de la fuerza en cada tensor por su longitud.

Teniendo en cuenta lo anterior, el modelo más adecuado resultará ser el d) aunque si la pieza estuviera fuertemente solicitada (o no estuviéramos seguros si lo está o no) convendría adoptar el b). En otras palabras, el modelo no es único y podrá variar con el nivel de solicitación y de un proyectista a otro. La única forma de llegar a un modelo único sería satisfaciendo enteramente las condiciones de compatibilidad para lo cual habría que introducir las ecuaciones constitutivas de los materiales y resolver enteramente un problema que es no lineal perdiéndose de esta manera la simplicidad del método.

La no unicidad en la solución crea una cierta sensación de fastidio en los proyectistas que, esperando una herramienta de cálculo directo, se encuentran con un amplio rango de posibilidades y libertades que no conducen a una única solución. Se trata de un proceso muy parecido al que enfrentan en el momento de proyectar una estructura al cual ya están acostumbrados y consideran natural.

Los esquemas de Figura 13.2.3.2.2.a) a 13.2.3.2.2.c) han sido analizados por Reineck en la Referencia (1) y corresponden al extremo de una viga que apoya a través de una nariz[^2].

**Figura 13.2.3.2.2**

![](figuras/fig-p211-1.jpg)

*Descripción de la figura:* tres modelos para el extremo de una viga que apoya a través de una nariz. Puntales en línea de trazos y tensores en línea llena.

- (a) Tensor horizontal AD desde el apoyo A; puntales AB, BD y DC; tensor vertical BC. B y C son los nudos superior e inferior del extremo de la viga.
- (b) El tensor horizontal del apoyo termina en un segundo tensor vertical, que llega al cordón inferior.
- (c) Un tensor inclinado va desde arriba del apoyo hasta el cordón inferior, sin tensor horizontal en la nariz.

**Figura 13.2.3.2.2.a):** El esquema corresponde a una viga ensayada por Cook y Mitchell (1988). Comparado con el esquema de Figura 13.2.3.2.2.b, presenta una distribución más sencilla de armaduras en las proximidades de la nariz. Dado que los resultados experimentales muestran cerca de la rotura una fisura que, partiendo del vértice de encuentro entre la nariz y el cuerpo de la viga, se extiende diagonalmente cortando el puntal “BD”, el modelo no parece del todo consistente con la configuración de rotura.  
**Figura 13.2.3.2.2.b):** Supera la observación hecha al modelo anterior pero controla deficientemente la apertura de la fisura que conduce a la rotura al no presentar armaduras normales a dicha fisura.  
**Figura 13.2.3.2.2.c):** Supera las dos observaciones hechas a los modelos anteriores pero no es capaz de resistir adecuadamente fuerzas horizontales aplicadas en el apoyo.

**Figura 13.2.3.2.3**

![](figuras/fig-p211-2.jpg)

*Descripción de la figura:* dos modelos para una ménsula corta cargada inferiormente. a) Un tensor vertical sube la carga hasta el borde superior de la ménsula, donde un tensor horizontal la lleva a la columna. b) Un tensor diagonal va directamente desde la carga hasta el nudo superior de la columna.

Una razón que puede hacer preferible un modelo respecto a otro es la facilidad de armado. En la Figura 13.2.3.2.3 se muestran dos modelos “posibles” para una ménsula corta cargada inferiormente. Como puede apreciarse, el modelo a) puede armarse utilizando armaduras ortogonales horizontales y verticales mientras que el modelo b) requerirá el uso de una importante armadura diagonal.

Desde el punto de vista del consumo de armadura resultará más interesante el esquema b) mientras que si se le da prioridad a la facilidad de armado seguramente se optará por el esquema a).  
En términos generales los modelos de bielas conducen a mayores armaduras que las fórmulas empíricas desarrolladas a partir de resultados de ensayos. Esto se debe a que los modelos de bielas desprecian enteramente la resistencia a tracción del hormigón y consideran, en general, una capacidad de redistribución interna menor que la que realmente presentan los elementos.

##### 13.2.3.3. Modelos isostáticos y modelos hiperestáticos

Como ya se mencionó, los modelos de bielas pueden ser isostáticos relativos (ver modelos de Figuras 13.2.3.2.1.b) y d) y 13.2.3.2.2.c)), isostáticos o hiperestáticos. Si bien en general se obvian los modelos hiperestáticos por la dificultad existente en asignar rigideces a los diferentes elementos existen algunos casos en que en la bibliografía se proponen soluciones aproximadas a modelos estáticamente indeterminados.

En la bibliografía se encuentran modelos de bielas isostáticos correspondientes a estructuras hiperestáticas. Este es el caso de la viga de la Figura 13.2.3.3.1 cuyo modelo ha sido extraído de la Referencia (2).

**Figura 13.2.3.3.1**

![](figuras/fig-p212-1.jpg)

*Descripción de la figura:* modelo de bielas isostático de una viga de gran altura de dos tramos de luz ℓ, con altura h = ℓ y carga uniforme w.

- Reacciones: 0,4wℓ en cada apoyo exterior y 0,6wℓ + 0,6wℓ en el apoyo central.
- Tensor inferior de cada tramo: 0,16wℓ, a 0,05 ℓ del borde inferior.
- Tensor superior sobre el apoyo central: 0,20wℓ, a 0,35 ℓ por encima del tensor inferior.
- Puntales horizontales de los tramos: a 0,5 ℓ por encima del tensor inferior.
- La carga de cada tramo se reparte en partes de 0,4 ℓ, 0,2 ℓ y 0,4 ℓ; 0,4 ℓ corresponde al apoyo exterior.

##### 13.2.3.4. Modelos en la bibliografía

En la bibliografía, en particular en las Referencias (2) y (3), pueden encontrarse numerosas propuestas para modelos de bielas que ayudan en la resolución de los casos más frecuentes en la práctica. En la Figura 13.2.3.4.1 se muestran dos de ellos.

**Figura 13.2.3.4.1**

![](figuras/fig-p212-2.jpg)

*Descripción de la figura:* pared de altura h = 3L y luz L, con carga concentrada P arriba y dos apoyos abajo. Las zonas D son los extremos, de altura L, y la B el tramo central.

- Zona D superior (carga P concentrada, presión p = P/L del lado opuesto): tan θ = 2; T = P / (2 tan θ) = P/4.
- Zona D inferior (presión p = P/L arriba, dos apoyos abajo): tan θ = 2,5; T = P / (2 tan θ) = P/5.

**Figura 13.2.3.4.2**

![](figuras/fig-p213-1.jpg)

*Descripción de la figura:* viga de altura h y luz L simplemente apoyada, con carga uniforme superior p. Modelo trapecial con puntal horizontal C, puntales inclinados C_1 y tensor T; z es la distancia entre C y T, y θ el ángulo entre C_1 y T. El gráfico da las solicitaciones y la geometría en función de h / L.

Valores aproximados, leídos del gráfico:

| h / L | z / L | C_1 / (pL) | θ | T / (pL) ó C / (pL) |
|---|---|---|---|---|
| 0,5 | 0,33 | 0,61 | 55° | 0,38 |
| 0,6 | 0,40 | 0,57 | 60° | 0,32 |
| 0,7 | 0,46 | 0,55 | 64° | 0,27 |
| 0,8 | 0,51 | 0,54 | 66° | 0,24 |
| 0,9 | 0,54 | 0,53 | 68° | 0,21 |
| 1,0 | 0,57 | 0,53 | 68° | 0,20 |
| 1,1 | 0,58 | 0,53 | 68° | 0,20 |
| 1,2 a 1,6 | 0,59 | 0,53 | 68° | 0,20 |

La Figura 13.2.3.4.2 muestra la solución de una viga simplemente apoyada con carga uniforme superior.

**Figura 13.2.3.4.3**

![](figuras/fig-p213-2.jpg)

*Descripción de la figura:* el mismo modelo trapecial con la carga aplicada en el borde inferior, suspendida mediante tensores verticales hasta los nudos superiores.

Si se tuviera una viga de un tramo con carga uniforme inferior, las solicitaciones en las barras principales del modelo pueden obtenerse utilizando el gráfico anterior pero la carga inferior debe ser suspendida a través de una armadura de alma tal como se indica en la Figura 13.2.3.4.3.

#### 13.2.4. Dimensionamiento y verificación de elementos pertenecientes a modelos de bielas

##### 13.2.4.1. Formato general

En este punto se desarrollan los criterios propuestos por el CIRSOC 201-2005 para el dimensionamiento y verificación de modelos ya definidos.

En términos generales, y siguiendo el formato utilizado en el resto del CIRSOC 201-2005 se tendrá que verificar que (artículo A.2.6):

F_u ≤ φ · F_n  
donde  
F_u = Solicitación en un puntal, tensor o cara de una zona nodal calculada para cargas mayoradas  
F_n = Resistencia nominal de un puntal, tensor o cara de una zona nodal  
φ = Coeficiente de reducción de resistencia = 0,75

##### 13.2.4.2. Resistencia de las zonas nodales “F_{nn}”

El análisis de las zonas nodales ha ido evolucionando con el correr de los años desde las denominadas “zonas nodales hidrostáticas” hasta las llamadas “zonas nodales extendidas” conceptos sobre los que volveremos más adelante.

En general se tendrá (artículos A.5.1 y A.5.2):

F_{nn} = f_{ce} · A_{nz}

donde  
f_{ce} = Resistencia efectiva del hormigón en la zona nodal = β_n · 0,85 · f'c

β_n = 1,0 en zonas nodales limitadas por puntales, áreas de apoyo o ambas  
β_n = 0,8 en zonas nodales que anclan un tensor  
β_n = 0,6 en zonas nodales que anclan dos o más tensores

A_{nz} = según corresponda:

En modelos de bielas bidimensionales debe ser el menor de:  
a) el área de la cara de la zona nodal sobre la cual actúa F_u, considerada perpendicularmente a la recta de acción de F_u ó  
b) el área de una sección que atraviesa la zona nodal, considerada perpendicularmente a la recta de acción del esfuerzo resultante que actúa sobre la sección  
En modelos de bielas tridimensionales (p.e. cabezales de pilotes) el área de cada una de las caras de una zona nodal debe ser mayor o igual que la indicada para modelos bidimensionales y las geometrías de cada una de dichas caras deben ser similares a las geometrías de las proyecciones de los extremos de los puntales sobre las correspondientes caras de las zonas nodales.

##### 13.2.4.3. Resistencia de los puntales de hormigón “F_{ns}”

**Figura 13.2.4.3.1**

![](figuras/fig-p214-1.jpg)

*Descripción de la figura:* formas de los puntales. (a) Prisma: ancho constante, tensión f_c en ambos extremos. (b) Botella: el ancho aumenta entre los extremos. (c) Abanico: el ancho crece de un extremo a otro, con f_{c1} < f_c en el extremo ancho.

La siguiente expresión debe evaluarse en ambos extremos de un puntal y considerarse el menor valor obtenido (artículo A.3.1, A.3.5 y CA.3.5):

F_{ns} = A_{cs} · f_{ce} + A'_s · f'_s

donde  
A_{cs} = Sección transversal en el extremo en estudio

f_{ce} = Mínimo valor entre la resistencia efectiva a compresión del puntal y la resistencia efectiva de la zona nodal a la que concurre el extremo en estudio.  
A'_s = Armadura de compresión que puede disponerse si resulta necesario aumentar la resistencia de un puntal. No es imprescindible su presencia. De existir debe ser paralela al eje del puntal y debe estar encerrada por estribos o zunchos que verifiquen los requerimientos exigidos para columnas.  
f'_s = Para armaduras con f_y ≤ 420 MPa se puede adoptar igual a f_y.

La resistencia efectiva a la compresión de un puntal se evalúa como (artículo A3.2):

f_{ce} = β_s · 0,85 · f'_c

donde  
β_s = 1,00 Cuando a lo largo del puntal la sección transversal del mismo no varía. Esto se da en los campos de compresiones con forma de prisma (Figura 13.2.4.3.1.a) característicos de las columnas y de los bloques de compresión que se utilizan en el equilibrio de la flexión en vigas. También se presenta en flujos en forma de abanico como el indicado en la Figura 13.2.4.3.1.c) donde la tensión es variable pero no se presentan tensiones transversales.  
β_s = 0,75 En puntales con forma de botella (Figura 13.2.4.3.1.b)) que presenten armadura suficiente como para tomar las tracciones originadas en la expansión lateral del flujo de tensiones. Estas armaduras limitan la abertura de las fisuras aumentando la resistencia respecto a un elemento sin armadura o con armadura insuficiente.  
β_s = 0,60 En puntales con forma de botella (Figura 13.2.4.3.1.b)) que NO presenten armadura suficiente como para tomar las tracciones originadas en la expansión lateral del flujo de tensiones.  
β_s = 0,40 En puntales que se encuentren en elementos traccionados o en alas traccionadas de elementos tales como vigas cajón. El bajo valor de β_s tiene en consideración que los puntales comprimidos estarán atravesados por fisuras de tracción.  
β_s = 0,60 En el resto de los casos. Se hace referencia aquí a situaciones como las indicadas en la Figura 13.2.4.3.2.b) donde se muestra un puntal, que a diferencia del mostrado en la Figura 13.2.4.3.2.a), está cortado por una fisura oblicua a su eje.

**Figura 13.2.4.3.2**

![](figuras/fig-p215-1.jpg)

*Descripción de la figura:* viga fisurada con una carga concentrada en el centro. (a) Los puntales (punteados) quedan entre fisuras, paralelos a ellas. (b) El puntal está cortado por una fisura oblicua a su eje.

**Figura 13.2.4.3.3**

![](figuras/fig-p216-1.jpg)

*Descripción de la figura:* puntal con forma de botella. A la izquierda, fisuras paralelas al eje del puntal. A la derecha, modelo del flujo de tensiones, con apertura 2 (longitudinal) : 1 (transversal) y tensores transversales cerca de los extremos.

Como ya se ha dicho, para poder utilizar β_s = 0,75 en los puntales con forma de botella es necesario que los mismos cuenten con una armadura transversal adecuadamente anclada capaz de resistir esfuerzos transversales de tracción a través de las fisuras longitudinales que se originan en este tipo de puntales. Esa armadura puede calcularse suponiendo que el flujo de tensiones tiene un aspecto como el indicado en la Figura 13.2.4.3.3 (apertura 2 longitudinal: 1 transversal) o bien utilizando la siguiente expresión válida para hormigones de f'_c ≤ 42 MPa (artículo A.3.3.1):

$$ \sum \frac{A_{si}}{b_s \cdot s_i} \cdot \operatorname{sen} \alpha_i \geq 0{,}003 $$

**Figura 13.2.4.3.4**

![](figuras/fig-p216-3.jpg)

*Descripción de la figura:* malla ortogonal de armaduras que cruza un puntal. Las barras verticales, de área A_{s1} y separación s_1, forman un ángulo α_1 con el eje del puntal; las horizontales, de área A_{s2} y separación s_2, un ángulo α_2.

Esta expresión está desarrollada para armaduras que forman un ángulo α_i con el eje del puntal (Figura 13.2.4.3.4). En ella “A_{si}” representa el área de una barra de una capa que corre en dirección “i” multiplicada por el número de capas (por ejemplo 2 si hay una en cada cara), “s_i” es la separación entre barras que corren en la dirección “i” y “b_s” es el espesor de la sección de hormigón.

En vigas de gran altura se recomienda disponer este tipo de armaduras en ambas caras de la viga y en direcciones ortogonales. En ménsulas cortas con relaciones luz de corte/altura menores que uno las armaduras suelen estar constituidas por estribos horizontales. Si existieran armaduras en una única dirección se debe verificar α ≥ 40º (artículo A.3.3.2).

##### 13.2.4.4. Resistencia de los tensores “F_{nt}”

El CIRSOC 201-2005, artículo A.4.1, indica que la resistencia nominal de un tensor se determina con la siguiente expresión:

F_{nt} = A_{ts} · f_y + A_{tp} · (f_{se} + ∆f_p)

donde  
A_{ts} = Área de la armadura no tesa  
f_y = Tensión de fluencia especificada de la armadura no tesa  
A_{tp} = Área de la armadura tesa  
f_{se} = Tensión efectiva en la armadura tesa luego de producidas las pérdidas  
∆f_p = 420 MPa para armadura adherente y 70 MPa para armadura no adherente (f_{se} + ∆f_p) ≤ f_{py}  
f_{py} = Tensión de fluencia especificada de la armadura tesa

### 13.3. Nodos y zonas nodales

#### 13.3.1. Generalidades

Los nodos son puntos de intersección de los ejes de los puntales y tensores que componen un modelo de bielas y las zonas nodales son regiones de hormigón situadas alrededor de los nodos donde se produce la conexión física entre los miembros del modelo. En un nodo plano, para que pueda existir equilibrio es necesario que al mismo concurran al menos tres fuerzas que pueden provenir tanto de miembros del modelo como de reacciones.

**Figura 13.3.1.1**

![](figuras/fig-p217-1.jpg)

*Descripción de la figura:* trayectorias de tensiones de una viga de gran altura con su modelo de bielas superpuesto. El nudo A, en el apoyo, es de tipo CCT; el nudo B, en el extremo del puntal horizontal, es de tipo CCC.

**Figura 13.3.1.2**

![](figuras/fig-p217-2.jpg)

*Descripción de la figura:* nudos planos con tres barras: (a) CCC, tres barras comprimidas; (b) CCT, dos comprimidas y una traccionada; (c) CTT, una comprimida y dos traccionadas; (d) TTT, tres traccionadas.

Los nudos de un modelo pueden representar cambios muy fuertes en la dirección de las isostáticas (nudo singular o concentrado) o cambios más suaves (nudos distribuidos o continuos). Los nudos “A “ y “B” de la Figura 13.3.1.1 muestran dos ejemplos de lo dicho.

Los nodos se clasifican de acuerdo al tipo de fuerzas que concurren a los mismos. Se indica con “C” a las barras comprimidas que llegan a un nodo y con “T” a las traccionadas. De esta forma los nodos planos pueden denominarse como CCC, CCT, CTT y TTT de acuerdo al esfuerzo que presenten las barras concurrentes. Ejemplos de estos nudos pueden verse en la Figura 13.3.1.2.

#### 13.3.2. Tipos de zonas nodales

##### 13.3.2.1. Zonas nodales hidrostáticas

Si bien en la actualidad se trabaja casi exclusivamente con las denominadas “zonas nodales extendidas”, en la bibliografía menos reciente suelen encontrarse referencias a las denominadas “zonas nodales hidrostáticas”. Estas últimas reciben este nombre porque la longitud de sus caras se determina de modo que todas ellas estén sometidas a igual tensión normal. Las caras de una zona nodal hidrostática son normales a los ejes miembros concurrentes y por lo tanto no están sometidas a esfuerzos tangenciales. De esta forma la representación del estado plano de tensiones a que están sometidas se reduce a un punto en el círculo de Mohr y de allí su denominación de “hidrostáticas” (aunque la condición no se verifique para tensiones normales al plano). Para extender su uso a nodos a los que concurren barras traccionadas, éstas se suponen ancladas más allá del nodo a través de anclajes rectos, ganchos, etc, transformados en una “placa hipotética” que apoya directamente sobre una cara del nodo produciendo compresiones sobre la misma.

El requerimiento de contar con igual presión en todas las caras muchas veces complica operativamente el uso de este tipo de nodos.

##### 13.3.2.2. Zonas nodales extendidas

Tal como se muestra en la Figura 13.3.2.2.1, una zona nodal extendida es la porción de un elemento limitada por la intersección del ancho efectivo de un puntal (w_s) con el ancho efectivo de un tensor (w_t).

En estas zonas, el esfuerzo de cada tensor se debe anclar a partir de la sección crítica definida como la sección normal al tensor que pasa por el punto en el que el baricentro de la armadura del tensor abandona la zona nodal extendida e ingresa al tramo.

**Figura 13.3.2.2.1**

![](figuras/fig-p218-1.jpg)

*Descripción de la figura:* zona nodal extendida en un apoyo de longitud ℓ_b. El tensor T tiene ancho efectivo w_t y el puntal C, inclinado un ángulo θ, ancho efectivo w_s = w_t · cos θ + ℓ_b · sen θ. La «sección crítica para el anclaje del tensor» es la normal al tensor donde su baricentro sale de la zona nodal extendida.

Estas zonas pueden estar incluyendo o no un nudo hidrostático.

##### 13.3.2.3. Zonas nodales a las que concurren más de tres fuerzas

En la Figura 13.3.2.3.1 se muestra un modelo de bielas en el que se presentan dos nudos, los ubicados por debajo de las cargas concentradas, a los que concurren más de tres fuerzas. En estos casos es usual proceder a resolver dos de las fuerzas en su resultante creando un subnodo a ese efecto. La Figura 13.3.2.3.1.c) muestra un ejemplo de este tipo de solución.

**Figura 13.3.2.3.1**

![](figuras/fig-p219-1.jpg)

*Descripción de la figura:* (a) modelo de una viga con dos cargas concentradas y tensores verticales en el alma. (b) El mismo modelo con las zonas nodales y los anchos de los puntales. (c) Detalle del nudo bajo la carga, dividido en Subzona Nodal A y Subzona Nodal B, unidas por la resultante de los dos puntales.

**BIBILIOGRAFÍA**

(1) Reineck, Karl-Heinz (Editor), “Examples for the Design of Structural Concrete with Strut-and-Tie Models”, SP-208, American Concrete Institute, 2002  
(2) Practical Design of Structural Concrete - fib - September 1999  
(3) Schlaich, Jörg; Schäfer, Kurt; Jennewein, Mattias, “Toward a Consistent Design of Structural Concrete”, PCI Journal, V.32, N.º 3, May-June, 1987, pp. 74-150

## Modelos de bielas – ejemplos

#### Ejemplo 13.I

**Enunciado:** Calcular y adoptar las armaduras de la siguiente viga y verificar su aptitud general para resistir las cargas indicadas.

![](figuras/fig-p221-1.jpg)

*Descripción de la figura:* viga de 1,20 m de altura y 0,35 m de espesor. Apoyos de 0,40 m de ancho y 3,70 m de luz libre entre ellos. Dos cargas V_u = 952 kN, simétricas, separadas 1,30 m entre sí.

**Materiales:**

- Hormigón: H–30 (f'_c = 30 MPa)
- Acero: ADN 420 (f_y = 420 MPa)

**Cargas:**

- Peso propio: Su efecto se ha incluido en el valor de la parte permanente de las cargas concentradas.
- V_D = 476 kN; V_L = 238 kN
- Placas de apoyo: 0,40 m × 0,35 m (espesor de la viga)

**Resolución:**

**a) Identificación de las zonas “B” y “D”**

![](figuras/fig-p221-2.jpg)

*Descripción de la figura:* zonas «D» de la viga, de longitud h = altura de la viga: las perturbadas por las reacciones (h desde el eje de cada apoyo), por la carga «A» (h a cada lado) y por la carga «B» (h a cada lado). Superpuestas cubren toda la viga.

Si se acepta como criterio general que las zonas afectadas por las discontinuidades geométricas o de cargas tienen una extensión igual a la mayor dimensión de la sección transversal, las figuras anteriores representarían las zonas perturbadas por las cargas exteriores aplicadas y por las reacciones. Como puede observarse, al superponer las tres figuras se llega a la conclusión de que toda la viga se encuentra perturbada por lo que la hipótesis de mantenimiento de secciones planas no es aplicable en ninguna de sus secciones.

**b) Cálculo de las fuerzas actuantes en las fronteras de las zonas “D”**

Dado que toda la viga es una gran zona “D”, las fuerzas en las fronteras serán las acciones exteriores y las reacciones:

R = V_u = 1,2 · V_D + 1,6 · V_L = 1,2 · 476 kN + 1,6 · 238 kN = 952 kN

**c) Elección del modelo de bielas**

Las Figuras (a), (b) y (c) representan tres posibles modelos de bielas a aplicar en la resolución del problema.

![](figuras/fig-p222-1.jpg)

*Descripción de la figura:* tres modelos posibles. (a) Trapecio: puntales directos de cada carga a su apoyo y un tensor inferior. (b) Con un tensor vertical en cada zona de corte: la carga baja por un puntal, sube por el tensor y baja por otro puntal al apoyo. (c) Combinación de los dos: parte de la carga va directamente al apoyo y parte pasa por el tensor vertical.

El modelo (a) no presenta armaduras verticales de alma por lo que esta solución controlará la fisuración diagonal sólo a través de la cuantía mínima de armadura de alma que no resultará proporcional a los esfuerzos que en ella se desarrollen. Por otra parte, la armadura inferior será constante entre apoyos y será necesario anclar en los nodos extremos el 100% de la carga máxima del tensor inferior.

El modelo (b) requiere armadura de alma. Esta armadura será la necesaria para resistir una carga igual a cada una de las cargas exteriores independientemente de cual sea la distancia de dichas cargas a los apoyos. La fuerza en las armaduras inferiores es variable y la fuerza que es necesario anclar en los apoyos es menor a la fuerza máxima que se produce en el tensor central.

El modelo (c) es el propuesto en “Practical Design of Concrete Structures” publicado en Septiembre de 1999 por la FIB. Se trata de un modelo empírico que permite una transición gradual entre vigas de esbeltez normal y vigas de gran altura por lo que la armadura de alma disminuye cuando disminuye la relación entre la distancia de las cargas al apoyo y la altura de la viga. Se trata de un modelo más afinado pero más complejo de resolver.

Para este ejemplo adoptaremos el modelo (b).

**d) Geometría general y esfuerzos en los puntales y tensores**

En la siguiente figura se han indicado la numeración de nodos y barras que se utilizan en la resolución de este ejemplo y las dimensiones generales del modelo. En la elección de las dimensiones del modelo se han tenido en cuenta los anchos asignados a los puntales y a los tensores. Se trata de un proceso que requiere tanteos por lo que no es conveniente iniciar el cálculo con anchos muy pequeños. El utilizar anchos algo mayores a los necesarios conduce a armaduras un poco mayores que las estrictamente necesarias pues los “brazos internos” disminuyen.

En base a una estimación aproximada de esfuerzos se fijan los anchos del Puntal 2 (0,25 m) y del Tensor 7 (0,20 m). Los nodos 2 y 3 se ubican a media distancia horizontal entre los nodos 1 y 4.

![](figuras/fig-p223-1.jpg)

*Descripción de la figura:* modelo adoptado, simétrico. Cargas V_u = 952 kN y reacciones R = 952 kN.

| Nodo | Ubicación |
|---|---|
| 1 | Apoyo |
| 2 | Extremo superior del tensor vertical |
| 3 | Extremo inferior del tensor vertical |
| 4 | Bajo la carga |

| Barra | Tipo | Entre los nodos |
|---|---|---|
| 1 | Puntal | 2 y 4 |
| 2 | Puntal | 4 y su simétrico |
| 3 | Puntal | 1 y 2 |
| 4 | Puntal | 3 y 4 |
| 5 | Tensor | 2 y 3 |
| 6 | Tensor | 1 y 3 |
| 7 | Tensor | 3 y su simétrico |

- Distancias horizontales: 0,70 m entre los nodos 1 y 3, y 0,70 m entre los nodos 3 y 4.
- Distancias verticales: 0,125 m del borde superior al eje del Puntal 2; 0,975 m entre ejes de puntal y tensor; 0,10 m del eje del tensor al borde inferior.
- Los puntales 3 y 4 forman 54,32° con la horizontal.

Equilibrio de fuerzas verticales en Nodo 1: F_{u3} = R / sen 54,32º = 1171,95 kN  
Equilibrio de fuerzas horizontales en Nodo 1: F_{u6} = F_{u3} · cos 54,32º = 683,49 kN  
Equilibrio de fuerzas verticales en Nodo 2: F_{u5} = F_{u3} · sen 54,32º = R = 952,00 kN  
Equilibrio de fuerzas horizontales en Nodo 2: F_{u1} = F_{u3} · cos 54,32º = 683,49 kN  
Equilibrio de fuerzas verticales en Nodo 3: F_{u4} = F_{u5} / sen 54,32º = 1171,95 kN  
Equilibrio de fuerzas horizontales en Nodo 3: F_{u7} = F_{u6} + F_{u4} · cos 54,32º = 1366,97 kN  
Equilibrio de fuerzas horizontales en Nodo 4: F_{u2} = F_{u1} + F_{u4} · cos 54,32º = 1366,97 kN

Las fuerzas máximas (puntal 2 y tensor 7) pueden verificarse mediante la expresión:

F_{u máx} = M_{u máx} / z = 952,00 kN · 1,4 m / 0,975 m = 1366,97 kN

**e) Dimensiones de puntales, tensores y zonas nodales**

![](figuras/fig-p223-2.jpg)

*Descripción de la figura:* el modelo con los anchos de puntales y tensores y las zonas nodales en negro. La zona nodal bajo cada carga está dividida en dos subzonas.

La Figura anterior muestra el aspecto final que presentan las zonas nodales, tensores y puntales. Seguidamente se analizan los criterios utilizados para definir la geometría de cada uno de estos elementos. A primera vista se aprecia que la zona nodal 4 ha sido subdividida en dos subzonas para poder resolver el problema de la concurrencia de más de tres fuerzas a un nodo (artículo CA.2.3).

En los puntos siguientes se irán definiendo las dimensiones de las zonas nodales y de los puntales y, simultáneamente se irá verificando su resistencia. Se supondrá que se dispone una armadura en forma de malla ortogonal en ambas caras del elemento estructural de modo que los puntales cuyo flujo tenga forma de botella puedan alcanzar su máxima resistencia, es decir (artículo A.3.2):

f_{ce} = β_s · 0,85 · f'_c = 0,75 · 0,85 · 30 MPa = 19,125 MPa

En los puntales prismáticos se tendrá en cambio (artículo A.3.2):

f_{ce} = β_s · 0,85 · f'_c = 1,00 · 0,85 · 30 MPa = 25,50 MPa

En el modelo se presentan tres tipos de nodos asociados a las siguientes resistencias (artículo A.5.2):

**CCC:** f_{ce} = β_n · 0,85 · f'_c = 1,00 · 0,85 · 30 MPa = 25,50 MPa  
**CCT:** f_{ce} = β_n · 0,85 · f'_c = 0,80 · 0,85 · 30 MPa = 20,40 MPa  
**CTT:** f_{ce} = β_n · 0,85 · f'_c = 0,60 · 0,85 · 30 MPa = 15,30 MPa

En todos los casos debe verificarse: F_u ≤ φ · F_n (artículo A.2.6)

Para todos los elementos del reticulado, el factor de reducción de la resistencia será:  
φ = 0,75

**e.1) Zona nodal 1 y puntal 3**

θ = ángulo inclinación Puntal 3 = atan (0,975 m / 0,70 m)  
θ = 54,32º

![](figuras/fig-p224-1.jpg)

*Descripción de la figura:* zona nodal 1, en el apoyo de 0,40 m. Alto 0,20 m (Tensor 6). El Puntal 3, inclinado un ángulo θ, tiene un ancho de 0,4416 m. α es el ángulo de la hipotenusa de la zona nodal con la horizontal.

α = atan (0,20 m / 0,40 m) = 26,56º

hipot = (0,40^2 m^2 + 0,20^2 m^2)^{1/2} = 0,4472 m

Ancho Puntal 3 = hipot · cos(90° – θ – α) = 0,4416 m

**Para el Puntal 3:**

F_{ns} = f_{ce} · A_{cs}  
F_{ns} = 0,4416 m · 0,35 m · 19125 kPa = 2955,76 kN

F_{u3} = 1171,95 kN < φ F_{ns} = 2216,82 kN

**Para la zona nodal 1 (tipo CCT):**

- Por acción del puntal 3: Dado que las secciones transversales y el esfuerzo que se utilizan para la verificación son iguales y β_s < β_n al verificar el Puntal 3 automáticamente verifica la cara de la zona nodal.

- Por acción de R: F_u = 952 kN < φ · área placa apoyo · f_{ce} =

= 0,75 · 0,40 m · 0,35 m · 20400 kPa =  
= 2142,00 kN

- Por acción del tensor 6: F_{u6} = 683,49 kN < 0,75 · ancho viga · 0,2 m · f_{ce} =

= 1071 kN

**e.2) Zona nodal 2 y puntal 1**

Adoptando como datos las dimensiones de la hipotenusa (ancho Puntal 3) y del cateto menor (ancho máximo disponible Puntal 1) se obtiene, para el cateto mayor:

(0,4416^2 m^2 – 0,25^2 m^2)^{1/2} = 0,364 m

Dado que el Puntal 3 mantiene su ancho constante y ha sido verificado en su encuentro con la Zona Nodal 1 no requiere una nueva verificación. El Puntal 1 por su parte se verificará en su encuentro con la Subzona Nodal 4B por presentar allí su menor ancho.

![](figuras/fig-p225-1.jpg)

*Descripción de la figura:* zona nodal 2: cara superior de 0,3640 m (Tensor 5), cara vertical de 0,25 m (Puntal 1) e hipotenusa de 0,4416 m (Puntal 3).

**Zona nodal 2 (tipo CCT):**

Por acción del puntal 1: F_{u1} = 683,49 kN < φ · 0,25 m · ancho viga · f_{ce} =  
= 0,75 · 0,25 m · 0,35 m · 20400 kPa =  
= 1338,75 kN

Por acción del puntal 3: F_{u3} = 1171,95 kN < φ · 0,4416 m · ancho viga · f_{ce} =  
= 0,75 · 0,4416 m · 0,35 m · 20400 kPa =  
= 2364,77 kN

Por acción del tensor 5: F_{u5} = 952 kN < φ · 0,3640 m · ancho viga · f_{ce} =  
= 0,75 · 0,3640 m · 0,35 m · 20400 kPa =  
= 1949,22 kN

**e.3) Zona nodal 3 (tipo CTT):**

![](figuras/fig-p226-1.jpg)

*Descripción de la figura:* el nodo 3, con el Tensor 5, el Puntal 4 y los Tensores 6 y 7, equivale a un nodo con el Tensor 5, el Puntal 4 y un tensor ficticio «7 – 6».

Dado que sólo parte de la armadura del cordón inferior se anclará en esta zona nodal (aunque se continúe el 100% de la armadura hasta el apoyo y no se produzca un anclaje, la armadura sufrirá una variación importante de esfuerzo) y otra parte continuará hasta el apoyo (Zona Nodal 1), puede pensarse que en la Zona Nodal 3 sólo se efectúa una transferencia de esfuerzos entre tres elementos, el Puntal 4, el Tensor 5 y un tensor ficticio cuya fuerza es igual a la diferencia entre la de los tensores 7 y 6.  
Dado que se trata de una zona a la que concurren dos o más tensores, es la que presenta menor resistencia “f_{ce}”.

Despejaremos las dimensiones mínimas para esta zona nodal y, dado que es el elemento de menor resistencia del modelo, cualquier puntal que llegue a esta zona quedará automáticamente verificado si éste cumple con dichas dimensiones mínimas.

Cara enfrentada al puntal 4: F_{u4} / (φ · ancho viga · f_{ce}) =  
= 1171,95 kN / (0,75 · 0,35 m · 15300 kPa) = 0,29 m

Cara enfrentada al tensor 5: F_{u5} / (φ · ancho viga · f_{ce}) =  
= 952,00 kN / (0,75 · 0,35 m · 15300 kPa) = 0,24 m

Cara enfrentada al tensor 7-6: (F_{u7} – F_{u6}) / (φ · ancho viga · f_{ce}) =  
= (1366,97 – 683,49) kN / (0,75 · 0,35 m · 15300 kPa) =  
= 0,17 m

Ya se ha adoptado un ancho de 0,20 m para la cara enfrentada a los tensores 6 y 7. Se fija ahora un valor de 0,25 m para la cara enfrentada al Tensor 5 con lo que queda totalmente definida la geometría de esta zona nodal.

![](figuras/fig-p226-2.jpg)

*Descripción de la figura:* zona nodal 3: 0,20 m de alto (tensor 7 – 6) y 0,25 m de ancho (Tensor 5). La cara enfrentada al Puntal 4 mide 0,3202 m > 0,29 m: Verifica.

**e.4) Zona nodal 4 (tipo CCC):**

![](figuras/fig-p227-1.jpg)

*Descripción de la figura:* zona nodal 4, dividida en dos subzonas. Llegan los puntales 1 (ancho 0,1781 m), 2 (ancho 0,25 m) y 4 (ancho 0,3053 m). La resultante 1 + 4 va de una subzona a la otra.

| Subzona | Catetos o lados | Hipotenusa o lado mayor |
|---|---|---|
| Subzona Nodal 4A | 0,40 m (placa de apoyo) y 0,25 m (Puntal 2) | 0,4717 m |
| Subzona Nodal 4B | 0,1781 m (Puntal 1) y 0,3053 m (Puntal 4) | 0,4340 m (resultante 1 + 4) |

A esta zona nodal concurren más de tres esfuerzos por lo que se reemplazan dos de ellos, el 1 y el 4, por su resultante de modo de obtener un caso ordinario de tres esfuerzos concurrentes. Para resolver dos de los esfuerzos en uno se recurre al uso de subzonas nodales. Los puntales 1 y 4 concurren a la Subzona Nodal 4B de la cual parte un puntal resultante hacia la Subzona Nodal 4A. La Subzona 4B se ha planteado como hidrostática de modo que todas sus caras son normales a los ejes de los puntales concurrentes y sobre todas ellas actúa la misma tensión normal. La Subzona 4A tiene su geometría definida a partir de que son conocidos sus catetos (el mayor corresponde a la dimensión de la placa de apoyo y el menor tiene el ancho adoptado para el Puntal 2).

**e.4.1) Subzona nodal 4A**

Al adoptar el ancho del Puntal 2 y estar definidas las dimensiones de la placa a través de la que se aplica la carga concentrada exterior este nudo tiene sus dimensiones definidas. Por tratarse de un nudo al que concurren tres puntales su resistencia es mayor o igual que la correspondiente a la de cada uno de los puntales por lo que, verificando la resistencia de los puntales queda automáticamente verificada la resistencia del nudo siendo necesario verificar solamente la cara en la que se aplica la carga exterior.

Por acción de V_u: F_u = 952 kN < φ · área placa apoyo · f_{ce} =  
= 0,75 · 0,40 m · 0,35 m · 25500 kPa =  
= 2677,5 kN

La resultante de los puntales 1 y 4 vale:

F_{uh} = Componente horizontal = F_{u1} + F_{u4} · cos 54,32º = 683,49 kN + 1171,95 kN · cos 54,324º = 1366,98 kN

F_{uv} = Componente vertical = F_{u4} · sen 54,32º = 1171,95 kN · sen 54,324º = 952,00kN

Resultante 1–4 = (F_{uh}^2 + F_{uv}^2)^{1/2} = 1665,81 kN

θ_R = ángulo de la resultante = atan (F_{uv} / F_{uh}) = 34,854º

La hipotenusa de la Subzona Nodal 4A vale: hipot = (0,25^2 m^2 + 0,40^2 m^2)^{1/2} = 0,4717 m

El ancho del puntal resultante 1–4 se obtiene como:

Ancho puntal 1–4 = hipot · cos(90º – θ_R – α_A) = 0,434 m

siendo: α_A = atan (0,25 m / 0,40 m) = 32º

Se está ahora en condiciones de verificar los puntales 2 y 1–4:

F_{u2} = 1366,98 kN < φ · ancho puntal · ancho viga · f_{ce} =  
= 0,75 · 0,25 m · 0,35 m · 25500 kPa = 1673,44 kN

F_{u1-4} = 1665,81 kN < φ · ancho puntal · ancho viga · f_{ce} =  
= 0,75 · 0,434 m · 0,35 m · 19125 kPa = 2178,82 kN

**e.4.2) Subzona nodal 4B**

Dado que se ha definido “a priori” que se trata de una zona hidrostática se puede calcular el ancho correspondiente a los puntales 1 y 4 a partir de igualar las tensiones normales sobre el nudo:

σ_{1-4} = Tensión correspondiente al puntal 1–4 = F_{u1-4} / (ancho puntal · ancho viga) =  
= 1665,81 kN / (0,434 m · 0,35 m) =  
σ_{1-4} = 10966,49 kN/m^2

Ancho puntal 1 = F_{u1} / (σ_{1-4} · ancho viga) =  
= 683,49 kN / (σ_{1-4} · 0,35 m) = 0,178 m (\*)

Ancho puntal 4 = F_{u4} / (σ_{1-4} · ancho viga) =  
= 1171,95 kN / (σ_{1-4} · 0,35 m) = 0,305 m

(\*) Puede discutirse si este puntal tiene forma de “botella” por lo que su seguridad, si fuera prismático, sería aún mayor.

Como se trata de una zona nodal tipo “CCC”, al verificar la resistencia de los puntales la resistencia del nodo queda automáticamente verificada. Por otra parte, dado que los puntales presentan una tensión igual a la del puntal 1-4 y éste ya ha sido verificado, la verificación de estos puntales resulta innecesaria.

**f) Armaduras**

**f.1) Secciones necesarias para los tensores**

Las áreas necesarias de armadura se despejan de la expresión: F_u ≤ φ · F_{nt} = 0,75 · A_{ts} · f_y

| Elemento | F_u [kN] | A_{ts} necesaria [mm²] | (A_{ts} necesaria) [cm²] |
|---|---|---|---|
| Tensor 5 | 952,00 | 3022 | (30,22) |
| Tensor 6 | 683,49 | 2170 | (21,70) |
| Tensor 7 | 1366,97 | 4340 | (43,40) |

**f.2) Tensor 5**

Es posible pensar que el ancho de distribución de las armaduras correspondientes a este tipo de tensores (la barra 5 es muy similar a las barras representativas de los estribos en el reticulado de Ritter–Mörsch) sea igual a: z · cotg θ

En este caso se tiene: z = 0,975 m y θ = 54,32º por lo que el ancho anterior resulta igual a 0,70 m. La armadura necesaria resulta entonces igual a:

3022 mm^2 / 0,70 m = 4317 mm^2/m (43,17 cm^2/m)

Se utilizará un estribado en dos ramas con una separación que no deberá superar a (artículo 11.8.4):

mínimo (d / 5; 0,30 m) = mínimo (1,10 m / 5; 0,30 m) = 0,22 m

Se adopta un estribado: d_b16 c/ 0,09 m = 2 · 201 mm^2 / 0,09 m = 4467 mm^2/m  
(44,67 cm^2/m)

**f.3) Tensor 7**

Tal como se ha visto, la armadura necesaria para este tensor es 4340 mm^2 (43,40 cm^2). Se adopta: 8 d_b25 + 2 d_b16 = 8 · 491 mm^2 + 2 · 201 mm^2 = 4330 mm^2 (43,30 cm^2)

**f.4) Tensor 6**

La armadura necesaria es de 2170 mm^2 (21,70 cm^2). El armado de este tensor admite varias estrategias. Una de ellas consiste en utilizar la mínima cantidad de armadura necesaria. En ese caso podrían continuarse 4 d_b25 + 2 d_b16 = 2366 mm^2 (23,66 cm^2) de la armadura correspondiente al Tensor 7. Otra estrategia podría consistir en continuar el 100% de la armadura del Tensor 7 hasta el apoyo de modo de disminuir la longitud de anclaje necesaria. Se volverá sobre el tema al estudiar el detalle de los anclajes.

**f.5) Armadura necesaria para los puntales con forma de botella**

Se dispondrá una armadura en forma de parrillas ortogonales en ambas caras.

Se adopta la siguiente relación entre armaduras verticales y horizontales:

![](figuras/fig-p229-1.jpg)

*Descripción de la figura:* la misma malla de la Figura 13.2.4.3.4: barras verticales A_{s1} con separación s_1 y ángulo α_1 respecto del eje del puntal, y horizontales A_{s2} con separación s_2 y ángulo α_2.

$$ \sum \frac{A_{s1}}{b_s \cdot s_1} \cdot \operatorname{sen} \alpha_1 \geq 0{,}0018 $$

$$ \sum \frac{A_{s2}}{b_s \cdot s_2} \cdot \operatorname{sen} \alpha_2 \geq 0{,}0012 $$

De modo que se verifica la cuantía mínima total de: (artículo A.3.3.1)

$$ \sum \frac{A_{si}}{b_s \cdot s_i} \cdot \operatorname{sen} \alpha_i \geq 0{,}003 $$

Asimismo se tiene que: b_s = 0,35 m = 350 mm; α_1 = 35,68º; α_2 = 54,32º

Por lo que resulta:  
A_{s1} / s_1 = 0,0018 · 350 mm · (1000 mm/m) / sen 35,68º = 1080 mm^2/m (10,80 cm^2/m)  
A_{s2} / s_2 = 0,0012 · 350 mm · (1000 mm/m) / sen 54,32º = 517 mm^2/m (5,17 cm^2/m)

En cada cara se dispondrá una armadura vertical d_b12 c/ 0,20 m (2 · 113 mm^2 / 0,20 m = 1130 mm^2/m = 11,30 cm^2/m) y una horizontal d_b8 c/ 0,19 m (2 · 50,3 mm^2 / 0,19 m = 529 mm^2/m = 5,29 cm^2/m). Las separaciones han sido adoptadas en función de lo visto en f.2.

**g) Anclajes**

**g.1) Tensor 6 en zona nodal 1**

Tal como se aprecia en la figura, la zona nodal extendida dispone de una longitud de 0,47 m para acomodar la longitud de anclaje.

![](figuras/fig-p230-2.jpg)

*Descripción de la figura:* zona nodal 1 extendida: 0,20 m de alto, eje del tensor a 0,10 m del borde inferior y puntal a 54,32°. Al nivel del eje del tensor, la longitud disponible desde el borde es de 0,47 m.

Se prevé anclar con ganchos normales que tengan un recubrimiento de 0,05 m sobre la prolongación de la barra más allá del gancho. Lo anterior permite que, para las barras de 25 mm de diámetro se tenga una longitud de anclaje de: (artículo 12.5.2 y 12.5.3)

ℓ_{dh necesario} = 0,70 · 0,24 · 0,025 m · 420 MPa / (30 MPa)^{1/2} = 0,32 m

ℓ_{dh disponible} = 0,40 m + (0,10 m / tan 54,32º) – 0,05 m = 0,47 m – 0,05 m = 0,42 m

por lo que la geometría general de la zona nodal extendida resulta apta.

El diámetro del mandril de doblado para las barras será (artículo 7.2.1):

Barras de 16 mm: 6 · d_b16 = 96 mm  
Barras de 25 mm: 8 · d_b25 = 200 mm

y las prolongaciones rectas de los ganchos normales serán (artículo 7.1.2):

Barras de 16 mm: 12 · d_b16 = 192 mm  
Barras de 25 mm: 12 · d_b25 = 300 mm

**g.2) Tensor 7 en zona nodal 3**

A partir de la Zona Nodal 3 dejarían de ser necesarias dos de las barras de 25 mm de diámetro. Suponiendo un anclaje recto se tendrá (artículo 12.2.2):

![](figuras/fig-p231-1.jpg)

*Descripción de la figura:* extremo de la viga con los nodos 1, 2 y 3. La longitud disponible para anclar las barras del Tensor 7, desde el borde de la viga hasta el límite de la zona nodal 3 extendida, es de 1,10 m.

$$ \ell_d = \frac{3 \cdot f_y \cdot \psi_t \cdot \psi_e \cdot \lambda}{5 \cdot \sqrt{f'_c}} \cdot d_b $$

ℓ_{d necesario} = 3 · 420 MPa · 0,025 m / [5 · (30)^{1/2} MPa] = 1,15 m

La longitud disponible resulta igual a:

ℓ_{d disponible} = 0,20 m + 0,70 m + 0,25 m / 2 + 0,10 m / tan 54,32º – 0,05 m =  
ℓ_{d disponible} = 1,097 m – 0,05 m = 1,05 m

Lo anterior indica que las barras no pueden anclarse rectas. Del lado seguro se realizará un anclaje con ganchos normales.

**g.3) Tensor 5**

Se utilizan estribos conformados por barras de 16 mm de diámetro. Para este caso se pueden utilizar ganchos a 90º con una prolongación recta igual al diámetro del mandril de doblado e iguales a 6 d_{be} = 96 mm (artículo 7.1.3).

**h) Esquema general de armaduras**

![](figuras/fig-p231-3.jpg)

*Descripción de la figura:* vista de la viga y sección transversal con las armaduras.

Estribos verticales, de un apoyo al otro:

| d_{be} [mm] | sep. [m] | Longitud del tramo [m] |
|---|---|---|
| 12 | 0,20 | 0,55 |
| 16 | 0,09 | 0,70 |
| 12 | 0,20 | 2,00 |
| 16 | 0,09 | 0,70 |
| 12 | 0,20 | 0,55 |

Estribos horizontales: d_{be} = 8 mm, sep. 0,19 m, en una altura de 0,95 m.

Armadura inferior, con ganchos en los extremos:

| Nivel | Barras |
|---|---|
| Cuarto nivel | 2 d_b16 |
| Tercer nivel | 2 d_b25 |
| Segundo nivel | 2 d_b25 |
| Primer nivel | 4 d_b25 |

#### Ejemplo 13.II

**Enunciado:** Calcular y adoptar las armaduras de la columna y la ménsula de la figura y verificar su aptitud general para resistir las cargas indicadas. Ambas tienen un espesor de 0,35 metros.

**Materiales:**

- Hormigón: H–30 (f'_c = 30 MPa)
- Acero: ADN 420 (f_y = 420 MPa)

![](figuras/fig-p232-1.jpg)

*Descripción de la figura:* ménsula en el extremo superior de una columna de 0,40 m de lado. La ménsula sobresale 0,25 m; su altura es de 0,25 m en el borde y 0,50 m junto a la columna. Las cargas V_u = 300 kN (vertical) y H_u = 60 kN (horizontal, hacia afuera) actúan sobre la cara superior, a 0,54 m de la cara opuesta de la columna.

**Cargas:**

- Peso propio: Su efecto se ha incluido en las cargas concentradas.
- Placa de apoyo: 0,10 m × 0,35 m (espesor de la columna y de la ménsula). Altura de la placa: 0,02 m

**Resolución:**

**a) Identificación de las zonas “B” y “D”**

![](figuras/fig-p232-2.jpg)

*Descripción de la figura:* la zona «D» abarca la ménsula y 0,40 m de columna por debajo de ella; el resto de la columna es zona «B».

En la figura se ha dividido la zona superior de la estructura en una zona “D” que incluye la ménsula y parte de la columna y una zona “B” representativa del fuste de la columna.

**b) Elección del modelo y cálculo de las fuerzas actuantes en las fronteras de las zonas “D**

Como es usual en este tipo de elementos, el modelo a adoptar admite múltiples variantes. Se ha elegido un modelo particularmente sencillo (enseguida se verá que aún así su resolución es bastante laboriosa) para no alargar exageradamente el desarrollo dando prioridad a la presentación y comentario de algunos puntos que no aparecieron en el Ejemplo 13.I.

![](figuras/fig-p232-3.jpg)

*Descripción de la figura:* modelo adoptado para la ménsula y la columna.

| Nodo | Ubicación |
|---|---|
| 1 | Arriba, sobre la armadura traccionada de la columna |
| 2 | Bajo la carga |
| 3 | Sobre la armadura traccionada, a la altura del arranque de la ménsula |
| 4 | Sobre el cordón comprimido, a la altura del nodo 3 |
| 5 | Sobre la armadura traccionada, 0,40 m por debajo del nodo 3 |
| 6 | Sobre el cordón comprimido, a la altura del nodo 5 |

| Barra | Tipo | Entre los nodos |
|---|---|---|
| 1 | Tensor | 1 y 2 |
| 2 | Tensor | 1 y 3 |
| 3 | Puntal | 1 y 4 |
| 4 | Puntal | 2 y 4 |
| 5 | Tensor | 3 y 4 |
| 6 | Tensor | 3 y 5 |
| 7 | Puntal | 3 y 6 |
| 8 | Puntal | 4 y 6 |
| 9 | Tensor | 5 y 6 |
| 10 | Tensor | 5 hacia abajo |
| 11 | Puntal | 5 hacia abajo, inclinado |
| 12 | Puntal | 6 hacia abajo |

- Distancias verticales: 0,05 m del borde superior al Tensor 1; 0,45 m entre los nodos 1 y 3; 0,40 m entre los nodos 3 y 5.
- Distancias horizontales: 0,05 m de la cara de la columna a los nodos 1, 3 y 5; 0,275 m hasta los nodos 4 y 6; 0,229 m más hasta el nodo 2.

La reacción vertical en el nudo 6 resulta de particular interés para comenzar a fijar las dimensiones del modelo. Asimismo se adopta una distancia de 0,05 m entre el eje de los tensores 1, 2 y 6 y el filo externo del hormigón.

Calcularemos la profundidad del eje neutro de tensiones “a” necesaria para resistir el momento flector a nivel del Nudo 6 suponiendo que se trata de un caso de flexión compuesta con gran excentricidad y tomando momentos respecto a la armadura traccionada cuya posición está dada por el Nudo 5.

M_u = V_u · (0,54 m – 0,05 m) + H_u · (0,02 m + 0,50 m + 0,40 m) =

= 300 kN · 0,49 m + 60 kN · 0,92 m = 202,20 kNm

M_u = φ · M_n = 0,75 · M_n ⇒ M_n = 202,20 kNm / 0,75 = 269,6 kNm

(0,75: Valor correspondiente a modelos de bielas)

m_n = M_n / (0,85 · f'_c · b · d^2)

m_n = 269,6 kNm / ( 0,80 · 0,85 · 30000 kPa · 0,35 m · (0,35 m)^2) = 0,30824

(0,80: Valor correspondiente a un nudo tipo CCT)

k_a = 1 – (1 – 2 · m_n)^{1/2} = 0,38071 ⇒ a = k_a · d = k_a · 0,35 m = 0,133 m

Se adopta: a = 0,15 m

**c) Esfuerzos en los puntales y tensores**

NOTA: Las operaciones están efectuadas con más decimales que los mostrados

Equilibrio de fuerzas verticales en Nodo 2: F_{u4} = V_u / sen 63,03º = 336,61 kN  
Equilibrio de fuerzas horizontales en Nodo 2: F_{u1} = F_{u4} · cos 63,03º + H_u = 212,67 kN  
Equilibrio de fuerzas horizontales en Nodo 1: F_{u3} = F_{u1} / cos 58,57º = 407,84 kN  
Equilibrio de fuerzas verticales en Nodo 1: F_{u2} = F_{u3} · sen 58,57º = 348,00 kN  
Equilibrio de fuerzas horizontales en Nodo 4: F_{u5} = H_u = 60,00 kN  
Equilibrio de fuerzas verticales en Nodo 4: F_{u8} = F_{u3} · sen 58,57º + F_{u4} · sen 63,03º =  
F_{u8} = = 648,00 kN  
Equilibrio de fuerzas horizontales en Nodo 3: F_{u7} = F_{u5} / cos 55,49º = 105,91 kN  
Equilibrio de fuerzas verticales en Nodo 3: F_{u6} = F_{u2} + F_{u7} · sen 55,49º = 435,27 kN  
Equilibrio de fuerzas horizontales en Nodo 6: F_{u9} = H_u = 60,00 kN  
Equilibrio de fuerzas verticales en Nodo 6: F_{u12} = F_{u7} · sen 55,49º + F_{u8} = 735,27 kN  
Equilibrio de fuerzas horizontales en Nodo 5: F_{u11} = F_{u9} / cos 55,49º = 105,91 kN  
Equilibrio de fuerzas verticales en Nodo 5: F_{u10} = F_{u6} + F_{u11} · sen 55,49º = 522,54 kN

Dado que luego serán de utilidad, se calculan las resultantes de los puntales 3 y 4 y de los puntales 7 y 8:

Componente horizontal de F_{u3-4} = F_{u3} · cos 58,57º – F_{u4} · cos 63,03º = 60,00 kN  
Componente vertical de F_{u3-4} = F_{u3} · sen 58,57º + F_{u4} · sen 63,03º = 648,00 kN  
F_{u3-4} = 650,77 kN  
Ángulo de F_{u3-4} = atan (648 kN / 60 kN) = 84,71º

Componente horizontal de F_{u7-8} = F_{u7} · cos 55,49º = 60,00 kN  
Componente vertical de F_{u7-8} = F_{u7} · sen 55,49º + F_{u8} · sen 90º = 735,27 kN  
F_{u7-8} = 737,72 kN  
Ángulo de F_{u7-8} = atan (735,27 kN / 60 kN) = 85,33º

**d) Dimensiones de puntales, tensores y zonas nodales**

A los nodos 4 y 6 concurren más de tres esfuerzos por lo que se recurre a su subdivisión en zonas nodales de modo de trabajar siempre con no más de tres esfuerzos concurrentes. Por lo general, en el caso de subdivisión, los subnodos resultantes son hidrostáticos. En este caso se ha utilizado una solución menos restrictiva en la que uno solo de los subnodos se ha proyectado como hidrostático a fin de facilitar su construcción geométrica. Cabe comentar que este tipo de elementos sólo puede resolverse en tiempos razonables utilizando algún programa de dibujo asistido por computadora (CAD) que agilice las inevitables iteraciones que, por brevedad, se han omitido en los ejemplos y programas elementales de cálculo de estructuras que permitan obtener rápidamente los esfuerzos en las barras y efectuar correcciones en la geometría en forma muy rápida. Sólo así se pueden hacer en un tiempo razonable los ajustes geométricos necesarios para llegar a un modelo relativamente ajustado.

![](figuras/fig-p234-1.jpg)

*Descripción de la figura:* el modelo de la ménsula con los anchos de puntales y tensores y las zonas nodales en negro.

![](figuras/fig-p234-2.jpg)

*Descripción de la figura:* geometría de las zonas nodales, con el ancho de la cara enfrentada a cada barra.

| Zona nodal | Barra: ancho [m] |
|---|---|
| 1 | 1: 0,10 · 2: 0,10 · 3: 0,136 |
| 2 | 1: 0,10 · 4: 0,218 |
| 3 y 5 | 5 y 9: 0,05 · tensores verticales: 0,10 · 7 y 11: 0,109 |
| 4A | 3: 0,102 · 4: 0,083 · 3-4: 0,16 |
| 4B | 3-4: 0,156 · 5: 0,05 · 8: 0,15 |
| 6A | 7: 0,025 · 8: 0,15 · 7-8: 0,171 |
| 6B | 7-8: 0,156 · 9: 0,05 · cara inferior (12): 0,15 |

En las figuras anteriores se han volcado las geometrías acotadas de los diferentes nudos. Las dimensiones han sido medidas directamente sobre los dibujos realizados mediante un programa CAD.

**e) Verificación de las zonas nodales**

En el modelo se presentan tres tipos de nodos asociados a las siguientes resistencias:

**CCC:** f_{ce} = β_n · 0,85 · f'_c = 1,00 · 0,85 · 30 MPa = 25,50 MPa  
**CCT:** f_{ce} = β_n · 0,85 · f'_c = 0,80 · 0,85 · 30 MPa = 20,40 MPa  
**TTC:** f_{ce} = β_n · 0,85 · f'_c = 0,60 · 0,85 · 30 MPa = 15,30 MPa

| Nodo # | Nodo Tipo | f_{ce} [MPa] | Acción Tipo | Acción # | F_u [kN] | Ancho [m] | F_n [kN] | φ · F_n [kN] | Verifica? | (φ · F_n)/F_u |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TTC | 15,3 | T | 1 | 212,67 | 0,100 | 535,50 | 401,63 | Si | 1,89 |
| 1 | TTC | 15,3 | T | 2 | 348,00 | 0,100 | 535,50 | 401,63 | Si | 1,15 |
| 1 | TTC | 15,3 | C | 3 | 407,84 | 0,136 | 728,28 | 546,21 | Si | 1,34 |
| 2 | CCT | 20,4 | T | 1 | 212,67 | 0,100 | 714,00 | 535,50 | Si | 2,52 |
| 2 | CCT | 20,4 | Carga | V_u | 300,00 | 0,100 | 714,00 | 535,50 | Si | 1,79 |
| 2 | CCT | 20,4 | C | 4 | 336,61 | 0,218 | 1556,52 | 1167,39 | Si | 3,47 |
| 3 | TTC | 15,3 | T | 6-2 | 87,27 | 0,100 | 535,50 | 401,63 | Si | 4,60 |
| 3 | TTC | 15,3 | T | 5 | 60,00 | 0,050 | 267,75 | 200,81 | Si | 3,35 |
| 3 | TTC | 15,3 | C | 7 | 105,91 | 0,109 | 583,70 | 437,77 | Si | 4,13 |
| 4A | CCC | 25,5 | C | 3 | 407,84 | 0,102 | 910,35 | 682,76 | Si | 1,67 |
| 4A | CCC | 25,5 | C | 4 | 336,61 | 0,083 | 740,78 | 555,58 | Si | 1,65 |
| 4A | CCC | 25,5 | C | 3-4 | 650,77 | 0,160 | 1428,00 | 1071,00 | Si | 1,65 |
| 4B | CCT | 20,4 | C | 3-4 | 650,77 | 0,156 | 1113,84 | 835,38 | Si | 1,28 |
| 4B | CCT | 20,4 | T | 5 | 60,00 | 0,050 | 357,00 | 267,75 | Si | 4,46 |
| 4B | CCT | 20,4 | C | 8 | 648,00 | 0,150 | 1071,00 | 803,25 | Si | 1,24 |
| 5 | TTC | 15,3 | T | 10-6 | 87,27 | 0,100 | 535,50 | 401,63 | Si | 4,60 |
| 5 | TTC | 15,3 | T | 9 | 60,00 | 0,050 | 267,75 | 200,81 | Si | 3,35 |
| 5 | TTC | 15,3 | C | 11 | 105,91 | 0,109 | 583,70 | 437,77 | Si | 4,13 |
| 6A | CCC | 25,5 | C | 7 | 105,91 | 0,025 | 223,13 | 167,34 | Si | 1,58 |
| 6A | CCC | 25,5 | C | 8 | 648,00 | 0,150 | 1338,75 | 1004,06 | Si | 1,55 |
| 6A | CCC | 25,5 | C | 7-8 | 737,72 | 0,171 | 1526,18 | 1144,63 | Si | 1,55 |
| 6B | CCT | 20,4 | C | 7-8 | 737,72 | 0,156 | 1113,84 | 835,38 | Si | 1,13 |
| 6B | CCT | 20,4 | T | 9 | 60,00 | 0,050 | 357,00 | 267,75 | Si | 4,46 |
| 6B | CCT | 20,4 | C | 12 | 735,27 | 0,150 | 1071,00 | 803,25 | Si | 1,09 |

Como puede apreciarse, las menores seguridades se presentan para el encuentro del Puntal 12 con la Zona Nodal 6B y del Tensor 2 con la Zona Nodal 1. En un modelo adecuadamente proporcionado esto es lo que suele suceder, es decir que, desde el punto de vista de los nudos y de los puntales, suele resultar suficiente verificar solamente las zonas donde se aplican las cargas concentradas exteriores o de frontera y los puntales más solicitados correspondientes a cada una de las resistencias que se puedan presentar de acuerdo al tipo de puntal y a la armadura transversal dispuesta.

**f) Verificación de los puntales**

Para evitar disponer una armadura horizontal fuerte en la zona de columna que se encuentra por fuera de la altura de la ménsula corta no se intentará aprovechar al máximo la resistencia de los puntales con forma de botella que se encuentren por debajo de la ménsula. Para estos elementos se adoptará β_s = 0,60 en lugar de 0,75.

| Puntal | Forma | β_s | F_u [kN] | Ancho [m] | F_n [kN] | φ · F_n [kN] | Verifica | (φ · F_n)/F_u |
|---|---|---|---|---|---|---|---|---|
| 3 | Botella | 0,75 | 407,84 | 0,102 | 682,763 | 512,07 | Si | 1,26 |
| 4 | Botella | 0,75 | 336,61 | 0,083 | 555,581 | 416,69 | Si | 1,24 |
| 3-4 | Abanico | 1,00 | 650,77 | 0,156 | 1392,3 | 1044,2 | Si | 1,60 |
| 7 | Botella | 0,60 | 105,91 | 0,025 | 133,875 | 100,41 | No | 0,95 |
| 8 | Prisma | 1,00 | 648,00 | 0,15 | 1338,75 | 1004,1 | Si | 1,55 |
| 7-8 | Abanico | 1,00 | 737,72 | 0,156 | 1392,3 | 1044,2 | Si | 1,42 |
| 11 | Botella | 0,60 | 105,91 | 0,025 | 133,875 | 100,41 | No | 0,95 |
| 12 | Prisma | 1,00 | 735,27 | 0,15 | 1338,75 | 1004,1 | Si | 1,37 |

Como puede apreciarse, los puntales 7 y 11 sugieren la necesidad de realizar un ligero ajuste en el modelo el cual es posible porque los puntales y zonas nodales adyacentes presentan reservas de seguridad suficientes como para modificar sus dimensiones. Dado que la diferencia existente es muy pequeña y las modificaciones no alterarán las fuerzas en los tensores, se consideran válidos los resultados generales y se continúa con el cálculo.

Por otra parte, dado que la ménsula se encuentra en el extremo de una columna que llevará armadura vertical en todas sus caras, las dimensiones de los puntales 8 y 12 podrían haberse disminuido bastante teniendo en cuenta la presencia de dichas armaduras.

**g) Armaduras**

**g.1) Secciones necesarias para los tensores**

Las áreas necesarias de armadura se despejan de la expresión: F_u ≤ φ · F_{nt} = 0,75 · A_{ts} · f_y

| Tensor | F_u [kN] | A_{ts} necesaria [mm²] | (A_{ts} necesaria) [cm²] |
|---|---|---|---|
| 1 | 212,67 | 675 | (6,75) |
| 2 | 348,00 | 1105 | (11,05) |
| 5 | 60,00 | 190 | (1,90) |
| 6 | 435,27 | 1382 | (13,82) |
| 9 | 60,00 | 190 | (1,90) |
| 10 | 522,54 | 1659 | (16,59) |

**g.2) Tensor 1**

Para poder doblar adecuadamente las armaduras en el extremo de la ménsula se adopta una armadura 6 d_b12 = 678 mm^2 (6,78 cm^2)

**g.3) Tensor 10**

Tal como se ha visto, la armadura necesaria para este tensor es 1659 mm^2 (16,59 cm^2). Se adopta: 3 d_b25 + 2 d_b12 = 3 · 491 mm^2 + 2 · 113 mm^2 = 1699 mm^2 (16,99 cm^2)  
Esta armadura se dispondrá constante a lo largo de los tensores 2 y 6 para anclarse finalmente en la Zona Nodal 1.

**g.4) Tensores 5 y 9**

La armadura necesaria en cada uno de ellos es 190 mm^2 (1,90 cm^2).

Con el criterio visto en el Ejemplo 13.I se podría pensar en distribuir esta armadura en una zona de longitud igual a: z · cotg θ

En este caso se tiene: z = 0,275 m y θ = 34,51º por lo que resulta una longitud igual a 0,40 m. La armadura necesaria será entonces igual a:

190 mm^2 / 0,40 m = 475 mm^2/m (4,75 cm^2/m)

Mirando a la pieza en su conjunto se observa que la misma no debería llevar un estribado menor al correspondiente a una columna ni menor al correspondiente al mínimo de corte (en principio, el cálculo ajustado al corte debería conducir a una armadura menor que la calculada por modelos de bielas pues estos últimos no consideran ninguna colaboración del hormigón en la resistencia al corte aunque en algún caso particular la situación podría invertirse si se utilizaran ángulos muy inferiores a 45º).

**Como columna:**

- Diámetro mínimo del estribo: d_{be} = 8 mm
- Separación máxima del estribado: s = 0,14 m
- Área estribado mínimo: 2 · 50,3 mm^2 / 0,14 m = 719 mm^2/m

Mínimo Corte: Para f'_c = 30 MPa corresponde:  
(A_v/s)_{mín} = (f'_c)^{1/2} · b_w / (16 · f_{yt}) = 285 mm^2/m (2,85 cm^2/m)

Se adopta por lo tanto el estribado mínimo de columna.

**g.5) Armadura necesaria para los puntales con forma de botella**

Se dispondrá una armadura en forma de estribos horizontales en ambas caras por lo que A_{s1} = 0 mm^2. Tal como se ha mencionado antes, esta armadura se dispondrá solamente para confinar los puntales 3 y 4 por lo que al utilizar la expresión

$$ \sum \frac{A_{s2}}{b_s \cdot s_2} \cdot \operatorname{sen} \alpha_2 \geq 0{,}003 $$

![](figuras/fig-p237-2.jpg)

*Descripción de la figura:* la misma malla de la Figura 13.2.4.3.4: barras verticales A_{s1} con separación s_1 y ángulo α_1 respecto del eje del puntal, y horizontales A_{s2} con separación s_2 y ángulo α_2.

corresponde adoptar el menor de los ángulos entre puntal y armadura horizontal que, por una diferencia bastante pequeña, corresponde al Puntal 3 con 58,57º por lo que resulta entonces para un ancho de 0,35 m (350 mm):

A_{s2} / s_2 = 0,003 · 350 mm · (1000 mm/m) / sen 58,57º

A_{s2} / s_2 = 1230 mm^2/m (12,3 cm^2/m)

Se adoptan estribos horizontales de dos ramas d_b10 c / 0,12 m (1308 mm^2/m)

**h) Anclajes**

Los únicos puntos conflictivos que presenta este ejemplo se dan en los anclajes de los tensores 1 y 2. En las figuras se han representado las distancias entre los límites de las Zonas Nodales extendidas y los filos de la sección de hormigón necesarios para poder calcular luego las longitudes de anclaje disponibles.

![](figuras/fig-p238-1.jpg)

*Descripción de la figura:* longitudes disponibles para el anclaje. Zona nodal 1: 0,17 m en vertical y 0,13 m en horizontal. Zona nodal 2: 0,21 m en horizontal.

Al determinar las necesidades en términos de longitudes de anclaje se observará que los espacios disponibles no alcanzan para alojar anclajes con ganchos normales por lo que habrá que recurrir a extender las barras con anclajes rectos más allá de las zonas nodales. Para no alargar innecesariamente el ejemplo no se entra en detalles al respecto comentando solamente que las barras del Tensor 2 al extenderse horizontalmente estarán en una zona de mala adherencia mientras que las barras del Tensor 1 al anclarse en un recorrido vertical estarán en una zona de buena adherencia.

En la figura siguiente se muestra solamente dos posiciones, 1 y 2, correspondientes respectivamente al Tensor 1 y a la armadura dispuesta para aumentar la resistencia de los puntales 3 y 4.

![](figuras/fig-p238-2.jpg)

*Descripción de la figura:* armado de la ménsula. Posición 1: 6 d_b12, que bajan por la cara traccionada de la columna, siguen el borde superior y bajan por la cara inclinada de la ménsula. Posición 2: estribos cerrados horizontales d_b10 c/ 0,12 m en la altura de la ménsula.

[^1]: Haciendo referencia a Daniel Bernoulli (1700-1782), matemático suizo a quien se asocia con la hipótesis de mantenimiento de las secciones planas.

[^2]: Para facilitar su visualización las figuras han sido adaptadas.
