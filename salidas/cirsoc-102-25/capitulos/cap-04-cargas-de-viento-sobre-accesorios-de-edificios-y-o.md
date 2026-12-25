# Capítulo 4. Cargas de viento sobre accesorios de edificios y otras estructuras (SPRFV) – procedimiento direccional

*Reglamento CIRSOC 102-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 117–152.*

## 4.1. Alcance

### 4.1.1. Tipos de estructura

Este capítulo se aplica a la evaluación de cargas de viento sobre accesorios de edificios (tales como estructuras y equipamiento sobre azoteas) y otras estructuras de todas las alturas (tales como paredes libres llenas, carteles libres llenos, chimeneas, tanques, carteles abiertos, entramados planos simples y torres reticuladas) usando el Procedimiento Direccional.

Los pasos necesarios para la evaluación de cargas de viento sobre accesorios de edificios y otras estructuras se muestran en Tabla 4.1-1. Los pasos requeridos para la evaluación de cargas de viento en el SPRFV de silos y tanques cilíndricos están en Tabla 4.1-2.

Nota para el usuario: El Capítulo 4 se usa para evaluar presiones de viento sobre los SPRFV de paredes libres llenas, carteles libres llenos, chimeneas, tanques, carteles abiertos, entramados planos simples y torres reticuladas. Las cargas de viento sobre estructuras y equipamiento ubicados en la parte superior de cubiertas se pueden evaluar de las disposiciones de este capítulo. Las presiones de viento se calculan usando expresiones específicas basadas en el Procedimiento Direccional.

**Tabla 4.1-1. Pasos para calcular las cargas de viento sobre SPRFV de equipamientos sobre superficies de cubiertas y otras estructuras**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad de viento $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de efecto de ráfaga, $G$, ver artículo 1.9.<br>• Factor de altitud del terreno, $K_e$, ver artículo 1.12. |
| 4 | Obtener el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica, $q_z$ o $q_h$, ver expresión (1.13-1). |

**Tabla 4.1-1 (Cont.). Pasos para calcular las cargas de viento sobre SPRFV de equipamientos sobre superficies de cubiertas y otras estructuras**

| Paso | Descripción |
|---|---|
| 6 | Obtener el coeficiente de fuerza, $C_f$, o de presión (GC):<br>• carteles libres llenos o paredes libres llenas, Figura 4.4-1,<br>• chimeneas, tanques, equipamiento sobre azoteas, Figura 4.5-1,<br>• carteles abiertos, entramados, Figura 4.5-2,<br>• torres reticuladas, Figura 4.5-3,<br>• coeficiente combinado para equipos en cubierta, $(GC_r)$, ver artículo 4.5.1,<br>• coeficiente para paneles solares en cubierta, $(GC_{rn})$, ver artículo 4.5.3 y 4.5.4 o<br>• coeficiente para paneles solares en el terreno, $(GC_{gn})$ y $(GC_{gm})$, ver artículo 4.5.5. |
| 7 | Calcular la fuerza de viento, $F$:<br>• expresión (4.4-1) para carteles y paredes,<br>• expresión (4.5-2) y expresión (4.5-3) para estructuras y equipamiento sobre cubiertas,<br>• expresión (4.5-1) para otras estructuras, (4.5-8) para paneles solares en el terreno. |

**Tabla 4.1-2. Pasos para calcular las cargas de viento sobre SPRFV de recipientes cilíndricos circulares verticales, silos y tanques**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad de viento $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de efecto de ráfaga, $G$, ver artículo 1.9.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11.<br>• Factor de altitud del terreno, $K_e$, ver artículo 1.12. |
| 4 | Obtener el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica, $q_h$, ver expresión (1.13-1). |
| 6 | Obtener el coeficiente de fuerza en paredes, ver artículos 4.5.2.1 y 4.5.2.4. |
| 7 | Obtener el coeficiente de presión externa $(GC_p)$ en cubiertas y superficies inferiores, si está elevado, ver artículos 4.5.2.2 y 4.5.2.3. |
| 8 | Calcular la fuerza de viento, $F$, o presión, $p$:<br>• expresión (4.5-1) para paredes,<br>• expresión (4.5-4) para cubiertas. |

### 4.1.2. Condiciones

Una estructura cuyas cargas de viento de diseño se evalúan de acuerdo con este artículo debe cumplir con la totalidad de las siguientes condiciones:

1. La estructura es de forma regular, como se define en el artículo 1.2; y

2. La estructura no tiene características de respuesta que la hagan objeto de cargas transversales de viento, desprendimiento de vórtices, inestabilidad debida a galope y flameo; y no tiene un sitio de emplazamiento para el cual los efectos de canalización o el golpeteo en la estela debido a obstrucciones a barlovento, requieran consideración especial.

### 4.1.3. Limitaciones

Las disposiciones de este capítulo toman en consideración el efecto de amplificación de carga causado por ráfagas en resonancia con vibraciones en la dirección del viento de estructuras flexibles.

Las estructuras que no cumplan con los requisitos del artículo 4.1.2 o tengan características de respuesta o formas inusuales, se deben diseñar recurriendo a bibliografía reconocida que documente tales efectos de carga de viento o deben usar los procedimientos especificados en el Capítulo 6.

### 4.1.4. Protección

No se permiten reducciones en la presión dinámica debidas a la aparente protección brindada por edificios y otras estructuras o características del terreno

## 4.2. Requisitos generales

### 4.2.1. Parámetros de carga de viento especificados en Capítulo 1

Los siguientes parámetros de carga de viento se deben adoptar de acuerdo con el Capítulo 1:

• Velocidad básica de viento V, en m/s, artículo 1.5.

• Factor de direccionalidad de viento, K_d, artículo 1.6.

• Categoría de exposición, artículo 1.7.

• Factor topográfico, K_{zt}, artículo 1.8.

• Clasificación de cerramientos, artículo 1.10.

• Factor de altitud, K_e, artículo 1.12.

## 4.3. Presión dinámica

Se calcula de acuerdo con el artículo 1.13.

> **Comentario C 4.3.** Presión dinámica. Ver C 1.13.

## 4.4. Cargas de viento de diseño – paredes libres llenas y carteles llenos

### 4.4.1. Paredes libres llenas y carteles libres llenos

La fuerza de viento de diseño para paredes libres llenas y carteles libres llenos se debe calcular mediante la siguiente expresión:

$$ F = q_h GC_f A_s \tag{4.4-1} $$

donde:

F fuerza de viento de diseño, en N;

q_h presión dinámica, en N/m², evaluada a la altura h (definida en la Figura 4.4-1) de acuerdo con el artículo 1.13;

G factor de efecto de ráfaga del artículo 1.9;

C_f coeficiente de fuerza neta de la Figura 4.4-1;

A_s área total de la pared libre llena o cartel libre lleno, en m^2.

> **Comentario C 4.4.1.** Paredes libres llenas y carteles libres llenos. Las especificaciones en la Figura 4.4-1 se basan en resultados de estudios en túnel de viento de capa límite (Letchford, 1985, 2001; Holmes, 1986; Letchford and Holmes, 1994; Ginger y asoc., 1998a y 1998b; Letchford and Robertson, 1999; y Metha y asoc., 2012).
>
> La siguiente expresión (Fox and Levitan, 2005) da un ajuste de superficie curva a los datos del coeficiente de presión media neta promediado por área de Letchford (2001) y Holmes (1986) (equivalente a los coeficientes de fuerza media en este caso):
>
> $$ C_f = \{1{,}563 + 0{,}008542\ln(x) - 0{,}06148y + 0{,}009011[\ln(x)]^2 - 0{,}2603y^2 - 0{,}08393y[\ln(x)]\}/0{,}85 $$
>
> donde:
>
> x = B/s; y = s/h
>
> El valor 0,85 en el denominador modifica los coeficientes de fuerza derivados del túnel de viento en un formato donde se puede usar el factor de efecto de ráfaga tal como se lo define en el artículo 1.9.
>
> Los coeficientes de fuerza para los casos A y B se generaron a partir de la expresión precedente y luego se redondearon a los 0,05 más próximos. Esa expresión es solamente válida dentro del intervalo de las relaciones de B/s y s/h dados en la figura para Casos A y B.
>
> De todos los estudios pertinentes, solo Letchford (2001) trataba específicamente la excentricidad (ver Caso B). Letchford informó que sus datos suministraron una armonización razonable a las recomendaciones de Cook (1990) para usar una excentricidad de 0,25 veces el ancho promedio del cartel.
>
> Sin embargo, los datos eran demasiado limitados en alcance para justificar el cambio del valor de la excentricidad existente de 0,2 veces el ancho promedio del cartel, que también se usa en la norma de 2011 de Australia/Nueva Zelanda (Standards Australia, 2011).
>
> Metha y asoc. (2012) ensayaron una variedad de relaciones de aspecto (B/s) y separaciones relativas (s/h) para carteles de doble cara con todos los costados cerrados para abordar prácticas industriales actuales. El estudio incluyó tanto ensayos en túnel de viento como ensayos en escala natural para calibrar los modelos del túnel de viento (Zuo y asoc.; Smith y asoc., 2014). Estas configuraciones de carteles exhibieron una reducción del 16 % en promedio, de los coeficientes de fuerza, con un rango de 9 % a 22 %, comparados a los coeficientes de fuerza de carteles de una cara, dados por la expresión de arriba. Estos ensayos también mostraron que la excentricidad de 0,2 veces el ancho del cartel es excesivamente conservativa. Las excentricidades reportadas en el estudio estuvieron en un rango entre 0,039 a 0,105 veces el ancho del cartel, con un promedio de 0,061. Ensayos reportados por Giannoulis y asoc. (2012) apoyan los hallazgos de Metha y asoc. (2012).
>
> El caso C se agregó para tener en cuenta las presiones más altas observadas en túnel de viento (Letchford, 1985, 2001; Holmes, 1986; Letchford and Holmes, 1994; Ginger y asoc., 1998a y 1998b; y Letchford and Robertson, 1999) y en estudios a escala natural (Robertson y asoc., 1997) cerca del borde a barlovento de una pared o cartel libre para direcciones de viento oblicuas.
>
> Las expresiones de regresión lineal se ajustaron a los datos de coeficientes de presión media neta locales (para la dirección de viento 45°) a partir de los estudios de viento de referencia para generar coeficientes de fuerza para regiones cuadradas que comiencen en el borde de barlovento.
>
> Las presiones cerca de este borde se incrementan significativamente cuando la longitud de la estructura se incrementa. No se disponía de datos sobre la distribución espacial de presiones para estructuras con baja relación de aspecto (B/s < 2).
>
> La ilustración de la muestra para el caso C en la parte superior de la Figura 4.4-1 es para un cartel con una relación de aspecto B/s = 4. Para carteles con relación B/s diferentes, el número de regiones es igual al número de entradas del coeficiente de fuerza ubicados debajo de cada encabezamiento de columna B/s.
>
> Para direcciones de viento oblicuas (Caso C) se ha observado que los coeficientes de fuerza se incrementan para los carteles separados del terreno comparados con paredes apoyadas sobre el terreno (Letchford, 1985, 2001 y Ginger y asoc., 1998a). La relación entre coeficientes de carteles separados y apoyados sobre el terreno (p. ej.: s/h = 0,8 y 1 respectivamente) es 1,25, que es la misma relación que usa la norma Australiana/Neo Zelandesa (Standards Australia 2002). La nota 4 de la Figura 4.4-1 permite la interpolación lineal entre estos dos casos.
>
> Para paredes y carteles apoyados en el terreno (s/h = 1) el centro de presión vertical medio fluctúa de 0,5h a 0,6h (Holmes, 1986; Letchford, 1989; Letchford and Holmes, 1994, Robertson y asoc., 1995, 1996; y Ginger y asoc., 1998a) siendo 0,55h el valor promedio. Para paredes y carteles separados del terreno, el centro geométrico es lo que mejor representa el centro de presión vertical supuesto.
>
> La reducción en C_f debida a la porosidad (Nota 2) sigue una recomendación (Letchford, 2001). Ambos datos, de túnel de viento y de escala natural, han demostrado que las esquinas reducen significativamente las presiones netas en la región cerca del borde a barlovento de la pared o cartel (Letchford and Robertson, 1999).

