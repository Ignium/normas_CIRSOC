# Apéndice 3. Proyecto para cargas cíclicas (fatiga)

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 273–293; del PDF de Comentarios: 255–258.*

Este Apéndice es aplicable a miembros y uniones solicitados por cargas cíclicas dentro del rango elástico de tensiones, de frecuencia e intensidad suficiente para iniciar la fisuración y la falla progresiva que definen el estado límite de fatiga.

Su contenido se organiza de la siguiente manera:

- 3.1. Especificaciones generales

- 3.2. Determinación de las tensiones máximas y del rango de tensión

- 3.3. Verificación del estado límite de fatiga para material base y juntas soldadas. Rango de tensión de diseño

- 3.4. Verificación del estado límite de fatiga para bulones y partes roscadas. Rango de tensión de diseño

- 3.5. Requerimientos especiales para fabricación y montaje.

> **Comentario general del Apéndice 3.**
>
> Las especificaciones de este Apéndice son prácticamente las mismas contenidas en el Capítulo K y en el Apéndice K del Reglamento CIRSOC 301-2005.
>
> Cuando el estado límite de fatiga sea una consideración del Proyecto Estructural, su intensidad se verá afectada principalmente por el número de variaciones de carga, el valor del rango de tensión y la intensidad de las concentraciones de tensiones asociadas a los detalles específicos. Normalmente la mayoría de los elementos de las estructuras de edificios no están sometidos a un gran número de ciclos de carga con máxima tensión. Por ello en general no es necesario considerar los problemas de fatiga en el Proyecto de estructuras de edificios. Sin embargo, cuando se presentan y son suficientemente severos, el efecto de fatiga es importante y será necesario satisfacer todas las especificaciones del Apéndice 3 del Reglamento CIRSOC 301-2018.

## 3.1. Especificaciones generales

Las especificaciones de este Apéndice son aplicables a tensiones determinadas por la acción de cargas de servicio en combinaciones para estados límite de servicio. La máxima tensión debida a cargas de servicio será menor o igual a 0,66 F_y.

El rango de tensión se define como la magnitud del cambio de tensión debido a la aplicación y retiro de las sobrecargas útiles no mayoradas. En el caso de tensiones oscilatorias alternadas el rango de tensión será calculado como la suma de los valores absolutos de la máxima tensión repetida de tracción y de la máxima tensión repetida de compresión o por la suma de los valores absolutos de las máximas tensiones de corte en sentidos opuestos, en todos los casos en el punto de probable iniciación de la fisuración.

En el caso de juntas a tope con soldaduras a tope de penetración completa, el máximo rango de tensión calculado por la expresión (3.1) será de explicación sólo para aquellas soldaduras sin defectos que satisfagan los requerimientos de aceptación dados en las Secciones 6.12.2. y 6.13.2. del Reglamento CIRSOC 304-2007.

No se evaluará la resistencia a los efectos de fatiga si el rango de tensión debido a las sobrecargas útiles es menor que el umbral de rango de tensión, F_{TH,} dado en la Tabla 3.1. de este Apéndice.

No se evaluará la resistencia a los efectos de fatiga si el número de aplicaciones de las sobrecargas útiles en la vida útil del elemento estructural considerado es menor que 2x10^4.

No se evaluará la resistencia a los efectos de fatiga en miembros de edificios solicitados por acciones de viento especificadas por el Reglamento CIRSOC 102-2005.

La resistencia a los efectos de fatiga determinada por las especificaciones de este Apéndice será aplicable a estructuras con adecuada protección contra la corrosión y sometidas a atmósferas poco corrosivas, tal como las condiciones atmosféricas normales.

La resistencia a los efectos de fatiga determinada por las especificaciones de este Apéndice sólo será aplicable a estructuras sometidas a temperaturas menores o iguales que 150ºC.

El Proyectista deberá especificar ya sea los detalles completos incluyendo dimensiones de soldaduras, o bien especificar los ciclos previstos en la vida útil y los rangos máximos de momentos flectores, esfuerzos de corte y reacciones para las uniones.

> **Comentario C 3.1.** Especificaciones generales. En general, miembros y uniones sometidos a unos pocos miles de ciclos de carga no sufren los efectos de fatiga, excepto tal vez algunos casos de detalles particularmente sensibles a fatiga y en que las tensiones son totalmente alternadas. Esto es porque el rango de tensión estática de diseño admisible está limitado por la tensión de diseño estática. Con bajos niveles de tensiones de tracción cíclicas, el punto es alcanzado con un rango de tensión también pequeño y la fisuración por fatiga no se inicia, independientemente del número de ciclos de carga. Este nivel de tensión se define como umbral de rango de tensión de fatiga F_{TH}.
>
> Extensos programas de ensayos realizados en probetas a escala natural y fundamentados en análisis teóricos de tensiones (Fisher, Frank,Hirt y McNamee, 1970; Fisher, Albrecht, Yen y Kliingerman, 1974) han confirmado las siguientes conclusiones generales:
>
> (1) Grandes rangos de tensiones y la presencia de muescas y entalladuras severas son las variables dominantes para los efectos de fatiga en vigas y detalles constructivos soldados.
>
> (2) Otras variables como las tensiones mínimas, medias y máximas no son importantes a los efectos del Proyecto Estructural.
>
> (3) Los aceros estructurales con límites de fluencia comprendidos entre 235 MPa y 690 MPa no presentan diferencias significativas en la resistencia a fatiga en detalles constructivos soldados fabricados de manera similar.

## 3.2. Cálculo de la tensión máxima y del rango de tensión

La determinación de las tensiones se hará por análisis elástico. Las tensiones no serán amplificadas por factores de concentración de tensiones resultantes de discontinuidades geométricas.

Para bulones y barras roscadas sometidos a tracción axil, se incluirán en el cálculo de la tensión los efectos de la acción de palanca, si ella existiera.

