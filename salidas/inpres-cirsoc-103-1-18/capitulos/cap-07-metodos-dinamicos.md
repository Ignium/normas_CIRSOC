# Capítulo 7. Métodos dinámicos

*Reglamento INPRES-CIRSOC 103 Parte I-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 73–77; del PDF de Comentarios: 51–54.*

## 7.0. Simbología

C_a parámetro característico del espectro de diseño.

C_d factor de amplificación de deformaciones.

C_m ordenada espectral reducida para el modo m.

R factor de reducción.

S_{am} ordenada espectral correspondiente al período del modo m.

T período fundamental de la construcción.

V_{od} corte basal obtenido del análisis dinámico.

V_{odi} corte basal obtenido del análisis dinámico para el acelerograma i.

V_{oe} corte basal obtenido del método estático.

a_{máx} aceleración máxima del acelerograma.

d_e desplazamiento elástico de la construcción.

d_{em} desplazamiento elástico de la construcción para el modo m.

d_u desplazamiento último de la construcción.

d_{um} desplazamiento último de la construcción para el modo m.

d_{ubk} desplazamiento horizontal último del nivel k, medido en el borde más desfavorable de la construcción.

d_{ubk-1} desplazamiento horizontal último del nivel k-1, medido en el borde más desfavorable de la construcción.

h_{sk} altura del nivel o piso k.

∆_{sk} diferencia entre desplazamientos horizontales correspondiente a cabeza y pie del nivel k, medidos en el borde más desfavorable de la construcción.

γ_r factor de riesgo.

θ_{sk} distorsión horizontal de piso del nivel k.

## 7.1. Generalidades

Este reglamento considera los siguientes procedimientos para análisis dinámico: modal espectral, de respuesta lineal en el tiempo.

> **Comentario C 7.1.** Generalidades. La utilización de métodos dinámicos se ha visto favorecida por la difusión de programas de análisis que los incluyen como rutina. Sin embargo se debe considerar que los aspectos más delicados de estos métodos siguen siendo la validez del modelo y la interpretación de los resultados. En ellos se debe centrar la atención del proyectista. Este requisito es tanto mayor cuanto más complejo es el método.
>
> En todos los casos se requiere la comparación de los resultados con los que corresponden a la aplicación del método estático (Cap. 6), como un modo de evitar errores gruesos.

### 7.1.1. Aplicación de la excitación sísmica

La excitación sísmica se supondrá actuando en los apoyos del modelo vibratorio, según las direcciones indicadas en el Capítulo 3.

Adicionalmente deberá considerarse la acción sísmica vertical en componentes de acuerdo a lo establecido en 6.3 y 3.5.2.

> **Comentario C 7.1.1.** Aplicación de la excitación sísmica. El criterio es consistente con la práctica consagrada en el mundo. En la mayoría de los casos prácticos será suficiente considerar un movimiento común a todos los apoyos. Sin embargo ciertas estructuras muy extensas pueden requerir la aplicación de movimientos independientes en los diferentes apoyos.

### 7.1.2. Modelo vibratorio de análisis

Para propósito de análisis se admite considerar estructura con base fija. Alternativamente se permite considerar deformabilidad del suelo de fundación.

Deberá incluir un número de grados de libertad dinámicos acorde con las características de la estructura para representar convenientemente los modos naturales más significativos de la repuesta dinámica. Las masas asociadas a los grados de libertad se determinarán según lo establecido en el Capítulo 3.

El modelo estructural deberá considerar el carácter espacial de la estructura. En estructuras con diafragmas rígidos incluirá dos grados de libertad traslacionales y un grado de libertad rotacional por diafragma. Las estructuras sin diafragmas rígidos deberán modelarse con grados de libertad adicionales para representar la influencia de los movimientos relativos entre las masas.

Las masas en estructuras de edificios se podrán discretizar en los niveles de losas de entrepiso y techo y, cuando se considere la interacción suelo estructura, a nivel de platea o manto de fundación.

Los grados de libertad dinámicos asociados con rotaciones alrededor de ejes horizontales deberán ser especialmente tenidos en cuenta en las estructuras que requieran la consideración del acoplamiento dinámico entre desplazamientos verticales y horizontales para su evaluación. Se empleará la condición establecida en la Sección 6.6 para determinar esa necesidad.

El modelo analítico debe incluir todos los elementos que puedan restringir la deformación de la construcción, sean reglamentariamente considerados estructurales o no (ver 8.3.).

> **Comentario C 7.1.2.** Modelo vibratorio de análisis. Se llama la atención sobre aspectos a considerar por el proyectista para garantizar la validez de los resultados. El modelo debe ser representativo de las deformaciones de la estructura. En muchos casos sólo la utilización de varios modelos permite evaluar una envolvente de situaciones.

