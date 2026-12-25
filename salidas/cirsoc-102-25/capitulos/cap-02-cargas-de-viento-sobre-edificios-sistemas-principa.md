# Capítulo 2. Cargas de viento sobre edificios - sistemas principales resistentes a la fuerza del viento (SPRFV) - procedimiento direccional

*Reglamento CIRSOC 102-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 89–114.*

## 2.1. Alcance

> **Comentario C 2.1.** Alcance. El Procedimiento Direccional que se desarrolla en este capítulo es la disposición anterior “edificios de todas las alturas”, de la Figura 3, del Capítulo 5 (Método 2) para SPRFV de CIRSOC 102-2005, que se ha agrupado con el Capítulo 4 (Método 1) del mismo reglamento.
>
> Se introduce aquí el término “procedimiento direccional” para designar el enfoque en el cual los coeficientes de presión reflejan la carga real sobre cada superficie del edificio como una función de la dirección del viento, es decir, vientos paralelos o perpendiculares a la línea de cumbrera. Existe otro procedimiento al que se conviene en llamar “procedimiento envolvente” en el cual los coeficientes representan condiciones de carga ficticias que representan la envolvente de los máximos valores de las componentes de fuerza inducida, independientemente de la dirección del viento. El procedimiento envolvente se encuentra en el Apéndice C.

### 2.1.1. Tipos de edificio

Este capítulo se aplica a la evaluación de cargas de viento sobre SPRFV de edificios cerrados, parcialmente cerrados y abiertos de todas las alturas utilizando el Procedimiento Direccional.

1. La Parte 1 se aplica a edificios de todas las alturas cuando es necesario separar las cargas de viento aplicadas sobre las paredes del edificio a barlovento, sotavento y laterales para evaluar adecuadamente las fuerzas internas en los elementos del SPRFV.

2. La Parte 2 se aplica a una clase especial de edificios designados como edificios cerrados o parcialmente cerrados de diafragma simple, tal como se definen en el artículo 1.2, con h ≤ 10 m.

### 2.1.2. Condiciones

Un edificio cuyas cargas de viento de diseño se calculan de acuerdo con este capítulo, debe cumplir con las siguientes condiciones:

1. El edificio o estructura es de forma regular, como se define en el artículo 1.2.

2. El edificio no tiene características de respuesta que lo hagan objeto de cargas transversales de viento, desprendimientos de vórtices, inestabilidad debida a galope y flameo, o no tiene un sitio de emplazamiento para el cual los efectos de canalización o golpeteo en la estela debido a obstrucciones a barlovento generen consideración especial.

### 2.1.3. Limitaciones

Las disposiciones de este capítulo tienen en cuenta el efecto de amplificación de carga causado por ráfagas en resonancia con las vibraciones en dirección del viento de edificios flexibles.

Los edificios que no cumplan con los requisitos del artículo 2.1.2 o que tienen forma o características de respuesta inusuales, se deben diseñar recurriendo a bibliografía reconocida que documente tales efectos de carga de viento o bien deben usar los procedimientos de simulación física o computacional especificados en el Capítulo 6.

### 2.1.4. Protección

La aparente protección brindada por edificios y otras estructuras o características del terreno no podrá tomarse en cuenta para justificar reducciones en la presión dinámica.

### 2.1.5. Cargas de viento de diseño mínimas

La carga de viento que se debe usar en el diseño del SPRFV para un edificio cerrado o parcialmente cerrado, no debe ser menor que 0,75 kN/m^2 multiplicado por el área de la pared del edificio y 0,4 kN/m^2 multiplicado por el área de cubierta del edificio, proyectadas sobre un plano vertical normal a la dirección supuesta del viento. Las cargas de paredes y cubiertas se deben aplicar simultáneamente. La fuerza del viento de diseño para edificios abiertos no debe ser menor que 0,75 kN/m^2 multiplicado por el área A_f.

> **Comentario C 2.1.5.** Cargas de viento de diseño mínimas. Este artículo especifica una carga de viento mínima que se debe aplicar horizontalmente sobre toda la proyección vertical del edificio tal como se muestra en la Figura C 2.1-1. Este caso de carga se debe aplicar como un caso de carga separado que se agrega a los casos de carga normal especificados en otras partes de este capítulo.
>
> **Figura C 2.1-1. Aplicación de la carga mínima de viento**
>
> ![](../figuras/fig-C2.1-1.jpg)
>
> *Descripción de la figura:* dos vistas en perspectiva de un edificio con cubierta a dos aguas y, junto a cada una, la carga mínima aplicada horizontalmente sobre su proyección vertical. Viento perpendicular a la cumbrera: +0,75 kN/m² en la altura de la pared y +0,40 kN/m² en la altura de la cubierta. Viento paralelo a la cumbrera: +0,75 kN/m² en toda la superficie del frente, incluido el tímpano. Nota: los valores están en kN/m².

## Parte 1. Edificios cerrados, parcialmente cerrados, parcialmente abiertos y abiertos de todas las alturas

## 2.2. Requisitos generales

Los pasos para evaluar las cargas de viento sobre los SPRFV de edificios cerrados, parcialmente cerrados, parcialmente abiertos y abiertos de todas las alturas se presentan en Tabla 2.2-1.

Nota para el usuario: se debe usar la Parte 1 del Capítulo 2 para evaluar las presiones de viento sobre el SPRFV de edificios cerrados, parcialmente cerrados, parcialmente abiertos o abiertos con cualquier forma de planta general, altura del edificio o geometría de cubierta similares a las Figuras que se presentan. Estas disposiciones utilizan el tradicional método “todas las alturas” (procedimiento direccional) al calcular las presiones de viento usando expresiones de presión de viento específicas que se aplican a cada superficie del edificio.

### 2.2.1. Parámetros de carga de viento especificados en Capítulo 1

Los siguientes parámetros de carga de viento se deben adoptar de acuerdo con el Capítulo 1:

• Velocidad básica de viento, V, en m/s, artículo 1.5.

• Factor de direccionalidad de viento, K_d, artículo 1.6.

• Categoría de exposición, artículo 1.7.

• Factor topográfico, K_{zt}, artículo 1.8.

• Factor de efecto de ráfaga, G o G_f, artículo 1.9.

• Clasificación de cerramiento, artículo 1.10.

• Coeficiente de presión interna, (GC_{pi}), artículo 1.11.

• Factor de altitud, K_e, artículo 1.12.

• Coeficiente de exposición para la presión dinámica, K_z o K_h, artículo 1.13.1, y presión dinámica, q_z, artículo 1.13.2.

## 2.3. Presión dinámica

Se calcula de acuerdo con el artículo 1.13.

> **Comentario C 2.3.** Presión dinámica. Ver C 1.13.

## 2.4. Cargas de viento: sistema principal resistente a la fuerza del viento – SPRFV

### 2.4.1. Edificios rígidos y flexibles cerrados, parcialmente cerrados y parcialmente abiertos

Las presiones de viento de diseño para el SPRFV de edificios de todas las alturas se deben calcular mediante la siguiente expresión:

$$ p = q GC_p – q_i (GC_{pi}) \tag{2.4-1} $$

donde:

p presión de viento de diseño, en N/m^2.

q = q_z para paredes a barlovento evaluada a la altura z sobre el terreno.

q = q_h para paredes a sotavento, laterales y cubiertas evaluada a la altura h.

q_i = q_h para paredes a barlovento, paredes a sotavento, laterales y cubiertas de edificios cerrados y para la evaluación de la presión interna negativa en edificios parcialmente cerrados o parcialmente abiertos.

q_i = q_z para la evaluación de la presión interna positiva en edificios parcialmente cerrados o parcialmente abiertos donde la altura z está definida como el nivel de la abertura más elevada en el edificio que podría afectar la presión interna positiva. Para edificios ubicados en regiones donde se pueda dar el arrastre de detritus por el viento, el vidriado que no sea resistente a impactos o no esté protegido con un revestimiento resistente a impactos, se debe tratar como una abertura de acuerdo con el artículo 1.10.3. Para la evaluación de la presión interna positiva, q_i se puede evaluar conservadoramente a la altura h (q_i = q_h).

G factor de efecto de ráfaga, artículo 1.9.4. Para edificios flexibles se usa G_f, artículo 1.9.5.

C_p coeficiente de presión externa de Figuras 2.4-1, 2.4-2 y 2.4-3.

(GC_{pi}) coeficiente de presión interna de Tabla 1.11-1.

Las presiones dinámicas q y q_i se deben evaluar usando la exposición definida en el artículo 1.7.3. La presión se debe aplicar simultáneamente sobre las superficies de las paredes a barlovento, sotavento y cubiertas como se define en Figuras 2.4-1, 2.4-2 y 2.4-3.

**Tabla 2.2-1. Pasos para calcular las cargas de viento para el SPRFV de edificios cerrados, parcialmente cerrados, parcialmente abiertos y abiertos de todas las alturas**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo de aplicación, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de efecto de ráfaga, $G$, ver artículo 1.9.<br>• Clasificación de cerramiento, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1. |
| 4 | Obtener el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Calcular la presión dinámica $q_z$ o $q_h$, ver expresión (1.13-1). |
| 6 | Obtener el coeficiente de presión externa, $C_p$ o $C_N$:<br>• Figura 2.4-1 para paredes y cubiertas planas, cubiertas a dos y a cuatro aguas, cubiertas a vertiente única y cubiertas en mansarda,<br>• Figura 2.4-2 para cubiertas en cúpula,<br>• Figura 2.4-3 para cubiertas abovedadas,<br>• Figura 2.4-4 para cubierta de vertiente única, edificios abiertos,<br>• Figura 2.4-5 para cubierta a dos aguas, edificios abiertos,<br>• Figura 2.4-6 para cubierta a dos aguas con diedro negativo, edificios abiertos,<br>• Figura 2.4-7 para el caso de carga de viento paralelo a la generatriz de cubiertas de vertiente única, a dos aguas con diedro positivo o negativo, edificios abiertos. |
| 7 | Calcular la presión de viento, $p$, sobre cada superficie del edificio:<br>• expresión (2.4-1) para edificios rígidos y flexibles,<br>• expresión (2.4-3) para edificios abiertos. |