En el caso de tensión axil combinada con flexión, la máxima tensión de cada clase será aquélla determinada por los efectos concurrentes de las cargas aplicadas.

Para miembros con secciones transversales simétricas, los pasadores y soldaduras serán dispuestos simétricamente respecto de los ejes del miembro, o bien las tensiones resultantes de la excentricidad serán incluidas en la determinación del rango de tensión.

Para miembros de ángulo simple donde el centro de gravedad de las soldaduras de unión se ubica entre la línea del centro de gravedad de la sección transversal del ángulo y el eje de gravedad del ala unida, se podrán ignorar los efectos de la excentricidad. Si el centro de gravedad de las soldaduras de unión se ubica fuera de dicha zona, se deberán incluir en el cálculo del rango de tensión las tensiones debidas al efecto de la excentricidad.

> **Comentario C 3.2.** Determinación de la tensión máxima y del rango de tensión. Tensiones oscilatorias que no incluyan tensiones de tracción, no causan la propagación de fisuras, por lo que esta situación de variación de carga no se considera una situación de fatiga.
>
> Por otra parte, en elementos de barras sometidos solamente a tensiones de compresión, se pueden iniciar fisuras de fatiga en zonas que tengan altas tensiones residuales. En esos casos, generalmente las fisuras no se propagarán más allá de la región con tensiones residuales, porque la tensión residual será aliviada por la fisura. Por esta razón los rangos de tensiones que están completamente en compresión no son investigados por fatiga. Para casos que incluyen tensiones cíclicas alternadas (tensiones reversibles), el rango de tensión se calculará como la suma de los valores absolutos de la máxima tensión de compresión y de la máxima tensión de tracción producidas para las distintas direcciones de actuación de la sobrecarga útil.

## 3.3. Verificación del estado límite de fatiga para material base y juntas soldadas. Rango de tensión de diseño

El rango de tensión bajo la acción de las cargas de servicio será menor o igual que el rango de tensión de diseño, determinado según las siguientes especificaciones:

(a) Para Categorías de tensión A, B, B', C, D, E y E', el rango de tensión de diseño F_{SR} será determinado por la expresión (3.1).

$$ F_{SR} = \left(\frac{327\,C_f}{N}\right)^{0{,}333} \ge F_{TH} \tag{3.1} $$

siendo:

F_{SR} el rango de tensión de diseño, en MPa.

C_f la constante obtenida de la Tabla 3.1. de este Apéndice según la categoría de tensión.

N - el número de variaciones del rango de tensión en la vida útil de la estructura.

- el número de variaciones del rango de tensión por día x 365 x años de vida útil.

F_{TH} el umbral de rango de tensión de fatiga, rango de tensión máximo para vida útil indefinida, obtenido de la Tabla 3.1., en MPa.

(b) Para categoría de tensión F, el rango de tensión de diseño F_{SR} (MPa) será determinado por la expresión (3.2).

$$ F_{SR} = \left(\frac{11 \times 10^4\,C_f}{N}\right)^{0{,}167} \ge F_{TH} \tag{3.2} $$

(c) Para chapas traccionadas unidas con juntas en cruz, en Te o en ángulo, con soldaduras transversales a la dirección de la tensión del tipo a tope de penetración completa, a tope de penetración parcial, de filete o combinación de ellas, el rango de tensión de diseño en la sección transversal de la chapa traccionada cercana al pie de la soldadura, será determinado según las siguientes especificaciones:

• Basado en que la iniciación de la fisura se produce en el pie de la soldadura, el rango de tensión de diseño de la chapa traccionada, F_{SR}, deberá ser determinado por la expresión (3.3), para Categoría C, lo que resulta:

$$ F_{SR} = \left(\frac{14{,}4 \times 10^{11}}{N}\right)^{0{,}333} \ge 68{,}9 \text{ MPa} \tag{3.3} $$

• Basado en que la iniciación de la fisura se produce en la raíz de la soldadura, cuando se usan soldaduras a tope de penetración parcial transversales, con o sin soldaduras de filete de refuerzo o contorno, el rango de tensión de diseño de la chapa traccionada en la sección transversal cercana al pie de la soldadura deberá ser determinado por la expresión (3.4), correspondiente a la Categoría C':

$$ F_{SR} = R_{JPP}\left(\frac{14{,}4 \times 10^{11}}{N}\right)^{0{,}333} \tag{3.4} $$

siendo:

R_{JPP} el factor de reducción para soldaduras transversales de penetración parcial (JPP) reforzadas o no reforzadas. Si R_{JPP} = 1 se usará Categoría C:

$$ = \left(\frac{1{,}12 - 1{,}01\left(\dfrac{2a}{t_p}\right) + 1{,}24\left(\dfrac{w}{t_p}\right)}{t_p^{0{,}167}}\right) \times 0{,}68 \le 1{,}0 \tag{3.5} $$

2 a la longitud de la cara de la raíz no soldada en la dirección del espesor de la chapa traccionada, en cm.

w el lado de la soldadura de filete de refuerzo o contorno, si existe, en la dirección del espesor de la chapa traccionada, en cm.

t_p el espesor de la chapa traccionada, en cm.

• Basado en que la iniciación de la fisura se produce desde las raíces del par de soldaduras transversales de filete ubicadas en lados opuestos de la chapa traccionada, el rango de tensión de diseño F_{SR} de la sección transversal cercano al pie de las soldaduras deberá ser determinado por la expresión (3.6), correspondiente a la Categoría C'':

$$ F_{SR} = R_{FIL}\left(\frac{14{,}4 \times 10^{11}}{N}\right)^{0{,}333} \tag{3.6} $$

siendo:

R_{FIL} el factor de reducción para juntas que sólo usan un par de soldaduras de filete transversales. Si R_{FIL} = 1 se usará Categoría C.

$$ = \left(\frac{0{,}10 + 1{,}24\,(w/t_p)}{t_p^{0{,}167}}\right) \times 0{,}68 \le 1{,}0 \tag{3.7} $$