### 4.4.2. Carteles llenos adosados

La presión de viento de diseño sobre un cartel lleno adosado a la pared de un edificio, donde el plano del cartel es paralelo y está en contacto con el plano de la pared, y el cartel no se extiende más allá de los bordes laterales o superior de la pared, se debe evaluar usando los procedimientos para las presiones de viento sobre las paredes de acuerdo con el Capítulo 5, tomando el coeficiente de presión interna (GC_{pi}) igual a 0.

Este procedimiento también se aplica a carteles llenos adosados, pero no en contacto directo con la pared, suponiendo que la distancia entre el cartel y la pared no es mayor que 1 m y que el borde del cartel está por lo menos 1 m hacia el interior de los bordes libres de la pared, p. ej., bordes laterales y superior y borde inferior de paredes elevadas.

> **Comentario C 4.4.2.** Carteles llenos adosados. Los carteles adosados a paredes y sujetos a las limitaciones geométricas del artículo 4.4.2 deberían experimentar presiones de viento aproximadamente iguales a las presiones externas sobre la pared a la cual están adosados. Los requisitos de dimensiones para carteles soportados por entramados, donde hay una pequeña brecha entre el cartel y la pared, se basan en el juicio colectivo de la comisión de ASCE.

## 4.5. Cargas de viento de diseño – otras estructuras

La fuerza de viento de diseño para otras estructuras (chimeneas, tanques, carteles abiertos, entramados planos simples, y torres reticuladas), ya sea montados en el suelo o sobre el techo, se debe calcular mediante la siguiente expresión:

$$ F = q_z GC_f A_f \tag{4.5-1} $$

donde:

F fuerza de viento de diseño, en N;

q_z presión dinámica, en N/m^2, evaluada, como se define en el artículo 1.13, a la altura z del centroide del área A_f;

G factor de efecto de ráfaga del artículo 1.9;

C_f coeficiente de fuerza de las Figuras 4.5-1 a 4.5-4;

A_f área proyectada normal al viento excepto donde C_f está especificado para el área de la superficie real, en m^2.

> **Comentario C 4.5.** Cargas de viento de diseño – otras estructuras. Se requiere que la Categoría de Riesgo para equipamiento sobre azoteas o accesorios sea no menor que la del edificio sobre la cual se halla montado ni tampoco menor que cualquier otra instalación a la cual el equipamiento presta servicio. Por ejemplo, si un conjunto de paneles solares está en el techo de un hospital, la carga de viento de diseño del conjunto de paneles se basa en la Categoría de Riesgo del hospital, aun si los paneles no son necesarios para el funcionamiento del hospital.
>
> En ASCE (2011) se pueden encontrar lineamientos para estimar G, C_f y A_f para estructuras que se encuentran en la industria petroquímica y otras instalaciones industriales que no están incluidas en CIRSOC 102 ni ASCE 7.

### 4.5.1. Estructuras y equipamientos ubicados sobre techos de edificios

La fuerza lateral, F_h, y la fuerza vertical, F_v, sobre estructuras y equipamientos ubicados sobre techos o azoteas de edificios, excepto lo que se especifique para paneles solares montados en los techos (artículos 4.5.3 y 4.5.4) y para estructuras identificadas en el artículo 4.5, se deben calcular como se especifica a continuación.

La fuerza lateral resultante, F_h, se debe calcular con la expresión (4.5-2) y aplicarse a una altura sobre la superficie del techo igual o mayor que la del centroide del área proyectada, A_f.

$$ F_h = q_h GC_r A_f \tag{4.5-2} $$

donde:

F_h fuerza de viento de diseño, en N;

(GC_r) = 1,9 para estructuras y equipamientos ubicados sobre azoteas con A_f menor que (0,1Bh). Se puede reducir linealmente (GC_r) de 1,9 a 1,0 cuando el valor de A_f se incrementa de (0,1B·h) a (B·h);

q_h presión dinámica, en N/m^2, evaluada a la altura media de cubierta del edificio;

A_f área vertical proyectada de la estructura o equipamiento sobre azoteas sobre un plano normal a la dirección del viento, en m^2.

Las dimensiones B y h son las del edificio sobre el cual se encuentra ubicado el equipamiento.

La fuerza vertical de levantamiento, F_v, sobre estructuras y equipamientos ubicados sobre azoteas, se debe calcular mediante la siguiente expresión:

$$ F_v = q_h GC_r A_r \tag{4.5-3} $$

donde:

F_v fuerza de viento de diseño, en N;

(GC_r) = 1,5 para estructuras y equipamientos ubicados sobre azoteas con A_r menor que (0,1B·L). Se puede reducir linealmente (GC_r) de 1,5 a 1,0 cuando el valor de A_r se incrementa de (0,1B·L) a (B·L);

q_h presión dinámica, en N/m^2, evaluada a la altura media de cubierta del edificio;

A_r área horizontal proyectada de la estructura o equipamiento sobre azotea, en m^2.

Las dimensiones B y L son las del edificio sobre el cual se encuentra ubicado el equipamiento.

> **Comentario C 4.5.1.** Estructuras y equipamientos ubicados sobre techos de edificios. El tratamiento de este tema, que no estaba en CIRSOC 102-2005, fue evolucionando en sucesivas ediciones de ASCE 7. En ASCE 7-10 las expresiones (4.5-2) y (4.5-3) sólo eran aplicables a edificios de hasta 18,3 m de alto. En ASCE 7-16 las cargas de viento sobre estructuras y equipamientos sobre techos se revisaron para poder usar esas expresiones en edificios de todas las alturas. El cambio da una representación mejorada de la limitada investigación disponible (Hosoya y asoc., 2001 y Kopp and Traczuk, 2007). También elimina inconsistencias entre los datos para equipamiento en techos hasta 18,3 m y en techos levemente por encima de esa altura. La investigación en Hosoya y asoc. (2001) sólo trataba un valor de A_f (0,04B·h). La investigación en Kopp and Traczuk (2007) analiza valores de A_f = 0,02B·h y 0,03B·h, y valores de A_r = 0,0067BL. Debido a que se supone que GC_r se aproxima a 1,0 mientras A_f o A_r se aproxima a aquella del edificio (B·h o B·L), se incluye una interpolación lineal como forma de evitar una función escalón en la carga, si el diseñador estructural quiere tratar otros tamaños. Las cargas aquí recomendadas se ajustan mejor a unidades cuyo tamaño es mucho menor que el del edificio, A_f < 0,05B·h y A_r < 0,01B·L. Se espera que las cargas resultantes sean conservadoras si se aplican a estructuras alargadas que se extiendan sobre el techo más de 0,1B o 0,1L.
>
> Ambos estudios muestran fuerzas de levantamiento altas sobre el equipamiento en techos. Por ello se abordan fuerzas de levantamiento en el artículo 4.5.1.
>
> Es usual ocultar equipamiento mecánico, de plomería o eléctrico detrás de mamparas. Desde el punto de vista aerodinámico se caracteriza a las mamparas como estructuras no cubiertas por el techo y emplazadas lo suficientemente lejos de los bordes del edificio como para no ser consideradas parapetos. Hay disponibles muchos tipos de mamparas, en un rango que va desde las paredes sólidas a los paneles porosos. Aunque el uso de mamparas es predominante hay poca investigación disponible para guiar la estimación de cargas sobre las mamparas y sobre el equipamiento que está detrás de ellas. Por ello, las mamparas, el equipamiento detrás de las mamparas, sus soportes y fijaciones al edificio se deben diseñar para la carga de viento completa determinada de acuerdo con el artículo 4.5.1. Los diseñadores pueden considerar una reducción de las cargas de diseño cuando dispongan de una substancial cantidad de datos que soporten esa reducción, obtenidos con los procedimientos especificados en el Capítulo 6. Por ejemplo, los estudios de Zuo y asoc. (2011) y Erwin y asoc. (2011) sugieren que las cargas de viento en algunos tipos de materiales y equipamientos detrás de mamparas pueden ser sobreestimadas por las ecuaciones definidas en el artículo 4.5.
>
> Las fuerzas de viento de diseño para tanques o estructuras similares montadas a nivel de suelo se determinarán de acuerdo con el artículo 4.5.2.
>
> Con excepción de la Figura 4.5-3, los valores de coeficientes de presión y fuerza en las tablas de las Figuras 4.5-1 y 4.5-2 no han cambiado respecto de CIRSOC 102-2005, que provienen de ANSI A58.1-1972. Los coeficientes especificados en estas tablas se basan en ensayos de túnel de viento llevados a cabo en condiciones de flujo uniforme y baja turbulencia, y su validez en flujos turbulentos de capa límite aún tiene que establecerse completamente. Los coeficientes de presión adicionales para condiciones que no están especificadas aquí, se pueden encontrar en dos referencias (SIA, 1956; y ASCE, 1961).
>
> En lo relativo a la Figura 4.5-3, los coeficientes de fuerza son un refinamiento de los coeficientes especificados en ANSI A58.1-1982 y ASCE 7-93. Los coeficientes de fuerza especificados se ofrecen como un procedimiento simplificado que se puede usar para torres reticuladas y son consistentes con los coeficientes de fuerza dados en CIRSOC 306-2018 y ANSI/TIA-222-G-2009.
>
> Este reglamento no pretende excluir el uso de otra bibliografía reconocida para el diseño de estructuras especiales, tales como torres de transmisión y telecomunicaciones. No se ofrecen recomendaciones para cargas de viento sobre tirantes de torres al igual que en previas ediciones de este reglamento. Es necesario referirse a bibliografía reconocida para el diseño de estas estructuras especiales tal como se hace notar en el artículo 4.1.3. Para el diseño de mástiles, ver NAAMM (2007). Para el diseño de soportes estructurales de carteles, luminarias y señales de tránsito en autopistas ver AASHTO LRFDLTS-1 (AASHTO 2015).

### 4.5.2. Silos, tanques y recipientes cilíndricos verticales cerrados con h ≤ 40 m, D ≤ 40 m y 0,25 ≤ H/D ≤ 4

Los silos, tanques y recipientes cilíndricos cerrados verticales de similar tamaño agrupados con un espaciamiento de centro a centro mayor que 2 diámetros se tratan como estructuras aisladas según los artículos 4.5.2.1, 4.5.2.2 y 4.5.2.3.

Para espaciamientos menores que 1,25 diámetros se tratan como agrupados y la presión de viento se calcula según el artículo 4.5.2.4.

Para espaciamientos intermedios se usan valores de C_p (o C_f) obtenidos por interpolación lineal.

donde:

h altura media de cubierta del silo, tanque o recipientes cilíndricos verticales cerrados, en m, según Figura 4.5-4;

H altura de la parte sólida del cilindro, en m;

D diámetro del cilindro, en m, y

C_p, C_f coeficiente de presión o de fuerza.

> **Comentario C 4.5.2.** Silos, tanques y recipientes cilíndricos verticales cerrados con h ≤ 40 m, D ≤ 40 m y 0,25 ≤ H/D ≤ 4. El artículo 4.5 contiene las recomendaciones para evaluar cargas de viento sobre paredes y techos de silos y tanques. Las recomendaciones están mayormente basadas en Standards Australia (2011) y en los ensayos de viento de estructuras cilíndricas bajas hechas a altos números de Reynolds (Re > 1,0×10^5) por Sabransky and Melbourne (1987) y Macdonald y asoc. (1988, 1990). En los ensayos en túnel de viento se encontraron incrementos significativos en las fuerzas de arrastre de silos agrupados, por ello las especificaciones de silos y tanques agrupados se incluyen en esta sección.
>
> Para calcular el factor de ráfaga G, el período estructural T debe basarse en el análisis de la estructura completa: tanque y estructura de soporte.

