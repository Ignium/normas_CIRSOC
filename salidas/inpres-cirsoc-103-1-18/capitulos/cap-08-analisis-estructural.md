# Capítulo 8. Análisis estructural

*Reglamento INPRES-CIRSOC 103 Parte I-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 79–85; del PDF de Comentarios: 55–64.*

## 8.0. Simbología

C_d factor de amplificación de deformaciones.

CE coeficiente de estabilidad.

E_s módulo de deformación dinámica del suelo.

P_k carga gravitatoria total operante sobre el nivel k, incluido éste.

R factor de reducción.

S_e solicitaciones para acción en estado elástico.

S_u solicitaciones últimas reducidas obtenidas según este Reglamento.

V_k esfuerzo de corte en el nivel k.

V_n resistencia lateral de piso.

V_{ni} resistencia nominal a corte del elemento i.

W_i carga gravitatoria operante en el nivel i.

Y_k distancia de la construcción al eje medianero o al eje de la junta sísmica en el nivel k.

Y_{ke} distancia del eje de junta sísmica a la construcción existente en el nivel k.

d_{ebk} máximo desplazamiento horizontal elástico de borde del nivel k de la construcción.

d_{ubk} desplazamiento horizontal último del nivel k, medido en el borde más desfavorable de la construcción.

h_k altura del nivel o piso k medida desde el nivel de referencia.

h_{sk} altura del nivel o piso k, comprendida entre los niveles k y k–1.

n número de niveles o masas.

β relación entre el corte de diseño y la capacidad a corte en los elementos ubicados entre el nivel k y el nivel k-1.

∆_{sk} diferencia entre desplazamientos horizontales correspondiente a cabeza y pie del nivel k, medidos en el borde más desfavorable de la construcción.

γ_r factor de riesgo.

ψ coeficiente de amplificación por efecto P-D [sic; P-Delta].

## 8.1. Métodos de análisis estructural

La estructura debe ser considerada, en general, como un conjunto espacial sometido a las acciones determinadas según los distintos métodos mencionados en la sección 2.7. Se admitirá el empleo de modelos bidimensionales si la estructura presenta doble simetría e irregularidad torsional baja (renglón 1_a, Tabla 2.3).

> **Comentario C 8.1.** Métodos de análisis estructural. Se reitera el requerimiento de evaluar el comportamiento espacial de la estructura, para poner en evidencia los acoplamientos entre traslaciones y torsiones. Además esta disposición es indispensable para alertar a los profesionales acerca de los efectos espaciales de la acción sísmica.

### 8.1.1. Análisis elástico lineal

Se debe considerar la rigidez de la sección fisurada en el caso de materiales no homogéneos (hormigón armado o mampostería), según lo establecido en las Partes II y III de este Reglamento. Se admite una redistribución del corte de hasta un 30% entre los elementos del sistema estructural, manteniendo el equilibrio.

> **Comentario C 8.1.1.** Análisis elástico lineal. En general el análisis elástico será el punto de partida para adoptar decisiones finales de diseño como por ejemplo terminar de definir el mecanismo de colapso. También servirá de comparación para establecer la magnitud de las redistribuciones, las deformaciones plásticas originadas por las redistribuciones y las deformaciones finales.
>
> La directiva acerca de la consideración de la rigidez de los componentes de hormigón o mampostería es consistente con la evaluación del comportamiento para acciones que alcanzan el límite elástico de las construcciones.

### 8.1.2. Otros métodos

Se aceptan otros métodos para el análisis estructural. En ese caso el proyectista debe presentar una justificación de los procedimientos y de la interpretación de los resultados a satisfacción de la Autoridad de Aplicación.

