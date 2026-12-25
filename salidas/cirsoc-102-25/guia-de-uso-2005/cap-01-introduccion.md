# 1. Introducción

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 1–6.*

La naturaleza del viento y sus efectos han cobrado un importante papel en el diseño de edificios y otras estructuras, y el objetivo es establecer diseños por cargas de viento para prevenir accidentes y reducir daños a la propiedad a un nivel aceptable. Para lograr este objetivo, la investigación internacional es permanente y se trabaja en diferentes áreas. En el Anexo a este Capítulo, se puede encontrar información acerca de las Comisiones Internacionales de Trabajo sobre Cargas de Viento, y una selección de Bibliografía Técnica básica.

### 1.1. OBJETIVO DE LA GUÍA

El objetivo de esta guía es proporcionar orientación en el uso de las disposiciones sobre cargas de viento del Reglamento CIRSOC 102-2005, y además brindar el listado de títulos que fueron los antecedentes base de este Reglamento, junto con otros adicionales que se han detallado en el Capítulo de Referencias y en los Comentarios de este Reglamento. También contiene dos temas importantes: ejemplos resueltos y preguntas formuladas frecuentemente.

Esta guía presenta diez ejemplos resueltos. En los cálculos se brindan detalles suficientes de cargas de viento para ayudar al lector a interpretar adecuadamente las disposiciones del Reglamento CIRSOC 102-2005. Los Capítulos, Tablas y Figuras de este Reglamento se citan con frecuencia en esta Guía, y para evitar repeticiones se darán sus números correspondientes, sin referencia adicional. Es necesario disponer de un ejemplar de este Reglamento para seguir los ejemplos y trabajar con esta guía.

### 1.2. LIMITACIONES

Los posibles errores o limitaciones de este Reglamento dependen directamente del conocimiento exacto de los parámetros y factores utilizados en los algoritmos que definen las cargas de viento para aplicaciones de diseño:

Velocidad básica de viento V  
Factor de exposición K_z  
Efecto topográfico K_{zt}  
Factor de direccionalidad K_d  
Factor de efecto de ráfaga G  
Coeficientes de presión y fuerza:

C_p, (GC_{pf}) para SPRFV  
(GC_p) para C & R  
(GC_{pi})

Las limitaciones de uso de cada uno de ellos en este Reglamento se tratan brevemente a continuación.

#### 1.2.1. Evaluación de la velocidad de viento

La estimación de la velocidad básica del viento depende de la longitud y calidad de los registros de viento y del modelo estadístico utilizado. La calibración del anemómetro, el registro preciso de la altura del instrumento y la asignación adecuada de la rugosidad del terreno circundante pueden afectar la calidad de los datos de velocidades de viento. Además, un conjunto más extenso de datos proporciona una estimación estadística más confiable. En el desarrollo del mapa de velocidades de viento de la Figura 1 se aplicó la distribución de Gumbel, para una velocidad básica asociada a un período de recurrencia de 50 años y con una probabilidad anual de ser superada de 0,02.

El presente Reglamento da una descripción más realista de las velocidades de viento que la edición previa. Quizás la limitación más seria es que las velocidades de viento de diseño no están referidas a la dirección, y las anomalías potenciales se definen solamente en términos de regiones especiales de viento. Estas regiones especiales incluyen cadenas montañosas, gargantas o valles de ríos. En estas regiones se pueden encontrar vientos inusuales debidos a efectos orográficos o a la canalización del viento. Este Reglamento permite estudios climatológicos regionales y consultas con ingenieros especialistas, meteorólogos y/o la autoridad jurisdiccional para evaluar cualquier anomalía en el viento que pueda conducir a velocidades mayores.

Los vientos provenientes de tornados no se incluyen en el desarrollo del mapa de velocidades básicas de viento en virtud de su rara ocurrencia. Los tornados intensos pueden tener velocidades de viento a nivel del terreno en el rango de 65 a 90 m/s; sin embargo, la probabilidad anual de ocurrencia de este rango de velocidades de viento puede ser menor que 10^{-5} (intervalo de recurrencia medio de más de 100.000 años). Si resulta necesario, las estructuras especiales y los refugios contra tormentas se pueden diseñar para resistir tornados.