#### 4.5.2.1. Paredes externas de silos, tanques y recipientes cilíndricos verticales cerrados – aislados

Para calcular la fuerza de arrastre global en silos, tanques y recipientes cilíndricos verticales cerrados usando la expresión (4.5-1) se permite el uso de un coeficiente de arrastre (C_f) de 0,63 basado en la superficie de la proyección de las paredes (D·H), cuando H/D está dentro del rango de 0,25 a 4,0 y el cilindro está apoyado en el suelo o soportado por columnas.

El espaciamiento (C) debe ser menor o igual que la altura H como se muestra en la Figura 4.5-4.

donde:

C espaciamiento entre el suelo y el fondo del cilindro según Figura 4.5-4.

> **Comentario C 4.5.2.1.** Paredes externas de silos, tanques y recipientes cilíndricos verticales cerrados – aislados. Este artículo especifica el coeficiente de arrastre C_f para las paredes de recipientes cilíndricos, silos y tanques. El coeficiente de arrastre se adopta de Standards Australia (2011). Note que el coeficiente de fuerza de arrastre de 0,63 obtenido de una integración de las ecuaciones en AS/NZS 1170.2 (Standards Australia 2002) está cerca del valor para el tipo de superficie lisa de la Figura 4.5-1.

#### 4.5.2.2. Techos de silos, tanques y recipientes cilíndricos verticales cerrados - aislados

Las presiones netas de diseño en los techos de silos, tanques y recipientes cilíndricos verticales cerrados se calculan con la expresión (4.5-4):

$$ p = q_h (GC_p – (GC_{pi})) \tag{4.5-4} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica evaluada a la altura media de cubierta h, en N/m^2;

C_p coeficiente de presión externa para techos según la Figura 4.5-5;

(GC_{pi}) coeficiente de presión interna para estructuras techadas según la expresión (1.11), y

G factor de efecto de ráfaga según artículo 1.9.

Las presiones externas en techos cónicos, planos o domos con ángulo menor que 10° de silos, tanques y recipientes cilíndricos verticales cerrados se calcularán con los coeficientes de presión externa C_p dados en la Figura 4.5-5 para Zonas 1 y 2. Las presiones externas en domos con ángulo mayor que 10° se calculan según la Figura 2.4-2.

> **Comentario C 4.5.2.2.** Techos de silos, tanques y recipientes cilíndricos verticales cerrados - aislados. Esta sección específica los coeficientes de presión externa (C_p) de los techos de recipientes cilíndricos, silos y tanques. Se cubren dos condiciones, como se muestra en la Figura 4.5-5: techos que tienen un ángulo de inclinación θ < 10º, y techos que tienen 10º < θ < 30º. Los resultados de θ < 10º se basan en comparaciones entre domos y techos planos del Capítulo 27 de ASCE 7-10 para condiciones de máxima sustentación. Los resultados de 10º < θ < 30º son consistentes con los datos de Sabransky y Melbourne (1987) y Macdonald y asoc. (1988, 1990). De acuerdo con los ensayos en túnel de viento sólo se observan succiones en los techos definidos.

#### 4.5.2.3. Fondos de silos, tanques y recipientes cilíndricos verticales cerrados separados del suelo - aislados

Los coeficientes de presión externa C_p para el fondo de silos, tanques y recipientes cilíndricos verticales cerrados separados del suelo se toman iguales a 0,8 y -0,6, ambos casos.

Para estructuras con una separación C ≤ h/3 se usa interpolación lineal entre los valores anteriores y C_p = 0,0 de acuerdo con la relación C/h, donde C y h están definidos como se muestra en la Figura 4.5-4.

Para el cálculo de las presiones externas en la cara inferior, la presión dinámica se debe tomar igual a q_h.

> **Comentario C 4.5.2.3.** Fondos de silos, tanques y recipientes cilíndricos verticales cerrados separados del suelo - aislados. Cuando el tanque o silo está elevado respecto del piso, la cara externa del fondo queda expuesta a la acción del viento. Esta sección específica los coeficientes de presión externa (C_p) del fondo de recipientes cilíndricos, silos y tanques. Los coeficientes de arrastre se adoptan de Standards Australia (2011).

#### 4.5.2.4. Techos y paredes externas de silos, tanques y recipientes cilíndricos verticales cerrados - agrupados

Para grupos de tres o más silos, tanques o recipientes cilíndricos verticales con espaciamiento de centro a centro menor que 1,25D, los coeficientes de presión en cubiertas, C_p, y coeficientes de fuerza de arrastre, C_f, en las paredes proyectadas son calculados usando la Figura 4.5-6. La presión neta de diseño en los techos se calcula con la expresión (4.5-4). La fuerza de arrastre global se calcula con la expresión (4.5-1).

> **Comentario C 4.5.2.4.** Techos y paredes externas de silos, tanques y recipientes cilíndricos verticales cerrados - agrupados. Los valores de C_p y C_f de techos y paredes de silos agrupados se basan en buena medida en Standards Australia (2011) y en ensayos en túnel de viento de Sabransky and Melbourne (1987) y Macdonald y asoc. (1990). Ensayos realizados por Sabransky and Melbourne (1987) sobre un grupo de tres silos alineados perpendicularmente a la dirección del viento, con un espaciamiento de 0,25D entre paredes adyacentes (1,25D de centro a centro) indicaron que el coeficiente de arrastre del cilindro central es 65 % más alto que si estuviese aislado. Los coeficientes de presión sobre todo el techo fueron significativamente más grandes en magnitud que los correspondientes a modelos aislados. Se concluyó en que un espaciamiento de 0,25D produce la máxima interferencia entre dos cilindros finitos.

### 4.5.3. Paneles solares en techos de edificios de todas las alturas, con techos planos, a dos o cuatro aguas, con inclinaciones menores a 7°

Tal como se ilustra en la Figura 4.5-7, la presión de viento de diseño para paneles solares colocados sobre techos se aplica a aquellos instalados en edificios cerrados, parcialmente abiertos o parcialmente cerrados de todas las alturas, con techos o azoteas planas, a dos o cuatro aguas con inclinaciones θ ≤ 7°, con paneles que cumplan con:

• L_p ≤ 2,10 m,

• ω ≤ 35°,

• h_1 ≤ 0,65 m,

• h_2 ≤ 1,25 m,

con un huelgo mínimo de 6 mm entre paneles, que cumplan con una distancia entre huelgos no superior a 2,1 m. Además, para aplicar las presiones de diseño indicadas en este artículo, la distancia libre horizontal mínima entre los paneles y el borde del techo debe ser el mayor entre 2(h_2 – h_{pt}) y 1,25 m.

donde:

L_p longitud de la cuerda del panel, en m,

ω ángulo entre el panel y el techo, en grados,

h_1 separación entre la parte inferior del panel y la superficie del techo, en m,

h_2 altura máxima del panel sobre la superficie del techo, en m,

h_{pt} altura del parapeto, en m, según Figura 4.5-7,

Las presiones de viento diseño en los paneles solares ubicados en los techos se calculan con las expresiones (4.5-5) y (4.5-6):

$$ p = q_h (GC_{rn}) \tag{4.5-5} $$

donde:

p presión de viento de diseño, en N/m²;

q_h presión dinámica evaluada a la altura media de cubierta h, en N/m^2;

$$ (GC_{rn}) = (γ_p) (γ_c) (γ_E) (GC_{rn})_{nom} \tag{4.5-6} $$

donde:

γ_p = mín (1,2; 0,9 + h_{pt} / h);

γ_c = máx (0,6 + 0,06L_p; 0,8); y

γ_E = 1,5 para cargas de levantamiento en paneles que están expuestos y dentro de una distancia 1,5L_p desde el final de una fila a un borde expuesto del conjunto,

γ_E = 1,0 en cualquier lugar para cargas de levantamiento y para cargas hacia abajo, como se ilustra en la Figura 4.5-7.

Un panel se define como expuesto si d_0 al borde del techo > 0,5h y se cumple una de las siguientes condiciones:

1. d_1 al conjunto adyacente > máx (4h_2; 1,25 m) ó

2. d_2 al panel de la fila siguiente > máx (4h_2; 1,25 m).

(GC_{rn})_{nom} coeficiente de presión neta nominal para paneles solares como se indica en la Figura 4.5-7.

El procedimiento del artículo 4.5.4 está permitido cuando se cumplen las siguientes condiciones: ω ≤ 2°, h_2 ≤ 0,25 m, se tiene un huelgo mínimo de 6 mm entre todos los paneles y la distancia entre huelgos no excede 2,1 m.

El techo será diseñado para las dos situaciones siguientes:

1. El caso donde los colectores solares están presentes. En esta situación las cargas de viento actuando en los colectores solares de acuerdo con este artículo deben ser aplicadas simultáneamente con las cargas de viento sobre el techo especificadas en otros artículos actuando en las áreas no cubiertas por la proyección en planta de los colectores solares. Para este caso, las cargas de viento sobre el techo especificadas en otros artículos no necesitan ser aplicadas en áreas cubiertas por la proyección en planta de los colectores solares.

2. Los casos donde los paneles solares no están presentes.