> **Comentario C 3.3.** Verificación del estado límite de fatiga para material base y juntas soldadas. Rango de tensión de diseño. La resistencia a la fatiga se ha obtenido de una relación exponencial entre el número de ciclos a la falla N y el rango de tensión S_r, llamada relación S-N de la forma:
>
> $$ N = \frac{C_f}{S_r^n} \tag{C-3.1} $$
>
> Generalmente la relación general se grafica como una función log-log lineal de la forma (Log N = A- n Log S_r). La Figura C-3.1. muestra la familia de curvas de resistencia a la fatiga identificadas como categorías A, B, B', C, C', D, E y E'. Estas relaciones fueron establecidas en base a una extensa base de datos de ensayos desarrollados en Estados Unidos y en otros países (Keating y Fisher, 1986). El rango de tensión de diseño ha sido desarrollado por ajuste del coeficiente C_f de manera que entregue una curva de diseño que abarque dos desviaciones estándar del error estándar de la estimación de los ciclos de vida de fatiga bajo la relación S-N media de los datos reales de ensayo. Estos valores de C_f corresponden a una probabilidad de falla de 2,5% en la vida útil de Proyecto.
>
> **Figura C-3.1. Curvas de resistencia a la fatiga**
>
> ![](../figuras/fig-C-3.1.jpg)
>
> *Descripción de la figura:* rango de tensiones $F_{SR}$ (ksi a la izquierda, MPa a la derecha) en función del número de ciclos $N$, de $10^5$ a $10^8$, en escala logarítmica, para las categorías A, B, B', C y C', D, E y E'. La línea de trazos es el umbral $F_{TH}$ de cada categoría. Los valores se calculan con las constantes $C_f$ y los umbrales de la Tabla 3.1 del Reglamento.
>
> La Tabla 3.1. del Anexo 3 del Reglamento se organiza en 8 secciones con los parámetros necesarios para el proyecto para fatiga:
>
> La Sección 1 presenta la información necesaria y ejemplos para elementos de acero (chapa base) con bordes cortados, recortes o agujeros taladrados o escariados.
>
> La Sección 2 presenta la información necesaria y ejemplos de varios tipos de uniones con pasadores incluyendo barras de ojo y barras unidas por pernos.
>
> La Sección 3 presenta la información necesaria y ejemplos relacionados con uniones soldadas utilizadas en barras armadas, tales como soldaduras longitudinales y transversales a tope y de filete.
>
> La Sección 4 presenta la información necesaria y ejemplos de soldaduras de filete extremas longitudinales que trasmiten corte.
>
> La Sección 5 presenta la información necesaria y ejemplos para varios tipos de soldaduras a tope y de filete que son transversales a la tensión aplicada.
>
> La Sección 6 presenta la información necesaria y ejemplos sobre una variedad de elementos unidos a bordes de alas o a placas de alma con soldaduras a tope de penetración parcial o completa o soldaduras de filete.
>
> La Sección 7 presenta la información necesaria y ejemplos sobre piezas cortas accesorias unidas a otros elementos estructurales.
>
> La Sección 8 presenta la información necesaria y ejemplos de: impacto en el metal base de pernos de corte y soldaduras de tapón y de muesca; corte en garganta de soldaduras de filete y en soldaduras de tapón y de muesca; tracción en la rosca de bulones, torniquetes y barras roscadas.
>
> La Tabla es la misma designada como A-K.3.1. del Reglamento CIRSOC 301-2005. Solo presenta una modificación en la Sección 8.5.
>
> Cuando los detalles constructivos incluyen más de una categoría en un mismo lugar de un miembro, el rango de tensiones deberá ser limitado al correspondiente a la categoría más severa.
>
> Cuando las muescas o entalladuras producidas por la fabricación se ubiquen en zonas sometidas a un pequeño rango de tensiones, a menudo no será necesaria una sección del miembro mayor que la requerida para cargas estáticas.
>
> Para los elementos con chapas traccionadas unidas en su extremo por soldaduras transversales a tope o de filete, en las cuales hay más de un punto de inicio de la fisura por fatiga, uno de esos puntos será más crítico que los otros, dependiendo del tipo de junta soldada y del espesor del material. Independientemente del punto en que se inicia la fisura dentro de la junta, el rango de tensión de diseño se aplicará al material unido en el pie de la soldadura.

## 3.4. Verificación del estado límite de fatiga para bulones y partes roscadas . Rango de tensión de diseño

El rango de tensión para cargas de servicio será menor o igual que el rango de tensión de diseño determinado según las siguientes especificaciones:

(a) Para pasadores mecánicos en uniones sometidas a fuerzas de corte, el máximo rango de tensión en el material unido para cargas de servicio será menor o igual que el rango de tensión de diseño calculado con la expresión (3.1) donde C_f y F_{TH} serán tomados de la Sección 2 de la Tabla 3.1. de este Apéndice.

(b) Para bulones de alta resistencia, bulones comunes, y varillas de anclaje roscadas con roscas cortadas, laminadas o esmeriladas, el máximo rango de tensión de tracción en el área neta a tracción para fuerzas axiles y momento aplicadas y fuerzas resultantes del efecto de la acción de palanca, será menor o igual que el rango de tensión de diseño determinado con la expresión (3.8), (como para Categoría G). El área neta a tracción A_t, en cm^2 será calculada con la expresión (3.9).

$$ F_{SR} = \left(\frac{1{,}28 \times 10^{11}}{N}\right)^{0{,}333} \ge 48 \tag{3.8} $$

$$ A_t = \frac{\pi}{4}\,(d_b - 0{,}9382\,P)^2 \tag{3.9} $$

siendo:

P el paso de rosca, en cm / rosca.

d_b el diámetro nominal (diámetro del cuerpo o espiga), en cm.