> **Comentario C 2.4.1.** Edificios rígidos y flexibles cerrados, parcialmente cerrados y parcialmente abiertos. En la expresión (2.4-1), aparece un término de presión dinámica q_i que se define como “presión dinámica para la determinación de presión interna”. La presión interna positiva está dictada por la presión externa positiva en la cara a barlovento en el punto donde hay una abertura.
>
> La presión externa positiva en la abertura está gobernada por el valor de q en el nivel de la abertura, y no por q_h. La presión interna positiva, q_i, puede ser evaluada con criterio conservador a la altura h, (q_i = q_h).
>
> Para edificios bajos esto no significa mucha diferencia. Pero por ejemplo, para un edificio de 90 m de altura en exposición B con una abertura más alta a 18 m, la diferencia entre q_{90} y q_{18} representa un 59 % de incremento en la presión interna.
>
> Esta diferencia no es realista y representa un grado innecesario de conservadurismo. Por consiguiente, resulta más realista adoptar la presión dinámica de la abertura más alta del edificio, q_i = q_z, para la evaluación de la presión interna positiva en edificios parcialmente cerrados o parcialmente abiertos (z está definida como el nivel de la abertura más alta en el edificio que podría afectar la presión interna positiva).
>
> Para edificios situados en regiones con detritus transportados por el viento, con vidriados que no son resistentes a impacto o no estén protegidos con un sistema protector contra impactos, q_i, debe ser tratado con la suposición de que habrá una abertura.
>
> Los coeficientes de presión dados en la Figura 2.4-1 reflejan la carga real sobre cada superficie del edificio como una función de la dirección del viento: es decir, vientos perpendiculares o paralelos a la línea de cumbrera.
>
> La observación en ensayos en túnel de viento muestra que pueden presentarse áreas de muy baja presión negativa y aún leve presión positiva en todas las estructuras de cubierta, particularmente cuando la distancia a partir del borde de barlovento se incrementa y el flujo de viento se vuelve a adherir a la superficie.
>
> Estas presiones pueden suceder aún para estructuras de cubierta relativamente planas o de baja pendiente. Se han utilizado la experiencia y el criterio a partir de estudios en túnel de viento para especificar ya sea presión cero o presiones negativas leves (-0,18) dependiendo del coeficiente de presión negativa. Estos valores requieren que el diseñador estructural considere una presión neta de viento positiva leve o nula en las combinaciones de cargas del Apéndice B.
>
> Las cargas en pórticos de cubiertas en forma de cúpula de la Figura 2.4-2 se adaptaron de los Eurocódigos 1995. Las cargas se basan en datos obtenidos en un flujo atmosférico modelado de capa límite que no cumple completamente con los requisitos para los ensayos en túnel de viento especificados en esta norma (Blessmann, 1971).
>
> Las cargas para tres cúpulas (h_D/D = 0,5, f/D = 0,5), (h_D/D = 0, f/D = 0,5), y (h_D/D = 0, f/D = 0,33), son aproximadamente consistentes con los datos de Taylor (1991), quien usó una capa límite atmosférica como se requiere en esta norma. Se definen dos casos de carga, uno de los cuales tiene una variación lineal de la presión desde A hasta B como en el Eurocódigo (1995) y uno en el cual la presión en A se mantiene constante de 0º a 25º. Estos dos casos se basan en la comparación de las disposiciones del Eurocódigo con Taylor (1991).
>
> El Caso A (el cálculo del Eurocódigo) es necesario en muchos casos para definir el máximo levantamiento. El Caso B es necesario para definir adecuadamente las presiones positivas para algunos casos, que no pueden ser aislados con la información normal y que pueden resultar en corte máximo en la base.
>
> Para cúpulas con diámetros mayores que 60 m, el diseñador estructural debe considerar el uso de ensayos en túnel de viento. La respuesta resonante no se considera en estas disposiciones. Los ensayos en túnel de viento se deben usar para la consideración de la respuesta resonante.
>
> Los momentos flexores locales en la cáscara de la cúpula pueden ser mayores que los predichos por este método debido a la diferencia entre las distribuciones de presión local instantánea y aquellas predichas por la Figura 2.4-2. Si la cúpula está sostenida sobre paredes verticales inmediatamente abajo, es apropiado considerar las paredes como una “chimenea” usando la Figura 4.5-1.
>
> A diferencia de ASCE 7, que hasta la revisión de 2022 hace un tratamiento de las cargas de viento sobre cubiertas abovedadas basado en el modelo de Albert Smith, que data de 1914 (Smith, 1914), la Figura 2.4-3 presenta un tratamiento actualizado conforme al estado del arte, basado en la revisión realizada por Natalini y Natalini (2017). Los coeficientes que se especifican provienen principalmente de ensayos en túnel de viento con simulación de capa límite atmosférica realizados en el Building Research Establishment, en Gran Bretaña (Blackmore and Tsokri, 2006) y en la Universidad Federal de Rio Grande do Sul, Brasil ((Blessmann, 1987; Blessmann e Loredo-Souza, 1988, 1989).

### 2.4.2. Intencionalmente en blanco

En blanco para futuras previsiones.

### 2.4.3. Edificios abiertos o cubiertas aisladas, de vertiente única o a dos aguas con diedro positivo o negativo

Las presiones netas de diseño para el SPRFV de edificios abiertos o cubiertas aisladas de vertiente única o a dos aguas, con diedro positivo o negativo, se deben calcular mediante la siguiente expresión:

$$ p = q_h GC_N \tag{2.4-3} $$

donde:

p presión de viento de diseño, en N/m^2;

q_h presión dinámica evaluada a la altura media de cubierta, h, usando la exposición definida en el artículo 1.7.3 que de por resultado las cargas de viento más altas para cualquier dirección en el lugar;

G factor de efecto de ráfaga del artículo 1.9.4. Para edificios flexibles se usa G_f, artículo 1.9.5;

C_N coeficiente de presión neta obtenido de las Figuras 2.4-4 a 2.4-7.

Los coeficientes de presión neta, C_N, incluyen las contribuciones de las caras superior e inferior de las superficies. Se deben investigar todos los casos de carga que se presentan para cada ángulo de cubierta. Los signos positivos y negativos significan presión actuando hacia y alejándose de la superficie superior de la cubierta, respectivamente.

> **Comentario C 2.4.3.** Edificios abiertos o cubiertas aisladas, de vertiente única o a dos aguas con diedro positivo o negativo. Las Figuras 2.4-4 hasta 2.4-7 y 5.5-1 hasta 5.5-3 se presentan para cargas de viento sobre SPRFV y componentes y revestimientos de edificios abiertos con cubiertas como las mostradas, respectivamente. Este trabajo se basa en la Norma Australiana/Neozelandesa AS/NZS 1170.2-2002 (Standards Australia and Standards New Zealand, 2002), con modificaciones a los coeficientes de presión para SPRFV basados en estudios recientes (Altman, 2001; Uematsu and Stathopoulos, 2003).
>
> Dos casos de carga, A y B, se dan en las Figuras 2.4-4 hasta 2.4-7. Estas distribuciones de presión proveen de cargas que envuelven los resultados de mediciones detalladas en túnel de viento de momentos y fuerzas normales simultáneos.
>
> Se necesita la aplicación de ambos casos de carga para envolver las combinaciones de fuerzas normales y momentos máximos que son apropiados para la forma de cubierta particular y configuración de obstrucciones. La carga de viento de cubiertas sobre cubiertas de edificios abiertos es altamente dependiente de la existencia de mercaderías o bienes almacenados bajo la cubierta que restringen el flujo de viento.
>
> Restringir el flujo puede introducir substanciales presiones actuando hacia arriba sobre la superficie inferior de la cubierta, incrementando así la carga resultante de levantamiento sobre la cubierta.
>
> Las Figuras 2.4-4 a 2.4-7 y 5.5-1 a 5.5-3 ofrecen dos opciones al diseñador estructural.
>
> La opción 1 (flujo de viento libre) implica que una porción pequeña (menos que 50 %) o nula de la sección transversal debajo de la cubierta está bloqueada. La opción 2 (flujo de viento obstruido) implica que una porción significativa (más del 75 % es la referencia típica en la bibliografía) de la sección transversal está bloqueada por mercaderías o materiales debajo de la cubierta.
>
> Claramente, los valores cambiarán de un conjunto de coeficientes al otro siguiendo algún tipo relación suave pero aún desconocida. Al desarrollar las disposiciones incluidas en esta norma, el valor de 50 % de bloqueo se seleccionó para la opción 1, con la expectativa de que represente una transición de alguna manera conservadora. Si el diseñador estructural no tiene claro el uso del espacio debajo de la cubierta, o si el uso podría cambiar y restringir el flujo libre de aire, entonces se deberán usar las cargas de diseño de ambas opciones.

#### 2.4.3.1. Edificios abiertos o cubiertas aisladas con ángulo de inclinación menor o igual que 5º

Para edificios abiertos o cubiertas aisladas con ángulo de inclinación menor o igual que 5º que tengan cenefas o parapetos se debe agregar la carga horizontal resultante de considerar las cenefas o parapetos usando el artículo 2.4.5 con q_p igual a q_h, para viento perpendicular a la cumbrera.

Para viento paralelo a la cumbrera, en techos de cualquier inclinación, se debe agregar la carga horizontal resultante de considerar las cenefas, parapetos o tímpanos usando el artículo 2.4.5 con q_p igual a q_h, o la fuerza de fricción que se define a continuación, lo que fuera mayor.

Se deben considerar fuerzas de fricción actuando sobre la totalidad de las superficies superior e inferior de una cubierta aislada vacía o la totalidad de la superficie superior para una cubierta aislada totalmente bloqueada. Los valores del coeficiente de empuje por fricción se obtienen de la Tabla 2.4-1 y las fuerzas de fricción se deben combinar con las fuerzas debidas a la presión normal.

**Tabla 2.4-1. Coeficientes de empuje por fricción**

| Tipo de superficie | Coeficiente de empuje por fricción |
|---|---|
| Superficies lisas sin ondulaciones o nervaduras transversales a la dirección del viento | 0,01 |
| Superficies con ondulaciones transversales a la dirección del viento | 0,02 |
| Superficies con nervaduras transversales a la dirección del viento | 0,04 |

### 2.4.4. Voladizos de cubierta

La presión externa positiva en la superficie inferior de voladizos de cubierta a barlovento se debe calcular usando C_p = +0,8 y combinada con las presiones en la superficie superior calculadas usando la Figura 2.4-1.

### 2.4.5. Parapetos

La presión de viento de diseño para el efecto de parapetos sobre SPRFV de edificios rígidos o flexibles con cubierta plana y cubiertas a dos o a cuatro aguas, se debe calcular mediante la siguiente expresión:

$$ p_p = q_p (GC_{pn}) \tag{2.4-4} $$

donde:

p_p presión neta combinada, en N/m^2, sobre el parapeto debido a la combinación de las presiones netas de las superficies frontal y posterior del parapeto. Los signos positivo y negativo significan presión neta actuando hacia y alejándose del lado frontal (exterior) del parapeto;

q_p presión dinámica, en N/m^2, evaluada en la parte superior del parapeto;

(GC_{pn}) coeficiente de presión neta combinada,

= +1,5 para parapeto a barlovento,

= -1,0 para parapeto a sotavento.

> **Comentario C 2.4.5.** Parapetos. Ver comentario C 4.6.

### 2.4.6. Casos de carga de viento de diseño

Los SPRFV de edificios de todas las alturas, cuyas cargas de viento se han obtenido según las disposiciones de este capítulo, se deben diseñar para casos de carga de viento que se definen en la Figura 2.4-8.

Excepción: Los edificios que cumplen con los requisitos del artículo 2.4.7.1 sólo se deben diseñar para los Casos 1 y 3 de la Figura 2.4-8.

La excentricidad, e, para estructuras rígidas se debe medir desde el centro geométrico del frente del edificio y se debe considerar para cada eje principal (e_x, e_y).

La excentricidad, e, para estructuras flexibles se debe calcular a partir de la siguiente expresión y se debe considerar para cada eje principal (e_x, e_y):

$$ e = \frac{e_Q + 1{,}7\,I_{\bar z}\sqrt{\left(g_Q\,Q\,e_Q\right)^2 + \left(g_R\,R\,e_R\right)^2}}{1 + 1{,}7\,I_{\bar z}\sqrt{\left(g_Q Q\right)^2 + \left(g_R R\right)^2}} \tag{2.4-5} $$

donde:

e_Q excentricidad, e, tal como se define para estructuras rígidas en la Figura 2.4-8.

e_R distancia entre el centro elástico de corte y el centro de masa de cada piso.

I_{z̅}, g_Q, Q, g_R, R están definidos en el artículo 1.9.

El signo de la excentricidad, e, debe ser más o menos, el que cause el efecto de carga más severo.

> **Comentario C 2.4.6.** Casos de carga de viento de diseño. Los requerimientos para casos de carga de torsión en la presente edición del reglamento han sido revisados con respecto a la edición de 2005.
>
> La investigación en túnel de viento (Isyumov, 1983; Boggs y asoc., 2000; Isyumov and Case, 2000; Xie and Irwin, 2000) ha mostrado que la carga torsional está causada por la presión no uniforme sobre las diferentes caras del edificio debido al flujo de viento alrededor del edificio, los efectos de interferencia de los edificios cercanos y del terreno, y por los efectos dinámicos sobre edificios más flexibles.
>
> Los casos de carga 2 y 4 de la Figura 2.4-8 especifican el efecto de una carga torsional debida al 75 % del máximo arrastre por viento para el caso de carga 2, con 15 % de excentricidad. Aunque esto es consistente con la experiencia en túnel de viento sobre edificios cuadrados y rectangulares con relaciones de aspecto hasta cerca de 2,5, podría no cubrir todos los casos. Aún en edificios simétricos y de formas comunes, se han observado torsiones mayores.
>
> Por ejemplo, estudios en túnel de viento muestran con frecuencia una torsión correspondiente a la máxima fuerza de arrastre con un 5 % o más de excentricidad (sin reducción). Por lo tanto el diseñador podría en ciertos casos estudiar también el efecto de torsiones en este último rango aunque no estén requeridas por el reglamento.
>
> En edificios con ciertos sistemas estructurales, pueden ocurrir cargas más severas cuando la carga de viento resultante actúa en diagonal al edificio. Para tener en cuenta este efecto y el hecho de que muchos edificios exhiben respuesta máxima en la dirección transversal al viento (el reglamento en la actualidad no tiene procedimientos analíticos para este caso), una estructura debería ser capaz de resistir el 75 % de la carga de viento de diseño aplicada simultáneamente a lo largo de cada eje principal tal como se requiere en el caso 3 de la Figura 2.4-8.
>
> Para edificios flexibles, los efectos dinámicos pueden incrementar la carga torsional. Puede presentarse una carga torsional adicional debido a la excentricidad entre el centro elástico de corte y el centro de masa en cada nivel de la estructura. La expresión (2.4-5) tiene en cuenta este efecto.
>
> Es importante notar que puede ocurrir una torsión significativa en edificios de baja altura también (Isyumov and Case, 2000) y, por lo tanto, los requisitos de carga de viento del artículo 2.4.6, que en la Figura 9 de CIRSOC 102-2005 estaban limitados a edificios de más de 20 metros de altura, se aplican ahora a edificios de todas las alturas.
>
> Para edificios con formas inusuales, edificios rectangulares con relaciones de aspecto más grandes, y edificios dinámicamente sensibles, siempre se deben aplicar el procedimiento en túnel de viento, que se especifica en el Capítulo 6.

### 2.4.7. Edificios exceptuados de casos torsionales de carga de viento

> **Comentario C 2.4.7.** Edificios exceptuados de casos torsionales de carga de viento. Como se indicó en el artículo C 2.4.6, un edificio experimentará causas torsionales causadas por presiones no uniformes sobre diferentes caras del edificio. A causa de estas cargas torsionales, se deben investigar los cuatro casos de carga, como se definen en la Figura 2.4-8, excepto en edificios con diafragmas flexibles y en edificios con diafragmas que no son flexibles y cumplen los requisitos para distribución espacial y rigidez del sistema principal resistente a la fuerza del viento (SPRFV).
>
> Los requisitos de distribución espacial y rigidez del SPRFV para los casos simples que se muestran son necesarios para asegurar que la torsión causada por el viento no controla el diseño. El artículo 2.4.7 presenta los diferentes requisitos que, de ser cumplidos por el SPRFV de un edificio, hacen que no sea necesario investigar los casos de carga de viento torsionales. También son posibles muchas otras configuraciones, pero se vuelve muy complejo describir sus limitaciones de una manera simple.
>
> En general, el diseñador debería proporcionar y colocar los elementos verticales del SPRFV en cada dirección de tal manera que el centro de presión de las fuerzas de viento en cada piso se localice cerca del centro de rigidez del SPRFV, minimizando de esta manera la torsión inherente del viento sobre el edificio. Se debería evitar una excentricidad torsional mayor al 5 % del ancho del edificio en edificios con diafragmas rígidos para evitar grandes fuerzas de corte y para evitar la distorsión entre pisos, que puede dañar las paredes interiores y el revestimiento.
>
> La siguiente información, que se refiere a la Figura C 2.4.7-1, se proporciona para ayudar a los diseñadores a determinar si los casos de cargas de viento torsionales controlan el diseño (Figura 2.4-8, casos de carga 2 y 4). Las expresiones que se muestran en la figura para el caso general de un edificio de planta cuadrada o rectangular que tiene excentricidades inherentes e_1 o e_2 respecto de los ejes principales 1 y 2, respectivamente, se pueden usar para determinar la localización y rigidez del SPRFV en cada dirección de eje principal.
>
> Usando las expresiones contenidas en la Figura C 2.4.7-1, se puede mostrar que los edificios regulares (en el sentido definido en INPRES-CIRSOC 103-2018, Parte I, Art. 2.6), pueden ser exceptuados en forma segura de los casos de carga torsionales de la Figura 2.4-8. Los edificios regulares cumplen en cada piso los requisitos de excentricidad especificados entre el centro de masa (o alternativamente el centro de rigidez) y el centro geométrico con la relación especificada de cortes de diseño de piso debido a viento y debido a sismo. Un criterio conservador consiste en comparar la excentricidad entre el centro de masa y el centro de rigidez, y entre el centro geométrico y el centro de rigidez y adoptar la que sea mayor. Los edificios que tienen una excentricidad inherente entre el centro de masa y el centro de rigidez y son diseñados para fuerzas sísmicas según normas, tienen una resistencia torsional más alta que si los centros de masa y rigidez fueran coincidentes.
>
> Se puede demostrar usando las expresiones contenidas en la Figura C 2.4.7-1 y un análisis de desplazamientos, para determinar el máximo desplazamiento de cada piso, que edificios con diafragmas que no son flexibles y que están definidos como torsionalmente regulares ante cargas de viento no necesitan ser diseñados para los casos torsionales de la Figura C 2.4.7-1. Además, es permisible incrementar el caso de carga de viento básico proporcionalmente de tal manera que el desplazamiento máximo en cualquier piso no sea menor que el desplazamiento máximo bajo el caso de carga torsional. Entonces el edificio se puede diseñar para el caso básico de carga incrementado sin necesidad de considerar los casos de carga torsionales.

#### 2.4.7.1. Alcance

No se necesita considerar los casos torsionales de carga en la Figura 2.4-8 (Caso 2 y Caso 4) para un edificio que cumple las condiciones de los artículos 2.4.7.2, 2.4.7.3, 2.4.7.4 o 2.4.7.5, o si se puede mostrar por otros medios que los casos torsionales de la Figura 2.4-8 no controlan el diseño.

#### 2.4.7.2. Edificios de una y dos plantas

Los edificios de una planta con altura menor o igual a 10 m, los edificios de hasta dos plantas con construcción de entramado liviano y los edificios de hasta dos plantas diseñados con diafragmas flexibles están exceptuados de considerar los casos torsionales de carga.

#### 2.4.7.3. Edificios controlados por la acción sísmica

a) Edificios con diafragmas no flexibles en cada nivel: Las estructuras de edificios que son torsionalmente regulares bajo carga sísmica según el artículo 2.6 de INPRES-CIRSOC 103-2018 Parte I y cumplen con los siguientes puntos están exceptuados:

• La excentricidad entre el centro de masa y el centroide geométrico del edificio en cada nivel no excede el 15 % del ancho total del edificio en cada eje principal considerado en cada nivel.

• El corte de diseño para la acción sísmica especificado según INPRES-CIRSOC 103-2018 Parte I en cada piso debe ser, al menos, 1,5 veces el corte de diseño para las cargas de viento definidas según este Reglamento.

Las cargas de diseño para viento y sismo consideradas cuando se evalúan estas condiciones de excepción serán los casos de carga sin torsión.

b) Edificios con diafragmas flexibles en cada nivel: Las estructuras de edificios que son torsionalmente regulares bajo carga sísmica según el artículo 2.6 de INPRES-CIRSOC 103-2018 Parte I y cumplen con la siguiente condición están exceptuados:

• El corte de diseño para la acción sísmica especificado según INPRES-CIRSOC 103-2018 Parte I para cada elemento vertical del sistema resistente a cargas horizontales debe ser, al menos, 1,5 veces el corte de diseño en dicho elemento para las cargas de viento definidas según este Reglamento.

Las cargas de diseño para viento y sismo consideradas cuando se evalúa esta condición de excepción serán los casos de carga sin torsión.

#### 2.4.7.4. Edificios clasificados como torsionalmente regulares bajo carga de viento