> **Comentario C 8.1.2.** Otros métodos. Otros métodos que consideren directamente el comportamiento no lineal de las estructuras están condicionados a la aprobación de la Autoridad de Aplicación.
>
> Actualmente están disponibles los siguientes métodos: Análisis estático no lineal incremental; Procedimiento de respuesta no lineal en el tiempo y Diseño basado en desplazamiento. A continuación se hace una breve síntesis de cada uno.
>
> a) Análisis estático no lineal incremental
>
> Consiste en aplicar las fuerzas estáticas equivalentes en incrementos finitos que se definen a partir de los cambios de las condiciones elásticas de la estructura, es decir, cuando se produce cada una de las etapas de plastificación de cada una de las rótulas plásticas previstas. El método requiere definir la ubicación y modo de plastificación de cada una de las rótulas para que la estructura se convierta en mecanismo de colapso. La definición de las rótulas requiere garantizar que el resto de la estructura se mantiene elástica, por ejemplo, aplicando los principios del diseño por capacidad.
>
> El método está incluido en muchos programas de análisis estructural pero la documentación que los acompaña no siempre es suficiente guía para la aplicación correcta. Otra dificultad reside en que el método proporciona una ley fuerza-desplazamiento que incluye parte de la sobrerresistencia, lo que debe tenerse en cuenta al interpretar los resultados. Finalmente la definición del sistema de fuerzas estáticas, que se vincula al primer modo de vibración en condiciones de plastificación, es un tema delicado.
>
> Muchos expertos consideran que este método es apropiado para la verificación y refuerzo de estructuras existentes. Incluso la norma NERHP 450 lo incluye para esos casos.
>
> b) Procedimiento de respuesta no lineal en el tiempo
>
> Consiste en aplicar desplazamientos definidos por un acelerograma en la base de la construcción en forma incremental. Luego de cada incremento se redefinen las propiedades elásticas de la estructura en función de las deformaciones en cada una de las rótulas. El método requiere definir la ubicación y el modo de plastificación de cada una de las rótulas necesarias para que la estructura se convierta en mecanismo de colapso. La definición de las rótulas requiere garantizar que el resto de la estructura se mantiene elástica, por ejemplo, aplicando los principios del diseño por capacidad. Los acelerogramas deberían cumplir las condiciones requeridas por el procedimiento de respuesta lineal en el tiempo (7.3.).
>
> El método por el momento está reservado a la investigación o a estructuras muy especiales, aunque ya está incluido en algunas normas. La principal dificultad es la interpretación de la enorme cantidad de información.
>
> c) Diseño basado en desplazamientos
>
> El método reconoce que los daños o el colapso están más vinculados a la deformación que a la resistencia de la estructura. Consiste en establecer a priori la deformación límite de la estructura y, a partir del espectro de diseño de desplazamientos, definir el período y la rigidez equivalente de la estructura. Conocido el desplazamiento y la rigidez equivalente se obtiene la demanda de corte y por lo tanto la resistencia requerida. En los sistemas de un grado de libertad el método es directo y fácil de aplicar. En sistemas de varios grados de libertad se complica la definición de la deformación límite y de la distribución de fuerzas.
>
> Otra dificultad del método es la inclusión de la influencia de la plastificación de la estructura. Hay muchas variantes propuestas para la aplicación del método, entre las más conocidas la de Chopra y la de Priestley.

## 8.2. Modelación estructural

### 8.2.1. Deformabilidad de los diafragmas

Se debe considerar la deformabilidad de los diafragmas, excepto en los casos establecidos en 8.2.1.1. o en 8.2.1.2. para los que se admite la simplificación de no considerar la influencia de la deformabilidad de los diafragmas. La condición de los diafragmas y el modo de evaluar su deformabilidad deben constar específicamente en la memoria de la estructura. En cualquier caso se deben cumplir también las condiciones constructivas establecidas en las partes II, III y IV de este Reglamento.

> **Comentario C 8.2.1.** Deformabilidad de los diafragmas. La mayoría de los edificios de hormigón armado tienen losas o entrepisos cuya rigidez horizontal permite suponerlos diafragmas rígidos. Este no es el caso de muchas construcciones industriales o de edificios bajos con cubiertas metálicas o de madera. El proyectista debe considerar la influencia de la flexibilidad del diafragma en el modelo de análisis. Es obvio que esta consideración debe ser consistente con el método de evaluación de la acción sísmica aplicado.
>
> Cuando los diafragmas son flexibles en construcciones bajas (hasta tres niveles) se pueden considerar dos casos extremos como envolventes de la situación real: una distribución de acciones en la hipótesis de diafragma rígido y una en la hipótesis de falta de diafragma. Cuando los diafragmas son muy flexibles o inexistentes es imposible la transferencia de acciones torsionales a la estructura en su conjunto, por lo que se deben omitir del análisis. En esos casos la distribución de fuerzas entre los elementos verticales se debe hacer por áreas tributarias, es decir considerando a los entrepisos como vigas sobre apoyos rígidos. La condición establecida en 8.2.1.2. permite la simplificación de considerar a los diafragmas como infinitamente flexibles.
>
> El cumplimiento de la condición 8.2.1.1. implica además el cumplimiento de lo especificado en las partes II, III y IV de este Reglamento para que el diafragma pueda considerarse rígido. Dada la frecuencia del caso de diafragmas de hormigón armado, algunas recomendaciones indican:
>
> a) Losas macizas de hormigón armado
>
> Losas apoyadas en más de dos bordes d ≥ L_o/50
>
> Losas apoyadas de otro modo d ≥ L_o/30
>
> Siendo d el espesor de la losa y L_o la luz libre menor de la losa.
>
> b) Placas nervadas o placas mixtas hormigón acero
>
> Separación entre nervios 1/s_x + 1/s_y ≤ 1/(12d_o)
>
> Siendo s_x y s_y la separación entre nervios según las direcciones x e y respectivamente y d_o el espesor de la placa entre nervios.
>
> En construcciones en general d_o ≥ 5cm. En construcciones de grupos B o C hasta 7m o dos pisos de altura d_o ≥ 3 cm. La altura total de los nervios d debe cumplir a).
>
> Si la placa entre nervios está formada por elementos premoldeados que se unen por colado in situ, las uniones deben permitir el empalme efectivo de las armaduras de los elementos de la placa con 25% de capacidad adicional.
>
> c) Diafragmas constituidos por elementos premoldeados
>
> Se colocará un encadenado perimetral y un encadenado en correspondencia con cada sistema resistente vertical. Los encadenados serán de hormigón armado colado in situ y deben contener el espesor total de la losa o placa (incluidos los nervios).