### 7.1.3. Determinación de la respuesta

Para la determinación de la respuesta puede aplicarse cualquier procedimiento, siempre que esté fundado en los principios de la dinámica estructural. El proyectista debe justificar la aplicabilidad del método, la validez del modelo y la validez de los resultados.

## 7.2. Procedimiento modal espectral

El procedimiento modal espectral consiste en el análisis de un modelo matemático lineal de la estructura para determinar las aceleraciones, fuerzas y desplazamientos máximos resultantes de la respuesta dinámica al movimiento del suelo representado por el espectro de diseño. Cuando la estructura presente doble simetría e irregularidad torsional baja (renglón 1_a, Tabla 2.3) se admite analizar cada dirección por separado con modelos planos.

> **Comentario C 7.2.** Procedimiento modal espectral. El análisis modal es aplicable para calcular la respuesta lineal elástica de estructuras con múltiples grados de libertad. Se basa en el hecho de que la respuesta es la superposición de las respuestas de los modos individuales. Cada modo tiene su propia deformada, la forma modal, su período y su propio amortiguamiento. En consecuencia la respuesta de la estructura puede ser modelada por la respuesta de un número de vibradores de un solo grado de libertad, cada uno representativo de cada modo y la excitación que el sismo induce en cada uno. Para ciertos tipos de amortiguamiento esta representación es matemáticamente exacta. Para las estructuras reales la experiencia ha mostrado que el uso del análisis modal, con vibradores de un solo grado de libertad y amortiguamiento viscoso proporciona una aproximación suficiente para la respuesta elástica real.
>
> El propósito del análisis modal es obtener la máxima respuesta para cada uno de los modos importantes, las que luego se superponen apropiadamente. Esta superposición debe tomar en cuenta que los máximos de cada modo no son simultáneos.
>
> Se debe tener en cuenta que los métodos de superposición proporcionan resultados en valor absoluto y los valores máximos resultantes para distintos esfuerzos no son simultáneos. Por lo tanto se debe considerar cuidadosamente la simultaneidad y la influencia del sentido de los esfuerzos en los resultados.

### 7.2.1. Determinación de los modos naturales de vibración

Para la determinación de los modos naturales de vibración, se admitirá que los materiales se comportan en forma lineal elástica. Para la rigidez de elementos de hormigón y mampostería se considerarán las secciones fisuradas de acuerdo con lo establecido en las Partes II y III de este Reglamento.

> **Comentario C 7.2.1.** Determinación de los modos naturales de vibración. Las condiciones establecidas corresponden a la excitación de sismos que demandarán deformaciones importantes, si bien se trata de evaluar el comportamiento elástico de la estructura. Por eso los períodos pueden ser significativamente mayores que los que se obtienen de mediciones en edificios reales para excitaciones ambientales o artificiales de pequeña amplitud. En gran medida ello se debe a la presencia de cerramientos frágiles que durante un sismo importante quedarán dañados.

### 7.2.2. Determinación de la respuesta

La ordenada espectral para cada modo se determinará mediante:

$$ C_m = S_{am}\,\gamma_r / R \tag{7.1} $$

> **Comentario C 7.2.2.** Determinación de la respuesta. El análisis del modelo tiene dos etapas: el análisis modal, que es la determinación de las formas, los factores de participación y los períodos correspondientes a cada modo; y la superposición modal, que es la resultante de la acción conjunta de los modos excitados según el espectro de diseño.
>
> Una de las causas de error más comunes es la introducción de los pesos en lugar de las masas, cuando el programa requiere tal información por separado, los períodos son aumentados por un factor aproximado de 3. Otra fuente de error frecuente es el sistema de unidades, en particular con programas de origen norteamericano. En consecuencia se llama la atención al proyectista sobre la necesidad de familiarizarse con el programa que utiliza e investigar cuidadosamente las unidades que utiliza, la fuente de las que el programa determina las masas y la pertinencia de los datos que introduce.
>
> La expresión [7.1] es consistente con la idea de que la ductilidad se desarrolla uniformemente en la estructura, ya que aplica la misma reducción a la excitación de todos los modos. Por lo tanto es necesario que se considere esta cuestión al analizar los resultados. Se supone que el resultado final proporciona la información correspondiente al límite elástico de la estructura.

### 7.2.3. Modos a considerar

Se incluirán todos los modos significativos. Esta condición es satisfecha si los modos considerados representan la contribución de al menos el 90% de la masa total de la construcción para cada una de las direcciones analizadas.

> **Comentario C 7.2.3.** Modos a considerar. En rigor las estructuras tienen un número de grados de libertad mucho mayor que el que es posible representar en el modelo. A su vez el número de modos que proporciona un cierto modelo es suficientemente grande como para que muchas veces sea conveniente, o aún necesario, limitar el número de los que se considera en la determinación de la respuesta. El criterio establecido, considerar un número de modos que movilice al menos el 90% de la masa total, es consistente con la práctica internacional y, además, es lógico si se considera la precisión con la que se puede evaluar la acción sísmica.