Los edificios que cumplen la definición de torsionalmente regulares contenida en el artículo 1.2 están exceptuados.

Excepción: Si un edificio no califica como torsionalmente regular ante carga de viento, se permite basar el diseño en el caso básico de carga de viento (Caso 1) incrementado proporcionalmente de manera que el máximo desplazamiento en cada nivel no sea menor que el máximo desplazamiento para el Caso 2 de carga torsional.

#### 2.4.7.5. Edificios con diafragmas flexibles diseñados para carga de viento incrementada

Los casos torsionales de carga no necesitan ser considerados si la presión de viento de diseño para los Casos 1 y 3 de la Figura 2.4-8 es incrementada por un factor de 1,5.

## Parte 2. Edificios cerrados, parcialmente cerrados o parcialmente abiertos de diafragma simple con altura menor o igual que 10 m – procedimiento simplificado

> **Comentario (Parte 2).**
>
> El procedimiento que se describe en el artículo 2.5 es equivalente al Procedimiento Simplificado del Capítulo 4 de CIRSOC 102-2005. A diferencia de aquél no es necesario adoptar un Factor de Importancia y la Velocidad Básica de Viento se adopta de uno de los tres mapas de las Figuras 1.5-1 A-C conforme a la Categoría de Riesgo; lo cual se relaciona a cambios generales en la estructura del Reglamento y no específicamente a este procedimiento simplificado. Debido a que las figuras de donde se extraen los coeficientes de carga para construir las tablas de valores de este método son diferentes en esta revisión a las de CIRSOC 102-2005, se limitó el método a inclinaciones de cubierta de hasta 7º para mantener la consistencia del procedimiento entre una y otra revisión. Los dieciséis valores de velocidades de viento con que se entra a la Tabla 2.5-2 se eligieron para que el usuario aplique el método en una amplia variedad de casos sin necesidad de hacer interpolaciones. Esos dieciséis valores comprenden las estructuras de categoría I, II, III y IV de CABA, Córdoba, Corrientes, Formosa, Posadas, Resistencia, Rosario, Salta, San Juan, San Luis, San Miguel de Tucumán y Santa Rosa; y estructuras de categoría I y II de Bahía Blanca, Rawson, Río Gallegos, Ushuaia y Viedma. Para valores intermedios de velocidades se permite interpolar o tomar el valor superior más cercano.
>
> Además, las especificaciones se desdoblaron en las correspondientes a SPRFV, que están en esta sección, y las correspondientes a C&R, que están en la Parte 2 del Capítulo 5.
>
> La Parte 2 del Capítulo 2 se incluye en este Reglamento para que el Proyectista o Diseñador Estructural de edificios de diafragma simple, relativamente comunes, de baja altura (h ≤ 10 m), y forma regular, (ver definiciones de “edificio de diafragma simple” y “edificio de forma regular”) pueda elegir directamente de una Tabla las presiones para las paredes y la cubierta, requiriendo en algunos casos multiplicar los mismos por un factor en función de la categoría de exposición. ASCE 7-22 no incluye un procedimiento simplificado.
>
> Se debe notar que en cuanto a la resultante sobre el SPRFV en un edificio de diafragma simple, el efecto de la presión interna sobre las paredes se anula; no así en la cubierta. Esto es debido a que las fuerzas de viento se transfieren por diafragmas horizontales (tales como entrepisos y cubiertas) a los elementos verticales del SPRFV (tales como paredes de corte, arriostramientos en X, o pórticos a flexión) y la recolección de fuerzas de viento proveniente de los lados del edificio a barlovento y sotavento, tiene lugar en los diafragmas horizontales. Una vez transferidas tales fuerzas hacia los diafragmas horizontales a través de los sistemas de paredes, dichas fuerzas se transforman en una fuerza neta de viento horizontal que se transmite a los elementos verticales. Las presiones internas iguales y opuestas sobre las paredes se compensan en el diafragma horizontal. El Procedimiento Simplificado combina las presiones a barlovento y sotavento en una presión neta de viento horizontal, con las presiones internas anuladas.
>
> Se advierte al usuario la necesidad de considerar la aplicación precisa de las cargas de paredes a sotavento y barlovento a los elementos del diafragma de cubierta donde puedan existir aberturas y donde se diseñen elementos particulares tales como riostras. El diseño de los elementos de cubierta del SPRFV está influenciado aún por las presiones internas, pero debido a las limitaciones impuestas al tipo de edificio de diafragma simple, se puede suponer que el levantamiento máximo – producido por una presión interna positiva – es el caso de carga determinante. Para que el Proyectista o Diseñador Estructural utilice el Método Simplificado, el edificio debe cumplir la totalidad de los siete requisitos del artículo 2.5.2., de otro modo se debe usar el Método Direccional de la Parte 1. Los valores están tabulados para la exposición B; se proporcionan factores de multiplicación para las demás exposiciones comunes.
>
> Se han utilizado los siguientes valores en la preparación de las Tablas:
>
> h = 10 m;
>
> Exposición B;
>
> K_z = 0,71;
>
> K_d = 0,85;
>
> G = 0,85;
>
> K_{zt} = 1,0;
>
> K_e = 1,0;
>
> (GC_{pi}) = ± 0,18 (edificio cerrado y parcialmente abierto)
>
> (GC_{pi}) = ± 0,55 (edificio parcialmente cerrado)
>
> Coeficientes de presión según la Figura 2.4-1.

## 2.5. Requisitos generales

### 2.5.1. Procedimiento de diseño

El procedimiento especificado en este artículo se aplica al cálculo de cargas de viento para el SPRFV de edificios que cumplan los requisitos del artículo 2.5.2.

Los pasos necesarios para dicho cálculo se muestran en Tabla 2.5-1.

Nota para el usuario: La parte 2 del Capítulo 2 es un método simplificado para el cálculo de las presiones de viento para los SPRFV de edificios cerrados o parcialmente cerrados de diafragma simple cuya altura es h ≤ 10 m. Las presiones de viento se obtienen directamente de una Tabla. El edificio debe tener una forma de planta y geometría de cubierta semejante a las Figuras presentadas. Este método es una simplificación del método tradicional “para todas las alturas”, (Procedimiento Direccional) contenido en la Parte 1 de este capítulo.

