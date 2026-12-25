# Apéndice C. Cargas de viento sobre edificios – SPRFV procedimiento envolvente

*Reglamento CIRSOC 102-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 249–262.*

## C.1. Alcance

> **Comentario C C.1.** Alcance. El procedimiento envolvente contiene las anteriores disposiciones para “edificios de baja altura” en el método 2 de CIRSOC 102-2005 para SPRFV, Figura 4, que sufrió cambios en sucesivas revisiones a partir de ASCE 7-10. Las presentes disposiciones son aplicables a edificios de baja altura cerrados, parcialmente cerrados y parcialmente abiertos; y no son aplicables a edificios con techo abovedado, ni en cúpula ni de forma inusual.

### C.1.1. Tipos de edificio

Este Capítulo se aplica a la evaluación de las cargas de viento del SPRFV usando el procedimiento envolvente, en edificios de baja altura que cumplan con la definición del artículo 1.2.

### C.1.2. Condiciones

Para usar el procedimiento de este capítulo en la obtención de cargas, el edificio debe cumplir con todas las siguientes condiciones:

1. El edificio es de forma regular, como se define en el artículo 1.2.

2. El edificio no tiene características de respuesta que lo hagan objeto de cargas transversales de viento, desprendimientos de vórtices, inestabilidad debida a galope o flameo, o no tiene un sitio de emplazamiento para el cual merezcan consideración especial los efectos de canalización o el golpeteo en la estela (llamado bataneo en la literatura de aeronáutica) debida a obstrucciones a barlovento.

3. El edificio no tiene techo abovedado, ni en cúpula ni de ninguna forma inusual.

### C.1.3. Limitaciones

Las disposiciones de este Capítulo toman en consideración las cargas medias y fluctuantes causadas por viento actuando sobre edificios rígidos.

Los edificios que no cumplan con los requisitos del artículo C.1.2 se deben diseñar usando los procedimientos apropiados del Capítulo 2, bibliografía reconocida que documente tales efectos de la carga de viento, o bien deben usar los procedimientos especificados en el Capítulo 6.

### C.1.4. Protección

No se permiten reducciones en la presión dinámica debido a la aparente protección aportada por edificios y otras estructuras o características del terreno.

Nota para el usuario: se puede usar este Apéndice para determinar la presión de viento sobre el SPRFV de edificios de baja altura que tengan una cubierta plana o una cubierta a dos o a cuatro aguas. Estas disposiciones utilizan el Procedimiento Envolvente, calculando las presiones de viento mediante la expresión específica que sea aplicable a cada superficie del edificio. Para formas y alturas de edificios, para los cuales se aplican estas disposiciones, este método generalmente produce la presión de viento más baja respecto de todos los métodos analíticos especificados en el cuerpo central de este Reglamento.

## C.2. Requisitos generales

Los pasos requeridos para la determinación de las cargas de viento del SPRFV en edificios de baja altura se muestran en Tabla C.2-1.

**Tabla C.2-1. Pasos para determinar cargas de viento sobre SPRFV de edificios de baja altura**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio, ver Tabla 1.14-1. |
| 2 | Determinar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Determinar los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de altitud, $K_e$, ver artículo 1.12 y Tabla 1.12-1.<br>• Clasificación de cerramientos, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1. |
| 4 | Determinar el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Determinar la presión dinámica, $q_z$, o $q_h$, de la expresión (1.13-1). |
| 6 | Determinar el coeficiente de presión externa, $(GC_{pf})$, para cada caso de carga usando el artículo C.3.2 para cubiertas a dos aguas y cubiertas planas.<br>**Nota para el usuario:** Ver la Figura C AC.3-3 para obtener lineamientos referidos a cubiertas a cuatro aguas. |
| 7 | Calcular la presión de viento, $p$, de la expresión (C.3-1). |

> **Comentario C C.2.** Requisitos generales. El procedimiento envolvente que se presenta en este Apéndice se aplica a "estructuras de forma regular", como se definió en el Capítulo 1 y sus comentarios.

### C.2.1. Parámetros de carga de viento especificados en el Capítulo 1

Los siguientes parámetros de carga de viento se deben determinar de acuerdo con el Capítulo 1:

• Velocidad básica de viento V, ver artículo 1.5.

• Factor de direccionalidad del viento K_d, ver artículo 1.6.

• Categoría de exposición, ver artículo 1.7.

