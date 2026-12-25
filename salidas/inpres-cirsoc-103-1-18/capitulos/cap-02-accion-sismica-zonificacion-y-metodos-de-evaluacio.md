# Capítulo 2. Acción sísmica: zonificación y métodos de evaluación

*Reglamento INPRES-CIRSOC 103 Parte I-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 31–39; del PDF de Comentarios: 21–28.*

## 2.0. Simbología

N_i número de golpes del ensayo de penetración normalizado para el estrato i.

N_m número medio de golpes del ensayo de penetración normalizado.

S_{ui} resistencia al corte no drenada para el estrato i, en kPa.

S_{um} resistencia media al corte no drenada, en kPa.

T período fundamental de vibración de la construcción, en segundos.

T_2 período correspondiente al fin del tramo de aceleración constante del espectro de diseño, en segundos.

V_{si} velocidad de la onda de corte para el estrato i, en m/s.

V_{sm} velocidad media de la onda de corte, en m/s.

t_i espesor del estrato de suelo i, en m.

∆_{bk} diferencia entre desplazamientos horizontales correspondiente a cabeza y pie del nivel k, medidos en un borde de la construcción en la dirección analizada.

∆_{mk} promedio de la diferencia entre desplazamientos horizontales correspondiente a cabeza y pie del nivel k, medidos en bordes opuestos de la construcción en la dirección analizada.

∆_{mk+1} promedio de la diferencia entre desplazamientos horizontales correspondiente a cabeza y pie del nivel k+1, medidos en bordes opuestos de la construcción en la dirección analizada.

γ_r factor de riesgo.

## 2.1. Introducción

La acción sísmica se evaluará considerando la base de la construcción sometida a un movimiento representativo del terremoto de diseño.

El terremoto de diseño se define en función de la peligrosidad sísmica, de las condiciones del sitio y de la importancia de la construcción.

Se admiten para el análisis los métodos detallados en 2.7. El empleo de otros métodos requerirá la aprobación especial de la Autoridad de Aplicación.

## 2.2. Zonificación sísmica

El territorio nacional se divide en cinco zonas sísmicas de acuerdo con la peligrosidad sísmica existente en cada región. La Tabla 2.1 indica el nivel de peligrosidad asignado a cada zona y el mapa de la Figura 2.1 indica la zonificación.

En el Anexo A se detalla la zonificación asignada a cada circunscripción del territorio argentino. En la página web www.inpres.gov.ar ingresando con las coordenadas geográficas del sitio (latitud y longitud) se encuentra la zona sísmica correspondiente.

**Tabla 2.1. Peligrosidad sísmica**

| Zona sísmica | Peligrosidad |
|---|---|
| 0 | Muy reducida |
| 1 | Reducida |
| 2 | Moderada |
| 3 | Elevada |
| 4 | Muy elevada |

> **Comentario C 2.2.** Zonificacción sísmica. El peligro sísmico en el territorio nacional se define en función de estudios realizados hasta 1983. Se basa en la estimación de la energía liberada considerando la historia sísmica y los registros obtenidos desde los comienzos de la instrumentación en la República. Básicamente es la misma zonificación incluida en la versión 1983 de Reglamento INPRES- CIRSOC 103.
>
> Con el avance de estudios de microzonificación y de fallamiento, así como de la tasa de deformación de las fallas podrá modificarse esa zonificación en el futuro. Además podrán ponerse en vigencia factores de modificación por la proximidad a fallas, expresados en mapas específicos, como sucede, por ejemplo, en Estados Unidos.

## 2.3. Clasificación del sitio de emplazamiento de la construcción

> **Comentario C 2.3.** Clasificación del sitio de emplazamiento de la construcción. Todos los Reglamentos consideran la influencia del suelo sobre el efecto sísmico en la construcción. En versiones anteriores, esa influencia se relacionaba con la tensión admisible del suelo para diseñar las fundaciones. Sin embargo las investigaciones posteriores han demostrado que la influencia se relaciona con una masa más importante de suelo y no con un parámetro geotécnico de un estrato determinado. Se ha comprobado que para las construcciones comunes se debe considerar la influencia de los treinta metros superiores de suelo. Es por esto que se ha abandonado la expresión “Clasificación del suelo” de las versiones anteriores y en cambio se adopta la expresión “Clasificación del sitio” para caracterizar los espectros de diseño.

### 2.3.1. Influencia del suelo

Para la determinación de las acciones sísmicas de diseño, el sitio del emplazamiento se clasifica en seis categorías según las características de los suelos comprendidos en una profundidad de 30m desde la superficie de terreno natural.

La clasificación se basa en la velocidad media de la onda de corte V. A los efectos de la sm clasificación del sitio es suficiente la evidencia geológica, la información existente de estudios preliminares o de los realizados con motivo de la construcción en estudio. Es aceptable utilizar la correlación entre la velocidad de la onda de corte y el ensayo de penetración normalizado (SPT) o la resistencia al corte no drenada. La Tabla 2.2 presenta la clasificación de los sitios.