**Tabla 2.5-1. Pasos para calcular las cargas de viento sobre los SPRFV de edificios cerrados o parcialmente cerrados de diafragma simple ($h \le 10$ m)**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio u otra estructura, ver Tabla 1.14-1. |
| 2 | Adoptar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Obtener los parámetros de carga de viento:<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Verificar que el edificio no esté sometido a efectos topográficos, $K_{zt} = 1$, ver artículo 1.8 y Figura 1.8-1.<br>• Clasificación de cerramientos, ver artículo 1.10. |
| 4 | Las cargas de viento para el sistema principal resistente a la fuerza del viento se obtienen a partir de la Tabla 2.5-2. Las cargas de viento de diseño se deben aplicar normales a la superficie, y se considerará que actúan simultáneamente con la presión neta combinada de pared aplicada sobre todas las superficies de pared a barlovento, y con la presión neta de cubierta aplicada sobre todas las superficies de cubierta. |
| 5 | Las cargas sobre componentes y revestimientos (C&R) se obtienen de acuerdo con el Capítulo 5, Parte 2 [sic]. |

*Nota de transcripción:* el paso 5 remite a la Parte 2 del Capítulo 5, que trata edificios con altura mayor que 20 m; el procedimiento simplificado para C&R de edificios de baja altura está en la Parte 6 (artículo 5.13).

### 2.5.2. Campo de validez

Un edificio cerrado total o parcialmente cuyas cargas de viento de diseño se calculan de acuerdo con este apartado debe cumplir las siguientes condiciones:

1. Se trata de un edificio con diafragmas simples, tal como se define en el artículo 1.2,

2. el ángulo de inclinación de la cubierta del edificio es menor o igual a 7º,

3. la altura media de la cubierta del edificio es menor o igual a 10 m,

4. el edificio es de forma regular, como se define en el artículo 1.2,

5. el edificio no se encuadra como edificio flexible, como se define en el artículo 1.2,

6. la estructura del edificio no posee juntas de dilatación o separaciones, y

7. el edificio no está sujeto a los efectos topográficos del artículo 1.8 (esto es, K_{zt} = 1,0).

**Tabla 2.5-2. Sistema principal resistente a la fuerza del viento – Presiones del viento de diseño para edificios de diafragma simple, cerrados, parcialmente cerrados y parcialmente abiertos, con $h \le 10$ m. Procedimiento simplificado. Paredes y cubiertas.**

Presión del viento de diseño (N/m²), según la clasificación del edificio:

| Velocidad básica del viento (m/s) | Cubiertas: edificio cerrado o parcialmente abierto | Cubiertas: edificio parcialmente cerrado | Paredes: edificio cerrado, parcialmente cerrado o parcialmente abierto |
|---|---|---|---|
| 40,0 | -756 | -974 | 750 |
| 42,9 | -870 | -1120 | 750 |
| 45,7 | -987 | -1271 | 849 |
| 46,0 | -1000 | -1288 | 860 |
| 49,0 | -1135 | -1461 | 976 |
| 51,4 | -1249 | -1608 | 1074 |
| 52,5 | -1303 | -1678 | 1120 |
| 55,1 | -1435 | -1848 | 1234 |
| 57,1 | -1541 | -1984 | 1325 |
| 59,1 | -1651 | -2126 | 1419 |
| 61,2 | -1770 | -2280 | 1522 |
| 62,8 | -1864 | -2400 | 1603 |
| 65,7 | -2040 | -2627 | 1754 |
| 67,4 | -2147 | -2765 | 1846 |
| 68,5 | -2217 | -2856 | 1907 |
| 73,5 | -2553 | -3288 | 2195 |

Notas:

1. Las presiones del viento indicadas representan lo siguiente:<br>Cubierta: Presión neta (suma de las presiones externa e interna) aplicada normalmente a todas las superficies de la cubierta.<br>Paredes: Presión neta combinada (suma de las presiones a barlovento y sotavento, externas e internas) aplicada normalmente a toda superficie de pared a barlovento.
2. Los valores indicados son para exposición B. Para otras exposiciones, estos valores se deben multiplicar por los siguientes factores: exposición C, 1,41; exposición D, 1,68.
3. Los valores indicados para la cubierta se basan en un área tributaria menor o igual que 10 m [sic, m²]. Para áreas tributarias mayores, los valores se deben multiplicar por los siguientes factores de reducción. Se permite interpolación lineal del factor para áreas intermedias a los valores indicados: área ≤ 10 m², 1,0; 25 m², 0,9; ≥ 100 m², 0,8.
4. Los signos más y menos indican presiones que actúan hacia y desde la superficie exterior, respectivamente.
5. Para cubiertas se dan dos valores de presión, que consideran la posibilidad de sobrepresiones o succiones internas, alternativamente. Deben emplearse ambos casos.
6. Para valores intermedios de velocidad se permite interpolar cuadráticamente las presiones.
7. Las presiones son para el diseño del SPRFV. Los elementos de paredes y cubiertas se deben diseñar, además, para las presiones indicadas como C&R.

*Nota de transcripción:* la nota 5 habla de dos valores de presión para cubiertas, pero la tabla del original da un solo valor para cada clasificación del edificio.

### 2.5.3. Revestimiento permeable al aire

Las cargas de viento de diseño determinadas según la Tabla 2.5-2 se deben usar para todo revestimiento permeable al aire, a menos que se garanticen cargas menores a través de datos de ensayos aprobados o de bibliografía reconocida para el tipo de revestimiento permeable considerado.

### 2.5.4. Flexibilidad del diafragma

El procedimiento de diseño presentado en este artículo se aplica a edificios que tienen diafragmas, ya sean rígidos o flexibles. El análisis estructural debe considerar la rigidez relativa de los diafragmas y de los elementos verticales del SPRFV.

Los diafragmas construidos con paneles de madera se pueden idealizar como flexibles.

Los diafragmas construidos de losas de hormigón o losas mixtas de hormigón-acero, en los que cada uno tiene una relación de lados de 2 o menos, se pueden idealizar como rígidos para consideración de las cargas de viento.

## Figuras y tablas del final del capítulo

**Figura 2.4-1. Coeficientes de presión externa, $C_p$. Sistema principal resistente a la fuerza del viento. Edificios cerrados, parcialmente cerrados o parcialmente abiertos. Para todo $h$. Paredes y cubiertas**

![](../figuras/fig-2.4-1.jpg)

*Descripción de la figura:* plantas y elevaciones con las presiones sobre paredes y cubiertas para tres tipos de cubierta: a dos y a cuatro aguas; de vertiente única, con el viento hacia el lado bajo y hacia el lado alto (Nota 4); y en mansarda (Nota 6). La pared a barlovento lleva $q_z G C_p$, variable con la altura; la pared a sotavento, las paredes laterales y la cubierta llevan $q_h G C_p$. La pendiente de cubierta a barlovento se dibuja con flechas en los dos sentidos (presión y succión); la de sotavento, con succión.

Simbología:

- $B$ = dimensión horizontal del edificio, en m, medida normal a la dirección del viento.
- $L$ = dimensión horizontal del edificio, en m, medida paralela a la dirección del viento.
- $h$ = altura media de la cubierta en m. Para $\theta \le 10°$, $h$ será la altura del alero.
- $z$ = altura sobre el terreno, en m.
- $G$ = factor de efecto de ráfaga.
- $q_z$, $q_h$ = presión dinámica, en N/m², evaluada a la altura respectiva.
- $\theta$ = ángulo del plano de la cubierta respecto de la horizontal, en grados.

*Nota de transcripción:* en las elevaciones, la cota vertical de la pared a barlovento está rotulada $B$ en el original [sic], aunque $B$ es una dimensión en planta.

**Figura 2.4-1 (cont.). Coeficientes de presión externa, $C_p$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios cerrados, parcialmente cerrados o parcialmente abiertos. Para todo $h$. Paredes y cubiertas**

**Coeficientes de presión en paredes, $C_p$**

| Superficie | $L/B$ | $C_p$ | Usar con |
|---|---|---|---|
| Pared a barlovento | Todos los valores | 0,8 | $q_z$ |
| Pared a sotavento | 0 – 1 | -0,5 | $q_h$ |
| Pared a sotavento | 2 | -0,3 | $q_h$ |
| Pared a sotavento | ≥ 4 | -0,2 | $q_h$ |
| Paredes laterales | Todos los valores | -0,7 | $q_h$ |

**Coeficientes de presión para cubiertas, $C_p$, para usar con $q_h$**

Viento normal a la cumbrera, para $\theta \ge 10°$. Barlovento, según el ángulo $\theta$ en grados:

| $h/L$ | 10 | 15 | 20 | 25 | 30 | 35 | 45 | ≥ 60 ^# |
|---|---|---|---|---|---|---|---|---|
| ≤ 0,25 | -0,7<br>-0,18 | -0,5<br>0,0\* | -0,3<br>0,2 | -0,2<br>0,3 | -0,2<br>0,3 | 0,0\*<br>0,4 | 0,4 | 0,01 θ |
| 0,5 | -0,9<br>-0,18 | -0,7<br>-0,18 | -0,4<br>0,0\* | -0,3<br>0,2 | -0,2<br>0,2 | -0,2<br>0,3 | 0,0\*<br>0,4 | 0,01 θ |
| ≥ 1,0 | -1,3\*\*<br>-0,18 | -1,0<br>-0,18 | -0,7<br>-0,18 | -0,5<br>0,0\* | -0,3<br>0,2 | -0,2<br>0,2 | 0,0\*<br>0,3 | 0,01 θ |

Viento normal a la cumbrera, para $\theta \ge 10°$. Sotavento, según el ángulo $\theta$ en grados:

| $h/L$ | 10 | 15 | ≥ 20 |
|---|---|---|---|
| ≤ 0,25 | -0,3 | -0,5 | -0,6 |
| 0,5 | -0,5 | -0,5 | -0,6 |
| ≥ 1,0 | -0,7 | -0,6 | -0,6 |