#### 8.2.1.1. Diafragma rígido

Se aceptará considerar al diafragma como idealmente rígido si cumple simultáneamente:

a) El diafragma tiene forma de polígono convexo que puede inscribirse en un rectángulo de relación de lados máxima 1:3.

b) Presenta entrantes (formas L, T, H, E, etc.) con dimensiones inferiores al 25% de la longitud del lado paralelo del rectángulo que circunscribe la planta. En construcciones de hasta 3 niveles el límite se extiende al 30%.

c) Los huecos o perforaciones (patios, escaleras, ascensores, etc.) con las siguientes condiciones:

• El área máxima de la suma de los huecos es 1/10 del área de la planta.

• La dimensión sumada de todos los huecos máxima en una dirección es 1/3 de la dimensión paralela de la planta en esa dirección.

• Cualquier hueco está separado de los bordes de la planta o de otros huecos como mínimo 1/4 de la dimensión de la planta en esa dirección.

• Dos o más huecos separados entre sí menos de 1/6 de la dimensión paralela de la planta o 1/2 de la dimensión del hueco menor serán considerados una única perforación a los fines de esta sección. Para la aplicación de esta disposición los huecos de forma irregular se podrán considerar rectángulos de dimensiones proporcionales a la relación de dimensiones paralelas del hueco equivalente.

#### 8.2.1.2. Diafragma totalmente flexible

El diafragma puede considerarse totalmente flexible si la máxima deflexión horizontal propia excede el doble del promedio de los desplazamientos relativos (del nivel) de los dos elementos verticales que menos se desplazan. Las deformaciones se calcularán para las fuerzas sísmicas correspondientes. En ese caso, cada uno de los elementos verticales se diseñaran para las acciones correspondientes a su área de influencia y no se considerarán torsiones.

> **Comentario C 8.2.1.2.** Diafragma totalmente flexible. La comprobación indicada requiere modelar los diafragmas como vigas horizontales apoyadas en los elementos verticales. A esta viga se aplican las fuerzas sísmicas distribuidas según la distribución de masas correspondientes. El método indicado admite por extensión la consideración de la continuidad de los elementos componentes del diafragma (viga continua sobre apoyos elásticos) para la distribución de las fuerzas.

### 8.2.2. Deformabilidad del suelo

Para construcciones de los grupos A_o, A se deberá considerar la influencia de la deformabilidad del suelo y de las fundaciones en el modelo de análisis. El proyectista puede considerar esta influencia en cualquier otro caso. Para estimar la influencia de la deformabilidad del suelo se deben tomar valores del módulo de deformación del mismo para acciones instantáneas correspondientes a condiciones dinámicas, E_s. En las fundaciones profundas se debe tomar en cuenta la interacción horizontal del suelo. Los métodos a utilizar para evaluar la deformabilidad del suelo deben fundarse en principios aceptados de la mecánica de suelos y deben ser fundamentados por el proyectista.

Las solicitaciones a considerar, cuando el análisis incluye la deformabilidad del suelo deben ser iguales o mayores que el 85% de las solicitaciones obtenidas considerando la base fija.

> **Comentario C 8.2.2.** Deformabilidad del suelo. El suelo condiciona el comportamiento de la estructura. La deformación del suelo bajo las fundaciones aumenta el período fundamental de la construcción, modifica la distribución de solicitaciones entre los elementos verticales, influye sobre el amortiguamiento y aumenta los desplazamientos respecto los que tendría en la hipótesis de base fija.
>
> El aumento del período es significativo en las construcciones altas. En las construcciones de alturas medias o bajas, que generalmente tienen fundaciones superficiales independientes, es significativa la influencia sobre la distribución de solicitaciones. En cambio este aspecto es insignificante cuando la fundación es continua como en el caso de plateas rígidas o cajones de fundación formados por los subsuelos y sus muros. La influencia sobre el amortiguamiento es significativa en grandes construcciones muy pesadas, que generalmente corresponden a los grupos A o A_o, que muchas veces caen en el requerimiento de estudios especiales de riesgo y lo establecido en 1.2., segundo párrafo.
>
> El ANEXO A LOS COMENTARIOS DEL CAPÍTULO 8 [sic; los Comentarios publicados solo tienen anexo del Capítulo 9] proporciona métodos simplificados, aceptados por la práctica internacional, para la modelación del comportamiento del suelo. El límite establecido para la reducción de acciones que pudiera resultar de la representación de la deformabilidad del suelo es consistente con otros requerimientos similares en otros Capítulos del Reglamento y tiene por objeto evitar errores de modelación o comportamientos anómalos de la estructura.