> **Comentario C 2.3.1.** Influencia del suelo, C 2.3.3. Clasificación de sitios con suelos estratificados. La propiedad más significativa para la clasificación del sitio es la velocidad media de propagación de ondas de corte para amplitudes pequeñas, V_{sm}. Sin embargo no siempre está disponible ese dato, por lo que se acepta la correlación con los resultados del ensayo de penetración estándar (SPT), para todos los suelos y con el de la resistencia al corte no drenado, S_{um}, para arcillas.
>
> Cuando el suelo es estratificado se utilizan valores medios resultantes de un promedio ponderado.
>
> Los sitios se clasifican en seis categorías desde la A a la F. Esta última (F), requiere estudios especiales por fenómenos de inestabilidad dinámica, como licuación o inestabilidad de taludes.
>
> El método presentado en el Reglamento aparece como de aplicación directa. Sin embargo hay aspectos que requieren interpretación y juicio ingenieril adicional.
>
> La clasificación del sitio debería reflejar las condiciones del suelo que modificarán el movimiento inducido en la estructura o una parte significativa de ella. Para estructuras que reciben el movimiento a través de fundaciones superficiales, como zapatas, plateas, pilotes, o estructuras en las que el movimiento del suelo es trasmitido por las paredes de subsuelos, es razonable clasificar el sitio en la base de los 30m de suelo bajo la superficie del terreno.
>
> Sitios con suelos muy heterogéneos y erráticos pueden conducir a estimaciones exageradas o insuficientes. En ellos se hace necesario densificar las exploraciones e interpretar los resultados con criterio ingenieril antes que aplicar mecánicamente las expresiones incluidas en 2.3.3.
>
> Por otro lado las construcciones sobre suelos en pendiente o roca basal en pendiente con superficie natural horizontal pueden requerir estudios cuidadosos porque la excitación del suelo puede variar a lo largo de la construcción. En esos casos pueden ser necesarios estudios específicos del sitio que incluyan la modelación tridimensional de la propagación de ondas. Lo mismo sucede cuando la topografía es muy variable. Esos estudios pueden requerir la intervención de especialistas.

### 2.3.2. Suelos que requieren evaluación específica del sitio (S_F)

a) Suelos vulnerables o propensos a falla, pérdida de la capacidad portante o colapso bajo acciones sísmicas.

b) Suelos potencialmente licuables de acuerdo a lo establecido en el ANEXO B.

c) Arcillas altamente sensitivas, suelos colapsables débilmente cementados.

d) Turbas o arcillas altamente orgánicas de más de 3m de espesor.

**Figura 2.1. Zonificación sísmica de la República Argentina.**

![](../figuras/fig-2.1.jpg)

*Descripción de la figura:* mapa de la República Argentina a escala 1:5.000.000, con las zonas sísmicas 0 a 4 en colores y el aviso «Consultar www.inpres.gov.ar». La zona 4 abarca el sur de San Juan y el norte de Mendoza. La rodean la zona 3 (oeste de La Rioja, resto de San Juan y centro de Mendoza) y la zona 2. Hay otra zona 3 en Salta y Jujuy, y una tercera en el oeste de Tierra del Fuego. El listado por departamento está en el Anexo A. La leyenda del mapa da:

| Zona | Peligrosidad sísmica | Aceleración máxima del suelo |
|---|---|---|
| 0 | Muy reducida | 0,04 g |
| 1 | Reducida | 0,10 g |
| 2 | Moderada | 0,18 g |
| 3 | Elevada | 0,25 g |
| 4 | Muy elevada | 0,35 g |

*Nota de transcripción: para las zonas 1 y 2 la leyenda del mapa (0,10 g y 0,18 g) no coincide con los valores a_s de la Tabla 3.1 (0,08 y 0,15). Los espectros de diseño se definen con la Tabla 3.1.*

e) Arcillas de muy alta plasticidad con espesores mayores a 8m e Índice Plástico mayor a 75

f) Arcillas de media o baja rigidez de espesores mayores a 15m.

g) Suelos expuestos a inestabilidad de taludes, laderas o terraplenes.

**Tabla 2.2. Clasificación del sitio – Influencia del suelo**

| Tipo espectral | Sitio | Descripción del perfil de suelos | Velocidad media de la onda de corte, V_{sm} (m/s) | Nº de golpes medio del ensayo de penetración normalizado, N_m | Resistencia media al corte no drenado, S_{um} (kPa) |
|---|---|---|---|---|---|
| Tipo 1 | S_A | Formación de roca dura, con presencia superficial y escasa meteorización. | >1500 | - | - |
| Tipo 1 | S_B | Formación de roca dura con pequeña capa de suelo denso y/o roca meteorizada <3m | 760 a 1500 | - | - |
| Tipo 1 | S_C | Formación de roca blanda o meteorizada que No cumple con S_A y S_B. Gravas y/o arenas muy densas. Suelo cohesivo pre-consolidado, muy duro. Gravas y/o arenas de densidad media. | 360 a 760 | >50 | >100 |
| Tipo 2 | S_D | Suelo cohesivo consistente, de baja plasticidad. Gravas y/o arenas de baja densidad. | 180 a 360 | 15 a 50 | 50 a 100 |
| Tipo 3 | S_E | Suelo cohesivo blando de baja plasticidad. | <180 | <15 | <50 |
| (no asignado) | S_F | Suelos dinámicamente inestables. Requieren estudios especiales. | (vacía) | (vacía) | (vacía) |

### 2.3.3. Clasificación de sitios con suelos estratificados

En suelos estratificados para la clasificación del sitio se podrá utilizar la velocidad media de la onda de corte V, el número de golpes del ensayo de penetración normalizado o la sm resistencia media al corte no drenada de acuerdo a las siguientes expresiones.

$$ V_{sm} = \frac{30}{\left[\Sigma\left(\dfrac{t_i}{V_{si}}\right)\right]} \tag{2.1} $$