> **Comentario C 4.5.3.** Paneles solares en techos de edificios de todas las alturas, con techos planos, a dos o cuatro aguas, con inclinaciones menores a 7°. El artículo 4.5.3 aborda paneles solares de perfil bajo sobre techos con poca pendiente. Se especifican requerimientos para este tipo particular de conjunto de paneles solares porque tales sistemas (a) son de uso extendido y (b) han sido objeto de ensayos en túnel de viento que orientan sobre las cargas de viento de diseño apropiadas. La Figura 4.5-7 tiene un rango de aplicación que se ha limitado intencionalmente. La máxima altura por encima de la superficie del techo (h_2) para los paneles se limitó a 1,25 m y la longitud de la cuerda del panel (L_{p,} ver Figura 4.5-7) se limitó a 2 m. Datos de ensayos en túnel de viento (p. ej., Kopp, 2013) muestran que incrementar la altura total sobre el techo o incrementar la cuerda del panel incrementa las cargas de viento. De la misma manera, la separación entre los paneles y la superficie del techo (h_1) se limitó a 0,65 m; de otra manera el flujo de viento por debajo del panel puede causar una sustentación que exceda la especificada en la figura. Los requerimientos no son aplicables a estructuras abiertas porque los datos de ensayos provienen de estructuras cerradas, que tienen una aerodinámica diferente a las estructuras abiertas. Las zonas del techo que se muestran en la Figura 4.5-7 son más grandes que aquellas definidas para las cargas de viento, como se explicó en Banks (2012) y Kopp (2013). Para edificios con plantas no rectangulares, tales como las esquematizadas en la Figura C 4.5-1, adaptadas de SEAOC (2012), se pueden usar como guía cuando se aplican los requerimientos. Las esquinas con reentradas no crean una Zona 3 porque los vórtices de esquina sólo se forman en esquinas convencionales o protuberantes. De manera similar, las esquinas convencionales con ángulos de más de 90º tienden a debilitar los vórtices; a medida que este ángulo se vuelve más obtuso, las esquinas tienden a aplanarse y a producir una condición de flujo más parecida a la de un borde.
>
> Las curvas de coeficiente de presión neta nominal (GC_{rn})_{nom} se derivan de datos de ensayos en túnel de viento dentro de los rangos de parámetros permitidos por la Figura 4.5-7. Estas curvas se hicieron basándose en una metodología consistente con la usada para las cargas sobre Componentes y Revestimientos de CIRSOC 102 y ASCE 7. Los coeficientes de presión neta que se muestran en las curvas de la figura se denotan (GC_{rn})_{nom} porque estos valores necesitan ajustarse a las condiciones del borde de los conjuntos, tamaño del parapeto y el largo del panel solar.
>
> Los datos de túnel de viento indican que los valores de (GC_{rn})_{nom} no se relacionan linealmente con el ángulo de inclinación, ω, del panel en todo el rango de variación de ω. Los datos indican que hay un cambio relativamente pequeño, en los paneles con menor inclinación, en el rango de 1º a 5º. Luego hay un rápido incremento de los valores de (GC_{rn})_{nom} en el rango 5º a 15º. Nuevamente hay un cambio relativamente pequeño en los valores de (GC_{rn})_{nom} para ángulos mayores en el rango de 15º a 35º porque para ángulos de inclinación más altos, los paneles a barlovento crean turbulencia, lo que incrementa las cargas de viento en todos los paneles a sotavento (p. ej., Kopp y asoc., 2012; Kopp, 2013). Por lo tanto, se hizo la figura con dos curvas de (GC_{rn})_{nom} para tener en cuenta este fenómeno: una curva de (GC_{rn})_{nom} para paneles con poca inclinación, en el rango de 0º a 5º, y otra para paneles con mucha inclinación, en el rango de 15º a 35º. Para paneles con inclinación en el rango de 5º a 15º se permite interpolar linealmente.
>
> Los valores de (GC_{rn})_{nom} son tanto positivos como negativos. Los datos de ensayos en túnel de viento muestran presiones positivas y negativas similares para paneles solares (que son muy diferentes de las cargas de viento de diseño típicas de los componentes de techos).
>
> Típicamente, los parapetos empeoran las cargas de viento sobre paneles solares, especialmente en edificios anchos. Los parapetos levantan los vórtices encima de la superficie del techo, los empuja y los junta desde los bordes hacia el centro. No está enteramente claro porqué los efectos de los vórtices son más severos en esta situación; pero los ensayos muestran que esto puede resultar en cargas de viento significativamente más grandes que si no estuviesen los parapetos. El factor de altura de parapeto, γ_p, toma en cuenta este efecto.
>
> Los paneles solares se suelen instalar en grandes conjuntos en filas con espaciamiento muy estrecho, y los paneles de los extremos y las filas que están sobre los bordes experimentan presiones más grandes que los paneles interiores, que están protegidos por los paneles adyacentes. Para tomar en cuenta esas cargas más altas, se aplica un factor de mayoración de borde del conjunto, γ_E, tomado de SEAOC (2012). En el caso de tener los paneles colocados en una fila simple, se puede aplicar esta sección definiendo a todos los paneles como expuestos. La definición de panel expuesto se basa en las distancias d_0, d_1 y d_2 definidas en la Figura 4.5-7. Se llama la atención aquí en que en Figura 4.5-7 hay una diferencia de nomenclatura respecto de la Figura 29.4-7 de ASCE 7-22.
>
> Equipamiento y estructuras que sobresalen de la superficie del techo tales como salas de máquinas, unidades externas de aire acondicionado, elementos arquitectónicos para ocultar visuales, etc., pueden aportar algún beneficio al brindar protección a paneles localizados directamente a sotavento de los objetos. Por el contrario, las regiones alrededor de los bordes de tales estructuras pueden tener un flujo de viento acelerado bajo variadas direcciones de viento. Por ello el factor de mayoración se calcula basándose en la distancia al borde del edificio o al conjunto adyacente, despreciando cualquier otra estructura en la azotea. Esto resulta en que los paneles adyacentes a los objetos en la azotea están diseñados para cargas de viento más altas, para tomar en cuenta el flujo acelerado.
>
> Los requerimientos pueden usarse para cualquier orientación en planta relativa a los ejes o a los bordes del edificio; las dimensiones d_0, d_1 y d_2 se miden paralelamente a los ejes del conjunto en consideración. El requerimiento en la Figura 4.5-7 de que los paneles estén separados de los bordes del techo, hacia adentro, es para asegurar que los paneles estén alejados del viento de alta velocidad en las capas de corte separadas en los bordes. Si el conjunto consiste en una fila simple de paneles, o un solo panel, entonces d_2 está indefinido y γ_E = 1,5.
>
> Estudios en túnel de viento han mostrado que las cargas de viento sobre paneles solares en techos no necesitan ser aplicadas simultáneamente con las cargas para componentes y revestimientos sobre las porciones del techo que cubre el panel. Cuando un componente del techo tiene una porción de su área de influencia cubierta por un conjunto de paneles y el resto no, el componente debe ser diseñado con la carga de viento de los paneles sobre la parte cubierta aplicando simultáneamente las cargas para C&R en la parte no cubierta. Se debe chequear también, como un caso separado de carga, para cargas de viento de C&R actuando sobre todo el área como si los paneles solares no estuvieran presentes. Para la instalación de nuevos paneles en edificios existentes que hayan sido verificados con este reglamento, no se requiere este último caso de carga.
>
> Las cargas de viento de esta sección se obtuvieron para conjuntos de paneles solares planos sin tratamientos aerodinámicos, tales como deflectores o accesorios similares. En tales casos, las cargas de diseño deben obtenerse a partir de los procedimientos especificados en el Capítulo 6.
>
> Procedimiento para usar la Figura 4.5-7
>
> Para simplificar el uso de la figura se proporciona el siguiente procedimiento paso a paso.
>
> Paso 1: Confirme la aplicabilidad de la figura a la instalación solar y al edificio.
>
> Paso 2: Para paneles con ω ≤ 2º y h_2 ≤ 0,25 m use el procedimiento del artículo 4.5.4.
>
> Paso 3: Confirme que la distribución en planta cumple con la distancia mínima a los bordes del edificio, la cumbrera o limatesa.
>
> Paso 4: Determine las zonas en el techo.
>
> Paso 5: Determine el área efectiva de viento y el área normalizada de viento para cada elemento a ser evaluado.
>
> Paso 6: Obtenga (GC_{rn})_{nom} del gráfico que corresponda usando interpolación lineal para valores de ω entre 5º y 15º.
>
> Paso 7: Aplique el factor de ajuste de la longitud de la cuerda del panel, γ_c.
>
> Paso 8: Aplique el factor de borde del conjunto, γ_E, si fuera necesario.
>
> Paso 9: Aplique el factor de altura de parapeto, γ_p.
>
> Paso 10: Calcule (GC_{rn}).
>
> Paso 11: Calcule la presión, p, usando la expresión (4.5-5)
>
> **Figura C 4.5-1. Ejemplo de edificio con planta irregular para uso con cargas de viento en paneles solares montados en el techo**
>
> ![](../figuras/fig-C4.5-1.jpg)
>
> *Descripción de la figura:* planta de un edificio irregular de lados $W_L$ (mayor) y $W_S$ (menor) con las zonas de techo. La Zona 2 es una franja perimetral de ancho $2h$ y la Zona 3 está en las esquinas. No se requiere Zona 3 en los escalones de la planta de dimensión $\le h$, en las esquinas con ángulo interior $\ge 135°$ ni en las esquinas de reentrada.
>
> - $h$ = altura del edificio, en m.
> - $W_L$ = ancho de un edificio en su lado más largo, en m.
> - $W_S$ = ancho de un edificio en su lado más corto, en m.

### 4.5.4. Paneles solares paralelos a la superficie del techo en edificios de todas las alturas e inclinaciones de techo

Las presiones de viento de diseño para paneles solares colocados en edificios cerrados, parcialmente cerrados o parcialmente abiertos de todas las alturas, siendo los paneles paralelos a la superficie del techo, con una tolerancia de 2°, y una máxima altura sobre la superficie del techo, h_2, que no exceda 0,25 m, serán calculadas de acuerdo con este artículo.

Se debe tener un huelgo mínimo de 6 mm entre paneles, con espaciamiento entre huelgos que no exceda 2,1 m. Además, el conjunto debe estar ubicado por lo menos a 2h_2 desde el borde del techo, la cumbrera o la limatesa.

La presión de viento de diseño para los colectores solares se obtiene de la expresión (4.5-7):

$$ p = q_h (GC_p) (γ_E) (γ_a) \tag{4.5-7} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica evaluada a la altura media de cubierta h, en N/m^2;

(GC_p) coeficiente de presión externa para C&R en techos para la zona correspondiente, obtenido de las figuras apropiadas del Capítulo 5;

γ_E = factor de borde de conjunto = 1,5 para cargas de levantamiento en paneles que están expuestos y dentro de una distancia 1,5L_p desde el final de una fila a un borde expuesto del conjunto;

γ_E = 1,0 en cualquier lugar para cargas de levantamiento y para cargas hacia abajo, como se ilustra en la Figura 4.5-7.

Un panel se define como expuesto si d_0 al borde del techo es > 0,5h y se cumple una de las siguientes condiciones:

1. d_1 al conjunto adyacente > 1,25 m ó

2. d_2 al panel de la fila siguiente > 1,25 m.

γ_a = factor de ecualización de presiones en el panel, definido en la Figura 4.5-8.

El techo será diseñado para las dos situaciones siguientes:

1. El caso donde los colectores solares están presentes. En esta situación las cargas de viento actuando en los colectores solares de acuerdo con este artículo deben ser aplicadas simultáneamente con las cargas de viento sobre el techo especificadas en otros artículos actuando en las áreas no cubiertas por la proyección en planta de los colectores solares. Para este caso, las cargas de viento sobre el techo especificadas en otros artículos no necesitan ser aplicadas en áreas cubiertas por la proyección en planta de los colectores solares.

2. Los casos donde los paneles solares no están presentes.

> **Comentario C 4.5.4.** Paneles solares paralelos a la superficie del techo en edificios de todas las alturas e inclinaciones de techo. Las cargas de viento sobre paneles planos montados muy cerca y paralelos a la superficie del techo, tienden a ser más bajas que las cargas sobre un techo descubierto debido a la ecualización de presiones (Kopp y asoc., 2012; Kopp, 2013); excepto en el perímetro del conjunto. El factor de ecualización, γ_a, cuantifica esta reducción basándose en particular en datos de Stenabaugh y asoc. (2015). Para que ocurra la ecualización de presiones los paneles no deben ser muy grandes, se necesita dejar un huelgo entre paneles y la separación entre paneles y techo no debe ser muy grande. Los actuales requerimientos se basan en paneles de tamaño de hasta 2 m de lado, separaciones del techo de hasta 0,25 m y huelgos mínimos entre paneles de 0,006 m (6 mm). Huelgos entre paneles mayores y separaciones respecto al techo menores podrían disminuir aún más las cargas de viento, pero se requerirían ensayos en túnel de viento para sacar ventaja de esta diferencia. Para superficies de cubierta metálicas la separación máxima de 0,25 m entre paneles y techo se mide desde la parte plana de los paneles, más que desde la cresta de las nervaduras.
>
> Los paneles sobre el perímetro del conjunto pueden experimentar cargas de viento más altas. La definición de estos paneles expuestos es la misma que para paneles inclinados en el artículo 4.5.3.

### 4.5.5. Paneles solares montados en el terreno con inclinación fija

