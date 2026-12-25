# Capítulo 5. Cargas

*Reglamento CIRSOC 201-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 119–123.*

## 5.1. Alcance

Este capítulo debe aplicarse para la selección de las combinaciones y factores de carga empleados en el diseño, exceptuando lo que se permite en el Capítulo 27.

## 5.2. Generalidades

**5.2.1.** Las cargas deben incluir el peso propio, las cargas aplicadas y los efectos debidos al pretensado, las restricciones a los cambios de volumen y los asentamientos diferenciales.

> **Comentario C 5.2.1.** Las disposiciones de este Reglamento se deben utilizar con las cargas permanentes y sobrecargas mínimas de diseño especificadas en el Reglamento CIRSOC 101- 2025 y con las cargas debidas al sismo, al viento y a la nieve, indicadas en los Reglamentos INPRES-CIRSOC 103 - Parte II - 2026, CIRSOC 102-2025 y CIRSOC 104- 2026, respectivamente. Estos Reglamentos, con excepción del INPRES-CIRSOC 103 - Parte II - 2026, han sido desarrollados en base al ASCE/SEI 7-10.

**5.2.2.** Las estructuras sometidas a acciones sísmicas se deben diseñar de acuerdo con las prescripciones establecidas en el Reglamento INPRES-CIRSOC 103 - Parte II - 2026.

**5.2.3.** Se permiten reducciones de sobrecarga de acuerdo con el CIRSOC 101-2025.

## 5.3. Combinaciones y factores de carga

**5.3.1.** La resistencia requerida U debe ser por lo menos igual al efecto de las cargas mayoradas de la Tabla 5.3.1, con las excepciones y adiciones de los artículos 5.3.3 hasta 5.3.13.

**Tabla 5.3.1. Combinaciones de carga**

| Combinación de carga | Ecuación | Carga primaria |
|---|---|---|
| $U = 1{,}4D$ | (5.3.1a) | $D$ |
| $U = 1{,}2D + 1{,}6L + 0{,}5(L_r \text{ o } S \text{ o } R)$ | (5.3.1b) | $L$ |
| $U = 1{,}2D + 1{,}6(L_r \text{ o } S \text{ o } R) + (1{,}0L \text{ o } 0{,}5W)$ | (5.3.1c) | $L_r$ o $S$ o $R$ |
| $U = 1{,}2D + 1{,}0W + 1{,}0L + 0{,}5(L_r \text{ o } S \text{ o } R)$ | (5.3.1d) | $W$ |
| $U = 1{,}2D + 1{,}0E + 1{,}0L + 0{,}2S$ | (5.3.1e) | $E$ |
| $U = 0{,}9D + 1{,}0W$ | (5.3.1f) | $W$ |
| $U = 0{,}9D + 1{,}0E$ | (5.3.1g) | $E$ |