## 8.3. Particularidades estructurales

### 8.3.1. Influencia de las irregularidades estructurales

> **Comentario C 8.3.1.** Influencia de las irregularidades estructurales. Las irregularidades estructurales aumentan las incertidumbres sobre el comportamiento de la estructura para acciones sísmicas. Por lo tanto deben ser consideradas cuidadosamente y debería ser el primer paso en la verificación de la estructura. En otras palabras, la evaluación de los desplazamientos en planta y en altura, que son los indicadores de las irregularidades, debería ser completada antes de cualquier otra verificación.
>
> Las irregularidades estructurales, mencionadas en las Tablas 2.3. y 2.4., salvo las que específicamente se refieren al elemento, no se deben referir a un solo elemento o a unos pocos, sino a todo el sistema en la dirección que se estudia.

#### 8.3.1.1. Irregularidades extremas en planta o en altura

Las estructuras con irregularidad torsional extrema (línea 1_c de la Tabla 2.3) y/o con irregularidad de rigidez extrema (línea 1_c de la Tabla 2.4), deben ser rediseñadas de manera que presenten irregularidad torsional y de rigidez media o baja en los casos que se indican a continuación:

En las zonas 3 y 4 para los destinos A_o, A y B,

En las zonas 0, 1 y 2 para el destino A_o.

> **Comentario C 8.3.1.1.** Irregularidades extremas en planta o en altura. Las irregularidades extremas son fuente de incertidumbre y causa de daños evidenciados por todos los terremotos. En consecuencia la estructura debe rediseñarse para reducir la irregularidad. No se trata de una cuestión de análisis sino de diseño, la mayoría de las veces de diseño conceptual. Por lo tanto y sin necesidad de un modelo de análisis muy elaborado, antes de avanzar en el dimensionado se debe evaluar la regularidad estructural de acuerdo con Tablas 2.3. y 2.4. y, de ser necesario, rediseñar la estructura.

#### 8.3.1.2. Discontinuidad de componentes en elementos sismorresistentes verticales

Los componentes que soportan otros elementos discontinuos deben diseñarse para las solicitaciones que resultan de agotar la capacidad de los elementos interrumpidos.

Se deben aplicar los principios del diseño por capacidad para determinar dichas solicitaciones de acuerdo con las partes II, III y IV de este Reglamento. Cuando sea necesario se utilizará el factor de sobrerresistencia Ω_0 de la Tabla 5.1.

Se admite también el estudio del mecanismo de plastificación local que incluya la transferencia de todos los esfuerzos resistidos por el elemento interrumpido.

> **Comentario C 8.3.1.2.** Discontinuidad de componentes en elementos sismorresistentes verticales. Cuando un elemento sismorresistente se interrumpe, sea porque los esfuerzos se transfieren a un elemento paralelo, sea porque se transfieren dentro del plano del elemento, se crea la necesidad de soportar acciones verticales de origen sísmico debidas a la interrupción. Estas acciones verticales se pueden soportar de diversas maneras, con columnas o con vigas, por ejemplo. El análisis elástico es insuficiente para la evaluación de las acciones verticales de origen sísmico sobre los componentes afectados por la interrupción. La plastificación del elemento interrumpido originará esfuerzos mayores que los derivados del análisis elástico. Por lo tanto es necesario evaluar los esfuerzos en los componentes que soportan al elemento interrumpido en la condición de que éste último ha plastificado, independientemente de cuales sean los esfuerzos provenientes del análisis elástico.
>
> En el caso de estructuras de hormigón armado es suficiente aplicar los principios del diseño por capacidad requeridos por la parte II de este Reglamento. En el caso de estructuras de acero se aplicarán los factores de sobrerresistencia conforme a la parte IV de este Reglamento.

#### 8.3.1.3. Discontinuidad fuera del plano de elementos sismorresistentes

Todos los componentes estructurales involucrados en la transferencia de esfuerzos provocados por la discontinuidad, incluido el diafragma, deben verificarse para la combinación más desfavorable de las solicitaciones propias y de las derivadas de la transferencia de esfuerzos.

Adicionalmente se debe verificar que la relación demanda-capacidad del nivel en que aparece la discontinuidad es como mínimo el 90% de dicha relación en el nivel inmediato superior.