$$ N_m = \frac{30}{\left[\Sigma\left(\dfrac{t_i}{N_i}\right)\right]} \tag{2.2} $$

$$ S_{um} = \frac{30}{\left[\Sigma\left(\dfrac{t_i}{S_{ui}}\right)\right]} \tag{2.3} $$

## 2.4. Clasificación de las construcciones según su destino y funciones

A los fines del diseño sismorresistente, las construcciones se agrupan de acuerdo con sus funciones y con la trascendencia que puedan tener eventuales daños o colapsos de las mismas en caso de ocurrencia de sismos. Para ello se define un factor de riesgo para valorar las acciones sísmicas.

> **Comentario C 2.4.** Clasificación de las construcciones según su destino y funciones. La clasificación de las construcciones según su destino existe desde las primeras versiones modernas de los reglamentos de diseño sísmico. Su propósito es garantizar que las construcciones se proyecten en función de un riesgo sísmico uniforme, es decir que las construcciones más importantes o más peligrosas puedan soportar sismos más intensos con el mismo desempeño que las pertenecientes a categorías de menor importancia. Se entiende así que el riesgo sísmico es función de la peligrosidad de la zona y de las consecuencias del colapso potencial. Se mantiene la clasificación en cuatro grupos de riesgo como en las versiones anteriores.
>
> La clasificación se basa en:
>
> a) El grado de ocupación.
>
> b) La necesidad de ocupación u operatividad inmediata luego de un sismo.
>
> c) El riesgo o valor del contenido.
>
> Los ejemplos que acompañan a la descripción de cada grupo se deben entender dentro del marco conceptual expuesto y considerando la influencia que la construcción en estudio pueda tener sobre construcciones vecinas o sobre sus medios de acceso. La clasificación se expresa en un factor de riesgo, γ_r, que luego se utilizará para modificar la demanda sísmica sobre la estructura.

### 2.4.1. Grupo A_o (γ_r = 1,5)

Construcciones, instalaciones y equipamientos que cumplen funciones esenciales o bien el colapso total o parcial podría producir efectos catastróficos sobre importantes sectores de la población. Son construcciones cuyas estructuras, instalaciones, equipamientos y accesibilidad deben mantenerse en funcionamiento luego de ocurrido un terremoto destructivo. Ejemplo de este grupo son: sectores y componentes radiactivos de instalaciones con potencias superiores a 20 MW; depósitos de gases o líquidos inflamables o tóxicos, áreas esenciales de aeropuertos, hospitales, centros policiales y de bomberos, centrales de comunicación y radioemisoras de alcance regional, centrales de energía de emergencia, construcciones para servicios sanitarios básicos (agua potable).

### 2.4.2. Grupo A (γ_r = 1,3)

Construcciones o instalaciones cuyo colapso tiene gran repercusión debido a la ocupación o el uso. Construcciones cuyo contenido es de gran valor o de gran importancia pública. Construcciones de uso público de más de 300m^2 y que permitan la presencia de más de 100 personas. Ejemplos de este grupo son: edificios de servicios médicos, estaciones de radio y de televisión, centrales telefónicas, oficinas de correos, edificios gubernamentales de dependencias nacionales, provinciales o municipales, escuelas, colegios, universidades, cines, teatros, estadios, templos, terminales de transporte de pasajeros, grandes comercios y grandes industrias, museos, bibliotecas, centrales de energía, plantas de bombeo.

Construcciones de importancia pública no incluidas en el grupo A_o; obras de infraestructura en general que afecten a áreas pobladas por más de 10000 habitantes. Construcciones cuyo colapso pueda afectar a construcciones incluidas en el grupo A_o. Depósitos de combustibles hasta 100m^3.

### 2.4.3. Grupo B (γ_r = 1,0)

Construcciones destinadas a vivienda unifamiliar o multifamiliar; hoteles, comercios e industrias no incluidos en el grupo A. Construcciones cuya falla puede afectar a una del grupo A. Obras de infraestructura primaria no incluidas en el grupo A.

### 2.4.4. Grupo C (γ_r = 0,8)

Construcciones o instalaciones aisladas con ocupación inferior a 10 personas que no estén incluidas en los grupos anteriores y que no afecten a construcciones incluidas en los grupos anteriores: depósitos y casillas aislados, establos; silos y tanques apoyados en el suelo, siempre que no se encuentren comprendidos dentro de las categorías anteriores por su contenido o ubicación; etc.

## 2.5. Aplicación de los requerimientos sismorresistentes

> **Comentario C 2.5.** Aplicación de los requerimientos sismorresistentes. Se considera que en la zona sísmica 0 – zona de peligrosidad sísmica muy reducida – la probabilidad de terremotos destructivos es suficientemente baja como para que se pueda aceptar que las estructuras capaces de soportar la acción de viento podrán tener un desempeño aceptable para eventos sísmicos. Sin embargo se establece un límite inferior para la capacidad resistente de la construcción. De ese modo la verificación puede ser expeditiva. El proyectista puede, simplemente, amplificar los efectos del viento hasta alcanzar el corte basal requerido.

### 2.5.1. Construcciones en Zonas 1, 2, 3 y 4

Para construcciones emplazadas en zonas sísmicas 1, 2, 3 y 4 se aplicarán íntegramente los requerimientos que establece el presente Reglamento.

### 2.5.2. Construcciones en Zona 0

a) Para las construcciones del grupo A_o será de aplicación todo lo establecido en el presente Reglamento.