Viento normal a la cumbrera para $\theta < 10°$, y paralelo a la cumbrera para todo $\theta$:

| $h/L$ | Distancia horizontal desde el borde a barlovento | $C_p$ |
|---|---|---|
| ≤ 0,5 | 0 a $h/2$ | -0,9 ; -0,18 |
| ≤ 0,5 | $h/2$ a $h$ | -0,9 ; -0,18 |
| ≤ 0,5 | $h$ a $2h$ | -0,5 ; -0,18 |
| ≤ 0,5 | > $2h$ | -0,3 ; -0,18 |
| ≥ 1,0 | 0 a $h/2$ | -1,3\*\* ; -0,18 |
| ≥ 1,0 | > $h/2$ | -0,7 ; -0,18 |

\* Se da el valor para fines de interpolación.

\*\* El valor puede reducirse linealmente con el área sobre la cual es aplicable como sigue:

| Área (m²) | Factor de reducción |
|---|---|
| ≤ 10 | 1,0 |
| 25 | 0,9 |
| ≥ 100 | 0,8 |

^# Para cubiertas con pendiente mayor que 80° se debe usar $C_p = 0{,}8$.

Notas:

1. Los signos más y menos significan presiones que actúan acercándose a la superficie o alejándose de ella, respectivamente.
2. Se permite la interpolación lineal para valores de $L/B$, $h/L$ y $\theta$ distintos a los indicados. La interpolación sólo se llevará a cabo entre valores del mismo signo. Donde no se dan valores del mismo signo, se toma 0,0 a los fines de la interpolación.
3. Donde se listan dos valores de $C_p$ se quiere indicar que la pendiente de la cubierta a barlovento está sujeta a presiones positivas o negativas y la estructura de la cubierta se debe calcular para ambas condiciones. La interpolación para relaciones intermedias de $h/L$ en este caso se puede llevar a cabo solamente entre valores de $C_p$ del mismo signo.
4. Para cubiertas con una sola pendiente, la superficie completa de la misma es superficie a barlovento o a sotavento.
5. Referirse a la Figura 2.4-2 para cúpulas y Figura 2.4-3 para cubiertas abovedadas.
6. Para cubiertas en mansarda, la superficie superior horizontal y la superficie inclinada a sotavento se consideran en la tabla como superficies a sotavento.
7. El corte horizontal total, no debe ser menor que el determinado despreciando las fuerzas de viento sobres [sic] las superficies del techo, excepto para SPRFVs en el techo consistentes en entramados resistentes a momento.

**Figura 2.4-2. Coeficientes de presión externa, $C_p$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios cerrados, parcialmente abiertos, parcialmente cerrados con cubiertas en forma de cúpula de planta circular. Para todo $h$. Cúpulas**

![](../figuras/fig-2.4-2.jpg)

*Descripción de la figura:* elevación y planta de una cúpula de diámetro $D$ y flecha $f$ sobre una base de altura $h_D$. El punto A está en el arranque a barlovento, B en la clave (y en todo el arco B-B-B perpendicular al viento) y C en el arranque a sotavento. El gráfico da $C_p$ en A, B y C en función de la relación flecha/diámetro $f/D$ (de 0,05 a 0,5). Las curvas son poligonales; entre los puntos de la tabla siguiente varían linealmente.

**Valores de $C_p$ leídos del gráfico (aproximados)**

| Punto | $h_D/D$ | Vértices de la poligonal: $f/D$ → $C_p$ |
|---|---|---|
| A | 0 | 0,05 → +0,15 ; 0,5 → +0,8 |
| A | 0,25 | 0,05 → -1,4 ; 0,5 → +0,8 |
| A | ≥ 1,0 | 0,05 → -1,4 ; 0,10 → -1,7 ; 0,33 → -1,4 ; 0,5 → +0,8 |
| B | 0 | 0,05 → -0,25 ; 0,5 → -1,2 |
| B | ≥ 0,5 | 0,05 → -0,5 ; 0,10 → -0,8 ; 0,25 → -1,2 ; 0,5 → -1,5 |
| C | 0 | 0,0 constante |
| C | ≥ 0,5 | -0,5 constante |

Notación:

- $f$ = flecha de la cúpula, en m.
- $h_D$ = altura a la base del domo, en m.
- $D$ = diámetro, en m.
- $\theta$ = ángulo del plano del techo respecto de la horizontal, en grados.

Notas:

1. Se considerarán dos casos de carga:<br>Caso A: Los valores de $C_p$ entre A y B y entre B y C se determinarán mediante interpolación lineal a lo largo de arcos en la cúpula paralelos a la dirección del viento;<br>Caso B: $C_p$ será el valor constante de A para $\theta \le 25°$, y se determinará mediante interpolación lineal de 25° a B y de B a C.
2. Los valores de $C_p$ se debe [sic] usar con $q_{(h_D+f)}$ donde $h_D + f$ es la altura en la parte superior del domo.
3. Los signos más y menos significan presiones que actúan acercándose a la superficie o alejándose de ella, respectivamente.
4. $C_p$ es constante en la superficie del domo para arcos de círculos perpendiculares a la dirección del viento; por ejemplo, el arco que pasa por B-B-B y todos los arcos paralelos a B-B-B.
5. Para valores de $h_D/D$ entre los enumerados en las curvas del gráfico, se permitirá la interpolación lineal.
6. $\theta = 0°$ en la línea de arranque, $\theta = 90°$ en el punto superior del centro del domo. $f$ se mide a partir de la línea de arranque hasta la clave.
7. El corte horizontal total no debe ser menor que el determinado despreciando las fuerzas del viento en la superficie del techo.
8. Para valores de $f/D$ menores que 0,05 use la Figura 2.4-1.

**Figura 2.4-3. Coeficientes de presión externa, $C_p$. Sistema principal resistente a la fuerza del viento. Edificios cerrados, parcialmente cerrados o parcialmente abiertos. Para todo $h$. Cubiertas abovedadas**

![](../figuras/fig-2.4-3.jpg)

*Descripción de la figura:* zonas de una cubierta abovedada. Para viento normal a la cumbrera (elevación), la bóveda se divide en tres tercios: Zona I, tercio a barlovento; Zona II, tercio central; Zona III, tercio a sotavento (en la leyenda del original figura como «Zona II: Tercio a sotavento» [sic]; el dibujo la rotula III). Para viento paralelo a la cumbrera (planta de ancho $B$), medidas desde el borde a barlovento: Zona 1, de 0 a $B/10$; Zona 2, de $B/10$ a $B/2$; Zona 3, más allá de $B/2$.

**Coeficientes de presión externa, $C_p$. Viento normal a la cumbrera**

| $r$ | Zona | $C_p$ (-) | $C_p$ (+) |
|---|---|---|---|
| < 0,1 | I | -1,2 | Ver nota 2 |
| 0,1 a 0,3 | I | -1,65 + 4,5 $r$ | Ver nota 2 |
| > 0,3 | I | -0,3 | Ver nota 2 |
| Para todo $r$ | II | -0,75 | — |
| Para todo $r$ | III | -0,5 | — |

**Coeficientes de presión externa, $C_p$. Viento paralelo a la cumbrera**

| $r$ | Zona | $C_p$ |
|---|---|---|
| ≤ 0,1 | 1 | -1,35 |
| ≤ 0,1 | 2 | -0,8 |
| ≤ 0,1 | 3 | -0,4 |
| 0,1 a 0,3 | 1 | -1,1 |
| 0,1 a 0,3 | 2 | -0,8 |
| 0,1 a 0,3 | 3 | -0,4 |
| 0,3 a 0,5 | 1 | -1,1 |
| 0,3 a 0,5 | 2 | -1,0 |
| 0,3 a 0,5 | 3 | -0,5 |

Notación: $r$ = relación flecha/luz.

Notas:

1. Los signos más y menos significan presiones que actúan acercándose o alejándose de las superficies, respectivamente.
2. Considerar $C_p = 0{,}105 + 1{,}39\,r$ sobre la mitad a barlovento de la Zona I.
3. Sobre las zonas II, III y la mitad de la zona I más cercana a la cumbrera, sólo actuarán presiones negativas. En la mitad de la zona I más cercana al alero se considerarán ambas situaciones de presiones positivas y negativas.

**Figura 2.4-4. Coeficientes de presión neta, $C_N$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios abiertos. Cubiertas aisladas de vertiente única. $0{,}25 \le h/L \le 1{,}0$; $\theta \le 45°$; $\gamma = 0°, 180°$**

![](../figuras/fig-2.4-4.jpg)

*Descripción de la figura:* cubierta aislada de vertiente única, con ángulo $\theta$, longitud horizontal $L$ y altura media $h$. $C_{NW}$ actúa en la mitad a barlovento ($0{,}5L$) y $C_{NL}$ en la mitad a sotavento ($0{,}5L$). Con $\gamma = 0°$ el viento llega por el borde alto; con $\gamma = 180°$, por el borde bajo.

Notación:

- $L$ = dimensión horizontal del techo, medida en la dirección del viento a lo largo, en m.
- $h$ = altura media del techo, en m.
- $\gamma$ = dirección del viento, en grados.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