> **Comentario C 8.3.1.3.** Discontinuidad fuera del plano de elementos sismorresistentes. La discontinuidad de un elemento vertical en su plano implica transferencia de esfuerzos a elementos en planos paralelos o en el mismo plano. En esa transferencia están involucrados otros componentes estructurales y, eventualmente, el diafragma. Todos ellos deben verificarse para la combinación más desfavorable de las solicitaciones propias y de las derivadas de la transferencia de esfuerzos. Se debe prestar atención a la conexión de los elementos verticales con el diafragma y, considerando que la plastificación debe desarrollarse preferentemente en los elementos verticales, las solicitaciones en los diafragmas deben ser mayoradas.
>
> La discontinuidad en el plano del elemento puede ser causa de una disminución local en la relación demanda-capacidad, que incrementaría la demanda de ductilidad local. Por eso es necesario limitar la posible reducción de la relación mencionada.

#### 8.3.1.4. Piso débil

Los componentes que producen la discontinuidad de rigidez o resistencia deben ser diseñados en condición elástica. Por lo tanto las solicitaciones reducidas obtenidas a partir de los Capítulos 6 y 7, deberán ser corregidas según:

$$ S_e = \frac{S_u\,R}{1{,}5} \tag{8.1} $$

Excepción: La condición anterior no se aplica a estructuras de hasta 2 pisos si la resistencia lateral del nivel inferior es al menos 65% de la resistencia lateral del nivel superior.

Para justificar la clasificación de la regularidad de resistencia en altura (Tabla 2.4, línea 5_a), la resistencia lateral es la suma de las resistencias de todos los componentes verticales del piso.

$$ V_n = \Sigma\, V_{n_i} \tag{8.2} $$

El proyectista debe presentar un estudio del mecanismo de plastificación para evaluar la resistencia lateral. Alternativamente se admite la determinación de V_{ni} según los procedimientos indicados en las partes II, III o IV de este Reglamento.

> **Comentario C 8.3.1.4.** Piso débil. El piso débil produce una concentración de la demanda de ductilidad en el nivel correspondiente. Para evitarla es necesario diseñar el nivel en condición elástica, salvo el caso de construcciones muy bajas.

### 8.3.2. Sistemas o componentes estructurales no considerados parte de la estructura sismorresistente

Los componentes o sistemas cuya participación en la resistencia para acciones sísmicas fuera considerada despreciable u omitida por cualquier motivo pero que forman parte de sistemas resistentes para otras acciones, deben ser verificados para las solicitaciones inducidas por la deformación de la estructura. En particular se debe verificar que el componente en cuestión es capaz de soportar la deformación última impuesta sin perder estabilidad y manteniendo su capacidad para el propósito al que está destinado.

> **Comentario C 8.3.2.** Sistemas o componentes estructurales no considerados parte de la estructura sismorresistente. Aunque la resistencia y rigidez de estos componentes fuera despreciable se debe considerar la influencia de su presencia con un doble propósito. En primer lugar el componente debe permanecer estable para las condiciones de deformación última que le impondrá la estructura sismorresistente cuando desarrolle la ductilidad prevista. En segundo lugar se debe tener en cuenta las posibles modificaciones de comportamiento de la estructura principal por su presencia.

### 8.3.3. Componentes o sistemas considerados no estructurales

Se deben comprobar las posibles influencias desfavorables de la interacción entre componentes o elementos considerados no estructurales y los elementos o componentes estructurales, durante la deformación de la construcción por las acciones sísmicas.

> **Comentario C 8.3.3.** Componentes o sistemas considerados no estructurales. En muchos sismos la interacción de elementos no estructurales ha producido modificaciones del comportamiento estructural que derivaron en daños estructurales importantes. Es el caso de los sismos de Caracas (1964), Lima (1972), San Juan (1977), Mendoza (1977) y (1985), entre otros. En ellos la tabiquería de relleno de bloques cerámicos huecos (Mendoza) y aún muebles de madera (Lima) modificaron de tal modo el comportamiento supuesto de la estructura que se produjeron daños importantes. En el caso de Lima el edificio de la Biblioteca de la Universidad de La Molina colapsó.
>
> Para la velocidad de la deformación que origina un sismo muchos materiales tienen un comportamiento totalmente diferente del que tienen en condiciones de cargas de aplicación lenta; tanto su rigidez como su resistencia son considerablemente mayores. Como consecuencia se convierten de hecho en parte de la estructura sismorresistente, aunque el proyectista, por razones reglamentarias o por propia decisión los haya excluido del modelo analítico.

### 8.3.4. Influencia de rellenos en pórticos