b) Las construcciones de hasta 3 pisos o 12m de altura están eximidas de la aplicación del presente Reglamento.

c) Las construcciones de altura total superior a los 12m, diseñadas para los efectos del viento están eximidas de la aplicación del presente Reglamento si se cumplen simultáneamente las siguientes condiciones:

c_1) Han sido verificadas bajo los efectos del viento en las dos direcciones principales

c_2) La resultante en cada dirección de las fuerzas del viento es igual o mayor que el 1,5% del peso total de la construcción

c_3) El punto de aplicación de la fuerza resultante de la acción del viento se encuentra aproximadamente coincidente o por encima del centro de gravedad de la construcción.

Cuando no se cumplan los requisitos de c_1, c_2 y c_3 se deberá verificar la estructura bajo la acción de fuerzas horizontales aplicadas en los centros de gravedad de intensidad igual al 1,5% de los pesos respectivos y cumplir los requisitos sobre arriostramiento de fundaciones establecidos en el Capítulo 9.

## 2.6. Regularidad estructural

A los fines de seleccionar los procedimientos para la evaluación de la acción sísmica se debe valorar el grado de irregularidad de la estructura tanto en planta (Tabla 2.3.) como en altura (Tabla 2.4.). En la verificación de las condiciones de regularidad se considerarán efectos torsionales mediante una excentricidad adicional del 5% de la longitud de la planta perpendicular a la dirección de estudio.

> **Comentario C 2.6.** Regularidad estructural. Se reconoce que la “regularidad estructural” – concepto de difícil expresión cuantitativa – es una condición que garantiza la confiabilidad de la predicción de la respuesta de la construcción ante excitaciones sísmicas. Por lo tanto es un objetivo de diseño deseable. Así lo demuestra la experiencia de muchos terremotos, en particular los más recientes.
>
> En una estructura regular las demandas inelásticas producidas por movimientos sísmicos fuertes tienden a distribuirse bien en toda la estructura, resultando una dispersión de la disipación de energía y del daño. En estructuras irregulares el comportamiento inelástico puede concentrarse en las zonas de irregularidad resultando en una rápida falla de los elementos estructurales correspondientes. Adicionalmente algunas irregularidades introducen solicitaciones imprevistas en la estructura, frecuentemente no consideradas por los diseñadores cuando detallan el sistema resistente. Por último los métodos de análisis elástico empleados típicamente para el análisis estructural a menudo no pueden predecir bien la distribución de las demandas sísmicas en estructuras irregulares, conduciendo al diseño inadecuado en las zonas de irregularidad. Por estas razones los requerimientos están orientados a propiciar que las construcciones tengan configuraciones regulares y a prohibir irregularidades grandes en construcciones próximas a fallas activas, donde se esperan movimientos sísmicos muy fuertes y demandas inelásticas extremas.
>
> La regularidad tiene influencia sobre la elección del método de análisis pero también tiene influencia sobre la confiabilidad de sus resultados. Por eso y aunque en el Reglamento se vincula la regularidad con la elección del método de análisis, es necesario considerar el diseño para lograr disminuir las irregularidades.
>
> La clasificación se basa en el estudio de las deformaciones del sistema resistente, considerado como estructura espacial, y en condiciones geométricas. Todas ellas son de evaluación sencilla pero deben ser interpretadas conceptualmente. Es obvio que las deformaciones son los primeros resultados del análisis para evaluar y que si los resultados no son satisfactorios el proyectista debiera rediseñar la estructura para mejorarla.
>
> Las condiciones de regularidad torsional en planta y de regularidad de rigidez en altura son particularmente importantes y se ha considerado necesario limitar la irregularidad en las zonas sísmicas 3 y 4 para las construcciones más importantes desde el punto de vista sísmico, esto es, las de altura superior a tres niveles. Esto quiere decir que, si los resultados del análisis demuestran que la irregularidad es excesiva, el proyectista debe rediseñar la estructura para reducirla.
>
> Se llama la atención sobre la necesidad de interpretar conceptualmente las condiciones de regularidad, sin intentar interpretaciones límite o forzadas para encajar la construcción en determinada categoría. Antes bien el proyectista debería, en la duda, aplicar el criterio más restrictivo.

### 2.6.1. Regularidad en planta

La regularidad en planta se evaluará a través de la Tabla 2.3 que tiene en cuenta la regularidad torsional, la trayectoria de las acciones horizontales hasta las fundaciones y la perpendicularidad de los elementos resistentes.

**Tabla 2.3. Condiciones de regularidad en planta**

| Línea | Condiciones | Ver Sección |
|---|---|---|
| 1_a | Son estructuras torsionalmente regulares o con irregularidad torsional baja cuando en todos los niveles o masas se cumple: Δ_{bk}/Δ_{mk} ≤ 1,2 | |
| 1_b | Son estructuras con irregularidad torsional media cuando en algún nivel o masa se cumple: 1,2 < Δ_{bk}/Δ_{mk} ≤ 1,4 | |
| 1_c | Son estructuras con irregularidad torsional extrema cuando en algún nivel o masa se cumple: Δ_{bk}/Δ_{mk} ≥ 1,4 | 2.6.3- a) |
| 2_a | Son estructuras regulares cuando los elementos resistentes para acción sísmica son continuos en altura y el esfuerzo se mantiene en un único plano vertical | |
| 2_b | Son estructuras irregulares todos los casos no incluidos en 2_a | 2.6.3- b) |
| 3_a | Son estructuras regulares los sistemas formados por elementos perpendiculares o con doble simetría | 3.2 |
| 3_b | Son estructuras irregulares todos los casos no incluidos en 3_a | 3.2. |
| 4_a | Son estructuras regulares de esquinas entrantes cuando la proyección de la planta se extiende más allá de la esquina entrante una longitud menor al 15% de las dimensiones de la planta en las direcciones de análisis | |
| 4_b | Son estructuras irregulares de esquinas entrantes todas aquéllas no incluidas en 4_a | 2.6.3. e) |