• Factor topográfico, K_{zt}, ver artículo 1.8.

• Factor de altitud, K_e, ver artículo 1.12.

• Coeficiente de exposición para la presión dinámica, K_z o K_h, ver artículo 1.13.

Se tomará K_z o K_h = 0,7 para para alturas debajo de 30 m en terrenos de exposición B.

• Clasificación de cerramientos, ver artículo 1.10.

• Coeficiente de presión interna (GC_{pi}), ver artículo 1.11.

## C.3. Cargas de viento: sistema principal resistente a la fuerza del viento

### C.3.1. Presión de viento de diseño para edificios de baja altura

Las presiones de viento de diseño para el SPRFV de edificios de baja altura se pueden determinar mediante la siguiente expresión:

$$ p = q_h\,[(GC_{pf}) - (GC_{pi})] \quad (\text{N/m}^2) \tag{C.3-1} $$

donde:

q_h presión dinámica evaluada a la altura media de cubierta h como se define en el artículo 1.3.

(GC_{pf}) coeficiente de presión externa del artículo C.3.2.

(GC_{pi}) coeficiente de presión interna de la Tabla 1.11-1.

> **Comentario C C.3.1.** Presión de viento de diseño para edificios de baja altura. Para determinar la presión dinámica apropiada ver artículo C 1.13.1.
>
> Cargas sobre el Sistema Principal Resistente a la Fuerza del Viento:
>
> Los coeficientes de presión para SPRFV están básicamente separados en dos categorías:
>
> 1. Procedimiento direccional para edificios de todas las alturas (Figura 2.4-1) tal como se especifica en el Capítulo 2 para edificios que cumplen con los requisitos especificados allí.
>
> 2. Procedimiento envolvente para edificios de baja altura (Figura AC.3-1) tal como se especifica en este Apéndice para edificios que cumplen con los requisitos especificados allí.
>
> Al generar estos coeficientes, se usaron dos enfoques distintivamente diferentes. Para los coeficientes de presión dados en la Figura 2.4-1, se siguió el enfoque más tradicional y los coeficientes de presión reflejan la carga real sobre cada superficie del edificio como una función de la dirección del viento, a saber, vientos perpendiculares o paralelos a la línea de cumbrera.
>
> Para edificios de baja altura, sin embargo, los valores de (GC_{pf}) representan condiciones de carga ficticias que, cuando se aplican al edificio, envuelven las acciones estructurales deseadas (momento flexor, corte, empuje) independientemente de la dirección del viento.
>
> Para capturar todas las acciones estructurales apropiadas, el edificio se debe diseñar para todas las direcciones de viento, considerando a su vez cada esquina del edificio como esquina de referencia o de barlovento, tal como se muestra en los ocho esquemas de la Figura AC.3-1.
>
> En cada esquina, se aplican dos patrones de carga, uno para cada serie de direcciones de viento. En cada caso, aparece una zona denominada con la letra E en uno de los bordes de la cubierta perpendiculares a la línea de la cumbrera. Esta zona crea las acciones estructurales requeridas en el pórtico o contraviento extremo. Hay dos casos de carga con cuatro escenarios básicos para cada caso. Se debe notar también que para todas las pendientes de cubierta, los ocho casos de carga completos se deben considerar individualmente para determinar la carga crítica para un ensamble estructural dado o componente del mismo (Figura C AC.3-1).
>
> Para desarrollar los valores equivalentes apropiados de (GC_{pf}), los investigadores en la Universidad de Western Ontario (Davenport y asoc., 1978) utilizaron un enfoque que consistía esencialmente en permitir rotar al modelo del edificio en el túnel de viento a través de 360° completos, mientras se monitoreaba simultáneamente las condiciones de carga sobre cada una de las superficies (Figura C AC.3-2).
>
> Se consideraron ambas exposiciones, B y C. Usando coeficientes de influencia para pórticos rígidos, fue posible promediar espacial y temporalmente las presiones de la superficie para establecer las componentes de fuerzas exteriores máximas inducidas que se deben resistir. Más específicamente, se evaluaron las siguientes acciones estructurales:
>
> 1 - Levantamiento total.
>
> 2 - Corte horizontal total.
>
> 3 - Momento flexor en las esquinas (pórtico de dos articulaciones).
>
> 4 - Momento flexor en las esquinas (pórtico de tres articulaciones).
>
> 5 - Momento flexor en la cumbrera (pórtico de dos articulaciones).
>
> El próximo paso implicó desarrollar conjuntos de coeficientes de pseudopresión para generar condiciones de carga que envolvieran las componentes de fuerza máximas inducidas a ser resistidas en todas las exposiciones y direcciones de viento posibles.
>
> Nótese, por ejemplo, que la dirección de viento que produce el momento flexor máximo en la esquina de un pórtico no produciría necesariamente el máximo levantamiento total. Para desarrollar los coeficientes, se usaron los máximos de las componentes de fuerzas externas inducidas determinadas para cada una de las cinco categorías precedentes.
>
> El resultado final fue un conjunto de coeficientes que representan condiciones de carga ficticias pero que de manera conservadora envuelven las componentes de fuerza máximas inducidas (momento flexor, corte y empuje) que se deben resistir, independientemente de la dirección del viento.
>
> El conjunto original de coeficientes se generó para el conjunto de pórticos de edificios convencionales prediseñados, esto es pórticos de un solo piso resistentes a momentos en una de las direcciones principales y arriostrados en la otra dirección principal. El enfoque fue extendido más tarde a pórticos de un solo piso resistentes a momentos con columnas interiores (Kavanagh y asoc., 1983).
>
> Estudios subsecuentes en túnel de viento (Isyumov and Case, 1995) han demostrado que los valores de (GC_{pf}) de la Figura AC.3-1 también son aplicables para edificios de baja altura con sistemas estructurales diferentes de los pórticos resistentes a momentos. Aquel trabajo examinaba las presiones de viento instantáneas sobre edificios de baja altura con una cubierta a dos aguas con inclinación 4:12 y las fuerzas resultantes inducidas por el viento sobre el SPRFV.
>
> Se evaluaron dos SPRFV diferentes. Uno consistía en paredes de corte y cabriadas de cubierta con distintos espaciamientos. El otro tenía pórticos resistentes a momentos en una dirección, posicionados con los mismos espaciamientos que las cabriadas de cubierta y arriostramiento a viento diagonal en la otra dirección.
>
> Se realizaron ensayos en túnel de viento para exposiciones B y C. Los hallazgos de este estudio mostraron que los valores de (GC_{pf}) de la Figura AC.3-1 suministraban estimaciones satisfactorias de las fuerzas de viento para ambos tipos de sistema estructural.
>
> Este trabajo confirma la validez de la Figura AC.3-1, la cual refleja la acción combinada de presiones de viento sobre diferentes superficies exteriores de un edificio y aprovecha el promediado espacial.
>
> En los experimentos en túnel de viento originales, se verificaron ambas exposiciones de terreno, B y C. En estos primeros experimentos, la exposición B no incluía edificios cercanos. En general, los componentes de fuerza, momentos flexores, etc, se encontraron comparables en ambas exposiciones, aunque los valores de (GC_{pf}) asociados con el terreno de exposición B serían mayores que para el terreno de exposición C debido a la presión dinámica reducida en el terreno de exposición B.
>
> Los valores de (GC_{pf}) dados en la Figura AC.3-1, se derivan de estudios en túnel de viento modelados con terreno de exposición C. Sin embargo, también es posible utilizarlos en otras exposiciones cuando se usa la presión dinámica que representa la exposición apropiada.
>
> En exhaustivos estudios en túnel de viento llevados a cabo por Ho en la Universidad de Western Ontario (1992), se determinó que cuando los edificios de baja altura (h < 20 m) se encuentran localizados en terreno suburbano (exposición B que incluye edificios cercanos), las presiones en la mayoría de los casos son más bajas que aquellas comúnmente usadas en las normas y códigos existentes, aunque los valores muestran una gran dispersión debido a la alta turbulencia y a otras variables. Los resultados parecen indicar que se justifica alguna reducción en las presiones para edificios localizados en exposición B. En cualquier caso, es deseable diseñar edificios para las condiciones de exposición consistentes con las designaciones de exposición definidas en este Reglamento. En el caso de edificios de baja altura, el efecto de la mayor intensidad de turbulencia en terreno más rugoso (sea exposición A ó B versus C) incrementa los coeficientes de presión locales. A partir de ASCE 7-98 el efecto del incremento de la intensidad de turbulencia sobre las cargas se trata con un perfil truncado. Con este enfoque, se usa la exposición real del edificio, y el truncamiento del perfil corrige la subestimación en las cargas que se obtendrían si no se lo hiciera.
>
> La Figura AC.3-1 es la más apropiada para edificios de baja altura con ancho mayor que dos veces su altura y altura media de cubierta que no exceda 10 m. La base de datos original incluía edificios bajos con ancho no mayor que cinco veces la altura del alero, y altura de alero que no excede 10 m.
>
> En ausencia de datos más apropiados, la Figura AC.3-1 se puede usar también para edificios con altura media de cubierta que no exceda la menor dimensión horizontal y sea menor que o igual a 20 m. Más allá de estos límites ampliados, se debería usar la Figura 2.4-1.
>
> Toda la investigación para desarrollar y refinar el método de edificios de baja altura para cargas sobre SPRFV fue hecha sobre edificios con cubiertas a dos aguas. En ausencia de investigación sobre edificios con cubiertas a cuatro aguas, la Comisión de ASCE ha desarrollado un método racional para aplicar la Figura AC.3-1 a cubiertas a cuatro aguas basados en su experiencia, intuición y juicio ingenieril colectivo. Este método sugerido se presenta en la Figura C AC.3-3.
>
> Hay investigación que indica que el método para baja altura por sí mismo subestima la torsión causada por cargas de viento (Isyumov, 1982; e Isyumov and Case, 2000). A partir de ASCE 7-02 y en CIRSOC 102-2005 se agregaron requisitos para tener en cuenta este efecto torsional. En ASCE 7-22 y en la presente revisión de CIRSOC 102 estos requisitos están en una figura separada. La reducción de las cargas sobre sólo 50 % del edificio da por resultado un caso de carga torsional sin un incremento del corte previsto en la base. Esta reducción en resultados de carga en torsión equivalente concuerda con mediciones en túnel de viento hechas por Elsharawy y asoc. (2012, 2015) y Stathopoulos y asoc. (2013). En general, la disposición tendrá poco o ningún efecto sobre el diseño del SPRFV que tiene resistencia bien distribuida. Sin embargo, impactará en el diseño de sistemas con resistencia centralizada, tales como un núcleo único en el centro del edificio. Una ilustración del propósito de la nota sobre dos de los ocho patrones de carga se muestra en la Figura AC.3-2. Los ocho patrones completos se deberán modificar de esta manera como un conjunto separado de condiciones de carga, que se sumarán a los ocho casos de carga básicos.
>
> En la Tabla 1.11-1 se dan los coeficientes de presión interna (GC_{pi}) que se deben usar para cargas sobre el SPRFV. La carga de la presión interior puede ser crítica en pórticos resistentes a momentos de un piso y en el último piso de un edificio donde el SPRFV consiste en pórticos resistentes a momentos. Se deben considerar los casos de carga con presiones internas positivas y negativas. La carga de la presión interna se cancela en la determinación de la carga lateral total y del corte en la base.
>
> En la Figura AC.3-1 se incluyó en la definición de la dimensión “a” una excepción para edificios de grandes dimensiones que limita el tamaño de las áreas 1E a 6E.
>
> Investigación desarrollada por Alrawashdeh and Stathopoulos (2015) muestra que sin esa consideración la definición de “a” no es representativa en grandes edificios.