> **Comentario C 8.3.4.** Influencia de rellenos en pórticos. La presencia de rellenos de mampostería o de otros materiales, comúnmente considerados “no estructurales” modifica totalmente el funcionamiento estructural comparado con el de un pórtico libre. Se originan modos de falla diferentes al modo de flexión previsto habitualmente para los pórticos. Por lo tanto estos rellenos deben ser considerados cuidadosamente por el proyectista para evitar que la estructura tenga un comportamiento indeseable. Esta prevención alcanza a multitud de materiales aunque el relleno más común es la mampostería.
>
> La desvinculación estructural de los rellenos requiere normalmente que se provean espacios para permitir el movimiento relativo de los componentes, que generalmente deben ser sellados por las exigencias funcionales de la construcción. El proyectista, considerando la velocidad de deformación que impone la acción sísmica, debe garantizar que los sellos permitan el movimiento relativo sin originar esfuerzos significativos. El relleno del espacio con materiales compresibles del tipo del poliestireno expandido y similares es inaceptable desde este punto de vista.
>
> Cuando el relleno es solidario con la estructura se deben considerar los posibles modos de falla siguientes:
>
> a) Falla por corte de las piezas del pórtico en las zonas próximas a los nudos, debido a la concentración de esfuerzos que provoca la zona comprimida del muro (biela de compresión).
>
> b) Falla por corte de las piezas por el efecto de columna corta cuando los rellenos son parciales (antepechos o dinteles).
>
> c) Falla por corte de las columnas debido a la disminución de la altura libre causada por fallas por corte en juntas intermedias del panel de mampostería.
>
> d) Falla por compresión de las columnas debido al momento global (“momento de vuelco”) incrementado a consecuencia del aumento de rigidez del pórtico rigidizado.
>
> Es evidente que los elementos más críticos son las columnas y sobre ellas el proyectista debe concentrar su atención.
>
> Las disposiciones del Reglamento tienden a controlar estas fallas desfavorables pero se debe señalar que la solución es diseñar la estructura principal de modo que sea relativamente insensible a la presencia de la mampostería. Ello puede conseguirse si el plano que recibirá los rellenos tiene componentes (especialmente columnas) de suficiente rigidez y resistencia o si existen otros sistemas rígidos y resistentes en dirección paralela que puedan evitar la formación de mecanismos de plastificación desfavorables.
>
> Finalmente se llama la atención sobre la necesidad de respetar la coherencia entre el modelo de análisis estructural y la construcción que se analiza. La falta de coherencia entre ambos es la raíz de muchas fallas catastróficas de estructuras analizadas de acuerdo con la letra de los Reglamentos.

#### 8.3.4.1. Pórticos con relleno sin interferencias

Sólo se podrán prescindir de la influencia de los rellenos de mampostería cuando estén diseñados de modo que permitan la libre deformación del pórtico sin interferencias. Los rellenos, sus vínculos y en particular su estabilidad lateral se deberán verificar conforme al Capítulo 10.

#### 8.3.4.2. Pórticos con rellenos con interferencias

Cuando los rellenos interfieran con la estructura principal, el conjunto estructural deberá analizarse con y sin la presencia de los rellenos y será diseñada para la envolvente de ambas situaciones. En las zonas próximas a los nudos de las piezas concurrentes se debe comprobar la capacidad a corte para soportar los esfuerzos que provoque la acción del relleno.

### 8.3.5. Entrepisos sin vigas

Sólo se admiten como diafragmas. No se permiten como parte del sistema sismorresistente principal.

> **Comentario C 8.3.5.** Entrepisos sin vigas. Aunque muchos métodos de diseño para entrepisos sin vigas consideran el “pórtico equivalente” (CIRSOC 201, ACI 318), esta consideración debe limitarse al análisis para acciones verticales. La deformabilidad lateral de los sistemas de entrepisos sin vigas es demasiado grande como para que su estabilidad pueda garantizarse por el efecto de aporticamiento entre las columnas y la placa. Además es imposible soportar la concentración de ductilidad en la zona de la losa junto a la columna, como lo demuestran numerosos casos de colapsos. El terremoto de México 1985 es uno de ellos.
>
> Por consiguiente sólo son aceptables dentro de la estructura sismorresistente como diafragmas. Para las acciones horizontales la construcción debe tener un sistema resistente adicional, por ejemplo columnas empotradas en la fundación, pórticos, tabiques, triangulaciones, etc., adecuadamente ubicados.

## 8.4. Deformaciones

> **Comentario C 8.4.** Deformaciones. El control de deformaciones debe hacerse para la combinación de acciones más desfavorable en cada una de las direcciones de análisis.
>
> Las deformaciones obtenidas de los métodos de análisis elástico (estático, modal o lineal en el tiempo) se obtienen en el límite elástico para espectros reducidos y deben ser amplificadas para obtener las deformaciones últimas.

### 8.4.1. Control de la regularidad estructural

En cada dirección en estudio se determinarán los desplazamientos horizontales en los bordes más alejados y su promedio en cada nivel para verificar las condiciones de regularidad en planta según 2.6.1, aplicando la excentricidad accidental requerida.

> **Comentario C 8.4.1.** Control de la regularidad estructural. Se trata de la regularidad torsional para verificar el cumplimiento de las condiciones establecidas en la Tabla 2.3., que pueden incluir la necesidad de rediseñar la estructura. Según las condiciones de regularidad torsional se define la excentricidad accidental requerida en la Tabla 6.3.

### 8.4.2. Control de la distorsión horizontal de piso en las construcciones edilicias