> **Comentario C 5.3.1.** La resistencia requerida U se expresa en términos de cargas mayoradas. Las cargas mayoradas son las cargas especificadas en el CIRSOC 101-25 multiplicadas por los factores de carga apropiados. Si los efectos de las cargas, tales como fuerzas y momentos internos, están relacionados linealmente con las cargas, la resistencia requerida U puede expresarse en términos de los efectos de las cargas multiplicado por el factor de carga apropiado con el mismo resultado. Si los efectos de las cargas están relacionados con las cargas de forma no lineal, tal como los efectos P-delta en una estructura (Rogowsky and Wight, 2010) las cargas se mayoran antes de determinar sus efectos. La práctica usual para el diseño de fundaciones se describe en el artículo C 13.2.6.1. El análisis no lineal por medio de elementos finitos utilizando casos de cargas mayoradas se discute en el artículo C 6.9.3.
>
> El factor asignado a cada carga está influenciado por el grado de precisión con el cual normalmente se puede calcular la carga y por las variaciones esperadas para dicha carga durante la vida de la estructura. Por esta razón, a las cargas permanentes que se determinan con mayor precisión y son menos variables se les asigna un factor de carga más bajo que a las sobrecargas. Los factores de carga también toman en cuenta variabilidades inherentes del análisis estructural empleado para calcular los momentos y cortes.
>
> El Reglamento presenta factores de carga para combinaciones específicas de cargas. En cierta medida, se toma en consideración la probabilidad de la ocurrencia simultánea al asignar factores a las combinaciones de carga. Aunque las combinaciones de cargas más usuales están incluidas, el proyectista no debe suponer que estén cubiertos todos los casos.
>
> Debe darse la debida consideración al signo (positivo o negativo) en la determinación de U en las combinaciones de carga, dado que un tipo de carga puede producir efectos en sentido opuesto al de los producidos por otro tipo. Las combinaciones de carga con 0,9D están específicamente incluidas para el caso en el cual una carga permanente más alta reduce los efectos de otras cargas. Esta condición de carga puede ser crítica también para columnas controladas por tracción. En dicho caso, una reducción de la carga axial de compresión y desarrollo de tracción, con o sin, un incremento del momento puede producir una combinación critica de carga más desfavorable.
>
> Deben considerarse las diversas combinaciones de carga con el fin de determinar la condición de diseño crítica. Esto resulta particularmente cierto cuando la resistencia depende de más de un efecto de carga, tal como la resistencia a flexión y carga axial combinadas, o la resistencia a corte, en elementos con carga axial.
>
> Si algunas circunstancias inusuales requieren mayor confiabilidad en la resistencia de algún elemento en particular, distinta de aquella que se encuentra en la práctica habitual, puede resultar apropiada para dichos elementos una disminución en los factores de reducción de resistencia φ o un aumento en los factores de carga estipulados.
>
> El factor de carga por lluvia R en las ecuaciones (5.3.1b), (5.3.1c) y (5.3.1d) debería responder por todas las posibles acumulaciones de agua. Las cubiertas se deberían diseñar con suficiente pendiente o contraflecha con el fin de asegurar un drenaje adecuado debiendo considerarse cualquier flecha adicional a largo plazo de la cubierta debido a las cargas permanentes. Si la deformación de los elementos de cubierta pueda originar acumulación de agua, y esta a su vez producir incrementos en la deformación y mayor acumulación de agua, el diseño de la cubierta debería asegurar que este proceso se autolimite en algún punto.
>
> Con respecto a las combinaciones que incluyen la acción sísmica se debe consultar el Reglamento INPRES- CIRSOC 103 - Parte II - 2026.

**5.3.2.** Debe investigarse el efecto de una o más cargas que no actúen simultáneamente.

**5.3.3.** Se permite reducir a 0,5 el factor de sobrecarga L en las ecuaciones (5.3.1c), (5.3.1d) y (5.3.1e), excepto para (a), (b) o (c):

(a) Estacionamientos.

(b) Áreas definidas como lugares de reunión pública.

(c) En todas las áreas donde L sea mayor a 5 kN/m^2.

> **Comentario C 5.3.3.** La modificación al factor de carga de este requisito es diferente a las reducciones de sobrecarga basadas en el área cargada que permite el CIRSOC 101-25. La reducción de sobrecarga, basada en el área de carga, ajusta la sobrecarga nominal (L_0 en el CIRSOC 101-25) a L. La reducción de sobrecarga, como se especifica en el CIRSOC 101-25, puede ser usada en combinación con el factor de carga 0,5 especificado en este requisito.

**5.3.4.** Cuando corresponda, L debe incluir (a) hasta (f):

(a) Sobrecargas concentradas.

(b) Cargas vehiculares.

(c) Cargas de puente grúas.

(d) Cargas de pasamanos, guardarrail y sistemas de barrera vehicular.

(e) Efectos de impacto.

(f) Efectos de vibración.

**5.3.5.** Cuando W defina las cargas de viento a nivel de servicio, debe utilizarse 1,6W en vez de 1,0W en las ecuaciones (5.3.1d) y (5.3.1f), y 0,8W en vez del 0,5W en la ecuación (5.3.1c).