| Ángulo techo | Caso de carga | γ = 0°, sin bloqueo: $C_{NW}$ | γ = 0°, sin bloqueo: $C_{NL}$ | γ = 0°, con bloqueo: $C_{NW}$ | γ = 0°, con bloqueo: $C_{NL}$ | γ = 180°, sin bloqueo: $C_{NW}$ | γ = 180°, sin bloqueo: $C_{NL}$ | γ = 180°, con bloqueo: $C_{NW}$ | γ = 180°, con bloqueo: $C_{NL}$ |
|---|---|---|---|---|---|---|---|---|---|
| 0° | A | 1,2 | 0,3 | -0,5 | -1,2 | 1,2 | 0,3 | -0,5 | -1,2 |
| 0° | B | -1,1 | -0,1 | -1,1 | -0,6 | -1,1 | -0,1 | -1,1 | -0,6 |
| 7,5° | A | -0,6 | -1 | -1 | -1,5 | 0,9 | 1,5 | -0,2 | -1,2 |
| 7,5° | B | -1,4 | 0 | -1,7 | -0,8 | 1,6 | 0,3 | 0,8 | -0,3 |
| 15° | A | -0,9 | -1,3 | -1,1 | -1,5 | 1,3 | 1,6 | 0,4 | -1,1 |
| 15° | B | -1,9 | 0 | -2,1 | -0,6 | 1,8 | 0,6 | 1,2 | -0,3 |
| 22,5° | A | -1,5 | -1,6 | -1,5 | -1,7 | 1,7 | 1,8 | 0,5 | -1 |
| 22,5° | B | -2,4 | -0,3 | -2,3 | -0,9 | 2,2 | 0,7 | 1,3 | 0 |
| 30° | A | -1,8 | -1,8 | -1,5 | -1,8 | 2,1 | 2,1 | 0,6 | -1 |
| 30° | B | -2,5 | -0,5 | -2,3 | -1,1 | 2,6 | 1 | 1,6 | 0,1 |
| 37,5° | A | -1,8 | -1,8 | -1,5 | -1,8 | 2,1 | 2,2 | 0,7 | -0,9 |
| 37,5° | B | -2,4 | -0,6 | -2,2 | -1,1 | 2,7 | 1,1 | 1,9 | 0,3 |
| 45° | A | -1,6 | -1,8 | -1,3 | -1,8 | 2,2 | 2,5 | 0,8 | -0,9 |
| 45° | B | -2,3 | -0,7 | -1,9 | -1,2 | 2,6 | 1,4 | 2,1 | 0,4 |

Notas:

1. $C_{NW}$ y $C_{NL}$ denotan presiones netas (contribuciones de las superficies superior e inferior) para las mitades de barlovento (*windward*) y sotavento (*leeward*) de las superficies del techo, respectivamente.
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ entre 7,5° y 45°, se permite la interpolación lineal. Para valores de $\theta$ menores a 7,5°, use coeficientes de carga para 0°.
4. Los signos más y menos significan presiones que actúan hacia y desde la superficie superior del techo, respectivamente.
5. Se aplicarán todos los casos de carga mostrados para cada ángulo de techo.

**Figura 2.4-5. Coeficientes de presión neta, $C_N$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios abiertos. Cubiertas aisladas a dos aguas. $0{,}25 \le h/L \le 1{,}0$; $\theta \le 45°$; $\gamma = 0°, 180°$**

![](../figuras/fig-2.4-5.jpg)

*Descripción de la figura:* cubierta aislada a dos aguas, con ángulo $\theta$ en ambas pendientes, longitud horizontal total $L$ y altura media $h$. Viento normal a la cumbrera ($\gamma = 0°$): $C_{NW}$ actúa en la pendiente a barlovento y $C_{NL}$ en la pendiente a sotavento.

Notación:

- $L$ = dimensión horizontal del techo, medida en la dirección del viento a lo largo, en m.
- $h$ = altura media del techo, en m.
- $\gamma$ = dirección del viento, en grados.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

Dirección del viento $\gamma = 0°, 180°$:

| Ángulo del techo | Caso de carga | Sin bloqueo: $C_{NW}$ | Sin bloqueo: $C_{NL}$ | Con bloqueo: $C_{NW}$ | Con bloqueo: $C_{NL}$ |
|---|---|---|---|---|---|
| 7,5° | A | 1,1 | -0,3 | -1,6 | -1 |
| 7,5° | B | 0,2 | -1,2 | -0,9 | -1,7 |
| 15° | A | 1,1 | -0,4 | -1,2 | -1 |
| 15° | B | 0,1 | -1,1 | -0,6 | -1,6 |
| 22,5° | A | 1,1 | 0,1 | -1,2 | -1,2 |
| 22,5° | B | -0,1 | -0,8 | -0,8 | -1,7 |
| 30° | A | 1,3 | 0,3 | -0,7 | -0,7 |
| 30° | B | -0,1 | -0,9 | -0,2 | -1,1 |
| 37,5° | A | 1,3 | 0,6 | -0,6 | -0,6 |
| 37,5° | B | -0,2 | -0,6 | -0,3 | -0,9 |
| 45° | A | 1,1 | 0,9 | -0,5 | -0,5 |
| 45° | B | -0,3 | -0,5 | -0,3 | -0,7 |

Notas:

1. $C_{NW}$ y $C_{NL}$ denotan presiones netas (contribuciones de las superficies superior e inferior) para las mitades de barlovento (*windward*) y sotavento (*leeward*) de las superficies del techo, respectivamente.
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ entre 7,5° y 45°, se permite la interpolación lineal. Para valores de $\theta$ menores a 7,5°, use coeficientes de carga para techos aislados de vertiente única.
4. Los signos más y menos significan presiones que actúan hacia y desde la superficie superior del techo, respectivamente.
5. Se aplicarán todos los casos de carga mostrados para cada ángulo de techo.

**Figura 2.4-6. Coeficientes de presión neta, $C_N$. Sistema principal resistente a la fuerza del viento. Edificios abiertos. Cubiertas aisladas a dos aguas con diedro negativo. $0{,}25 \le h/L \le 1{,}0$; $\theta \le 45°$; $\gamma = 0°, 180°$**

![](../figuras/fig-2.4-6.jpg)

*Descripción de la figura:* cubierta aislada con diedro negativo (en V), con ángulo $\theta$ en ambas pendientes, longitud horizontal total $L$ y altura media $h$. Viento normal a la limahoya ($\gamma = 0°$): $C_{NW}$ actúa en la pendiente a barlovento y $C_{NL}$ en la pendiente a sotavento.

Notación:

- $L$ = dimensión horizontal del techo, medida en la dirección del viento a lo largo, en m.
- $h$ = altura media del techo, en m.
- $\gamma$ = dirección del viento, en grados.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.

Dirección del viento $\gamma = 0°, 180°$:

| Ángulo del techo | Caso de carga | Sin bloqueo: $C_{NW}$ | Sin bloqueo: $C_{NL}$ | Con bloqueo: $C_{NW}$ | Con bloqueo: $C_{NL}$ |
|---|---|---|---|---|---|
| 7,5° | A | -1,1 | 0,3 | -1,6 | -0,5 |
| 7,5° | B | -0,2 | 1,2 | -0,9 | -0,8 |
| 15° | A | -1,1 | 0,4 | -1,2 | -0,5 |
| 15° | B | 0,1 | 1,1 | -0,6 | -0,8 |
| 22,5° | A | -1,1 | -0,1 | -1,2 | -0,6 |
| 22,5° | B | -0,1 | 0,8 | -0,8 | -0,8 |
| 30° | A | -1,3 | -0,3 | -1,4 | -0,4 |
| 30° | B | -0,1 | 0,9 | -0,2 | -0,5 |
| 37,5° | A | -1,3 | -0,6 | -1,4 | -0,3 |
| 37,5° | B | 0,2 | 0,6 | -0,3 | -0,4 |
| 45° | A | -1,1 | -0,9 | -1,2 | -0,3 |
| 45° | B | 0,3 | 0,5 | -0,3 | -0,4 |

Notas:

1. $C_{NW}$ y $C_{NL}$ denotan presiones netas (contribuciones de las superficies superior e inferior) para las mitades de barlovento (*windward*) y sotavento (*leeward*) de las superficies del techo, respectivamente.
2. La situación sin bloqueo representa un flujo de viento relativamente sin obstrucciones debajo del techo, con un bloqueo menor o igual al 50 %. La situación con bloqueo denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Para valores de $\theta$ entre 7,5° y 45°, se permite la interpolación lineal. Para valores de $\theta$ menores a 7,5°, use coeficientes de carga para techos aislados de vertiente única.
4. Los signos más y menos significan presiones que actúan hacia y desde la superficie superior del techo, respectivamente.
5. Se aplicarán todos los casos de carga mostrados para cada ángulo de techo.

**Figura 2.4-7. Coeficientes de presión neta, $C_N$. Sistema principal resistente a la fuerza del viento – Parte 1. Edificios abiertos. Cubiertas aisladas. $0{,}25 \le h/L \le 1{,}0$; $\theta \le 45°$; $\gamma = 90°, 270°$**

![](../figuras/fig-2.4-7.jpg)

*Descripción de la figura:* tres cubiertas aisladas en perspectiva (vertiente única, dos aguas y diedro negativo), de ancho $L$, altura media $h$ y ángulo $\theta$, con el viento paralelo a la generatriz ($\gamma = 90°$). La distancia $x$ se mide desde el borde de barlovento en la dirección del viento.

Notación:

- $h$ = altura media del techo, en m.
- $\gamma$ = dirección del viento, en grados.
- $\theta$ = ángulo del plano del techo desde la horizontal, en grados.
- $x$ = distancia desde el borde de barlovento, en m.

| Distancia horizontal desde el borde de barlovento | Ángulo del techo | Caso de carga | Sin bloqueo: $C_N$ | Con bloqueo: $C_N$ |
|---|---|---|---|---|
| $x \le h$ | Todas las formas, $\theta \le 45°$ | A | -0,8 | -1,2 |
| $x \le h$ | Todas las formas, $\theta \le 45°$ | B | 0,8 | 0,5 |
| $h < x \le 2h$ | Todas las formas, $\theta \le 45°$ | A | -0,6 | -0,9 |
| $h < x \le 2h$ | Todas las formas, $\theta \le 45°$ | B | 0,5 | 0,5 |
| $x > 2h$ | Todas las formas, $\theta \le 45°$ | A | -0,3 | -0,6 |
| $x > 2h$ | Todas las formas, $\theta \le 45°$ | B | 0,3 | 0,3 |