Para juntas en las cuales el material dentro de la zona de apriete no se limita al acero, o juntas que no son pretensadas con los requerimientos de la Tabla J.3.1., todas las fuerzas axiles y momentos aplicados más los efectos de la acción de palanca (si existe) se supondrán tomados exclusivamente por los bulones o barras roscadas.

Para juntas en las cuales el material dentro de la zona de apriete es sólo acero y en las cuales los pasadores son pretensados según lo especificado en la Tabla J.3.1., se permite usar un análisis de la rigidez relativa de las partes unidas y de los bulones a fin de determinar el rango de tensión de tracción en los bulones pretensados debidos a las fuerzas axiles y momentos producidos por la totalidad de las sobrecargas útiles de servicio mas los efectos de la acción de palanca (si existe). Alternativamente el rango de tensión en los bulones puede ser tomado como el 20% del valor absoluto de la tensión en el área neta a tracción debida a la fuerza axil y al momento producidos por la acción de las cargas de servicio permanentes, sobrecargas útiles y otras cargas variables.

> **Comentario C 3.4.** Verificación del estado límite de fatiga para bulones y partes roscadas. Rango de tensión de diseño. La resistencia a fatiga de bulones sometidos a tracción es predecible si no existe pretensión o acción de palanca. En este Reglamento se dan criterios para cada detalle no pretensado tales como pernos y anclajes roscados. En el caso de bulones pretensados, la deformación de las partes unidas cuando se aplica el pretensado introduce una acción de palanca, cuya intensidad no es totalmente predecible (Kulak y otros, 1987). Los efectos de la acción de palanca no se limitan al cambio de la tracción promedio en el bulón e incluyen flexión en el área roscada bajo la tuerca. Por estas incertidumbres no se incluyen en el Reglamento criterios definitivos para calcular los efectos de la acción de palanca y para el rango de tensión de diseño. Para limitar las incertidumbres relacionadas con los efectos de la acción de palanca sobre la fatiga de bulones pretensados en detalles en que ella ocurre, el rango de tensión de diseño dado en la Tabla 3.1.(del Apéndice 3 del Reglamento) resulta apropiado para cargas de muchos ciclos solo si la acción de palanca producida por las cargas aplicadas es pequeña.
>
> En este Reglamento no se permite el uso de pasadores no pretensados para uniones sometidas a fuerzas cíclicas de corte. Los bulones instalados en uniones que cumplen las especificaciones de las uniones de deslizamiento crítico resultan ilesos cuando se los somete a tensiones cíclicas de corte suficientes, incluso para romper las partes unidas. De allí el criterio especificado en la Sección 2 de la Tabla 3.1. del Apéndice 3 del Reglamento.

## 3.5. Requerimientos especiales para fabricación y montaje

Si se utilizan barras longitudinales de respaldo se permite que permanezcan en su lugar, pero ellas deberán ser continuas. Si es necesario empalmarlas en juntas largas, las barras serán unidas a tope con soldaduras de penetración completa y el refuerzo será pulido antes del armado de la junta. Los respaldos laterales, si son dejados en su lugar deberán estar unidos por soldaduras de filete.

En uniones transversales sometidas a tracción, si se usan barras de respaldo, ellas deberán ser removidas y la junta respaldada escarificada y soldada.

En soldaduras transversales a tope de penetración completa en juntas en ángulo o en Te, en los ángulos entrantes serán agregadas soldaduras de filete de refuerzo de no menos de 6mm de lado.

Las superficies rugosas de los bordes cortados a soplete sujetos a rangos de tensión de tracción significativos deberán tener un esmerilado menor o igual que 25 μm (1000μin), donde la referencia estándar será ASME B46.1.

Los ángulos entrantes de cortes, rebajes y agujeros de acceso para soldar serán ejecutados con radios mayores o iguales a 10 mm por taladrado o punzonado y posterior escariado del agujero, o por corte térmico que forme el radio del corte. Si el radio es formado por corte térmico la superficie del corte será esmerilada hasta dejar la superficie brillante.

Para juntas a tope transversales en zonas de alta tensión de tracción, se usarán chapas de respaldo de inicio para permitir la terminación de la soldadura fuera de los extremos de la junta. Las chapas de respaldo de inicio deberán ser removidas y el extremo de la soldadura será nivelado con el borde de las chapas. No se permite el uso de topes extremos alineados con los bordes de las chapas.

Para los requerimientos de retornos extremos de soldaduras de filete sometidas a cargas cíclicas de servicio, ver la Sección J.2.2.(b) (Terminaciones de soldaduras de filete).

> **Comentario C 3.5.** Requerimientos especiales para fabricación y montaje. Cuando se utilicen barras longitudinales de respaldo y ellas sean dejadas en el lugar, será esencial que las mismas sean continuas o empalmadas con soldaduras a tope de penetración completa. La unión a tope deberá ser pulida antes del montaje. De lo contrario la unión transversal constituirá un defecto que tenderá a fisurarse y puede llevar a una falla prematura por fatiga o incluso a la rotura frágil del miembro soldado.
>
> En uniones transversales solicitadas a tracción, la no realización del escarificado y soldado de la junta es, en uniones Te, una condición inicial de fisuración. En soldaduras a tope, la raíz en la barra de respaldo suele tener discontinuidades que pueden reducir la resistencia a fatiga de la unión. La remoción del respaldo, el escarificado de la junta y el volver a soldar, elimina las discontinuidades no deseadas.
>
> Si se agregan soldaduras de filete en el contorno de soldaduras a tope de penetración completa en los ángulos entrantes de soldaduras en Te y en ángulo, se reduce la concentración de tensiones y mejora la resistencia a la fatiga.
>
> Estudios experimentales en vigas soldadas demostraron que si la rugosidad superficial en los bordes cortados a soplete es menor o igual que 25μm, las fisuras de fatiga no se desarrollarán desde ese borde, sino desde las soldaduras de filete longitudinales que unen las alas al alma (Fisher y otros, 1970; Fisher y otros, 1974). Esto generará una resistencia a la fatiga de categoría B sin necesidad de esmerilar los bordes cortados a soplete.
>
> Las discontinuidades originadas en las esquinas entrantes de cortes, recortes y agujeros de acceso para soldaduras realizados por corte a soplete o punzonado, producen concentración de tensiones en esos puntos, lo que puede reducir la resistencia a la fatiga.
>
> Para evitar una reducción significativa en la resistencia a la fatiga, es aconsejable escariar los agujeros punzonados y esmerilar las superficies cortadas a soplete hasta obtener una superficie brillante.
>
> El uso de chapas de respaldo de inicio en soldaduras a tope transversales mejora la resistencia de la unión soldada en los extremos de la misma. La remoción posterior de las chapas de respaldo de inicio y el esmerilado de los extremos a nivel con los bordes del miembro, elimina discontinuidades perjudiciales para la resistencia a fatiga.