> **Comentario C 4.5.5.** Paneles solares montados en el terreno con inclinación fija. Los requisitos en el artículo 4.5.5 se basan en principio en datos de túnel de viento presentados en Browne y asoc. (2020) reforzados con otros datos privados de ensayos en túnel de viento. Los coeficientes envuelven los datos disponibles para un rango amplio de parámetros geométricos (p. ej., ángulo de inclinación, espacio entre filas, longitud de la cuerda y separación entre paneles y el suelo) y por lo tanto se espera que sean conservadores. Todos los ensayos en túnel de viento se basaron en placas planas sólidas, por lo tanto, el huelgo entre módulos debe limitarse para asegurar que la superficie es nominalmente sólida.
>
> Las fuerzas y momentos de diseño que se derivaron usando los coeficientes de cargas de viento estáticos y dinámicos en esta sección, son apropiados para sistemas fijos montados a nivel de terreno que cumplan los requisitos del artículo 4.5.5.1, bajo la hipótesis de que las deflexiones inducidas por el viento son pequeñas y por lo tanto el sistema no es flexible. Como se discute en Taylor and Browne (2020), las estructuras flexibles, tales como los seguidores de eje simple, son propensos a experimentar efectos aeroelásticos e inestabilidades aerodinámicas, lo que debe ser considerado en el diseño de tales sistemas.
>
> Además de las disposiciones del artículo 4.5.5, el Estándar Industrial Japonés C 8955 (JIS 2017) aporta fórmulas aproximadas para obtener presiones uniformes positivas y negativas para conjuntos de paneles solares montados a nivel de terreno con inclinaciones entre 5° y 60°, que se pueden multiplicar por 0,6 para los paneles de la parte central de los conjuntos. Para variables o configuraciones que están fuera del alcance de estas disposiciones se puede acudir a los procedimientos especificados en el Capítulo 6 de CIRSOC 102.
>
> Un edificio u otra estructura se define en el Capítulo 1 como "rígido" cuando la frecuencia fundamental es mayor o igual a 1 Hz. Esta definición se aplica a estructuras con dimensiones características grandes y no es apropiada para estructuras pequeñas, tales como los sistemas de paneles fotovoltaicos montados a nivel de terreno. Para este tipo de estructuras la fuerza inercial del viento asociada con modos de vibración con frecuencias mucho más altas que un Hz puede ser substancial.
>
> El estudio de Strobel and Banks (2014) sobre la carga de viento debida a la resonancia potencial que se da con el desprendimiento de vórtices desde los paneles, arrojó luz sobre la necesidad de considerar cargas de viento (dinámicas) sobre conjuntos más allá del límite típico de 1 Hz que se usa para estructuras expuestas al viento. Este trabajo claramente implica además que el factor de efecto de ráfaga (G) en el artículo 1.9, o los factores equivalentes en otros reglamento y estándares, no aborda la resonancia potencial del efecto de estela causada por las filas a barlovento, dentro de un conjunto de paneles solares de varias filas. Esto está reflejado en la Sección 8.2 de SEAOC PV2 (2017). Por esta razón, en la Figura 4.5-11 se proporcionan coeficientes dinámicos de presión neta y momento para un rango amplio de frecuencias reducidas. Para estructuras más rígidas, con frecuencias reducidas mayores que 0,8, se puede usar con criterio conservador los coeficientes dinámicos de una frecuencia reducida de 0,8.
>
> Los coeficientes dinámicos representan la contribución de la respuesta resonante, mientras que los coeficientes estáticos incluyen las componentes media y de base de la carga (mean and background loading components). La carga media es el componente promediado en el tiempo, la carga de base es causada por ráfagas de viento o turbulencia actuando sobre la estructura, mientras que la componente resonante o inercial se origina en la inercia de la estructura cuando se mueve en sus modos fundamentales de vibración. Actualmente, para los textos teoricos la respuesta de base junto a la respuesta resonante conforman lo que se conviene en llamar respuesta dinámica de una estructura al viento. Llamaremos en adelante carga dinámica convencional a aquella que produce una respuesta de magnitud similar a la respuesta dinámica, para distinguirla de la carga dinámica representada por los coeficientes dinámicos de la Figura 4.5-11, que como se señaló, representan sólo la contribución de la respuesta resonante. Los momentos y fuerzas máximos totales de diseño son apropiadamente estimados usando los coeficientes de carga de viento estáticos y dinámicos de esta sección combinados.
>
> La componente dinámica se ha determinado sustrayendo a la carga total la suma de las componentes media y de base. La carga total se obtuvo sumando la componente media y el valor rms de la suma de las componentes resonante y base, como muestra Browne y asoc (2020), y es similar a la expresión (C 1.9-22). Por lo tanto, la componente dinámica de la Figura 4.5-11 es numéricamente menor que la carga dinámica convencional. Esta subestimación se vuelve significativa cuando las componentes dinámicas resonantes y de base son comparables en magnitud. En tales casos, puede aplicarse a los coeficientes dinámicos especificados un factor de corrección de hasta 1,5 si se requiriese estimaciones de la carga dinámica convencional.
>
> Los coeficientes dinámicos también se basan en la hipótesis conservadora de que las formas modales son iguales a uno en todas partes, lo que no considera detalles estructurales tales como restricciones en el sistema de soporte. Un análisis dinámico más abarcativo para una estructura específica probablemente resulte en cargas de viento dinámicas más bajas si se las compara con las que se obtienen de las disposiciones en el artículo 4.5.5.
>
> Los coeficientes dinámicos en la Figura 4.5-11 se han proporcionado para una relación de amortiguamiento de β = 0,01. En la Nota 1 de la misma figura se proporciona un factor de ajuste para valores mayores de amortiguamiento (hasta un máximo de 0,05). Este ajuste es físicamente correcto para la carga dinámica convencional, pero es una aproximación cuando se lo aplica a los coeficientes dinámicos de la Figura 4.5-11. El error en la carga de viento pico total que puede resultar de esta extrapolación se espera que esté en el rango de ±5 %, para valores típicos de carga de base y resonante.
>
> Para seleccionar los coeficientes dinámicos de carga de viento de la Figura 4.5-11 es esencial el conocimiento de las frecuencias naturales y el amortiguamiento estructural en los modos primarios de vibración del sistema. Un abordaje práctico para obtener estas propiedades dinámicas en sistemas de paneles solares fijos montados a nivel de terreno es llevar a cabo mediciones de campo en sistemas representativos a escala natural. Como se dijo en el artículo C 1.9, la mayoría de los programas usados en análisis estructural tienen la capacidad de proveer las frecuencias naturales de la estructura que está siendo analizada. También en el artículo C 1.9 se dan pautas sobre relaciones de amortiguamiento para varios tipos de estructuras. La relación de amortiguamiento usada en la Figura 4.5-11 debería ser el amortiguamiento estructural antes que el amortiguamiento total, el cual incluye el amortiguamiento aerodinámico.
>
> El amortiguamiento aerodinámico puede ser experimentado por una estructura que oscila en el aire. Puede ser positivo, sumándose con el amortiguamiento estructural, o negativo, lo que lleva a oscilaciones inestables.
>
> Las acciones de viento derivadas del uso combinado de los coeficientes de carga estáticos y dinámicos del artículo 4.5.5 son apropiadas para sistemas de paneles fijos montados a nivel del terreno que cumplan los requisitos especificados en el mismo y aceptando que las deflexiones inducidas por el viento son pequeñas, y por lo tanto, el sistema no es flexible. Como se explicó al principio de esta sección, estructuras flexibles, tales como los seguidores de eje simple, son propensos a experimentar efectos aeroelásticos e inestabilidades torsionales, como lo discute Taylor and Browne (2020), lo que debe ser considerado en el diseño de tales sistemas.

#### 4.5.5.1. Alcance

Las cargas de viento para paneles solares fotovoltaicos con inclinación fija montados sobre el terreno, que cumplan las limitaciones geométricas que se enumeran a continuación, se calculan de acuerdo con los artículos 4.5.5.2 y 4.5.5.3, con la notación indicada en la Figura 4.5-9.

• 1,8 m ≤ L_c ≤ 4,4 m

• (W_g/L_c) ≥ 7

• 0° ≤ ω ≤ 60°

• 0,50 ≤ (h/L_c) ≤ 0,80

• 0,20 ≤ (L_c/S) ≤ 0,60

• s_p ≤ 0,014L_c

• S_L ≤ 0,25L_c

• S_T ≤ 2S

• Número de filas ≥ 3

• Las filas tienen la misma longitud de cuerda.

• La relación de área bloqueada por los soportes al área total bajo el borde más bajo de los paneles ≤ 8 % sobre cualquier longitud de 4L_c.

donde:

L_c longitud de la cuerda del panel, en m,

W_g longitud de la fila más corta del conjunto, en m,

ω ángulo entre los paneles solares y la superficie del terreno, en grados,

h altura media del panel, en m,

S espaciamiento de filas de centro a centro, en m,

s_p espacio libre entre paneles adyacentes en ambas direcciones, en m,

S_L distancia horizontal en la dirección longitudinal de espacio abierto en una fila simple, en m,

S_T distancia horizontal en la dirección transversal de espacio abierto entre filas adyacentes, en m.

> **Comentario C 4.5.5.1.** Alcance. Los modelos de los paneles fotovoltaicos usados en la investigación en que se basa el artículo 4.5.5 fueron instalados en el túnel de viento sobre una superficie plana. Para emplazamientos en zona de montaña, se recomiendan estudios especiales basados en los procedimientos del Capítulo 6.

#### 4.5.5.2. Cargas de viento de diseño

La fuerza de viento de diseño, F_n, y el momento de diseño con respecto al centro del plano del panel, M_c, para paneles solares montados sobre el terreno se calculan según las Ecuaciones (4.5-8) y (4.5-9), respectivamente:

$$ F_n = q_h [±(GC_{gn})] A \tag{4.5-8} $$

$$ M_c = q_h [±(GC_{gm})] A L_c \tag{4.5-9} $$

donde:

$$ GC_{gn} = [\pm(GC_{gn_{estático}}) \pm (GC_{gn_{dinámico}})] \tag{4.5-10} $$

$$ GC_{gm} = [\pm(GC_{gm_{estático}}) \pm (GC_{gm_{dinámico}})] \tag{4.5-11} $$

F_n fuerza de viento de diseño, en N;

M_c momento de diseño, en Nm;

q_h presión dinámica para todas las superficies evaluada a la altura media del panel, h, en N/m^2;

$(GC_{gn_{estático}})$ Coeficiente de presión estática neta, según Figura 4.5-10;

$(GC_{gn_{dinámico}})$ Coeficiente de presión dinámica neta, según Figura 4.5-11, aplicado con el signo que resulte en el efecto de carga más desfavorable;

$(GC_{gm_{estático}})$ Coeficiente de momento estático, según Figura 4.5-10;

$(GC_{gm_{dinámico}})$ Coeficiente de momento dinámico, según Figura 4.5-11, aplicado con el signo que resulte en el efecto de carga más desfavorable;

A área efectiva de viento del elemento, en m^2.

Se deben calcular las cargas de diseño para las zonas interiores protegidas, Zona 1, y las zonas exteriores perimetrales, Zona 2, según Figura 4.5-9.

Para conjuntos con 0,20 ≤ (L_c/S) < 0,25, todas las filas se deben diseñar usando los coeficientes estáticos y dinámicos correspondientes a la Zona 2.

Cuando los efectos topográficos son significativos, es decir, K_{zt} calculado según la expresión (1.8-1), sea mayor que 1, se deben usar los coeficientes estáticos y dinámicos de la Zona 2 para todo el conjunto.

#### 4.5.5.3. Diseño de los soportes y fundaciones

Los soportes y las fundaciones se diseñan para la aplicación simultánea de la fuerza de diseño, F_n, y del momento de diseño, M_c. El valor de diseño empleado para la componente horizontal de F_n no será menor que 0,1 veces la componente vertical de F_n.

#### 4.5.5.4. Frecuencia reducida para sistemas de paneles solares montados sobre el terreno

La frecuencia reducida, N_s, para sistemas de paneles solares montados sobre el terreno se calculará con la expresión (4.5-12):

$$ N_s = n L_c/V \tag{4.5-12} $$

donde n es la frecuencia natural más baja del modo de interés (momento o flexión), en Hz, y V es la velocidad básica del viento en m/s.

## 4.6. Parapetos

Las cargas de viento sobre parapetos se especifican en el artículo 2.4.5 para edificios de todas las alturas diseñados utilizando el Procedimiento Direccional.