#### C.3.1.1. Coeficientes de presión externa (GC_{pf})

En este capítulo no se permite separar la combinación del factor de efecto de ráfaga y los coeficientes de presión externa (GC_{pf}).

### C.3.2. Casos de carga

Los edificios serán evaluados usando cada uno de los casos básicos de carga y los casos torsionales de carga actuando independientemente de acuerdo a este artículo.

Excepción: no se requiere diseñar para casos torsionales de carga para:

1. Edificaciones de una planta con h menor o igual a 10 m,

2. Edificaciones con entramados livianos de madera o metal (light-frame construction) de una y dos plantas, o

3. Edificaciones de una y dos plantas con diafragmas flexibles.

#### C.3.2.1. Casos de carga básicos

Los coeficientes de presión externa (GC_{pf}) para los casos básicos de carga se determinarán de acuerdo con la Figura AC.3-1. El edificio será evaluado tomando cada esquina como esquina de barlovento, con patrones de carga aplicados como se muestra y con todas las zonas cargadas en forma simultánea.

Cada esquina será evaluada separadamente para los dos casos de carga. Las zonas 2E y 3E serán aquellas localizadas a lo largo del borde de la cubierta que esté más cerca del borde que está siendo evaluado. Para obtener los casos de carga más severos se evaluarán combinaciones de presiones externas e internas (ver la Tabla 1.11-1) como se requiere.