Se ajustará a lo indicado para cada método o procedimiento: método estático (Cap. 6), procedimiento modal espectral o de respuesta lineal en el tiempo (Cap.7).

> **Comentario C 8.4.2.** Control de la distorsión horizontal de piso en las construcciones edilicias. El control de la distorsión horizontal de piso es fundamental en el diseño sísmico de edificios si se tiene en cuenta que en el campo inelástico el terremoto impone fundamentalmente deformaciones a la estructura y no fuerzas que quedan prácticamente bloqueadas luego de la fluencia de la estructura. Además la distorsión horizontal de piso está asociada a la supervivencia de elementos frágiles como particiones, ventanas, vidrieras, muebles, equipamiento o similares. Los límites establecidos son los aceptados internacionalmente y provienen de la experiencia de numerosos terremotos. Las condiciones establecidas en 6.4.2. se refieren principalmente a los edificios de arquitectura civil. Eventualmente el proyectista puede considerar los límites aplicables a otro tipo de instalaciones o construcciones.

### 8.4.3. Comprobación de las condiciones de regularidad en altura

Las distorsiones de los pisos sucesivos se emplearán para verificar las condiciones de regularidad en altura supuestas según 2.6.2.

> **Comentario C 8.4.3.** Comprobación de las condiciones de regularidad en altura. Se trata de la regularidad de rigidez para verificar el cumplimiento de las condiciones establecidas en la Tabla 2.4., que pueden incluir la necesidad de rediseñar la estructura.
>
> Se ha tomado la distorsión horizontal de piso media como un indicador de la regularidad vertical de la estructura, ya que es el único indicador aplicable por igual a todos los tipos estructurales y además es fácilmente comprobable.

### 8.4.4. Efecto P- Delta (Efecto de 2° orden)

Corresponden a las solicitaciones y deformaciones adicionales provocadas por las cargas gravitatorias sobre la estructura deformada por las acciones sísmicas.

> **Comentario C 8.4.4.** Efecto P- Delta (Efecto de 2° orden). Este efecto es significativo cuando los desplazamientos horizontales de la construcción son importantes en relación con las dimensiones de los componentes sismorresistentes verticales. En particular se trata de estructuras aporticadas con componentes de poca rigidez. Se debe cuidar especialmente el caso de entrepisos sin vigas, aun cuando éste sólo cumpla funciones de diafragma para las acciones horizontales.
>
> El procedimiento simplificado indicado (8.4.4.1. y 8.4.4.2.) proviene de reglamentos muy reconocidos.

#### 8.4.4.1. Consideración del efecto P-Delta

Los efectos P-Delta deberán tomarse en cuenta en las deformaciones y solicitaciones en los componentes cuando en algún nivel el coeficiente de estabilidad CE verifique la siguiente condición:

$$ CE = \frac{P_k\,\Delta_{sk}}{V_k\,h_{sk}}\,\frac{\gamma_r}{C_d} \ge 0{,}10 \tag{8.3} $$

Con

$$ P_k = \sum_{i=k}^{n} W_i \tag{8.4} $$

Cuando el valor del coeficiente de estabilidad CE supera el valor máximo dado por la expresión 8.5, la estructura es potencialmente inestable y debe ser rediseñada.

$$ CE_{MÁX} = \frac{0{,}5}{\beta\,C_d} < 0{,}25 \tag{8.5} $$

Donde β es la relación entre el corte de diseño y la capacidad a corte en los elementos ubicados entre el nivel k y el nivel k-1. En forma conservadora se admite tomar β = 1,0.

#### 8.4.4.2. Evaluación de los efectos P-Delta

Cuando el coeficiente de estabilidad CE sea mayor que 0.10 pero menor o igual que CE_{MÁX} el factor incremental relativo a los efectos P-D [sic; P-Delta] sobre los desplazamientos y solicitaciones en los componentes deberá ser determinado por medio de un análisis racional.

En forma alternativa se admite la forma simplificada de considerar los efectos P-Delta mediante la amplificación las deformaciones y los esfuerzos por el coeficiente de amplificación siguiente:

$$ \Psi = \frac{1{,}0}{(1{,}0 - CE)} \tag{8.6} $$

### 8.4.5. Efectos de martilleo, separaciones y juntas sísmicas

Para controlar los efectos de impacto entre construcciones adyacentes o entre cuerpos estructuralmente independientes de una misma construcción, se deberán proyectar y construir separaciones y juntas sísmicas de ancho suficiente.