> **Comentario C 4.6.** Parapetos. Previo a la edición de 2002 de la norma ASCE 7, no se habían incluido disposiciones para el diseño de parapetos debido a la falta de investigación directa. En la edición de 2002 de este estándar, se agregó un método racional basado en la experiencia, intuición y juicio colectivos de la comisión. En la edición 2005, las disposiciones para parapetos se actualizaron como resultado de la investigación realizada en la Universidad de Western Ontario (Mans y asoc, 2000 y 2001) y en la Universidad de Concordia (Stathopoulos y asoc, 2002a, 2002b).
>
> Las presiones de viento sobre un parapeto son una combinación de presiones de pared y cubierta, que dependen de la ubicación del parapeto y de la dirección del viento (Figura C 4.6-1). Un parapeto a barlovento experimentará la presión positiva de pared sobre su superficie frontal (lado exterior del edificio) y la presión negativa de zona de borde de cubierta sobre su superficie posterior (lado del techo).
>
> Este comportamiento se basa en el concepto de que la zona de succión causada por la separación de la corriente de viento en el alero de cubierta sube hacia la parte superior del parapeto cuando hay uno presente. Así la misma succión que actúa sobre el borde de cubierta también actuará en la parte posterior del parapeto.
>
> El parapeto a sotavento experimentará una presión positiva de pared sobre su superficie a barlovento (lado del techo) y una presión negativa de pared sobre su superficie posterior (contrafrente del edificio). Dado que generalmente los parapetos están demasiado separados, el parapeto a barlovento no produce protección sobre el parapeto a sotavento y por lo tanto no debe haber reducciones en la presión positiva sobre éste.
>
> Debido a que todos los parapetos se deben diseñar para todas las direcciones de viento, cada uno sería a su turno parapeto de barlovento y de sotavento, y por lo tanto se deben diseñar para ambos conjuntos de presiones.
>
> Para el diseño del SPRFV, las presiones usadas describen la contribución del parapeto a las cargas de viento totales sobre aquel sistema. Por simplicidad, las presiones frontales y posteriores sobre el parapeto se han combinado en un coeficiente para el diseño del SPRFV.
>
> El diseñador estructural típicamente no necesitará las presiones frontal y posterior separadas para el diseño del SPRFV. Las presiones internas dentro del parapeto, si las hubiera, se cancelan en la determinación del coeficiente combinado. La sumatoria de estos coeficientes de presión externa e interna, frontal y posterior es un nuevo término GC_{pn}, Coeficiente de presión neta combinada para un parapeto.
>
> Para el diseño de componentes y revestimientos, se utilizó un enfoque similar. Sin embargo, no es posible simplificar los coeficientes debido al aumento de complejidad de los coeficientes de presión de componentes y revestimientos. Sumado a esto, las presiones frontales y posteriores no están combinadas debido a que el diseñador estructural puede estar diseñando elementos separados sobre cada cara del parapeto.
>
> Se requiere la presión interna para determinar las presiones netas sobre las superficies a barlovento y sotavento del parapeto. Los requisitos guían al diseñador al correcto GC_p y presión dinámica a usar para cada superficie, tal como se ilustra en la Figura C 4.6-1. Las paredes interiores que sobresalen a través de la cubierta, tales como paredes de particiones y paredes cortafuegos, se deben diseñar como parapetos a barlovento tanto para SPRFV y componentes y revestimientos.
>
> La presión interior que pueda estar presente dentro de un parapeto, es altamente dependiente de la porosidad de la envolvente del parapeto. En otras palabras, depende de la probabilidad de que los materiales de la superficie de la pared dejen filtrar la presión de aire hacia las cavidades internas del parapeto.
>
> Para parapetos sólidos, tales como de hormigón o mampostería, la presión interior es cero debido a que no hay cavidades interiores. Ciertos materiales de pared pueden ser impermeables a las fugas de aire, y como tales tienen poca o ninguna presión o succión internas, de manera que puede resultar apropiado usar el valor de (GC_{pi}) para un edificio cerrado.
>
> Sin embargo, ciertos materiales y sistemas usados para construir parapetos que contienen cavidades, son más porosos, justificándose así el uso de valores de (GC_{pi}) para edificios parcialmente cerrados o más altos.
>
> Otro factor en la determinación de la presión interna es si la cavidad del parapeto se conecta con el espacio interno del edificio, permitiendo a la presión interna del edificio propagarse dentro del parapeto. Se deja al juicio del diseñador profesional la selección del coeficiente de presión interna apropiado.
>
> **Figura C 4.6-1. Presiones de viento de diseño en parapetos**
>
> ![](../figuras/fig-C4.6-1.jpg)
>
> *Descripción de la figura:* arriba, «Metodología utilizada para calcular presiones de parapeto exterior (SPRFV y Componentes y revestimientos)»: sección de un edificio con parapetos a barlovento (+) y a sotavento (-). El parapeto a barlovento recibe la presión positiva sobre la pared en el frente y la presión negativa sobre el techo en el contrafrente; el parapeto a sotavento, la presión positiva sobre la pared en el frente y la presión negativa sobre la pared en el contrafrente. Abajo, «Presión exterior e inferior [sic] sobre el parapeto (únicamente Componentes y revestimientos)»: sección de un parapeto con la presión exterior en ambas caras y la presión interior (+/-).

## 4.7. Voladizos de cubierta

Las cargas de viento sobre voladizos de cubierta se especifican en el artículo 2.4.4 para edificios de todas las alturas diseñados utilizando el Procedimiento Direccional.

## 4.8. Cargas de viento de diseño mínimas

La fuerza de viento de diseño para otras estructuras no debe ser menor que 0,8 kN/m^2 multiplicada por el área A_f.

> **Comentario C 4.8.** Cargas de viento de diseño mínimas. Este artículo especifica una carga de viento mínima que se debe aplicar horizontalmente sobre la proyección vertical completa del edificio u otra estructura, tal como se muestra en la Figura C 2.1-1. Este caso de carga se debe aplicar como un caso de carga separado que se agrega a los casos de carga normal especificados en otros artículos de este capítulo.

## Figuras y tablas del final del capítulo

**Figura 4.4-1. Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Paredes libres llenas y carteles libres llenos**

![](../figuras/fig-4.4-1.jpg)

*Descripción de la figura:* elevación y secciones de un cartel lleno o pared libre de ancho $B$, alto $s$ y altura total $h$. Si $s/h < 1$, la fuerza $F$ actúa a $s/2$; si $s/h = 1$, a $0{,}05h$ por encima del centro. Vistas en planta: en el caso A, $F$ actúa en el centro con viento normal; en el caso B, a $e = 0{,}2B$ del centro hacia el borde de barlovento; en el caso C, con viento oblicuo, hay una fuerza por cada región de ancho $s$ desde el borde de barlovento y otra en el resto.

Notación:

- $B$ = dimensión horizontal del cartel, en m.
- $e$ = excentricidad de la fuerza, en m.
- $F$ = fuerza de viento de diseño para otras estructuras, en N.
- $h$ = altura del cartel, en m.
- $L_r$ = dimensión horizontal de la esquina de retorno, en m.
- $R_{min} = t / \min(B \text{ y } s)$
- $R_{max} = t / \max(B \text{ y } s)$
- $s$ = dimensión vertical del cartel, en m.
- $t$ = espesor del cartel, en m.
- $\varepsilon$ = relación entre el área sólida y el área bruta.

**Coeficientes de fuerza $C_f$, caso A y caso B**

Columnas: relación de aspecto, $B/s$.

| Relación de espacio libre, $s/h$ | ≤ 0,05 | 0,1 | 0,2 | 0,5 | 1 | 2 | 4 | 5 | 10 | 20 | 30 | ≥ 45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1,80 | 1,70 | 1,65 | 1,55 | 1,45 | 1,40 | 1,35 | 1,35 | 1,30 | 1,30 | 1,30 | 1,30 |
| 0,9 | 1,85 | 1,75 | 1,70 | 1,60 | 1,55 | 1,50 | 1,45 | 1,45 | 1,40 | 1,40 | 1,40 | 1,40 |
| 0,7 | 1,90 | 1,85 | 1,75 | 1,70 | 1,65 | 1,60 | 1,60 | 1,55 | 1,55 | 1,55 | 1,55 | 1,55 |
| 0,5 | 1,95 | 1,85 | 1,80 | 1,75 | 1,75 | 1,70 | 1,70 | 1,70 | 1,70 | 1,70 | 1,70 | 1,75 |
| 0,3 | 1,95 | 1,90 | 1,85 | 1,80 | 1,80 | 1,80 | 1,80 | 1,80 | 1,80 | 1,85 | 1,85 | 1,85 |
| 0,2 | 1,95 | 1,90 | 1,85 | 1,80 | 1,80 | 1,80 | 1,80 | 1,80 | 1,85 | 1,90 | 1,90 | 1,95 |
| ≤ 0,16 | 1,95 | 1,90 | 1,85 | 1,85 | 1,80 | 1,80 | 1,85 | 1,85 | 1,85 | 1,90 | 1,90 | 1,95 |

**Figura 4.4-1 (continuación). Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Paredes libres llenas y carteles libres llenos**

![](../figuras/fig-4.4-1-p140R1.jpg)

*Descripción de la figura:* las dos tablas del caso C y la planta de una pared o cartel de longitud $B$ con una esquina de retorno de longitud $L_r$ en el extremo de barlovento; el viento llega en diagonal hacia esa esquina.

**Coeficientes de fuerza $C_f$, caso C**

Columnas: relación de aspecto, $B/s$.

| Región (distancia horizontal desde el borde de barlovento) | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| 0 a $s$ | 2,25 | 2,60 | 2,90 | 3,10\* | 3,30\* | 3,40\* | 3,55\* | 3,65\* | 3,75\* |
| $s$ a $2s$ | 1,50 | 1,70 | 1,90 | 2,00 | 2,15 | 2,25 | 2,30 | 2,35 | 2,45 |
| $2s$ a $3s$ | — | 1,15 | 1,30 | 1,45 | 1,55 | 1,65 | 1,70 | 1,75 | 1,85 |
| $3s$ a $10s$ | — | — | 1,10 | 1,05 | 1,05 | 1,05 | 1,05 | 1,00 | 0,95 |

| Región (distancia horizontal desde el borde de barlovento) | $B/s$ = 13 | $B/s$ ≥ 45 |
|---|---|---|
| 0 a $s$ | 4,00\* | 4,30\* |
| $s$ a $2s$ | 2,60 | 2,55 |
| $2s$ a $3s$ | 2,00 | 1,95 |
| $3s$ a $4s$ | 1,50 | 1,85 |
| $4s$ a $5s$ | 1,35 | 1,85 |
| $5s$ a $10s$ | 0,90 | 1,10 |
| > $10s$ | 0,55 | 0,55 |

\* Los valores se multiplicarán por el siguiente factor de reducción cuando exista una esquina de retorno ($L_r$ es la longitud del retorno, en el extremo de barlovento):

| $L_r/s$ | Factor de reducción |
|---|---|
| 0,3 | 0,9 |
| 1 | 0,75 |
| ≥ 2 | 0,6 |

Notas:

El término "carteles" en estas notas también se aplica a las paredes libres.

1. Los carteles con aberturas que comprendan menos del 30 % del área bruta se clasifican como carteles llenos. Se permitirá multiplicar por el factor de reducción $(1 - (1 - \varepsilon)^{1{,}5})$ a los coeficientes de fuerza para carteles llenos con aberturas.
2. Para considerar ambas direcciones del viento, normal y oblicua, se deben tener en cuenta los siguientes casos:

   Para $s/h < 1$ (cartel separado del suelo):

   - Caso A: La fuerza resultante actúa perpendicular a la cara del cartel en el centro geométrico.
   - Caso B: La fuerza resultante actúa perpendicular a la cara del cartel a una distancia desde el centro geométrico hacia el borde de barlovento igual a 0,2 veces el ancho promedio del cartel.
     - Para carteles de doble cara con todos los lados cerrados y $R_{max} \le 0{,}4$, se permite usar excentricidad de fuerza, $e = (0{,}2 - 0{,}25R_{max})B$.
     - Para carteles de dos caras con todos los lados cerrados y $R_{min} \le 0{,}75$, se permite multiplicar los valores de $C_f$ tabulados en los casos A y B por el factor de reducción, $(1 - 0{,}133R_{min})$.
     - Para $B/s \ge 2$, también se debe considerar el caso C;
   - Caso C: Las fuerzas resultantes actúan de forma perpendicular a la cara del cartel en los centros geométricos de cada región.

   Para $s/h = 1$ (cartel o pared apoyando en forma continua en el suelo): Considerar los mismos casos anteriores, pero con la fuerza resultante actuando a una distancia igual a $0{,}05h$ por encima del centro geométrico.