## Figuras y tablas del final del apéndice

**Tabla 3.1. Parámetros para el proyecto para fatiga**

SECCIÓN 1. MATERIAL PLANO FUERA DE CUALQUIER SOLDADURA

| Descripción | Categoría de tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|
| 1.1. Metal base, excepto aceros resistentes a la corrosión no bañados, con superficie laminada o limpia. Bordes cortados a soplete con superficie esmerilada con valor menor o igual a 25 μm, con extremos sin ángulos entrantes. | A | 250x10⁸ | 165 | Fuera de toda soldadura o unión estructural |
| 1.2. Metal base acero resistente a la corrosión no bañado con superficie laminada o limpia. Bordes cortados a soplete con superficie esmerilada con valor menor o igual a 25 μm, con extremos sin ángulos entrantes. | B | 120x10⁸ | 110 | Fuera de toda soldadura o unión estructural |
| 1.3. Elementos con agujeros taladrados o escariados. Elementos con ángulos entrantes en cortes, rebajes, bloques salientes u otra discontinuidad geométrica ejecutada según las especificaciones de la Sección 3.5., excepto agujeros de acceso. | B | 120x10⁸ | 110 | Cerca de cualquier borde externo o perímetro de agujero |
| 1.4. Secciones transversales laminadas con agujeros de acceso para soldar ejecutados según las especificaciones de la Sección J.1.6. y de la Sección 3.5.. Barras con agujeros taladrados o escariados para bulones de unión de arriostramientos ligeros donde existe una pequeña componente longitudinal de la fuerza de la riostra. | C | 44x10⁸ | 69 | Cerca de los ángulos entrantes de los agujeros de acceso o de cualquier pequeño agujero (puede contener bulones para uniones menores). |

SECCION 2. MATERIAL UNIDO EN UNIONES CON PASADORES MECÁNICOS

| Descripción | Categoría de tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|
| 2.1. Área bruta del metal base en juntas traslapadas unidas con bulones de alta resistencia en uniones que cumplen todas las especificaciones de las uniones de deslizamiento crítico. | B | 120x10⁸ | 110 | A lo largo de la sección bruta cerca del agujero. |
| 2.2. Metal base en la sección neta de la unión con bulones de alta resistencia diseñados en base a resistencia a corte pero fabricados e instalados con los requerimientos de las uniones de deslizamiento crítico. | B | 120x10⁸ | 110 | En la sección neta originada al lado del agujero |
| 2.3. Metal base en la sección neta de otras uniones con pasadores mecánicos excepto barras de ojo y barras unidas por perno. | D | 22x10⁸ | 48 | En la sección neta originada al lado del agujero. |
| 2.4. Metal base en la sección neta de barras de ojo y barras unidas por perno. | E | 11x10⁸ | 31 | En la sección neta originada al lado del agujero. |

**Tabla 3.1. (continuación). Ilustración de ejemplos típicos: Secciones 1 y 2**

![](../figuras/fig-p280R1.jpg)

*Descripción de la figura:* croquis de los casos 1.1 a 1.4 y 2.1 a 2.4, con la dirección de la tensión y la fisura potencial. 1.1 y 1.2: chapa y perfil sin uniones. 1.3: cortes, rebajes y agujeros. 1.4: agujeros de acceso y agujeros de unión de una riostra. 2.1: junta traslapada de deslizamiento crítico, con la fisura en la sección bruta. 2.2: unión proyectada como tipo aplastamiento que satisface las especificaciones de deslizamiento crítico, con la fisura en la sección neta. 2.3: bulones con ajuste sin juego, remaches u otros pasadores, con la fisura en la sección neta. 2.4: barra de ojo y barra unida por perno.

**Tabla 3.1. (continuación). Ilustración de ejemplos típicos: Secciones 3 y 4**

![](../figuras/fig-p281R1.jpg)

*Descripción de la figura:* croquis de los casos 3.1 a 3.6 y 4.1. SPC: soldadura a tope de penetración completa. 3.1: soldaduras longitudinales ala-alma y de platabanda. 3.2: sección cajón con barra de respaldo. 3.3: terminación de la soldadura junto a un agujero de acceso. 3.4: filetes intermitentes. 3.5: extremo de platabanda de longitud parcial, con y sin soldadura transversal. 3.6: platabanda más ancha que el ala, sin soldadura transversal en el extremo. 4.1: unión extrema de una barra (perfil o chapa de espesor $t$) con filetes longitudinales.

**Tabla 3.1. (continuación) Parámetros para el proyecto para fatiga**

SECCION 3. COMPONENTES DE UNIONES SOLDADAS DE BARRAS ARMADAS