### 7.2.4. Superposición modal

Para obtener el efecto total en una dirección de análisis, se utilizará el procedimiento de superposición cuadrática completa (CQC). Si los períodos de los modos a superponer están separados más del 10% del valor sucesivo se puede aplicar la superposición cuadrática simple (SSRS: raíz cuadrada de la suma de los cuadrados de los efectos modales).

> **Comentario C 7.2.4.** Superposición modal. La superposición modal debe tomar en consideración la probabilidad de simultaneidad de los máximos de respuesta de los distintos modos. En reglamentos anteriores se incluyó la suma de valores absolutos de la respuesta de todos los modos y la superposición cuadrática simple (raíz cuadrada de la suma de cuadrados de las respuestas individuales). Claramente la primera es extremadamente pesimista y se ha considerado conveniente eliminarla, siguiendo las tendencias de los últimos reglamentos.
>
> Cuando existan modos cuyos períodos difieran entre sí en menos del 10% no es confiable la aplicación de la superposición cuadrática (SSRS). El método CQC se puede aplicar en todos los casos. La mayoría de los programas disponibles hoy tienen incluidos ambos métodos.

### 7.2.5. Solicitaciones mínimas

Cuando el corte basal obtenido mediante el análisis modal espectral sea inferior al 85% del corte basal obtenido por el método estático (según 6.2.), las solicitaciones de diseño obtenidas por el método modal espectral se modificarán por el factor:

$$ 0{,}85\,V_{oe} / V_{od} \tag{7.2} $$

> **Comentario C 7.2.5.** Solicitaciones mínimas. Esta disposición es consistente con la práctica aceptada y tiene por objeto evitar errores gruesos en el modelo de análisis dinámico, así como detectar comportamientos anómalos de la estructura.

### 7.2.6. Torsión Accidental

Para cada dirección de análisis, los efectos torsionales se tendrán en cuenta mediante el desplazamiento de las masas una distancia igual a la excentricidad accidental definida en el artículo 6.2.4.2.

> **Comentario C 7.2.6.** Torsión accidental. Se aplica el mismo procedimiento simplificado que el del método estático (6.2.4.2.) para evaluar la influencia de la torsión accidental.

### 7.2.7. Deformaciones

Las deformaciones (θ_{sk}) se determinan a partir de los desplazamientos últimos de la construcción (d_u), obtenidos como superposición de los desplazamientos últimos de cada modo (d_{um}) según el artículo 7.2.4.

Los desplazamientos últimos de la construcción en el modo m (d_{um}) se obtendrán de los desplazamientos elásticos de dicho modo (d_{em}), multiplicados por el factor de amplificación de deformaciones C_d y divididos por el factor de riesgo (γ_r). Los desplazamientos elásticos en el modo m (d_{em}) provienen del análisis estructural con los espectros elásticos reducidos por el factor de reducción R, según indica la expresión [7.1].

$$ d_{um} = C_d\,d_{em} / \gamma_r \tag{7.3} $$

La distorsión horizontal de piso θ_{sk} provocada por la excitación sísmica se define como:

$$ \theta_{sk} = (d_{ubk} - d_{ubk-1})/h_{sk} = \Delta_{sk}/h_{sk} \tag{7.4} $$

La distorsión se evaluará considerando el desplazamiento del borde más desfavorable de la construcción.

La distorsión horizontal de piso máxima calculada no excederá los valores límites indicados en 6.4.2.

## 7.3. Procedimiento de respuesta lineal en el tiempo

El procedimiento de respuesta lineal en el tiempo consiste en el análisis de un modelo matemático lineal de la estructura para determinar su respuesta en el tiempo, a través de la integración numérica como respuesta, a la excitación de acelerogramas compatibles con los espectros de diseño de cada sitio.