3. Para el caso C donde $s/h > 0{,}8$, los coeficientes de fuerza se multiplicarán por el factor de reducción $(1{,}8 - s/h)$. Está permitido aplicar esta reducción con los especificados en la Nota 2.
4. Se permite la interpolación lineal para valores de $s/h$, $B/s$ y $L_r/s$ distintos de los mostrados.

**Figura 4.5-1. Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Chimeneas, tanques y estructuras similares**

| Sección transversal | Tipo de superficie | $h/D$ = 1 | $h/D$ = 7 | $h/D$ = 25 |
|---|---|---|---|---|
| Cuadrada (viento normal a la cara) | Todas | 1,3 | 1,4 | 2,0 |
| Cuadrada (viento según la diagonal) | Todas | 1,0 | 1,1 | 1,5 |
| Hexagonal u octogonal | Todas | 1,0 | 1,2 | 1,4 |
| Circular, $D\sqrt{q_z} > 5{,}3$ | Moderadamente suave | 0,5 | 0,6 | 0,7 |
| Circular, $D\sqrt{q_z} > 5{,}3$ | Rugosa ($D'/D \cong 0{,}02$) | 0,7 | 0,8 | 0,9 |
| Circular, $D\sqrt{q_z} > 5{,}3$ | Muy rugosa ($D'/D \cong 0{,}08$) | 0,8 | 1,0 | 1,2 |
| Circular, $D\sqrt{q_z} \le 5{,}3$ | Todas | 0,7 | 0,8 | 1,2 |

Notación:

- $D$ = diámetro de la sección transversal circular y menor dimensión horizontal de las secciones transversales cuadradas, hexagonales u octogonales en elevación bajo consideración, en m.
- $D'$ = profundidad de los elementos que sobresalen, como nervaduras y ribetes, en m.
- $h$ = altura de la estructura, en m.
- $q_z$ = presión dinámica evaluada a la altura $z$ sobre el suelo, en N/m².

Notas:

1. La fuerza del viento de diseño se calculará en función del área de la estructura proyectada en un plano vertical normal a la dirección del viento. Se supondrá que la fuerza actúa paralelamente a la dirección del viento.
2. Se permite la interpolación lineal para valores $h/D$ distintos de los mostrados.

**Figura 4.5-2. Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Estructuras abiertas. Carteles abiertos y estructuras reticuladas**

| $\varepsilon$ | Elementos de caras planas | Elementos circulares, $D\sqrt{q_z} \le 5{,}3$ | Elementos circulares, $D\sqrt{q_z} > 5{,}3$ |
|---|---|---|---|
| < 0,1 | 2 | 1,2 | 0,8 |
| 0,1 a 0,29 | 1,8 | 1,3 | 0,9 |
| 0,3 a 0,7 | 1,6 | 1,5 | 1,1 |

Notación:

- $\varepsilon$ = relación entre el área sólida y el área bruta.
- $D$ = diámetro de un miembro redondo típico, en m.
- $q_z$ = presión dinámica evaluada a la altura $z$ sobre el suelo, en N/m².

Notas:

1. Los carteles con aberturas que representen el 30 % o más del área bruta se clasifican como carteles abiertos.
2. El cálculo de las fuerzas del viento de diseño se basará en el área de todos los miembros expuestos y elementos proyectados en un plano normal a la dirección del viento. Se supondrá que las fuerzas actúan paralelamente a la dirección del viento.
3. El área $A_f$ consistente con estos coeficientes de fuerza es el área sólida proyectada normal a la dirección del viento.

**Figura 4.5-3. Coeficientes de fuerza, $(C_f)$. Otras estructuras. Todo $h$. Estructuras abiertas. Torres reticuladas**

| Sección transversal de la torre | $C_f$ |
|---|---|
| Cuadrado | $4{,}0\,\varepsilon^2 - 5{,}9\,\varepsilon + 4{,}0$ |
| Triángulo | $3{,}4\,\varepsilon^2 - 4{,}7\,\varepsilon + 3{,}4$ |

Notación:

- $\varepsilon$: relación entre el área sólida y el área bruta de una cara de la torre para el segmento en consideración.

Notas:

1. Para todas las direcciones del viento consideradas, el área $A_f$ consistente con los coeficientes de fuerza especificados será el área sólida de la cara de una torre proyectada en el plano de esa cara para el segmento de torre en consideración.
2. Los coeficientes de fuerza especificados son para torres con ángulos estructurales o elementos de lados planos similares.
3. Para torres que contienen miembros redondeados, es aceptable multiplicar los coeficientes de fuerza especificados por el siguiente factor al determinar las fuerzas del viento en dichos miembros:<br>$0{,}51\,\varepsilon^2 + 0{,}57$, pero no > 1,0
4. Las fuerzas del viento se aplicarán en las direcciones que den como resultado fuerzas y reacciones máximas en los miembros. Para torres con secciones transversales cuadradas, las fuerzas del viento se multiplicarán por el siguiente factor cuando el viento se dirija a lo largo de la diagonal de una torre:<br>$1 + 0{,}75\,\varepsilon$, pero no > 1,2
5. Las fuerzas del viento en los accesorios de la torre, como escaleras, conductos, luces, ascensores, etc., se calcularán utilizando los coeficientes de fuerza apropiados para estos elementos.
6. Se debe tener en cuenta el incremento de cargas debido a la adherencia de hielo. (Ver Reglamento CIRSOC 104).

**Figura 4.5-4. Nomenclatura. Otras estructuras. $h \le 40$ m, $D \le 40$ m, $0{,}25 \le H/D < 4{,}0$. Silos, tanques y recipientes cilíndricos verticales cerrados – aislados**

![](../figuras/fig-4.5-4.jpg)

*Descripción de la figura:* planta de un recipiente circular de diámetro $D$ con el ángulo $\alpha$ medido desde la dirección del viento, y dos vistas: apoyado en el suelo y elevado sobre el suelo con un espaciamiento $C \le H$. En ambas se marcan $h$, $H$ y $Z$.

Notación:

- $C$ = espaciamiento, en m.
- $D$ = diámetro de una estructura circular, en m.
- $h$ = altura media de la cubierta, en m.
- $H$ = altura del cilindro sólido, en m.
- $Z$ = altura al centroide del área proyectada de la estructura circular, en m.
- $\alpha$ = ángulo de la dirección del viento, en grados.

**Figura 4.5-5. Coeficientes de presión externa, $C_p$. Otras estructuras. $h \le 40$ m, $D \le 40$ m y $0{,}25 \le H/D < 4$. Techos de silos, tanques y recipientes cilíndricos verticales**

![](../figuras/fig-4.5-5.jpg)

*Descripción de la figura:* plantas y elevaciones con las dos zonas del techo separadas por una línea perpendicular al viento: Zona 1 a barlovento y Zona 2 a sotavento. En techos planos, cónicos con $\theta < 10°$ o abovedados, la Zona 1 tiene un largo $b$ medido desde el borde de barlovento. En techos cónicos con $10° < \theta < 30°$, la Zona 1 mide $0{,}6D$ y la Zona 2, $0{,}4D$.

Notación:

- $h$ = altura media de la cubierta, en m.
- $H$ = altura del cilindro sólido, en m.
- $D$ = diámetro de una estructura circular, en m.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

**Coeficientes de presión externa $C_p$**

| Zona | $C_p$ |
|---|---|
| Zona 1 | -0,8 |
| Zona 2 | -0,5 |

Notas:

Para techos con $\theta$ promedio menor a 10°, la dimensión, $b$, se determinará de la siguiente manera.

| $H/D$ | $b$ |
|---|---|
| 0,25 | $0{,}2D$ |
| 0,5 | $0{,}5D$ |
| ≥ 1,0 | $0{,}1h + 0{,}6D$ |

Se permite la interpolación lineal.

**Figura 4.5-6. Coeficientes de fuerza de arrastre, $(C_f)$, y coeficientes de presión del techo, $C_p$. Otras estructuras. $h \le 40$ m, $D \le 40$ m, $0{,}25 \le H/D < 4$, espacios entre centros $\le 1{,}25D$. Silos, tanques y recipientes cilíndricos verticales cerrados – agrupados**

![](../figuras/fig-4.5-6.jpg)

*Descripción de la figura:* plantas y elevaciones con las dos zonas del techo separadas por una línea perpendicular al viento: Zona 1 a barlovento y Zona 2 a sotavento. En techos planos, cónicos con $\theta < 10°$ o abovedados, cada zona mide $0{,}5D$. En techos cónicos con $10° < \theta < 30°$, la Zona 1 mide $0{,}6D$ y la Zona 2, $0{,}4D$.

Notación:

- $D$ = diámetro de una estructura circular, en m.
- $h$ = altura media del techo, en m.
- $H$ = la altura del cilindro sólido, en m.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

**Coeficiente de fuerza de arrastre $(C_f)$ en paredes proyectadas**

| $H/D$ | $C_f$ | Usar con |
|---|---|---|
| < 1 | 1,3 | $q_h$ |
| 2 | 1,1 | $q_h$ |
| 4 | 1,0 | $q_h$ |

**Coeficientes de presión del techo, $C_p$, para uso con $q_h$**

| Ángulo del techo | $H/D$ | Zona 1 | Zona 2 |
|---|---|---|---|
| $\theta < 10°$ | ≤ 0,5 | -0,9 | -0,5 |
| $\theta < 10°$ | ≥ 1,0 | -1,3 | -0,7 |
| $10° < \theta < 30°$ | ≤ 4,0 | -1,0 | -0,6 |

**Figura 4.5-7. Cargas de viento de diseño. Otras estructuras. Todas las alturas. Edificios cerrados, parcialmente cerrados y parcialmente abiertos. Paneles solares en techos con $\theta \le 7°$**

![](../figuras/fig-4.5-7.jpg)

*Descripción de la figura:* planta del techo con las zonas: Zona 3 en las esquinas ($2h \times 2h$), Zona 2 en el resto de una franja perimetral de ancho $2h$ y Zona 1 en el interior. Elevación con un panel de cuerda $L_p$ inclinado $\omega$ respecto del techo, a $h_1$ (borde inferior) y $h_2$ (borde superior), y el parapeto $h_{pt}$. Dos gráficos dan $(GC_{rn})_{nom}$ en función del área de viento normalizada $A_n$ (escala logarítmica). Una planta de conjuntos muestra los colectores expuestos ($\gamma_E = 1{,}5$): las filas de los bordes del conjunto y los extremos de cada fila en un largo $1{,}5L_p$; los demás no están expuestos ($\gamma_E = 1{,}0$). El ejemplo dibujado corresponde a $d_0 > 0{,}5h$, $d_1 > \max(4h_2;\ 1{,}25 \text{ m})$ y $d_2 < \max(4h_2;\ 1{,}25 \text{ m})$.

**Coeficiente de presión neta nominal, $(GC_{rn})_{nom}$**

Valores en los vértices de las rectas (lineales en el logaritmo de $A_n$). Los de $A_n$ = 500 y 5000 están rotulados en el gráfico; los de $A_n \le 1$ se leyeron de la escala (aproximados).

| $\omega$ | Zona | $A_n \le 1$ | $A_n = 500$ | $A_n = 5000$ |
|---|---|---|---|---|
| $0° \le \omega \le 5°$ | 1 | 1,5 | 0,35 | 0,10 |
| $0° \le \omega \le 5°$ | 2 | 2,0 | 0,45 | 0,15 |
| $0° \le \omega \le 5°$ | 3 | 2,3 | 0,50 | 0,15 |
| $15° \le \omega \le 35°$ | 1 | 2,0 | 0,56 | 0,3 |
| $15° \le \omega \le 35°$ | 2 | 2,9 | 0,65 | 0,4 |
| $15° \le \omega \le 35°$ | 3 | 3,5 | 0,80 | 0,5 |

**Figura 4.5-7 (continuación). Cargas de viento de diseño. Otras estructuras. Todas las alturas. Edificios cerrados, parcialmente cerrados y parcialmente abiertos. Paneles solares en techos con $\theta \le 7°$**

Notación:

- $A$ = área de viento efectiva, en m².
- $A_n$ = área de viento normalizada, adimensional.
- $d_0$ = para un conjunto de paneles solares en el techo, distancia horizontal ortogonal entre el borde del conjunto y el borde del edificio.
- $d_1$ = para un conjunto de paneles solares en el techo, distancia horizontal ortogonal entre bordes de conjuntos adyacentes, ignorando cualquier equipo de azotea, en m.
- $d_2$ = para paneles solares de un mismo conjunto en el techo, distancia horizontal desde el borde de un panel hasta el borde más cercano en la siguiente fila, en m.
- $h$ = altura media del techo de un edificio, excepto cuando el ángulo del techo $\theta$ sea menor o igual a 10°, en cuyo caso será la altura del alero, en m.
- $h_1$ = altura de la brecha entre los paneles y la superficie del techo, en m.
- $h_2$ = altura de un panel solar sobre el techo en el borde superior del panel, en m.
- $h_{pt}$ = altura media del parapeto sobre la superficie del techo adyacente, para usar con la ecuación 4.5-4 [sic], en m.
- $L_p$ = longitud de la cuerda del panel.
- $W_L$ = ancho de un edificio en su lado más largo, en m.
- $W_S$ = ancho de un edificio en su lado más corto, en m.
- $\gamma_E$ = factor de mayoración de borde.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.
- $\omega$ = ángulo que forma el panel solar con la superficie del techo en grados.

Notas:

1. $(GC_{rn})$ actúa hacia (+) y alejándose (-) de la superficie superior de los paneles.
2. Se permite la interpolación lineal para $\omega$ entre 5° y 15°.
3. $A_n = A \cdot (1000 / [\max(L_b;\ 4{,}5 \text{ m})^2])$, donde $A$ es el área de viento efectiva del elemento estructural del panel solar que se está considerando, y $L_b$ es el mínimo entre $0{,}4(hW_L)^{0{,}5}$ ó $h$ ó $W_s$, en m.

*Nota de transcripción:* $h_{pt}$ interviene en el factor $\gamma_p$ de la expresión (4.5-6), no en la (4.5-4).

**Figura 4.5-8. Factor de ecualización de presión del panel solar, $\gamma_a$. Otras estructuras. Todas las alturas. Edificios cerrados, parcialmente cerrados y parcialmente abiertos. Paneles solares paralelos a la superficie del techo en edificios de todas las alturas e inclinaciones de techo**

![](../figuras/fig-4.5-8.jpg)

*Descripción de la figura:* $\gamma_a$ en función del área de viento efectiva $A$ (m², escala logarítmica, 0,1 a 100).

Vértices leídos del gráfico (aproximados), con variación lineal en el logaritmo de $A$ entre ellos:

| $A$ (m²) | 0,1 a 1 | 10 a 100 |
|---|---|---|
| $\gamma_a$ | 0,8 | 0,4 |

**Figura 4.5-9. Parámetros para la aplicación de los requisitos. Otras estructuras. Sistema de paneles solares de inclinación fija montados en el terreno**

![](../figuras/fig-4.5-9.jpg)

*Descripción de la figura:* planta de un conjunto de filas de paneles con las zonas: la Zona 2 ocupa las tres filas de cada extremo en sentido transversal y un ancho $d_p$ en los extremos de las filas; la Zona 1 es el interior. Si las filas están desfasadas, el ancho de la Zona 2 depende de $d_s$. Se marcan $W_g$ (ancho del conjunto), $S$ (separación entre filas), $S_T$ (espacio libre transversal), $S_L$ (espacio libre longitudinal) y $S_p$ (espacio entre paneles). La elevación muestra la cuerda $L_c$, la inclinación $\omega$, la altura $h$ y las acciones $\pm(GC_{gn})$, $\pm F_n$ y $\pm(GC_{gn})$ [sic], $\pm M_c$.

Notas:

- $d_p$ = distancia horizontal del borde de la Zona 1 al extremo de la fila, en metros; $d_p = 4L_c$ o 9 m, el valor que resulte menor.
- $d_s$ = distancia horizontal entre extremos desfasados de filas contiguas, en m.

1. Cuando un área abierta con fines de acceso y/o de paso libre supere una distancia igual a $0{,}25L_c$ en la dirección longitudinal, o a $2S$ en la dirección transversal, se formará una nueva Zona 2 en el lugar donde se encuentran los conjuntos.
2. Cuando $d_s > 1{,}5L_c$, el ancho de la Zona 2 se incrementará hasta $d_s$ en la dirección longitudinal.
3. El ancho de la Zona 2 será siempre de tres hileras en sentido transversal.

**Figura 4.5-10. Cargas de viento de diseño: coeficientes estáticos de carga de viento. Otras estructuras. Sistema de paneles solares de inclinación fija montados en el terreno**

![](../figuras/fig-4.5-10.jpg)

*Descripción de la figura:* cuatro gráficos de los coeficientes estáticos (con signo ±) en función del área efectiva de viento $A$ (m², escala logarítmica, 0,1 a 1000), para las zonas 1 y 2.

Valores en los vértices de las rectas (lineales en el logaritmo de $A$ entre 1 y 500 m²). Los marcados con ⁽ᵃ⁾ se leyeron de la escala (aproximados); los demás están rotulados en el gráfico.

**Coeficientes de Presión Neta Estática para las zonas 1 y 2, $\pm(GC_{gn_{estático}})$**

| $\omega$ | Zona | $A \le 1$ m² | $A \ge 500$ m² |
|---|---|---|---|
| $0° < \omega \le 5°$ | 1 | 1,5 | 0,8 |
| $0° < \omega \le 5°$ | 2 | 2,5 | 1,5 |
| $15° \le \omega \le 60°$ | 1 | 3,0 ⁽ᵃ⁾ | 1,0 ⁽ᵃ⁾ |
| $15° \le \omega \le 60°$ | 2 | 5,0 ⁽ᵃ⁾ | 1,5 |

**Coeficientes de Momento Estático para las zonas 1 y 2, $\pm(GC_{gm_{estático}})$**

| $\omega$ | Zona | $A \le 1$ m² | $A \ge 500$ m² |
|---|---|---|---|
| $0° < \omega \le 5°$ | 1 | 0,20 ⁽ᵃ⁾ | 0,10 ⁽ᵃ⁾ |
| $0° < \omega \le 5°$ | 2 | 0,30 ⁽ᵃ⁾ | 0,20 ⁽ᵃ⁾ |
| $15° \le \omega \le 60°$ | 1 | 0,45 | 0,15 |
| $15° \le \omega \le 60°$ | 2 | 0,70 ⁽ᵃ⁾ | 0,20 ⁽ᵃ⁾ |

Notas:

1. Se permitirá la interpolación lineal para los valores de $\omega$ comprendidos entre 5° y 15°.
2. $(GC_{gn})$ representa las presiones netas (aporte de las superficies superior e inferior de los paneles solares); los signos más y menos corresponden a las fuerzas que actúan hacia y desde los paneles, respectivamente; cada elemento estructural se diseñará para soportar los máximos esfuerzos producidos por estos dos casos de carga.
3. $(GC_{gm})$ representa los momentos con respecto al centro del plano de los paneles (aporte de las superficies superior e inferior de los paneles solares) que comprende la longitud de la cuerda del panel $(L_c)$; los coeficientes positivos indican los momentos que actúan en el sentido contrario al de las agujas del reloj (ver la Figura 4.5-9), mientras que los coeficientes negativos indican los momentos que actúan en el sentido de las agujas del reloj; cada elemento estructural se diseñará para soportar los máximos esfuerzos producidos por estos dos casos de carga.

**Figura 4.5-11. Cargas de viento de diseño: coeficientes dinámicos de carga de viento. Otras estructuras. Sistema de paneles solares de inclinación fija montados en el terreno**

![](../figuras/fig-4.5-11.jpg)

*Descripción de la figura:* ocho gráficos de los coeficientes dinámicos (con signo ±) en función de la frecuencia reducida $N_s$ (0 a 0,8), para las zonas 1 y 2 y un amortiguamiento $\beta$ = 1 %.

Valores en los vértices de las poligonales (lineales en $N_s$). Los marcados con ⁽ᵃ⁾ se leyeron de la escala (aproximados); los demás están rotulados en el gráfico. En $0° < \omega < 15°$ no hay vértice en $N_s = 0{,}3$.

**Coeficientes de Presión Neta Dinámica para las zonas 1 y 2, $\pm(GC_{gn_{dinámico}})$**

| Área | $\omega$ | Zona | $N_s \le 0{,}2$ | $N_s = 0{,}3$ | $N_s \ge 0{,}7$ |
|---|---|---|---|---|---|
| $A \le A_1$ | $0° < \omega < 15°$ | 1 | 1,2 | — | 0,36 |
| $A \le A_1$ | $0° < \omega < 15°$ | 2 | 2,2 | — | 0,80 |
| $A \le A_1$ | $15° \le \omega \le 60°$ | 1 | 2,4 | 1,2 | 0,40 |
| $A \le A_1$ | $15° \le \omega \le 60°$ | 2 | 4,2 | 1,6 | 0,40 |
| $A \ge A_2$ | $0° < \omega < 15°$ | 1 | 0,90 | — | 0,20 |
| $A \ge A_2$ | $0° < \omega < 15°$ | 2 | 1,2 | — | 0,30 |
| $A \ge A_2$ | $15° \le \omega \le 60°$ | 1 | 1,7 | 0,8 | 0,40 |
| $A \ge A_2$ | $15° \le \omega \le 60°$ | 2 | 3,4 | 1,2 | 0,40 |

**Coeficientes de Momento Dinámico para las zonas 1 y 2, $\pm(GC_{gm_{dinámico}})$**

| Área | $\omega$ | Zona | $N_s \le 0{,}2$ | $N_s = 0{,}3$ | $N_s \ge 0{,}7$ |
|---|---|---|---|---|---|
| $A \le A_1$ | $0° < \omega < 15°$ | 1 | 0,27 | — | 0,08 |
| $A \le A_1$ | $0° < \omega < 15°$ | 2 | 0,40 ⁽ᵃ⁾ | — | 0,17 |
| $A \le A_1$ | $15° \le \omega \le 60°$ | 1 | 0,40 ⁽ᵃ⁾ | 0,26 | 0,10 ⁽ᵃ⁾ |
| $A \le A_1$ | $15° \le \omega \le 60°$ | 2 | 0,75 | 0,40 | 0,18 |
| $A \ge A_2$ | $0° < \omega < 15°$ | 1 | 0,20 ⁽ᵃ⁾ | — | 0,05 ⁽ᵃ⁾ |
| $A \ge A_2$ | $0° < \omega < 15°$ | 2 | 0,26 | — | 0,10 ⁽ᵃ⁾ |
| $A \ge A_2$ | $15° \le \omega \le 60°$ | 1 | 0,34 | 0,18 | 0,08 |
| $A \ge A_2$ | $15° \le \omega \le 60°$ | 2 | 0,64 | 0,28 | 0,08 |

Notación:

- $A_1 = 4L_c^2$ o 50 m², el que resulte menor.
- $A_2 = 15L_c^2$ o 100 m², el que resulte menor.
- $\beta$ = relación de amortiguación (% del crítico) en el modo de interés.

Notas:

1. Los coeficientes dinámicos con una relación de amortiguamiento, $\beta$, distinta del 1 % (0,01), se calcularán multiplicando los coeficientes de esta figura, por $\sqrt{(0{,}01/\beta)}$, donde $\beta \le 0{,}05$.
2. Se permitirá la interpolación lineal para valores intermedios del área de viento efectiva, $A$.