Para cubiertas planas, el ángulo de la cubierta, θ, se tomará como 0 y la línea que separa la zona 2 de la 3 y la zona 2E de la 3E estará localizada en el medio del ancho del edificio.

Cuando los coeficientes de presión externa (GC_{pf}) en las zonas 2 y 2E sean negativos, serán aplicados en dichas zonas a una distancia desde el borde de la cubierta igual a 0,5 veces la dimensión horizontal del edificio paralela a la dirección del SPRFV que se está diseñando, o 2,5 veces la altura del alero en la pared de barlovento; lo que sea menor. Sobre el resto de las zonas 2 y 2E que se extiende hacia la cumbrera, se aplicarán los coeficientes de presión (GC_{pf}) de las zonas 3 y 3E.

#### C.3.2.2. Casos de carga torsionales

Los casos de carga torsionales se determinarán de acuerdo con la Figura AC.3-2. Los coeficientes de carga, (GC_{pf}), de las zonas 1T a 6T se especifican en dicha figura. Para las zonas 1 a 6 y 1E a 6E, los valores de (GC_{pf}) se tomarán de la Figura AC.3-1 con el siguiente criterio: los del Caso de Carga 1 se aplicarán al Caso 3, y los del Caso 2 se aplicarán al Caso 4.

El edificio será evaluado tomando cada esquina como esquina de barlovento, con patrones de carga aplicados como se muestra y con todas las zonas cargadas en forma simultánea. Cada esquina será evaluada separadamente para los dos casos de carga. Las zonas 2E y 3E serán aquellas localizadas a lo largo del borde de la cubierta que esté más cerca del borde que está siendo evaluado. Para obtener los casos de carga más severos se evaluarán combinaciones de presiones externas e internas (ver la Tabla 1.11-1) como se requiere.