| Descripción | Categoría de tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|
| 3.1. Metal base y metal de aporte en barras sin piezas accesorias unidas, armadas con chapas o perfiles, unidos por soldaduras longitudinales: continuas a tope de penetración completa, respaldo retomado y soldado por el revés, o por soldaduras de filete continuas. | B | 120x10⁸ | 110 | Desde la superficie o discontinuidades internas en la soldadura fuera del extremo de la misma. |
| 3.2. Metal base y metal de aporte en barras sin piezas accesorias unidas, armadas con chapas o perfiles, unidos por soldaduras longitudinales: continuas a tope de penetración completa con barras de respaldo no removidas o continuas a tope de penetración parcial. | B' | 61x10⁸ | 83 | Desde la superficie o discontinuidades internas en la soldadura incluidas las soldaduras de unión de las barras de respaldo. |
| 3.3. Metal base y metal de aporte en la terminación de soldaduras longitudinales cerca de agujeros de acceso en barras armadas. | D | 22x10⁸ | 48 | Desde la terminación de la soldadura dentro del alma o ala. |
| 3.4. Metal base cerca de los extremos de los segmentos de soldaduras de filete intermitentes. | E | 11x10⁸ | 31 | En el material unido en el comienzo y en sito de soldadura. |
| 3.5. Metal base en los extremos de platabandas de longitud parcial y mas angostas que el ala que tengan extremos en ángulo recto o de ancho variable, con o sin soldaduras transversales; o platabandas mas anchas que el ala, con soldaduras transversales en el extremo. Espesor del ala ≤ 2 cm | E | 11x10⁸ | 31 | En ala en el pie de la soldadura extrema, o en ala en el final de la soldadura longitudinal, o en el borde del ala en contacto con el ancho de la platabanda. |
| 3.5. Ídem. Espesor del ala > 2 cm | E' | 3,9x10⁸ | 18 | Ídem |
| 3.6. Metal base en los extremos de platabandas de longitud parcial, mas anchas que el ala, sin soldaduras transversales en el extremo. | E' | 3,9x10⁸ | 18 | En el borde del ala cerca del extremo de la soldadura de la platabanda. |

SECCION 4. SOLDADURAS LONGITUDINALES DE FILETE EN UNIONES EXTREMAS

| Descripción | Categoría de tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|
| 4.1. Metal base en empalmes de barras axilmente cargadas con soldaduras longitudinales en las uniones extremas. Las soldaduras se ubicarán a cada lado del eje de la barra de manera que la tensión en la soldadura resulte balanceada. t ≤ 1,2 cm | E | 11x10⁸ | 31 | Iniciación desde el extremo de cualquier terminación de soldadura extendiéndose dentro del metal base. |
| 4.1. Ídem. t > 1,2 cm | E' | 3,9x10⁸ | 18 | Ídem |

**Tabla 3.1. (continuación) Parámetros para el proyecto para fatiga**

SECCION 5. SOLDADURAS TRANSVERSALES A LA DIRECCIÓN DE LA TENSIÓN

| Descripción | Categoría de Tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|
| 5.1. Metal base y metal de aporte en o adyacencias a empalmes soldados a tope con penetración completa en secciones laminadas o armadas soldadas, con mecanizado de la soldadura fundamentalmente paralelo a la dirección de la tensión y con calidad garantizada por inspección radiográfica o ultrasónica de acuerdo con los artículos 6.12. o 6.13. del Reglamento CIRSOC 304-2007 | B | 120x10⁸ | 110 | Desde discontinuidades internas del metal de aporte o a lo largo del límite de fusión. |
| 5.2. Metal base y metal de aporte en o adyacencias a empalmes soldados a tope con penetración completa, con mecanizado de la soldadura fundamentalmente paralelo a la dirección de la tensión, en transiciones de espesor o de ancho con pendiente menor o igual a 1 en 2,5. $F_y < 620$ MPa | B | 120x10⁸ | 110 | Desde discontinuidades internas del metal de aporte o a lo largo del límite de fusión o en el inicio de la transición cuando $F_y \ge 620$ MPa |
| 5.2. Ídem. $F_y \ge 620$ MPa | B' | 61x10⁸ | 83 | Ídem |
| 5.3. Metal base con $F_y$ menor o igual que 620 MPa y metal de aporte, en o las adyacencias de empalmes soldados a tope con penetración completa con mecanizado de la soldadura fundamentalmente paralelo a la dirección de la tensión, en transiciones de ancho con radio menor o igual que 600 mm, con el punto de tangencia cercano al extremo de la soldadura. | B | 120x10⁸ | 110 | Desde discontinuidades internas del metal de aporte o a lo largo del límite de fusión. |
| 5.4. Metal base y metal de aporte en o las adyacencias del pie de la soldadura a tope de penetración completa en empalmes o en juntas en Te o en ángulo, con o sin transición en espesor con pendiente menor o igual a 1 en 2,5, con soldadura de refuerzo no removida. | C | 44x10⁸ | 69 | Desde la superficie de la discontinuidad en el pie de la soldadura extendiéndose dentro del metal base o a lo largo del límite de fusión. |

**Tabla 3.1. (continuación). Ilustración de ejemplos típicos: Sección 5, casos 5.1 a 5.4**

![](../figuras/fig-p284R1.jpg)

*Descripción de la figura:* croquis de empalmes a tope transversales de penetración completa (SPC). 5.1: chapas de igual sección, con terminación de la soldadura. 5.2: transiciones de ancho y de espesor en pendiente. 5.3: transición de ancho con radio. 5.4: junta en Te y empalme a tope con refuerzo no removido; se señala el lugar de potencial inicio de fisura debido a la tracción por flexión.

**Tabla 3.1. (continuación) Parámetros para el proyecto para fatiga**

SECCION 5. SOLDADURAS TRANSVERSALES A LA DIRECCIÓN DE LA TENSIÓN