> **Comentario C 2.6.1.** Regularidad en planta. La Tabla 2.3 indica en qué circunstancias una construcción debe ser diseñada como irregular en planta para el propósito de este Reglamento. Un edificio puede tener una forma geométrica simétrica sin entrantes o alas pero aún ser clasificado como irregular en planta por la distribución vertical de masas o de elementos resistentes. Una causa importante de irregularidad es la falta de coincidencia entre los centros de masa y de rigidez, que provoca movimientos torsionales en la construcción. En consecuencia se atiende a varios aspectos para definir la regularidad en planta:
>
> • Regularidad torsional (Líneas 1_a, 1_b y 1_c de la Tabla 2.3):
>
> Importancia de movimientos torsionales cuando se aplican fuerzas en el centro de masas de cada nivel. En estructuras complejas es difícil definir el centro de rigidez en cada nivel. Por eso se ha preferido comparar los desplazamientos relativos de piso de los bordes de la construcción con el desplazamiento promedio. Es obvio que esta comparación sólo puede hacerse cuantitativamente luego de un primer análisis estructural; aunque el proyectista puede, según su experiencia, estimar configuraciones más o menos favorables.
>
> • Continuidad de los elementos resistentes (Líneas 2_a y 2_b de la Tabla 2.3):
>
> Se refiere a la coplanaridad en altura de todos los componentes de cada elemento resistente. En muchos casos las necesidades de proyecto funcional o estético llevan a desplazar los componentes a un plano paralelo respecto de la ubicación en los niveles adyacentes. Esta configuración crea acciones perpendiculares al plano del elemento que no son cuantificables fácilmente y, lo más grave, crean discontinuidades que tienden a concentrar las demandas de ductilidad.
>
> • Ortogonalidad o simetría de los elementos resistentes (Líneas 3_a y 3_b de la Tabla 2.3):
>
> Cuando los elementos no son ortogonales o no son doblemente simétricos es difícil predecir los planos principales de la construcción, sobre los que idealmente se aplicaría la acción sísmica en el método estático. Más importante aún es que hay un fuerte acoplamiento entre los movimientos en dos direcciones ortogonales, por lo que el método estático es inaplicable. Por último es difícil garantizar una distribución razonablemente uniforme de la demanda inelástica en esos casos.
>
> La figura C 2.1. ejemplifica las condiciones indicadas.
>
> **Figura C 2.1. Regularidad en planta**
>
> ![](../figuras/fig-C2.1.jpg)
>
> *Descripción de la figura:* tres partes.
>
> a) Evaluación de la regularidad torsional: plantas superpuestas de los niveles K-2, K-1 y K, con la del nivel K desplazada y girada. Se marcan los desplazamientos relativos de los bordes Δ_{bk mín} y Δ_{bk máx} y el promedio Δ_{mk} = (Δ_{bk máx} + Δ_{bk mín})/2. Regularidad: Δ_{bk}/Δ_{mk} ≤ 1,2. Irregularidad media: 1,2 < Δ_{bk}/Δ_{mk} ≤ 1,4. Irregularidad extrema: Δ_{bk}/Δ_{mk} ≥ 1,4.
>
> b) Ortogonalidad y simetría: cuatro plantas con tabiques. Son regulares las que tienen los tabiques en dos direcciones perpendiculares, tabiques perpendiculares más cuatro a 45° en las esquinas, y la hexagonal con tres tabiques en lados alternados. Es irregular la que tiene tabiques oblicuos sin simetría.
>
> c) Definición de desplazamiento y retranqueo: edificio en perspectiva con los elementos E_1 y E_2. «d_1 es el desplazamiento paralelo al plano del elemento E_1. d_2 es el retranqueo en el plano del elemento E_2.»

### 2.6.2. Regularidad en altura

La regularidad en altura se evaluará a través de la Tabla 2.4 que tiene en cuenta la distribución de la rigidez, las masas y la resistencia.

**Tabla 2.4. Condiciones de regularidad en altura**

| Línea | Condiciones | Ver Sección |
|---|---|---|
| 1_a | Son estructuras regulares o con irregularidad baja en rigidez cuando en todos los niveles o masas se cumple: Δ_{mk} ≤ 1,4 Δ_{mk+1} | |
| 1_b | Son estructuras con irregularidad de rigidez media cuando en algún nivel se cumple: 1,4 Δ_{mk+1} < Δ_{mk} ≤ 1,7 Δ_{mk+1} | |
| 1_c | Son estructuras con irregularidad de rigidez extrema cuando en algún nivel se cumple: 1,7 Δ_{mk+1} ≤ Δ_{mk} | 2.6.3- a) |
| 2 | Son estructuras con regularidad de masas cuando las masas de cada nivel varían menos de 30% respecto de los niveles adyacentes ⁽¹⁾ | 2.7.2. |
| 3 | Son estructuras con regularidad geométrica cuando en todos los niveles la dimensión horizontal del sistema resistente varía menos del 30% respecto de los niveles adyacentes | |
| 4_a | Son estructuras regulares cuando los elementos verticales son continuos en altura o los retranqueos en su plano son inferiores a la longitud del elemento. Las dimensiones de los componentes son constantes o crecientes hacia abajo | |
| 4_b | Son estructuras irregulares todos los casos no incluidos en 4_a | 2.6.3- b), 2.6.3- c) |
| 5_a | Son estructuras regulares en resistencia cuando en todos los niveles la resistencia lateral es superior al 80% de la resistencia del nivel inmediato superior | 2.6.3.d) |
| 5_b | Son estructuras irregulares todos los casos no incluidos en 5_a (piso débil) | 2.6.3.a), 2.6.3.d) |