> **Comentario C 5.3.5.** En el CIRSOC 102-05, las cargas de viento están definidas para el nivel de diseño de servicio, y un factor de carga para viento de 1,6 es apropiado para ser utilizado en las ecuaciones (5.3.1d) y (5.3.1f) y un factor de carga de 0,8 es apropiado para ser utilizado en la ecuación (5.3.1c). El nuevo proyecto CIRSOC 102-25 prescribe las cargas de viento al nivel de cálculo por resistencia y por lo tanto el factor de carga para fuerzas de viento es la unidad (1,0). Las velocidades básicas de viento para el nivel de diseño de resistencia se definen basándose en una ráfaga de viento de 3 segundos a 10 m sobre el nivel del terreno, para la categoría de exposición C, con un intervalo medio de recurrencia de 300, 700 y 1700 años, dependiendo de la categoría de riesgo de la estructura. Los factores de carga más altos en el artículo 5.3.5 se aplican cuando se utilizan para el cálculo de cargas de viento a nivel de servicio, correspondientes a un intervalo medio de recurrencia de 50 años.

**5.3.6.** Los efectos estructurales de las fuerzas debidas a las restricciones por cambios de volumen y asentamiento diferencial, T, deben considerarse en combinación con otras cargas cuando los efectos de T puedan afectar adversamente la seguridad estructural o el desempeño de la estructura. El factor de carga para T debe establecerse considerando la incertidumbre asociada con la magnitud esperada de T, la probabilidad de que el máximo efecto ocurra simultáneamente con otras cargas aplicadas, y las consecuencias potencialmente adversas en caso de que el efecto T sea mayor que el supuesto. El factor de carga de T no puede ser menor que la unidad (1,0).

> **Comentario C 5.3.6.** Existen varias estrategias para tener en cuenta movimientos causados por cambios volumétricos y asentamientos diferenciales. Las restricciones de estos movimientos pueden inducir fuerzas y momentos significativos en los elementos, como tracción en losas, y momentos y esfuerzos de corte en los elementos verticales. Las fuerzas debidas a efectos T rutinariamente no se calculan ni combinan con otros efectos. Los proyectistas prefieren usar técnicas que han funcionado bien en el pasado como es el uso de elementos y conexiones dúctiles que se acomoden al asentamiento diferencial y al movimiento causado por cambios volumétricos, suministrando al mismo tiempo la resistencia requerida para las cargas gravitacionales y laterales. Para limitar los efectos de los cambios volumétricos se utilizan juntas de expansión y fajas de control que se han desempeñado adecuadamente en estructuras similares. La armadura de contracción y temperatura generalmente se determina considerando el área de la sección bruta de hormigón y no según fuerzas calculadas.
>
> Cuando los movimientos de la estructura puedan producir daño en elementos de baja ductilidad, el cálculo de la fuerza estimada debería tener en cuenta la variabilidad inherente del movimiento esperado y de la respuesta de la estructura.
>
> Un estudio a largo plazo sobre los cambios volumétricos en estructuras prefabricadas (Klein and Lindenberg, 2009), contiene recomendaciones de procedimientos para tener en cuenta la rigidez de las conexiones, la exposición térmica, el ablandamiento de los elementos debido a la deformación diferida y otros factores que influyen en las fuerzas T.
>
> Fintel et al. (1986) presenta información sobre las magnitudes de los efectos de los cambios volumétricos en estructuras altas y recomienda procedimientos para incluir las fuerzas resultantes de esos efectos en el diseño.

**5.3.7.** Cuando la carga de fluidos F esté presente, debe incluirse en las ecuaciones de combinación de carga del artículo 5.3.1 de acuerdo con lo indicado en (a), (b), (c) o (d):

(a) Cuando F actúa sola o incremente los efectos de D, se debe incluir con un factor de carga de 1,4 en la ecuación (5.3.1a).

(b) Cuando F incremente la carga primaria, se debe incluir con un factor de carga de 1,2 en las ecuaciones (5.3.1b) hasta (5.3.1e).