*Nota de transcripción:* en el original, «Todas las formas» está en el renglón del caso A y «θ ≤ 45°» en el del caso B, separados por una línea; se leen como una sola condición válida para ambos casos.

Notas:

1. $C_N$ denota presiones netas (contribuciones de las superficies superior e inferior).
2. El flujo de viento claro denota un flujo de viento relativamente sin obstrucciones con un bloqueo menor o igual al 50 %. El flujo de viento obstruido denota objetos debajo del techo que inhiben el flujo de viento (> 50 % de bloqueo).
3. Los signos más y menos significan presiones que actúan hacia y desde la superficie superior del techo, respectivamente.
4. Se investigarán todos los casos de carga mostrados para cada ángulo de techo.
5. Para techos de vertiente única con $\theta < 5°$, los valores de $C_N$ que se muestran se aplican también para los casos donde $\gamma = 0°$ y $0{,}05 \le h/L \le 0{,}25$. Para otros valores de $h/L$ se aplica la Figura 2.4-4.

> **Figura C 2.4.7-1. Excepción para cargas torsionales de viento**
>
> ![](../figuras/fig-C2.4.7-1.jpg)
>
> *Descripción de la figura:* planta rectangular de $B \times L$ con tres tabiques paralelos al eje principal 1 (rigideces $k_{11}$, $k_{12}$, $k_{13}$, a distancias $d_{11}$, $d_{12}$, $d_{13}$ del centro de rigidez) y tres paralelos al eje principal 2 ($k_{21}$, $k_{22}$, $k_{23}$, a distancias $d_{21}$, $d_{22}$, $d_{23}$). Las excentricidades entre el centro de rigidez (c.r.) y el centro de presión (c.p.) son $e_1$ y $e_2$. La carga $W$ pasa por c.p. y la carga $0{,}75W$ está desplazada $0{,}15B$.
>
> Notación:
>
> - $B$ = dimensión en planta horizontal del edificio normal al viento
> - $L$ = dimensión en planta horizontal del edificio paralela al viento
> - c.r. = centro de rigidez
> - c.p. = centro de presión del viento
> - $k_{1i}$ = rigidez del tabique $i$ paralelo al eje principal 1
> - $k_{2j}$ = rigidez del tabique $j$ paralelo al eje principal 2
> - $d_{1i}$ = distancia del tabique $i$ a c.r. perpendicular al eje principal 1
> - $d_{2j}$ = distancia del tabique $j$ a c.r. perpendicular al eje principal 2
> - $e_1$ = distancia desde c.p. a c.r. perpendicular al eje principal 1
> - $e_2$ = distancia desde c.p. a c.r. perpendicular al eje principal 2
> - $J$ = momento polar de inercia de todos los tabiques SPRFV en el edificio
> - $W$ = carga de viento según lo exige la norma
> - $V_{1i}$ = fuerza del viento en el tabique $i$ paralelo al eje principal 1
> - $V_{2j}$ = fuerza del viento en el tabique $j$ paralelo al eje principal 2
> - $x_0$, $y_0$ = coordenadas para el c.r. desde el origen de cualquier eje conveniente $x$, $y$
>
> Ecuaciones:
>
> $$ y_0 = \frac{\sum_{i=1}^{n} y_{1i}\,k_{1i}}{\sum_{i=1}^{n} k_{1i}} \qquad x_0 = \frac{\sum_{i=1}^{n} x_{1i}\,k_{1i}}{\sum_{i=1}^{n} k_{1i}} $$
>
> $$ J = \sum_{i=1}^{n} k_{1i}\,d_{1i}^2 + \sum_{j=1}^{m} k_{2j}\,d_{2j}^2 $$
>
> $$ V_{1i} = \frac{(0{,}75W)\,k_{1i}}{\sum_{i=1}^{n} k_{1i}} + \frac{(0{,}75W)(e_1 + 0{,}15B)\,k_{1i}\,d_{1i}}{J} $$
>
> $$ V_{2j} = \frac{(0{,}75W)\,k_{2j}}{\sum_{j=1}^{m} k_{2j}} + \frac{(0{,}75W)(e_2 + 0{,}15B)\,k_{2j}\,d_{2j}}{J} $$
>
> *Nota de transcripción:* en la expresión de $x_0$ el original usa $x_{1i}$ y $k_{1i}$, con los mismos subíndices que en $y_0$ [sic]. En las expresiones de $V_{1i}$ y $V_{2j}$ se transcriben los subíndices tal como figuran.

**Figura 2.4-8. Casos de carga de viento de diseño. Sistema principal resistente a la fuerza del viento – Parte 1. Para todo $h$**

![](../figuras/fig-2.4-8.jpg)

*Descripción de la figura:* plantas del edificio con las presiones de diseño de cada caso.

| Caso | Presiones a barlovento | Presiones a sotavento | Momento torsor | Excentricidad |
|---|---|---|---|---|
| 1, eje x | $P_{WX}$ | $P_{LX}$ | — | — |
| 1, eje y | $P_{WY}$ | $P_{LY}$ | — | — |
| 2, eje x | $0{,}75P_{WX}$ | $0{,}75P_{LX}$ | $M_T = 0{,}75(P_{WX} + P_{LX})\,B_X e_X$ | $e_X = \pm 0{,}15 B_X$ |
| 2, eje y | $0{,}75P_{WY}$ | $0{,}75P_{LY}$ | $M_T = 0{,}75(P_{WY} + P_{LY})\,B_Y e_Y$ | $e_Y = \pm 0{,}15 B_Y$ |
| 3, ambos ejes a la vez | $0{,}75P_{WX}$ y $0{,}75P_{WY}$ | $0{,}75P_{LX}$ y $0{,}75P_{LY}$ | — | — |
| 4, ambos ejes a la vez | $0{,}563P_{WX}$ y $0{,}563P_{WY}$ | $0{,}563P_{LX}$ y $0{,}563P_{LY}$ | $M_T = 0{,}563(P_{WX} + P_{LX})\,B_X e_X + 0{,}563(P_{WY} + P_{LY})\,B_Y e_Y$ | $e_X = \pm 0{,}15 B_X$ ; $e_Y = \pm 0{,}15 B_Y$ |

Notación:

- $P_{WX}$, $P_{WY}$ = Presión de diseño de la cara de barlovento que actúa en el eje principal x e y, respectivamente.
- $P_{LX}$, $P_{LY}$ = Presión de diseño de la cara de sotavento que actúa en el eje principal x e y, respectivamente.
- $B_X$, $B_Y$ = Dimensiones horizontales del edificio en dirección normal al viento en las direcciones principales x e y respectivamente.
- $e_X$, $e_Y$ = Excentricidad para los ejes principales x e y de la estructura, respectivamente. La expresión que se muestra en la figura corresponde a edificios rígidos. Para edificios flexibles ver el artículo 2.4.6. Ver también nota 4.
- $M_T$ = Momento de torsión por unidad de altura que actúa sobre un eje vertical del edificio.

**Caso 1:** Presión de diseño total sobre el área de pared proyectada perpendicular a cada eje principal de la estructura, considerada separadamente a lo largo de cada eje principal. Presión de diseño total sobre paredes laterales y áreas de cubierta para viento paralelo a cada eje principal como se especifica en las Figuras 2.4-1 a 2.4-7. Todas las presiones actúan simultáneamente para cada dirección de viento principal.

**Caso 2:** Tres cuartos de la presión de viento de diseño sobre el área de pared proyectada perpendicular a cada eje principal de la estructura en conjunto con un momento torsor, considerado separadamente para cada eje principal. Las presiones sobre cubierta son el 75 % del caso 1. Todas las presiones y la torsión actúan simultáneamente para cada dirección de viento principal.

**Caso 3:** Presión del viento definida como en el Caso 1, pero con una reducción del 25 %. Para presión en la cubierta ver la nota 2. Todas las presiones actúan simultáneamente para cada dirección de viento principal.

**Caso 4:** Presión del viento y momento torsor definidos como en el Caso 2, pero con una reducción del 25 %. Para presión en la cubierta ver la nota 2. Todas las presiones y la torsión actúan simultáneamente para cada dirección de viento principal.

**Figura 2.4-8 (cont.). Casos de carga de viento de diseño. Sistema principal resistente a la fuerza del viento – Parte 1. Para todo $h$**

Notas:

1. Los diagramas muestran la vista en planta del edificio.
2. Por razones de claridad no se muestran las presiones sobre la cubierta. Para los casos 3 y 4 la presión resultante sobre cualquier área de la cubierta definidas [sic] por las dos direcciones de viento principales de los casos 1 y 2 deberán ser el 100 % del mayor valor de las presiones de cubierta definidos para casos 1 y 2 respectivamente.
3. Por razones de claridad no se muestran las presiones sobre las paredes laterales para los casos 1 y 2 y no se necesita considerarlas en pisos con diafragmas rígidos continuos con las paredes.
4. Se aplicará $M_T$ sobre diafragmas rígidos. Se permitirá aplicar $M_T$ sobre pisos con diafragmas flexibles o semirrígidos o sin diafragmas usando un bloque de presión distribuida sobre todas las paredes que reciben presión de viento normal, aplicado [sic] la proporción especificada para cada pared en la Figura 2.4-1, o usando otro método racional.