#### 1.2.2. Limitaciones en la evaluación de la respuesta estructural

Dado que la mayoría de los edificios y otras estructuras se pueden tratar como estructuras rígidas, el factor de efecto de ráfaga especificado en este Reglamento es adecuado. Para edificios y otras estructuras dinámicamente sensibles, se da un factor de efecto de ráfaga. La formulación de un factor de efecto de ráfaga G_f es principalmente para edificios y no siempre es aplicable a estructuras. Se debe notar que este factor se basa en la respuesta de golpeteo al viento longitudinal.

El desprendimiento de vórtices está casi siempre presente con los cuerpos cilíndricos. Se puede convertir en un problema cuando la frecuencia del desprendimiento de vórtices es cercana o igual a la frecuencia de los primero y segundo modos transversales de la estructura. La intensidad de la excitación se incrementa con la relación de aspecto (altura - ancho o longitud - ancho) y disminuye con el aumento de amortiguación estructural. Las estructuras con bajo amortiguamiento y con una relación de aspecto de 8 ó más, pueden ser propensas a una excitación por vórtices perjudicial. Si resulta posible la aparición de excitación torsional o transversal al viento, se debe buscar el consejo de un especialista.

Otra limitación con respecto a la evaluación de la respuesta estructual es que este Reglamento no define velocidades de viento de diseño aceptables para estados de servicio (deformación por flexión, oscilación dinámica). En la Tabla C-3 de los Comentarios se dan los factores de conversión para determinar las velocidades de viento apropiadas para intervalos de recurrencia media de 5 a 500 años.

#### 1.2.3. Limitaciones en la forma de edificios y otras estructuras

Los coeficientes de presión y fuerza se han obtenido de ensayos en túnel de viento y, en cantidad limitada, de ensayos a escala natural. Este Reglamento contiene coeficientes de presión y fuerza para las formas de edificios más comunes. Estos coeficientes se obtuvieron a partir de ensayos en túnel de viento de capa límite atmosférica o se emplearon exitosamente en la práctica por largo tiempo. No se incluyen muchas de las formas estructurales, (formas Y, T, L) o edificios elevados escalonados. Esta información se puede hallar en las fuentes que se indican en la Tabla A.3

Si para una misma forma se encuentran en la bibliografía valores diferentes de coeficientes de presión, se recomienda usar los valores de este Reglamento, por cuanto han sido cuidadosamente revisados a través del proceso de consenso.

El Proyectista o Diseñador Estructural puede usar los valores disponibles en la bibliografía cuando los coeficientes para una forma específica no se dan en este Reglamento. Sin embargo, además del juicio prudente, se aconseja tener en cuenta las siguientes consideraciones:

1. Fueron los coeficientes obtenidos de ensayos adecuados en túnel de viento de capa límite turbulenta (BLWT) o fueron generados bajo condiciones de flujo relativamente suave?  
2. Se debe considerar necesariamente el tiempo promedio que se usó para determinar si los coeficientes se pueden aplicar directamente a la evaluación de cargas de diseño o si necesitan modificarse.  
3. Se debe establecer la velocidad de viento de referencia y la categoría de exposición bajo la cual se generan los datos para computar adecuadamente la presión dinámica q.  
4. Si se usa un enfoque envolvente, los coeficientes deben ser apropiados para todas las direcciones de viento. Sin embargo, si se indica un enfoque direccional, entonces se debe indagar la aplicabilidad de los coeficientes como una función de la dirección de viento. Una limitación importante en el uso de los coeficientes direccionales, es que no se pudo verificar su adecuación para direcciones de viento diferentes de las normales.

## Anexo al capítulo 1.

**COMISIONES INTERNACIONALES**

Los miembros de las Comisiones de Trabajo de Cargas de Viento de Estados Unidos y Canadá, que se presentan en Tabla A.1. y A.2. desarrollaron las disposiciones sobre cargas de viento que luego fueron votadas y aprobadas mediante un proceso de consenso.

**Tabla A.1. Miembros de la Comisión de Trabajo sobre Cargas de Viento del ASCE 7 (1989-1995)**