⁽¹⁾ Se excluyen los techos livianos (peso propio inferior a 1,5 kN/m^2) o cuerpos salientes incluidos en el Capítulo 10.

> **Comentario C 2.6.2.** Regularidad en altura. La Tabla 2.4 indica en qué circunstancias una estructura debe ser considerada irregular en altura. Las irregularidades en altura afectan la respuesta en los distintos niveles e inducen fuerzas en esos niveles que son significativamente diferentes de la distribución asumida por el método estático establecido en el Capítulo 6. Las irregularidades en la configuración vertical de la construcción se pueden resumir en los siguientes aspectos:
>
> • Regularidad de rigidez (Líneas 1_a, 1_b y 1_c de la Tabla 2.4):
>
> Puede suceder que la altura de un nivel o las dimensiones de los componentes del sistema sean muy diferentes de las correspondientes de los niveles adyacentes. Aunque en la literatura es frecuente relacionar este concepto con la “rigidez de piso” en este Reglamento se ha preferido vincularlo con la regularidad de la deformada del sistema, representado por los desplazamientos relativos de los sucesivos niveles. Esto es así por dos motivos. El primero es que lo que interesa es el comportamiento del sistema, antes que el de los elementos individuales. El segundo es que es difícil evaluar la rigidez de piso en estructuras con fuerte acoplamiento entre pisos, como es el caso de estructuras con tabiques, como es la práctica frecuente en nuestro país.
>
> • Regularidad de masas (Línea 2 de la Tabla 2.4):
>
> Esta condición es fácil de comprender y su evaluación es muy sencilla.
>
> • Regularidad de dimensiones horizontales (Línea 3 de la Tabla 2.4):
>
> Esta condición se refiere a las dimensiones del sistema resistente, no a las dimensiones físicas de la construcción. Es decir que se deben considerar las distancias entre los elementos extremos. Las diferencias de las distancias entre los elementos resistentes ocasionan irregularidades de la rigidez torsional de la construcción. Las diferencias en las dimensiones físicas están más relacionadas con diferencias de masas, consideradas en el punto anterior.
>
> • Configuración vertical de los elementos resistentes (Líneas 4_a y 4_b de la Tabla 2.4):
>
> La tabla presenta dos aspectos a considerar. Uno es la continuidad de dimensiones de los componentes de los elementos: si los componentes son uniformes en altura o sus dimensiones crecientes desde arriba hacia abajo (esto es, siguiendo la ley de distribución de esfuerzos de la construcción completa) la construcción se considera regular.
>
> El otro aspecto es la continuidad de configuración de los elementos verticales. En ocasiones es necesario producir retranqueos en el plano de los elementos, por ejemplo desplazando un tabique en un nivel respecto de los niveles adyacentes en la dirección del plano del elemento. La construcción se puede considerar regular si el retranqueo es inferior a la longitud del elemento.
>
> Ambas condiciones deben cumplirse simultáneamente para que la construcción se considere regular.
>
> • Regularidad de resistencia lateral (Líneas 5_a y 5_b de la Tabla 2.4):
>
> Por resistencia lateral se entiende la resistencia para el esfuerzo de corte global a soportar por la construcción. La condición tiende a evitar la aparición de niveles o pisos débiles en los que se concentrarían las demandas inelásticas.
>
> La resistencia lateral en cada nivel es la suma de las resistencias a corte de los elementos resistentes. Sin embargo debe prestarse atención a las condiciones de vínculo interno que pueden limitar la capacidad a corte de los componentes verticales. Es el caso de columnas, por ejemplo, que para desarrollar toda su capacidad a corte dependen de la capacidad a flexión de las vigas.
>
> Esta condición es crítica para construcciones de cierta altura porque el piso débil suele ser causa de daños muy graves, en muchas ocasiones el colapso.
>
> **Figura C 2.2. Regularidad en altura**
>
> ![](../figuras/fig-C2.2.jpg)
>
> *Descripción de la figura:* esquemas en elevación.
>
> - a) Regularidad de rigidez. Regular: Δ_{mk} ≤ 1,4 Δ_{mk+1}. Irregularidad media: 1,4 Δ_{mk+1} ≤ Δ_{mk} ≤ 1,7 Δ_{mk+1}. Irregularidad extrema: Δ_{mk} > 1,7 Δ_{mk+1}.
> - b) Regularidad de masas: 0,7 ≤ W_k/W_{k+1} ≤ 1,3.
> - c) Regularidad geométrica: 0,7 ≤ L_k/L_{k+1} ≤ 1,3, con L_k la dimensión horizontal en el nivel k.
> - d) Regularidad de resistencia: V_{uk}/V_{uk+1} ≥ 0,80.
> - e.1) Regularidad de elementos: tabique continuo en toda la altura (H_E = H); tabique cuya longitud crece hacia abajo (L_k > L_{k+1}); tabique con un retranqueo en su plano, L_R, menor que la longitud del elemento, L_E.
> - e.2) Irregularidad de elementos: tabique que no llega al nivel superior (H_E < H); tabique cuya longitud disminuye hacia abajo (L_k < L_{k+1}, L_1 < L_2); tabique con un retranqueo L_R mayor que la longitud del elemento L_E.