> **Comentario C 8.4.5.** Efectos de martilleo, separaciones y juntas sísmicas. El propósito de la separación entre construcciones adyacentes o entre cuerpos de una misma construcción es lograr un mejor comportamiento sismorresistente y una evaluación más confiable de la respuesta de la construcción para la acción sísmica. Adicionalmente puede ser consecuencia de la necesidad de dividir la construcción para controlar otros efectos, como por ejemplo los originados por la temperatura o la retracción de fragüe.
>
> Por construcciones irregulares deben entenderse aquellas que:
>
> a) Tienen plantas en L, T, E, H o similares, cuando los entrantes superan el 25% del ancho del diafragma más angosto de la planta.
>
> b) Tienen sectores con distintas alturas, cuando la masa del cuerpo más elevado supera en 25% la masa del cuerpo más bajo. Se exceptúa el caso de partes de la construcción (Capítulo 10).
>
> c) Tienen condiciones de fundación muy diferentes en distintas partes de la construcción.

#### 8.4.5.1. Separación entre construcciones nuevas y existentes

Toda nueva construcción deberá proyectarse y construirse separada de las construcciones existentes.

Excepción: Se permitirá la continuidad de las construcciones adyacentes cuando se cumpla simultáneamente:

a) El conjunto estudiado como una única estructura espacial satisface todos los requerimientos del Reglamento.

b) La vinculación entre ambas construcciones tiene la capacidad necesaria para soportar las acciones resultantes de la unión.

c) Los niveles de los diafragmas horizontales difieren hasta el 30% del canto del componente vertical más débil en la dirección de la unión.

d) Los períodos propios de las construcciones adyacentes (supuestas independientes) difieren hasta el 15%.

> **Comentario C 8.4.5.1.** Separación entre construcciones nuevas y existentes. Cuando hay una construcción existente el esfuerzo por evaluar su comportamiento puede ser difícil o aún imposible. Por lo tanto para evitar efectos indeseables, como se ha comprobado en muchos sismos, es conveniente independizar la construcción nueva. La excepción atiende a contrapesar este criterio simplificador con los inconvenientes de una separación que crea problemas estructurales, de higiene y de desaprovechamiento de espacio.

#### 8.4.5.2. Separación de una construcción en bloques

Las construcciones irregulares en planta o elevación se proyectarán como cuerpos regulares por medio de separaciones sísmicas que deben cumplir lo indicado en 8.4.5.3, salvo que se compruebe satisfactoriamente la posibilidad de funcionamiento conjunto y se apliquen los procedimientos correspondientes de acuerdo a 2.7. No es necesario prolongar las juntas o separaciones por debajo del nivel de suelo (fundaciones) si éstas tienen por objeto la separación dinámica de las construcciones.

> **Comentario C 8.4.5.2.** Separación de una construcción en bloques. La principal razón para proponer la separación es lograr un funcionamiento más predecible de la construcción. También se trata de evitar posibles daños a los diafragmas en las zonas de conexión. Por último se trata de evitar las consecuencias de una deformabilidad excesiva de los diafragmas. Caben las mismas consideraciones que en C 8.4.5.1.
>
> Por otra parte la eventual ventaja de la desvinculación debe considerarse a la luz de algunos aspectos funcionales y constructivos importantes. El primero es el riesgo de que elementos o partes de la construcción, necesarios para la evacuación de un edificio, queden separados de la totalidad o parte de las áreas ocupadas. El segundo es que los elementos necesarios para transitar sobre las separaciones pueden ser de dimensiones muy importantes, debido a la separación requerida, con los inconvenientes correspondientes en cuanto a materialización, estanqueidad, etc.

#### 8.4.5.3. Dimensionamiento de separaciones y juntas sísmicas

La distancia Y_k de la construcción al eje medianero o al eje de la junta sísmica en cada nivel deberá cumplir simultáneamente las condiciones siguientes:

a) $$ Y_k \ge 1{,}05\,d_{ubk} \tag{8.7} $$

b) $$ Y_k \ge 2{,}5\,\text{cm} \tag{8.8} $$

En el caso de construcciones existentes, se define como eje de la junta sísmica a una línea que dista de dicha construcción:

c) $$ Y_{ke} \ge 2{,}5\,\text{cm} \tag{8.9} $$

d) $$ Y_{ke} \ge 1{,}05\,d_{ubke} \tag{8.10} $$

El subíndice “e” indica “existente”. En sustitución de la evaluación de los desplazamientos de la construcción existente se aceptará:

e) $$ Y_{ke} \ge 0{,}025\,h_k \tag{8.11} $$

El desplazamiento d_{ubk} es el máximo desplazamiento horizontal último de borde del nivel k de la construcción, reducido por γ_r.

$$ d_{ubk} = C_d\,d_{ebk} / \gamma_r \tag{8.12} $$

> **Comentario C 8.4.5.3.** Dimensionamiento de separaciones y juntas sísmicas. La definición del “eje de junta” es clara cuando se trata de bloques de una misma construcción. En el caso de construcciones nuevas junto a construcciones existentes se debe definir un “eje de junta” a partir de los desplazamientos probables de la construcción existente. Esa tarea puede ser demasiado engorrosa, por lo que se acepta la condición e) como variante.
>
> Se hace notar que en los distintos niveles el “eje de junta” no es necesariamente coplanar.