| Miembros de la Comisión | Institución | Localidad |
|---|---|---|
| Dr. Kishor C. Mehta, Presidente | Texas Tech University | Lubbock, TX |
| Dr. Jack E. Cermak | Colorado State University | Fort Collins, CO |
| Dr. Ahsan Kareem | University of Notre Dame | Notre Dame, IN |
| Mr. Gill Harris | CECO Building Systems | Columbus, MS |
| Dr. Richard D. Marshall ⁽*⁾ | Wind Research Services | Poolesville, MD |
| Dr. Dale C. Perry | Texas A&M University | College Station, TX |
| Mr. Herb Saffir | Herbert S. Saffir Consulting Engineers | Coral Gables, FL |
| Mr. Thomas Smith | National Roofing Contractors Association | Rosemont, IL |
| Dr. Ted Stathopoulos | Concordia University | Montreal, Canadá |
| Mr. Rick Vognild | Southern Building Code Congress International | Birmingham, AL |

⁽*⁾ Anteriormente con el National Institute of Standards and Technology, Gaithersburg, MD.

**Tabla A.2. Miembros de la Comisión de Trabajo sobre Cargas de Viento del ASCE 7 (1995-1998)**

Lawrence G. Griffis, Presidente

Howard S. Burton, James M. Delahay, Bradford K. Douglas, Gillian S. Harris, Peter A. Irwin, Ahsan Kareem, James R. McDonald, Joseph J. Messersmith, Jr., Dale C. Perry, Jon A. Peterka, Timothy A. Reinhold, Don R. Scott, Thomas L. Smith, Eric Stafford, Theodore Stathopoulos, Peter J. Vickery, Richard A. Vognild.

**BIBLIOGRAFÍA TÉCNICA BÁSICA**

Durante las últimas tres décadas se ha publicado una importante cantidad de bibliografía sobre ingeniería de viento. La mayor parte de ésta se encuentra en forma de trabajos de investigación en el Journal of Wind Engineering and Industrial Aerodynamics, Journal of Structural Engineering, Journal of the American Society of Civil Engineers, Proceedings of the International Conference on Wind Engineering (un total de nueve), Proceedings of the U.S. National Conferences on Wind Engineering (un total de ocho), Proceedings of the U.S. Asia-Pacific Conferences on Wind Engineering (un total de cuatro), y Proceedings of the European-African Conferences on Wind Engineering (dos). La bibliografía es extensa y erudita, sin embargo no se encuentra siempre en un formato que puedan usar los profesionales en la práctica.

Existen diversos libros de texto, manuales, normas y códigos, informes y trabajos que contienen material que puede ser usado para determinar cargas de viento. En la Tabla A.3 se presenta una lista de referencias seleccionadas, ordenadas por tema. En el Capítulo 4 se pueden encontrar referencias más detalladas sobre estos temas.

**Tabla A.3. Biblografía Técnica**

| Temas | Material de Referencia Seleccionado |
|---|---|
| Efectos del viento en edificios y estructuras | Simiu y Scanlan (1996); Lawson, vols. 1 y 2 (1980); Cook, vols. 1 y 2 (1985); Liu (1991); Dyrbye y Hansen (1996); Newberry y Eaton (1974); Holmes y Melbourne (1990); Homes [sic], Melbourne y Walker (1990); Holmes (2001). |
| Normas y códigos extranjeros | National Building Code of Canada NRCC (1995a, 1995b); Australian Standard AS1170.2 (1989); British Standard BS6399 (1995); Eurocode Draft (1994); ISO (1997); Australian/New Zealand Standard AS/NZS 1170.2 (2001). |
| Ensayos en túnel de viento | Reinhold (1982); ASCE (1987) |
| Investigación general sobre viento | Davenport (1979, 1978); ASCE (1961); Cermak (1977); Simiu (1981). |
| Coeficientes de presión y fuerza | ASCE (1961); Hoerner (1965); ASCE (1997). |
| Tornados, diseño de refugios | Minor, McDonald y Metha (1977); FEMA 83-A (1980); Minor (1982); Mc Donald (1983); FEMA 320 (1999); FEMA 361 (2000). |
| Protocolo de resistencia al impacto | SBCCI (1999); ASTM E1886-97; E1996-01; Miami/Dade County Building Code Compliance Office Protocol PA201-94 y PA203-94. |