### 2.6.3. Exigencias adicionales a las construcciones irregulares

a) Se debe rediseñar la estructura para reducir la irregularidad en las construcciones y zonas indicadas en 8.3.1.1.

b) Los componentes que soportan elementos discontinuos deben diseñarse para las solicitaciones que resultan de agotar la capacidad de los elementos interrumpidos (ver 8.3.1.2.)

c) Se debe verificar la transferencia de esfuerzos entre el elemento interrumpido y él o los elementos que reciben los esfuerzos (ver 8.3.1.3.)

d) La resistencia del piso se evalúa según 8.3.1.4

e) Se deben verificar la rigidez y la resistencia de los diafragmas

## 2.7. Métodos para la evaluación de la acción sísmica

La elección del procedimiento y el nivel mínimo de análisis a utilizar se realizarán teniendo en cuenta el destino de la construcción, la altura y el grado de regularidad.

### 2.7.1. Verificación simplificada

Los procedimientos aproximados para la determinación de las acciones sísmicas y de análisis estructural que se establecen en el Capítulo 4, son aplicables a los edificios comunes pertenecientes a los grupos B y C cuya estructura sismorresistente se compone exclusivamente de muros.

> **Comentario C 2.7.1.** Verificación Simplificada. La verificación simplificada es un procedimiento expeditivo aplicable a construcciones poco esbeltas y con una estructuración regular de muros. Los criterios de aplicación deben ser interpretados en sentido restrictivo. La única verificación es la resistencia a corte de los muros.

### 2.7.2. Método estático

El método estático consiste en la representación de la acción sísmica mediante un sistema de fuerzas estáticas equivalentes proporcionales a las cargas gravitatorias y a una forma supuesta del primer modo de vibración. Se admite para todas las construcciones hasta 3 niveles o de altura menor que 9m. Se admite también para construcciones que cumplan las condiciones indicadas en la Tabla 2.5.

**Tabla 2.5. Condiciones para la aplicación del método estático**

| Zona sísmica | Altura máxima de la construcción (m): A_o | Altura máxima (m): A | Altura máxima (m): B | Regularidad en planta, Tabla 2.3 – Línea: A_o | Regularidad en planta: A | Regularidad en planta: B | Regularidad en altura, Tabla 2.4 – Línea: A_o | Regularidad en altura: A | Regularidad en altura: B |
|---|---|---|---|---|---|---|---|---|---|
| 3 y 4 | 12 | 30 | 45 | 1_a, 3_a, 4_a | 1_b, 4_a | 1_b | 1_a, 2, 3, 5_a | 1_b, 2, 3, 5_a | 1_b, 2, 3, 5_a |
| 0\*, 1 y 2 | 16 | 45 | 60 | 1_b | 1_b | 1_b | 1_a, 2, 3 | 1_b, 2, 3 | 1_b, 2, 3 |

(*) Construcciones de la zona 0 para las que es exigible la aplicación completa del reglamento.

La altura de la construcción se mide desde el nivel más alto del terreno circundante hasta la última masa. Las masas se definen conforme a 3.6.1 y 3.6.2.