| Descripción | Categoría de Tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|
| 5.5. Metal base y metal de aporte en uniones extremas transversales de chapas traccionadas con soldaduras a tope de penetración parcial o en juntas en Te o en ángulo, con soldaduras de filete de refuerzo o contorno. $F_{SR}$ será el menor de los rangos de tensión entre los de inicio de la fisura en el pie o inicio de la fisura en la raíz. Iniciación de la fisura desde el pie: | C | 44x10⁸ | 69 | Iniciación desde discontinuidades geométricas en el pie de la soldadura extendida dentro del metal base, o iniciación en la raíz sometida a tracción extendida hacia arriba y luego hacia afuera a través de la soldadura. |
| 5.5. Ídem. Iniciación de la fisura desde la raíz: | C' | Expresión (3.4) | No proporcionado | Ídem |
| 5.6. Metal base y metal de aporte en uniones extremas transversales de chapas traccionadas usando un par de soldaduras de filete ubicadas en lados opuestos de la chapa. $F_{SR}$ será el menor de los rangos de tensión entre los de inicio de la fisura en el pie o inicio de la fisura en la raíz. Inicio de la fisura desde el pie: | C | 44x10⁸ | 69 | Iniciación desde discontinuidad geométrica en el pie de la soldadura extendida dentro del metal base o iniciación en la raíz sometida a tracción extendida hacia arriba y luego hacia afuera a través de la soldadura. |
| 5.6. Ídem. Inicio de la fisura en la raíz: | C'' | Expresión (3.5) [sic] | No proporcionado | Ídem |
| 5.7. Metal base de chapas traccionadas y en almas y alas de vigas laminadas y armadas, en el pie de las soldaduras transversales de filete adyacentes a rigidizadores transversales soldados. | C | 44x10⁸ | 69 | Desde discontinuidad geométrica en el pie del filete extendida dentro del metal base. |

*Nota de transcripción:* en el caso 5.6 el original remite a la expresión (3.5), que es el factor $R_{JPP}$ del caso 5.5. La de juntas con un par de filetes transversales es la (3.6).

**Tabla 3.1. (continuación). Ilustración de ejemplos típicos: Sección 5, casos 5.5 a 5.7**

![](../figuras/fig-p286R1.jpg)

*Descripción de la figura:* croquis de los casos 5.5 a 5.7. SPP: soldadura a tope de penetración parcial. 5.5: juntas en Te, en ángulo y a tope de penetración parcial; $t$ es el espesor de la chapa cargada y $2a$ la altura de la raíz sin soldar. 5.6: juntas en Te y en cruz con un par de filetes; se señala la fisuración potencial debida a la tracción por flexión. 5.7: chapa y perfil con rigidizador transversal soldado, con el espesor $t$ sin importancia. La imagen del original está dañada (trazos sueltos).

**Tabla 3.1. (continuación) Parámetros para el proyecto para fatiga**

SECCION 6. METAL BASE EN UNIONES SOLDADAS DE BARRAS TRANSVERSALES

| Descripción | Condición | Categoría de Tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|---|
| 6.1. Metal base de piezas accesorias unidas por soldaduras a tope de penetración completa sometidas a cargas longitudinales sólo cuando la pieza accesoria se une con un radio de transición R, y con la soldadura pulida. | R ≥ 600 mm | B | 120x10⁸ | 110 | Cerca del punto de tangencia del radio en el borde de la barra. |
| 6.1. Ídem | 600 mm > R ≥ 150 mm | C | 44x10⁸ | 69 | Ídem |
| 6.1. Ídem | 150 mm > R ≥ 50 mm | D | 22x10⁸ | 48 | Ídem |
| 6.1. Ídem | 50 mm > R | E | 11x10⁸ | 31 | Ídem |
| 6.2. Metal base de piezas accesorias de igual espesor unidas con soldadura a tope de penetración completa sometidas a cargas transversales con o sin cargas longitudinales, cuando la pieza accesoria se une con un radio de transición R, y con la soldadura pulida y con calidad garantizada por inspección radiográfica o ultrasónica de acuerdo con los artículos 6.12. o 6.13. del Reglamento CIRSOC 304-2007 | Cuando la placa de respaldo sea removida: R ≥ 600 mm | B | 120x10⁸ | 110 | Cerca de los puntos de tangencia del radio o en la soldadura o en el límite de fusión o en la barra o en la pieza accesoria. |
| 6.2. Ídem | Placa de respaldo removida: 600 mm > R ≥ 150 mm | C | 44x10⁸ | 69 | Ídem |
| 6.2. Ídem | Placa de respaldo removida: 150 mm > R ≥ 50 mm | D | 22x10⁸ | 48 | Ídem |
| 6.2. Ídem | Placa de respaldo removida: 50 mm > R | E | 11x10⁸ | 31 | Ídem |
| 6.2. Ídem | Cuando la placa de respaldo no sea removida: R ≥ 600 mm | C | 44x10⁸ | 69 | En el pie de la soldadura a lo largo de cualquiera de los bordes de la barra o de la pieza accesoria. |
| 6.2. Ídem | Placa de respaldo no removida: 600 mm > R ≥ 150 mm | C | 44x10⁸ | 69 | Ídem |
| 6.2. Ídem | Placa de respaldo no removida: 150 mm > R ≥ 50 mm | D | 22x10⁸ | 48 | Ídem |
| 6.2. Ídem | Placa de respaldo no removida: 50 mm > R | E | 11x10⁸ | 31 | Ídem |

**Tabla 3.1. (continuación). Ilustración de ejemplos típicos: Sección 6, casos 6.1 y 6.2**

![](../figuras/fig-p288R1.jpg)

*Descripción de la figura:* piezas accesorias unidas al borde o a la cara de una barra con soldadura a tope de penetración completa (SPC) y radio de transición $R$. 6.1: carga longitudinal. 6.2: igual espesor, con soldadura pulida (símbolo G) o con placa de respaldo, y secciones de la soldadura con la fisura potencial.

**Tabla 3.1. (continuación) Parámetros para el proyecto para fatiga**

SECCIÓN 6. METAL BASE EN UNIONES SOLDADAS DE BARRAS TRANSVERSALES