(c) Cuando el efecto de F sea permanente y contrarreste la carga primaria, se debe incluir con un factor de carga de 0,9 en la ecuación (5.3.1g).

(d) Cuando el efecto de F no es permanente, pero cuando está presente contrarresta el efecto de la carga primaria, F no se debe incluir en las ecuaciones (5.3.1a) hasta (5.3.1g).

**5.3.8.** Cuando el empuje lateral del suelo, H, esté presente, se debe incluir en las combinaciones de carga del artículo 5.3.1, con factores de carga que se ajusten a lo indicado en (a), (b), o (c):

(a) Cuando H actúe solo o incremente el efecto de otras cargas, debe incluirse con un factor de carga de 1,6.

(b) Cuando el efecto de H sea permanente y contrarreste el efecto de la carga primaria, deberá incluirse con un factor de carga de 0,9.

(c) Cuando el efecto de H no es permanente, pero cuando está presente contrarresta el efecto de la carga primaria, no se debe incluir H.

> **Comentario C 5.3.8.** El factor de carga requerido para presión lateral proveniente del empuje del suelo, agua en el suelo y otros materiales refleja su variabilidad y la posibilidad que el material pueda ser removido. El comentario del CIRSOC 101-25 incluye una discusión muy útil con respecto a los factores de carga para H.

**5.3.9.** Cuando una estructura esté ubicada en una zona inundable, el Proyectista o Diseñador Estructural deberá evaluar y definir las cargas

debidas a inundación y las combinaciones de carga correspondientes hasta tanto se emita un documento específico que las contemple.

> **Comentario C 5.3.9.** Cuando el emplazamiento de una obra se ubique en una zona sujeta a inundación, se recomienda que el Proyectista o Diseñador Estructural consulte sobre la frecuencia e intensidad del fenómeno para adoptar los recaudos pertinentes, hasta tanto se pueda desarrollar en el CIRSOC, un mapa de riesgo de inundación en la Argentina, similar al desarrollado en el documento ASCE/SEI 7-10.

**5.3.10.** Cuando una estructura esté sujeta a esfuerzos provocados por cargas de hielo atmosférico se deberán utilizar las cargas de hielo y las combinaciones de carga correspondientes, especificadas en el Reglamento CIRSOC 104-2026.

**5.3.11.** La resistencia requerida U debe incluir los efectos internos debidos a las reacciones inducidas por el pretensado con un factor de carga de 1,0.

> **Comentario C 5.3.11.** Para estructuras estáticamente indeterminadas, los momentos debidos a las reacciones inducidas por las fuerzas de pretensado, algunas veces llamados momentos secundarios, pueden ser importantes (Bondy, 2003; Lin and Thornton, 1972; Collins and Mitchell, 1997).

**5.3.12.** En el diseño de áreas de anclaje de postesado, se debe aplicar un factor de carga de 1,2 a la fuerza máxima del gato de tesado.

> **Comentario C 5.3.12.** El factor de carga 1,2 para la máxima fuerza aplicada por el gato al cordón da como resultado una carga de proyecto de aproximadamente un 113 % de la resistencia especificada a la fluencia del acero de pretensado, pero no mayor a 96 % de la resistencia nominal a tracción del acero de pretensado. Esto se compara bien con la máxima resistencia del anclaje, la cual es al menos 95 % de la resistencia nominal a tracción de la armadura de pretensado.

**5.3.13.** Los factores de carga para los efectos de pretensado utilizados con el método de puntal tensor deben incluirse en las ecuaciones de combinación de carga del artículo 5.3.1 de acuerdo con (a) o (b):

(a) Debe aplicarse un factor de carga de 1,2 a los efectos del pretensado donde los efectos del pretensado aumenten la fuerza neta en los puntales o tensores.

(b) Se debe aplicar un factor de carga de 0,9 a los efectos del pretensado donde éstos reducen la fuerza neta en los puntales o los tensores.