Para cubiertas planas, el ángulo de la cubierta, θ, se tomará como 0 y la línea que separa la zona 2 de la 3 y la zona 2E de la 3E estará localizada en el medio del ancho del edificio.

Cuando los coeficientes de presión externa (GC_{pf}) en las zonas 2 y 2E sean negativos, serán aplicados en dichas zonas para a una distancia desde el borde de la cubierta igual a 0,5 veces la dimensión horizontal del edificio paralela a la dirección del SPRFV que se está diseñando, o 2,5 veces la altura del alero en la pared de barlovento; lo que sea menor. Sobre el resto de las zonas 2 y 2E que se extiende hacia la cumbrera, se aplicarán los coeficientes de presión (GC_{pf}) de las zonas 3 y 3E.

### C.3.3. Carga horizontal total

La carga de corte horizontal total no será menor que aquella determinada despreciando las fuerzas de viento sobre la cubierta.

Excepción: estas disposiciones no se aplican a edificios que usan pórticos resistentes a momentos como SPRFV.

### C.3.4. Parapetos

La presión de viento de diseño para el efecto de los parapetos sobre el SPRFV de edificios de baja altura con cubierta plana, cubierta a dos aguas y cubierta a cuatro aguas, se debe determinar mediante la siguiente expresión:

$$ p_p = q_p\,(GC_{pn}) \quad (\text{N/m}^2) \tag{C.3-2} $$

donde:

p_p presión neta combinada sobre el parapeto debido a la combinación de las presiones netas de las superficies frontal y posterior del parapeto. Los signos positivos (y negativos) significan presión neta actuando hacia (y alejándose) del lado frontal (exterior) del parapeto.

q_p presión dinámica evaluada en el borde superior del parapeto.

(GC_{pn}) coeficiente de presión neta combinada

= +1,5 para el parapeto a barlovento

= -1,0 para el parapeto a sotavento

### C.3.5. Voladizos de cubierta

La presión externa positiva en la superficie inferior de un voladizo de cubierta a barlovento se debe determinar usando (GC_p) = 0,7 en combinación con las presiones en la superficie superior determinadas usando la Figura AC.3-1.

### C.3.6. Cargas de viento de diseño mínimas

La carga de viento que se debe usar en el diseño del SPRFV de un edificio cerrado o parcialmente cerrado no será menor que 0,8 kN/m^2 multiplicado por el área de la pared del edificio, y 0,4 kN/m^2 multiplicado por el área de cubierta del edificio proyectada sobre un plano vertical normal a la dirección supuesta del viento.