> **Comentario C 7.3.** Procedimiento de respuesta lineal en el tiempo. La respuesta de la estructura se obtiene por integración numérica de las ecuaciones de movimiento para un acelerograma que representa el movimiento del suelo. El acelerograma se presenta digitalizado en una serie de pasos suficientemente cortos comparados con el período de la estructura, habitualmente del orden de 1/100 s. Comenzando con el paso inicial se resuelven los desplazamientos de los grados de libertad de la estructura paso a paso en forma incremental. Esto requiere un esfuerzo computacional considerable, hoy posible con las PC y los programas disponibles. Sin embargo la interpretación de los resultados, que incluye un volumen grande de información, es la parte más trabajosa e importante del proceso.
>
> La principal ventaja de este procedimiento, con relación a la superposición modal espectral es que pueden obtenerse valores reales de la respuesta para un terremoto determinado.
>
> Esto incluye desplazamientos, deformaciones, solicitaciones e incluso características dependientes del desplazamiento, como puede ser el amortiguamiento. Sin embargo esta respuesta es altamente dependiente de las características particulares del terremoto considerado y pequeñas diferencias entre dos acelerogramas aparentemente iguales pueden producir grandes diferencias en la respuesta. Por eso es indispensable analizar la estructura para un número significativo de acelerogramas que cubran adecuadamente el espectro de diseño. Obviamente esto aumenta aún más el trabajo computacional y de interpretación de resultados. En lo posible los acelerogramas deben proceder de registros de terremotos reales, aunque pueden utilizarse acelerogramas generados artificialmente. Hoy se dispone de un número importante de tales registros.
>
> Cuanto mayor es la complejidad del método de análisis más experiencia y dedicación requiere la interpretación de sus resultados. Un caso en el que este método es conveniente es la evaluación del comportamiento de estructuras con aislación de base, para las que el análisis modal puede proveer resultados envolventes de solicitaciones pero no predice adecuadamente los desplazamientos.

### 7.3.1. Acelerogramas a utilizar

Las características de cada acelerograma a emplear serán tales que se satisfagan las siguientes condiciones:

a) La aceleración máxima será:

$$ a_{máx} \ge \gamma_r\,C_a \tag{7.5} $$

b) Para los periodos comprendidos entre 0,2 T y 1,5 T, la media de las ordenadas de los espectros de respuestas para los acelerogramas analizados no será inferior que la ordenada correspondiente al espectro de diseño establecido en el Capítulo 3 amplificadas por γ_r.

Se aplicará un mínimo de tres acelerogramas. Cuando no se dispongan de registros de terremotos, podrán utilizarse acelerogramas obtenidos por simulación numérica que cumplan las mismas condiciones que los registros reales. Cuando la construcción se ubique en zonas próximas a fallas se deberán incluir acelerogramas con pulsos largos e intensos de aceleración.

> **Comentario C 7.3.1.** Acelerogramas a utilizar. Se proporciona un modo para controlar la representatividad de los acelerogramas en relación con el terremoto de diseño, expresado por el espectro de diseño de este Reglamento.

### 7.3.2. Solicitaciones

Las solicitaciones requeridas surgirán de promediar las correspondientes a las obtenidas por la aplicación de cada acelerograma reducidas por R.

Cuando el corte basal obtenido mediante el análisis de respuesta en el tiempo V_{odi} de cada acelerograma sea inferior al 85% del corte basal obtenido por el método estático (según 6.2.), las solicitaciones para cada acelerograma se obtendrán modificando el correspondiente parámetro de respuesta por el factor:

$$ 0{,}85\,V_{oe} / V_{odi} \tag{7.6} $$

> **Comentario C 7.3.2.** Solicitaciones. Con las solicitaciones requeridas se verificará la capacidad de la estructura en estado límite último que corresponda. El límite establecido para el corte basal tiene por objeto controlar errores en el modelo o en su procesamiento.

### 7.3.3. Torsión Accidental

Para cada dirección de análisis, los efectos torsionales se tendrán en cuenta mediante el desplazamiento de las masas una distancia igual a la excentricidad accidental definida en el artículo 6.2.4.2.

> **Comentario C 7.3.3.** Torsión accidental. Se aplica el mismo procedimiento simplificado que el del método estático (6.2.4.2.) para evaluar la influencia de la torsión accidental.

### 7.3.4. Deformaciones

Los desplazamientos elásticos (d_e) surgirán de promediar los correspondientes a los obtenidos por la aplicación de cada acelerograma reducidos por R.

Para el control de deformaciones (θ_{sk}) se utilizarán los desplazamientos últimos de la construcción (d_u). Estos se obtienen a partir de los desplazamientos elásticos (d_e), multiplicados por el factor de amplificación de deformaciones (C_d) y reducidos por el factor de riesgo (γ_r).

$$ d_u = C_d\,d_e / (R \cdot \gamma_r) \tag{7.7} $$

*Nota de transcripción: así figura en el original. La expresión divide por R, aunque el texto de este artículo define d_e como desplazamientos ya reducidos por R; las expresiones análogas [6.17] y [7.3] no incluyen ese divisor.*

La distorsión horizontal de piso θ_{sk} provocada por la excitación sísmica se define como:

$$ \theta_{sk} = (d_{ubk} - d_{ubk-1})/h_{sk} = \Delta_{sk}/h_{sk} \tag{7.8} $$

La distorsión se evaluará considerando el desplazamiento del borde más desfavorable de la construcción.

La distorsión horizontal de piso máxima calculada no excederá los valores límites indicados en 6.4.2.