> **Comentario C 2.7.2.** Método Estático, C 2.7.3. Métodos dinámicos. La Tabla C 2.7.1. [sic; es la Tabla C 2.1, al final de este Comentario] muestra los métodos aplicables en cada caso según las condiciones de regularidad establecidas en 2.6.
>
> El método estático representa la acción sísmica por un conjunto de fuerzas horizontales paralelas a la dirección en estudio y aplicadas a cada una de las masas que componen la construcción. El análisis se realiza en dos direcciones independientemente y supone que tanto los desplazamientos como los movimientos torsionales en cada dirección están desacoplados, es decir, que no se influyen mutuamente. Por consiguiente no es aplicable a estructuras irregulares en planta, o con períodos de vibración muy próximos para cada una de las direcciones si los centros de masa y rigidez son casi coincidentes.
>
> El análisis modal espectral supone que la respuesta a la excitación sísmica se puede representar por la superposición de las respuestas individuales a cada uno de los modos de vibración, cuya excitación estaría dada por la aceleración espectral correspondiente a su período. Originalmente se lo limitó al análisis de estructuras simétricas para que el análisis se pudiera limitar a un grado de libertad por masa, en las que la respuesta para cada una de las direcciones se pudiera considerar independiente. Hoy, con la difusión de computadoras personales potentes y de programas de análisis espacial es posible independizarse de esa limitación. En consecuencia generalmente se utilizará un modelo tridimensional, con tres grados de libertad, dos traslaciones y una rotación, por masa.
>
> Ambos métodos se basan en la simplificación de considerar la plastificación de la estructura por medio de un factor de modificación de la respuesta R aplicado al espectro de diseño elástico. Esto supone que la estructura puede plastificar más o menos uniformemente en toda su extensión. Por consiguiente son inaplicables cuando la estructura presenta irregularidades que puedan provocar demandas de ductilidad concentradas en pocos lugares o niveles. Las acciones torsionales son consideradas del mismo modo por ambos métodos. La diferencia fundamental entre ambos métodos consiste en la distribución de fuerzas en altura. Mientras que el método estático se basa en la influencia del primer modo de vibración, con alguna corrección para tomar en cuenta el segundo modo en estructuras de período largo, el análisis modal espectral permite evaluar la influencia de todos los modos de vibración de la estructura.
>
> El comportamiento no lineal de las estructuras complejas sólo puede ser evaluado adecuadamente por medio de métodos de análisis no lineal estáticos o dinámicos. En este último caso se trata de la integración directa de las ecuaciones de movimiento. Estos métodos se utilizan principalmente en los trabajos de investigación y su utilización requiere la justificación exhaustiva de las hipótesis y del modelo empleado, así como de la validez de los resultados. La principal utilidad de su aplicación a casos concretos, también posible hoy con las computadoras disponibles entre los profesionales, es el seguimiento de la secuencia de plastificación para poder corregir las demandas de ductilidad excesivas.
>
> En los comentarios de los capítulos 6 y 7 se amplían consideraciones sobre la aplicación de cada uno de los métodos.
>
> **Tabla C 2.1. Aplicabilidad de los métodos de análisis estructural**
>
> | Tipo de regularidad | Condición de regularidad | Línea | Caso | Zonas 3 y 4: A_o | Zonas 3 y 4: A | Zonas 3 y 4: B | Zonas 0, 1 y 2: A_o | Zonas 0, 1 y 2: A | Zonas 0, 1 y 2: B |
> |---|---|---|---|---|---|---|---|---|---|
> | Regularidad en planta, Tabla 2.3. | 1 Torsional | 1_a | Regular | E | E | E | E | E | E |
> | Regularidad en planta, Tabla 2.3. | 1 Torsional | 1_b | Irregularidad media | D | E | E | E | E | E |
> | Regularidad en planta, Tabla 2.3. | 1 Torsional | 1_c | Irregularidad extrema | R | R | R | R | D | D |
> | Regularidad en planta, Tabla 2.3. | 2 Continuidad de elementos | 2_a | Regular | E | E | E | E | E | E |
> | Regularidad en planta, Tabla 2.3. | 2 Continuidad de elementos | 2_b | Irregular | E | E | E | E | E | E |
> | Regularidad en planta, Tabla 2.3. | 3 Ortogonalidad | 3_a | Regular | E | E | E | E | E | E |
> | Regularidad en planta, Tabla 2.3. | 3 Ortogonalidad | 3_b | Irregular | E | E | E | E | E | E |
> | Regularidad en planta, Tabla 2.3. | 4 Esquinas entrantes | 4_a | Regular | E | E | E | E | E | E |
> | Regularidad en planta, Tabla 2.3. | 4 Esquinas entrantes | 4_b | Irregular | D | D | E | E | E | E |
> | Regularidad en altura, Tabla 2.4. | 1 Rigidez | 1_a | Regular | E | E | E | E | E | E |
> | Regularidad en altura, Tabla 2.4. | 1 Rigidez | 1_b | Irregularidad media | D | E | E | D | E | E |
> | Regularidad en altura, Tabla 2.4. | 1 Rigidez | 1_c | Irregularidad extrema | R | R | R | R | D | E |
> | Regularidad en altura, Tabla 2.4. | 2 Masas | (vacía) | Regular | E | E | E | E | E | E |
> | Regularidad en altura, Tabla 2.4. | 2 Masas | (vacía) | Irregular | D | D | D | D | D | E |
> | Regularidad en altura, Tabla 2.4. | 3 Dimensiones horizontales | (vacía) | Regular | E | E | E | E | E | E |
> | Regularidad en altura, Tabla 2.4. | 3 Dimensiones horizontales | (vacía) | Irregular | D | D | D | D | D | E |
> | Regularidad en altura, Tabla 2.4. | 4 Retranqueos en su plano | 4_a | Regular | E | E | E | E | E | E |
> | Regularidad en altura, Tabla 2.4. | 4 Retranqueos en su plano | 4_b | Irregular | E | E | E | E | E | E |
> | Regularidad en altura, Tabla 2.4. | 5 Resistencia horizontal | 5_a | Regular | E | E | E | E | E | E |
> | Regularidad en altura, Tabla 2.4. | 5 Resistencia horizontal | 5_b | Irregular | R | R | R | R | D | E |
>
> **E**: Método Estático; **D**: Métodos Dinámicos; **R**: Rediseñar la Estructura
>
> *Nota de transcripción: esta tabla, orientativa, no coincide en todo con la Tabla 2.5 del Reglamento, que es la obligatoria. Por ejemplo, para el grupo A_o en zonas 3 y 4 la Tabla 2.5 exige la línea 3_a, y aquí la línea 3_b figura con método estático; y para el grupo B en zonas 0, 1 y 2 exige las líneas 2 y 3, y aquí el caso irregular figura con método estático.*

### 2.7.3. Métodos dinámicos

Las construcciones que no cumplen las condiciones enunciadas en la sección anterior deben ser analizadas por los métodos dinámicos del Capítulo 7. Se admite el empleo de estos métodos en cualquier caso.

El empleo de métodos dinámicos es también obligatorio cuando el período fundamental de vibración T es mayor que el triple del valor de T_2 (ver 3.5.1.1) correspondiente a la zona sísmica y al tipo espectral del sitio.