| Descripción | Condición | Categoría de Tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|---|
| 6.3. Metal base de piezas accesorias de distinto espesor unidas por soldaduras a tope de penetración completa sometidas a cargas transversales con o sin cargas longitudinales cuando la pieza accesoria se une con un radio de transición R, y con la soldadura pulida y con calidad garantizada por inspección radiográfica o ultrasónica de acuerdo con los artículos 6.12. o 6.13. del Reglamento CIRSOC 304-2007 | Cuando la placa de respaldo sea removida: R > 50 mm | D | 22x10⁸ | 48 | Al pie de la soldadura a lo largo del borde del material mas delgado. |
| 6.3. Ídem | Placa de respaldo removida: R ≤ 50 mm | E | 11x10⁸ | 31 | En la terminación de la soldadura en el radio pequeño. |
| 6.3. Ídem | Cuando la placa de respaldo no sea removida: cualquier radio | E | 11x10⁸ | 31 | Al pie de la soldadura a lo largo del borde del material mas delgado |
| 6.4. Metal base sometido a tensión longitudinal en el elemento transversal, con o sin tensión transversal, unido por soldaduras de filete o soldadura a tope de penetración parcial, paralelas a la dirección de la tensión, cuando la pieza accesoria se une con un radio de transición R, y con la soldadura pulida: | R > 50 mm | D | 22x10⁸ | 48 | En la terminación de la soldadura o desde el pie de la soldadura extendida dentro del elemento. |
| 6.4. Ídem | R ≤ 50 mm | E | 11x10⁸ | 31 | Ídem |

**Tabla 3.1. (continuación) Parámetros para el proyecto para fatiga**

SECCIÓN 7. METAL BASE EN PIEZAS ACCESORIAS CORTAS ⁽¹⁾

| Descripción | Condición | Categoría de Tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|---|
| 7.1. Metal base sometido a cargas longitudinales en piezas accesorias unidas por soldaduras a tope de penetración completa paralelas a la dirección de la tensión cuando la pieza accesoria se une con un radio de transición R menor que 50 mm, siendo a la longitud de la pieza accesoria en la dirección de la tensión, y b la altura de la pieza accesoria normal a la superficie de la barra : | a < 50 mm | C | 44x10⁸ | 69 | Inicio en el metal base en la terminación de la soldadura o en el pie de la soldadura extendiéndose en dirección al metal base. |
| 7.1. Ídem | 50 mm ≤ a ≤ menor valor entre 12 b o 100 mm | D | 22x10⁸ | 48 | Ídem |
| 7.1. Ídem | a > 100 mm cuando b ≤ 20 mm | E | 11x10⁸ | 31 | Ídem |
| 7.1. Ídem | a > menor valor entre 12 b ó 100 mm cuando b > 20 mm | E' | 3,9x10⁸ | 18 | Ídem |
| 7.2. Metal base sometido a cargas longitudinales en piezas accesorias unidas por soldaduras de filete o a tope de penetración parcial, con o sin cargas transversales en la pieza accesoria, cuando ella se une con un radio de transición R, y con la soldadura pulida: | R > 50 mm | D | 22x10⁸ | 48 | En la terminación de la soldadura extendida dentro del metal base. |
| 7.2. Ídem | R ≤ 50 mm | E | 11x10⁸ | 31 | Ídem |

⁽¹⁾ Pieza accesoria corta se define como cualquier pieza accesoria de acero soldada a la barra, la cual por su simple presencia e independientemente de sus cargas, crea una discontinuidad en el flujo de tensiones en la barra y de esa manera reduce la resistencia a fatiga.

**Tabla 3.1. (continuación). Ilustración de ejemplos típicos: Sección 7**

![](../figuras/fig-p291R1.jpg)

*Descripción de la figura:* piezas accesorias cortas soldadas a una chapa o a un ala, con su longitud $a$ en la dirección de la tensión y su altura $b$. 7.1: chapa, perfil, rigidizadores y otras piezas sobre el ala. 7.2: pieza accesoria con radio de transición $R$ unida con filetes o soldadura a tope de penetración parcial (SPP).

**Tabla 3.1. (continuación) Parámetros para el proyecto para fatiga**

SECCIÓN 8. VARIOS

| Descripción | Categoría de Tensión | Constante $C_f$ | Umbral $F_{TH}$ (MPa) | Punto potencial de inicio de fisura |
|---|---|---|---|---|
| 8.1. Metal base con pernos de corte unidos por soldadura de filete o soldadura eléctrica del perno. | C | 44x10⁸ | 69 | En el pie de la soldadura en el metal base. |
| 8.2. Corte en garganta de soldaduras de filete continua o intermitente, longitudinal o transversal. | F | 150x10¹⁰ Expresión (3-2) | 55 | En la raíz de la soldadura de filete y se extiende en la soldadura. |
| 8.3. Metal base en soldaduras de tapón o de muesca. | E | 11x10⁸ | 31 | En el extremo de la soldadura en el metal base. |
| 8.4. Corte en soldaduras de tapón o de muesca. | F | 150x10¹⁰ Expresión (3-2) | 55 | En la superficie de contacto extendiéndose en la soldadura. |
| 8.5. Bulones de alta resistencia no totalmente pretensados, bulones comunes y varillas roscadas con rosca cortada, esmerilada o laminada. El rango de tensión en el área neta traccionada será el debido a la sobrecarga útil mas el efecto de la acción de palanca, si ella existiera. | G | 3,9x10⁸ | 48 | En la raíz de la rosca extendida dentro del área traccionada. |

**Tabla 3.1. (continuación). Ilustración de ejemplos típicos: Sección 8**

![](../figuras/fig-p293R1.jpg)

*Descripción de la figura:* croquis de los casos 8.1 a 8.5. 8.1: pernos de corte soldados. 8.2: corte en la garganta de filetes longitudinales y transversales. 8.3 y 8.4: soldaduras de tapón o de muesca, con la fisura en el metal base y en la soldadura. 8.5: bulón de anclaje, tensor, varilla con horquilla y rosca traccionada, con el lugar de fisuras en la rosca.