> **Comentario C C.3.6.** Cargas de viento de diseño mínimas. Este artículo especifica una carga de viento mínima que se debe aplicar de forma horizontal sobre la proyección vertical completa del edificio tal como se muestra en la Figura C 2.1-1. Este caso de carga se debe aplicar como un caso separado que se agrega a los restantes casos de carga especificados en otros artículos de este capítulo.

## Figuras y tablas del final del apéndice

**Figura AC.3-1. Coeficientes de presión externa, $(GC_{pf})$. Sistema principal resistente a la fuerza del viento. $h \le 20$ m. Paredes y cubiertas a dos aguas. Edificios bajos cerrados, parcialmente cerrados y parcialmente abiertos**

![](../figuras/fig-AC.3-1.jpg)

*Descripción de la figura:* dos perspectivas de un edificio bajo con cubierta a dos aguas, con las superficies numeradas a partir de la esquina de barlovento. Superficies 1 (pared lateral de barlovento), 2 y 3 (faldones de barlovento y de sotavento) y 4 (pared lateral de sotavento); en el Caso 2, además, 5 (pared de hastial de barlovento) y 6 (pared de hastial de sotavento). Las superficies con E (1E, 2E, 3E, 4E) son la franja de ancho $2a$ junto a la esquina de barlovento; 5E y 6E son las franjas de ancho $a$ de las paredes de hastial. El rango de direcciones del viento va, en el Caso 1, de la perpendicular a la pared 1 hasta la diagonal hacia la esquina de barlovento; en el Caso 2, de la perpendicular a la pared de hastial 5 (paralela a la cumbrera) hasta la misma diagonal.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. **Excepción:** Para edificios con $0° \le \theta \le 7°$ y una menor dimensión horizontal superior a 90 m, la dimensión $a$ debe ser limitada a un máximo de $0{,}8h$.
- $h$ = altura media de la cubierta, en metros, excepto para $\theta \le 10°$, en que se deberá usar la altura del alero.
- $\theta$ = ángulo del plano de la cubierta con la horizontal, en grados.

**CASO 1.** Columnas: superficie del edificio.

| Ángulo de la cubierta $\theta$ en grados | 1 | 2 | 3 | 4 | 1E | 2E | 3E | 4E |
|---|---|---|---|---|---|---|---|---|
| 0 – 5 | 0,40 | -0,69 | -0,37 | -0,29 | 0,61 | -1,07 | -0,53 | -0,43 |
| 20 | 0,53 | -0,69 | -0,48 | -0,43 | 0,80 | -1,07 | -0,69 | -0,64 |
| 30 – 45 | 0,56 | 0,21 | -0,43 | -0,37 | 0,69 | 0,27 | -0,53 | -0,48 |
| 90 | 0,56 | 0,56 | -0,37 | -0,37 | 0,69 | 0,69 | -0,48 | -0,48 |

**CASO 2.** Columnas: superficie del edificio.

| Ángulo de la cubierta $\theta$ en grados | 1 | 2 | 3 | 4 | 5 | 6 | 1E | 2E | 3E | 4E | 5E | 6E |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 – 90 | -0,45 | -0,69 | -0,37 | -0,45 | 0,40 | -0,29 | -0,48 | -1,07 | -0,53 | -0,48 | 0,61 | -0,43 |

Notas:

1. Los signos más y menos significan presiones que actúan hacia y desde las superficies, respectivamente.
2. Para valores de $\theta$ distintos a los mostrados, se permite la interpolación lineal.

**Figura AC.3-2. Coeficientes de presión externa, $(GC_{pf})$. Casos de carga torsional para el sistema principal resistente a la fuerza del viento. $h \le 20$ m. Paredes y cubiertas a dos aguas. Edificios bajos cerrados, parcialmente cerrados y parcialmente abiertos**

![](../figuras/fig-AC.3-2.jpg)

*Descripción de la figura:* las mismas perspectivas de la Figura AC.3-1, para los casos torsionales. Caso 3: la mitad del edificio alejada de la esquina de barlovento, en la longitud $L$ (a partir de $0{,}5L$), lleva las superficies 1T, 2T, 3T y 4T; el resto conserva las superficies 1 a 4 y 1E a 4E, estas últimas de ancho $2a$. Caso 4: la mitad de cada pared de hastial alejada de la esquina de barlovento, en el ancho $B$ (a partir de $0{,}5B$), lleva las superficies 5T (barlovento) y 6T (sotavento); 5E y 6E tienen ancho $a$, y 1E a 4E, ancho $2a$.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. **Excepción:** Para edificios con $0° \le \theta \le 7°$ y una menor dimensión horizontal superior a 90 m, la dimensión $a$ debe ser limitada a un máximo de $0{,}8h$.
- $h$ = altura media de la cubierta, en metros, excepto para $\theta \le 10°$, en que se deberá usar la altura del alero.
- $\theta$ = ángulo del plano de la cubierta con la horizontal, en grados.

**CASO 3.** Columnas: superficie del edificio.

| Ángulo de la cubierta $\theta$ en grados | 1T | 2T | 3T | 4T |
|---|---|---|---|---|
| 0 – 5 | 0,10 | -0,17 | -0,09 | -0,07 |
| 20 | 0,13 | -0,17 | -0,12 | -0,11 |
| 30 – 45 | 0,14 | 0,05 | -0,11 | -0,09 |
| 90 | 0,14 | 0,14 | -0,09 | -0,09 |

**CASO 4.** Columnas: superficie del edificio.

| Ángulo de la cubierta $\theta$ en grados | 5T | 6T |
|---|---|---|
| 0 – 90 | 0,10 | -0,07 |

Notas:

1. Los signos más y menos significan presiones que actúan hacia y desde las superficies, respectivamente.
2. Para valores de $\theta$ distintos a los mostrados, se permite la interpolación lineal.

> **Figura C AC.3-1. Ilustración de la aplicación de carga en la Figura AC.3-1**
>
> ![](../figuras/fig-CAC.3-1.jpg)
>
> *Descripción de la figura:* ocho perspectivas de un edificio a dos aguas, cuatro para el «CASO 1. ESCENARIOS BÁSICOS» y cuatro para el «CASO 2. ESCENARIOS BÁSICOS». En cada una, una esquina distinta es la de barlovento y las superficies se numeran a partir de ella: 1 a 4 y 1E a 4E en el Caso 1; en el Caso 2, además, 5 y 5E en la pared de hastial de barlovento y 6 y 6E en la de sotavento. Se indican el rango de direcciones del viento y los lados de barlovento y sotavento.

> **Figura C AC.3-2. Cargas de Viento No-Estacionarias sobre edificios bajos para una dirección del viento determinada**
>
> ![](../figuras/fig-CAC.3-2.jpg)
>
> *Descripción de la figura:* arriba, un edificio bajo con sensores de presión en la cubierta y las paredes, la carga local en correas y en pórticos y la presión instantánea típica en un punto, en función del tiempo; el viento varía en azimut. Al centro, un pórtico con las presiones instantáneas, que se combinan por «simulación por computadora de líneas de influencia estructurales». Abajo, los resultados en función del tiempo: momento flexor instantáneo (máximo $M_{MAX}$), fuerza horizontal instantánea o corte (máximo $V_{MAX}$) y fuerza de levantamiento instantánea (máximo $T_{MAX}$).

> **Figura C AC.3-3. Aplicación de cargas para edificios bajos con techo a cuatro aguas**
>
> ![](../figuras/fig-CAC.3-3.jpg)
>
> *Descripción de la figura:* dos perspectivas de un edificio con techo a cuatro aguas. En el Caso de Carga 1, superficies 1 (pared de barlovento), 2 (faldón de barlovento), 3 (faldón de sotavento) y 4 (pared de sotavento), con las superficies 1E a 4E en la franja de ancho $2a$ junto a la esquina de barlovento; los faldones de los extremos se dividen en una parte 2 y una parte 3. En el Caso de Carga 2 se agregan las paredes de los extremos: 5 y 5E (barlovento) y 6 y 6E (sotavento), con 5E y 6E de ancho $a$.
>
> Notas:
>
> 1. Adaptar la carga que se muestra en la Figura AC.3-1 para edificios con techo a cuatro aguas como se muestra. Para una pendiente de techo a cuatro aguas determinada, use los coeficientes de techo de la tabla del Caso 1 para el Caso de carga 1 y el Caso de carga 2.
> 2. El corte horizontal total no debe ser menor que el determinado despreciando las fuerzas del viento en las superficies del techo.
