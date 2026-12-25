# Capítulo E. Proyecto de miembros comprimidos

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 95–124; del PDF de Comentarios: 97–106.*

Las especificaciones de este Capítulo son aplicables al proyecto de miembros prismáticos sometidos a compresión uniforme por fuerzas que actúan según el eje que pasa por los centros de gravedad de las secciones transversales. (Compresión axil).

Su contenido está organizado de la siguiente manera:

- E.1. Especificaciones generales. Resistencia de diseño a compresión axil

- E.2. Longitud efectiva y limitación de esbelteces

- E.3. Resistencia nominal a compresión por pandeo flexional de miembros sin elementos esbeltos

- E.4. Resistencia nominal a compresión por pandeo torsional y flexo-torsional

- E.5. Resistencia nominal a compresión de ángulos simples

- E.6. Barras armadas

- E.7. Resistencia nominal a compresión de miembros con elementos esbeltos.

• Para miembros simples y barras armadas de los Grupos I, II y III, sometidas a combinación de compresión axil y flexión ver las Secciones H.1. y H.2..

• Para barras armadas de los Grupos IV y V sometidas a combinación de compresión axil y flexión ver la Sección H.5.

• Para miembros sometidos a combinación de compresión axil y torsión ver la Sección H.3.

• Para la resistencia de diseño a compresión de elementos auxiliares de unión ver la Sección J.4.4.

• Para miembros comprimidos con almas de altura variable ver la Recomendación CIRSOC 301-1.

• Para la resistencia de diseño a compresión de barras de sección circular maciza ver el Reglamento CIRSOC 308-2007.

## E.1. Especificaciones generales

La resistencia de diseño a compresión de miembros axilmente comprimidos, P_d (kN) (excepto barras de sección circular maciza) se determinará por medio de la siguiente expresión:

$$ P_d = \phi_c\,P_n $$

siendo:

φ_c = 0,85

P_n la resistencia nominal a compresión, en kN.

La resistencia nominal a compresión P_n será el menor valor obtenido para los estados límite de pandeo flexional, pandeo torsional y pandeo flexotorsional según corresponda.

Las resistencias nominales P_n están dadas en las Secciones E.3, E.4, E.5, E.6 y E.7.

Los valores especificados para el factor de resistencia φ_c y para las tensiones críticas dadas en este Capítulo solo son válidos para las siguientes tolerancias de falta de rectitud y alabeo de las barras:

• Para secciones simples o secciones armadas de los Grupos I, II y III: L/1000

• Para secciones armadas de Grupos IV y V: L/500

siendo:

L la distancia entre puntos lateralmente arriostrados medida según el eje del miembro.

> **Comentario C E.1.** Especificaciones generales. En este Reglamento se mantiene el factor de resistencia adoptado por el Reglamento CIRSOC 301-2005 φ_c= 0,85. Las razones indicadas en la Especificación base AISC 2010 para llevar el factor de resistencia para miembros comprimidos axilmente a 0,90 no son aplicables a nuestro medio.
>
> Es importante destacar que los valores dados en este Capítulo para el factor de resistencia y las tensiones críticas son válidos para las deformaciones iniciales de rectitud y alabeo de los miembros, supuestas para el desarrollo de las expresiones de pandeo. Las deformaciones mayores disminuyen las resistencias de diseño.
>
> Es muy importante que esto sea indicado en la documentación de proyecto a fin de su verificación por parte de la Dirección Técnica de Obra y los responsables de la ejecución de la estructura. Es de hacer notar que esas deformaciones iniciales supuestas son menores que las tolerancias admitidas por las normas IRAM e IRAM-IAS.

## E.2. Factor de longitud efectiva y limitación de esbelteces

El factor de longitud efectiva k utilizado para determinar la esbeltez (kL/r) de los miembros comprimidos será determinado con las especificaciones del Capítulo C o del Apéndice 7, según corresponda.

siendo:

k el factor de longitud efectiva.

L la longitud lateralmente no arriostrada del miembro, en cm.

r el radio de giro de la sección bruta del miembro relativo al eje de pandeo considerado, en cm.

La esbeltez (kL/ r) de miembros comprimidos será menor o igual que 200.

En presencia de acciones dinámicas, excepto viento, el límite anterior se reducirá a 150.

En aquellos miembros cuya dimensión es determinada por una fuerza de tracción, pero que bajo otras combinaciones de cargas están solicitados por alguna fuerza de compresión, no es necesario cumplir la limitación de esbeltez establecida para miembros comprimidos.

> **Comentario C E.2.** Factor de longitud efectiva y limitación de esbelteces. El factor de longitud efectiva para cada miembro será determinado en función del método de análisis estructural usado para determinar la resistencia requerida a compresión axil según lo especificado en el Capítulo C o en el Apéndice 7, según corresponda.
>
> Los límites de esbeltez incluidos en esta Sección están basados en el juicio y experiencia profesional y en consideraciones prácticas de economía, facilidad de utilización y precauciones necesarias para minimizar daños inadvertidos durante la fabricación, transporte y montaje.
>
> El efecto de la no linealidad en la resistencia de barras comprimidas, dentro de tolerancias especificadas, está considerado en las expresiones de resistencia. Barras comprimidas con esbelteces mayores que 200 tienen resistencias de diseño muy bajas que hacen antieconómica su utilización y pueden resultar con deformaciones iniciales, generadas por su transporte y montaje, mayores que las especificadas, lo que vuelve inseguras a las expresiones de resistencia.
>
> Frente a acciones dinámicas que no sean de viento, los problemas citados adquieren mayor importancia, lo que justifica la limitación de esbelteces más restrictiva que ha sido adoptada.

## E.3. Resistencia nominal a compresión por pandeo flexional de miembros sin elementos esbeltos

Las especificaciones de esta Sección son aplicables a miembros sometidos a compresión axil uniforme con secciones sin elementos esbeltos, según se define en la Sección B.4.1.

La resistencia nominal (P_n) por pandeo flexional de miembros axilmente comprimidos (excepto barras de sección circular maciza) respecto de un eje, se determinará por:

$$ P_n = F_{cr}\,A_g\,(10^{-1}) \tag{E.3.1} $$

siendo:

P_n la resistencia nominal, en kN.

F_{cr} la tensión crítica de pandeo, en MPa.

A_g el área bruta de la sección del miembro, en cm^2.

La tensión crítica F_{cr} (MPa) será determinada de la siguiente manera:

(a) Para λ_c ≤ 1,5:

$$ F_{cr} = \left(0{,}658^{\lambda_c^2}\right) F_y \tag{E.3.2} $$

equivalentemente:

Para $\left(\dfrac{kL}{r}\right) \le 4{,}71\sqrt{\dfrac{E}{F_y}}$

$$ F_{cr} = \left(0{,}658^{\frac{F_y}{F_e}}\right) F_y \tag{E.3.2a} $$

(b) Para λ_c > 1,5:

$$ F_{cr} = \left[\frac{0{,}877}{\lambda_c^2}\right] \cdot F_y \tag{E.3.3} $$

equivalentemente:

Para $\left(\dfrac{kL}{r}\right) > 4{,}71\sqrt{\dfrac{E}{F_y}}$

$$ F_{cr} = 0{,}877\,F_e \tag{E.3.3a} $$

siendo:

F_y la tensión de fluencia mínima especificada, en MPa.

λ_c el factor de esbeltez adimensional.

$$ \lambda_c = \frac{1}{\pi}\,\frac{k\,L}{r}\,\sqrt{\frac{F_y}{E}} \tag{E.3.4} $$

E el módulo de elasticidad longitudinal, en MPa.

k el factor de longitud efectiva.

r el radio de giro de la sección transversal bruta relativo al eje de pandeo, en cm.

L la longitud real no arriostrada del miembro, correspondiente a la respectiva dirección de pandeo, en cm.

F_e la tensión de pandeo flexional elástico, en MPa, que será la determinada por la expresión (E.3.4a); o según lo especificado en el Apéndice 7, Sección 7.2.3(2), o de acuerdo a un análisis de pandeo elástico cuando sea aplicable.

$$ F_e = \frac{\pi^2 E}{\left(\dfrac{kL}{r}\right)^2} \tag{E.3.4a} $$

Para barras de sección circular maciza se aplicará lo especificado en la Sección 5.2. del Reglamento CIRSOC 308-2007.

> **Comentario C E.3.** Resistencia nominal a compresión por pandeo flexional de miembros sin elementos esbeltos. Las expresiones (E.3.2) y (E.3.3) representan esencialmente la curva 2P del Consejo de Investigación de Estabilidad Estructural (SSRC) basada en una curvatura inicial de L / 1.500 (Bjorhovde, 1972 y 1988; Galambos, 1988; Tide, 1985). Incluyen el efecto de las tensiones residuales.
>
> En la investigación original sobre la resistencia de columnas axilmente cargadas, basada en probabilidades, se recomendaron tres curvas de columnas. Ellas son el promedio de bandas curvas de resistencia para columnas de similar manufactura. Las bandas corresponden a distintas formas seccionales, de distinta manufactura y espesores. Por ejemplo columnas de tubos circulares sin y con costura entran en la banda de mayor resistencia [(Curva de columna 1P SSRC (Bjorhovde, 1972 y 1988; Bjorhovde y Birkemoe, 1979, Ziemian, 2010)]; columnas armadas de ala ancha realizadas con placas gruesas laminadas se incluyen en la banda de menor resistencia (Curva de columna 3P SSRC). La mayor cantidad de casos y datos se concentra en la banda intermedia (Curva de columna 2P SSRC). La decisión de la Especificación base AISC fue adoptar una sola curva (la Curva 2P) para todos los tipos de columna por razones de simplicidad operativa. Ello dio como resultado una mayor dispersión de datos y en consecuencia un mayor coeficiente de variación, lo que llevó a adoptar un factor de resistencia igual a 0,85. Este fue el criterio adoptado en el Reglamento CIRSOC 301-2005 que se mantiene en el presente Reglamento. La adopción de una única curva de pandeo por la AISC-LRFD para todos los tipos y formas de secciones, sean laminadas, soldadas, “livianas”, “pesadas”, y para cualquier dirección de pandeo, no responde ni a las consideraciones teóricas ni a los resultados de ensayos realizados en E.E.U.U. y Europa (Curvas de la SSRC, curvas del Eurocode 3, etc.) que llevarían a la adopción de más de una curva representativa de la resistencia para la distintas situaciones. La decisión tomada parece tener su origen en la búsqueda de facilitar la transición de uso del método ASD (tensiones admisibles) al LRFD ya que el primero tiene también una única curva.
>
> La mayor incidencia de las tensiones residuales en los perfiles "pesados" (espesores mayores de 40 mm) por su distribución más desfavorable (Curva 3P, SSRC, Bjorhovde, 1982; Eurocode 3, Parte 1, 1992) lleva a una menor confiabilidad para dichos perfiles cuando se utiliza la curva adoptada por la AISC-LRFD. Así los perfiles “pesados” quedarían subdimensionados. Sin embargo es en el mercado norteamericano donde se utilizan mas comúnmente dichos perfiles como columnas y no se han registrado comportamientos inaceptables. Este hecho y la posibilidad de disponer del software desarrollado para la Especificación AISC-LRFD fundamentan la adopción, en este Reglamento, de la curva única de pandeo para columnas de dicha Especificación, excepto para barras de sección circular maciza donde se adopta otra curva basada en el EUROCODE. Los fundamentos se dan en los Comentarios al Reglamento CIRSOC 308.
>
> Una discusión muy extensa y detallada sobre el tema de pandeo de columnas se puede consultar en la publicación “Pandeo en el campo real de barras de acero. Nueva norma americana AISC-LRFD de la construcción metálica y su comparación con la europea.” Ing. Omar Miño. (Mayo 1999).
>
> Las expresiones (E.3.2) y (E.3.3) se pueden expresar en función de la esbeltez λ = k.L/ r y de la tensión de pandeo flexional elástico, F_e, lo que puede resultar más familiar para algunos usuarios. Por ello se han incorporado en este Reglamento las expresiones (E.3.2a) y (E.3.3a).
>
> El límite entre pandeo flexional elástico e inelástico definido en estas expresiones por $4{,}71\sqrt{\dfrac{E}{F_y}}$ es el mismo que λ_c = 1,5 y que F_e = 0,444 F_y

## E.4. Resistencia nominal a compresión por pandeo torsional y flexo-torsional

Las especificaciones de esta Sección se aplican a:

• Miembros con sección de simetría simple o asimétrica y algunos miembros con sección de simetría doble, tales como columnas cruciformes o barras armadas de Grupos I, II y III, o en general secciones con poca rigidez torsional y/o pequeño C_w solicitadas por compresión axil uniforme.

• Todos aquellos miembros de sección abierta doblemente simétrica, cuando la longitud efectiva torsional lateralmente no arriostrada es mayor que la longitud efectiva flexional lateralmente no arriostrada.. La resistencia nominal (P_n) será determinada para el estado límite de pandeo flexotorsional o torsional según corresponda por:

$$ P_n = F_{cr}\,A_g\,(10^{-1}) \tag{E.4.1} $$

siendo:

P_n la resistencia nominal, en kN.

F_{cr} la tensión crítica de pandeo, en MPa.

A_g el área bruta de la sección del miembro, en cm^2.

La tensión crítica F_{cr} se determinará de la siguiente manera:

(a) Para secciones doble ángulo en contacto continuo o formando columnas del Grupo II y secciones Te, todas compactas o no compactas.

$$ F_{cr} = \left(\frac{F_{cry} + F_{crz}}{2H}\right)\left[1 - \sqrt{1 - \frac{4\,F_{cry}\,F_{crz}\,H}{(F_{cry} + F_{crz})^2}}\,\right] \quad (\text{MPa}) \tag{E.4.2} $$

siendo:

F_{cry} = F_{cr} que se obtiene de la expresión (E.3.2), (E.3.2a) o (E.3.3), (E.3.3a) para pandeo flexional alrededor del eje y de simetría con:

- (kL/r) = (kL/r_y) para secciones Te y doble ángulo en contacto continuo

- (kL/r) = (kL/r)_m de la Sección E.6 para secciones doble ángulo formando columnas de Grupo II.

$$ F_{crz} = \frac{G\,J}{A_g\,\bar{r}_o^{\,2}} \tag{E.4.3} $$

(b) Para todos los otros casos F_{cr} será determinada con la expresión (E.3.2a) o (E.3.3a) usando la tensión de pandeo elástico torsional o flexo-torsional F_e según corresponda, determinada de la siguiente manera:

b.1) Para secciones doblemente simétricas y de simetría puntual:

$$ F_e = \left[\frac{\pi^2\,E\,C_w}{(k_z\,L)^2} + G\,J\right]\frac{1}{I_x + I_y} \tag{E.4.4} $$

b.2) Para secciones de simple simetría donde el eje “y” es el de simetría:

$$ F_e = \frac{F_{ey} + F_{ez}}{2H}\left[1 - \sqrt{1 - \frac{4\,F_{ey}\,F_{ez}\,H}{(F_{ey} + F_{ez})^2}}\,\right] \tag{E.4.5} $$

b.3) Para secciones asimétricas, la tensión crítica elástica para pandeo flexo-torsional F_e es la menor de las raíces de la siguiente ecuación cúbica:

$$ (F_e - F_{ex})(F_e - F_{ey})(F_e - F_{ez}) - F_e^2\,(F_e - F_{ey})\left(\frac{x_0}{\bar{r}_o}\right)^2 - F_e^2\,(F_e - F_{ex})\left(\frac{y_0}{\bar{r}_o}\right)^2 = 0 \tag{E.4.6} $$

siendo:

L la longitud real del miembro no arriostrada a los efectos del pandeo torsional, en cm.

k_z el factor de longitud efectiva para pandeo torsional; k_z = 1 cuando los extremos del miembro tienen la torsión impedida y el alabeo libre.

E el módulo de elasticidad longitudinal, en MPa.

G el módulo de elasticidad transversal, en MPa.

C_w el módulo de alabeo, en cm^6.

J el módulo de torsión, en cm^4.

$$ F_{ex} = \frac{\pi^2 E}{\left(k_x L/r_x\right)^2} \tag{E.4.7} $$

$$ F_{ey} = \frac{\pi^2 E}{\left(k_y L/r_y\right)^2} \tag{E.4.8} $$

$$ F_{ez} = \left[\frac{\pi^2\,E\,C_w}{(k_z\,L)^2} + G\,J\right]\frac{1}{A_g\,\bar{r}_o^{\,2}} \tag{E.4.9} $$

$$ H = 1 - \left(\frac{x_o^2 + y_o^2}{\bar{r}_o^{\,2}}\right) \tag{E.4.10} $$

$$ \bar{r}_o^{\,2} = x_o^2 + y_o^2 + \frac{(I_x + I_y)}{A_g} \tag{E.4.11} $$

I_x, I_y los momentos de inercia respecto de los ejes principales, en cm^4.

x_o, y_o las coordenadas del centro de corte con respecto al centro de gravedad, en cm.

A_g él área bruta de la sección transversal del miembro, en cm^2.

L la longitud real no arriostrada para el correspondiente modo de pandeo y eje de pandeo, en cm.

k_x, k_y los factores de longitud efectiva para pandeo flexional según los ejes respectivos.

r_x, r_y los radios de giro respecto de los ejes principales x e y, en cm.

$\bar{r}_o$ el radio de giro polar respecto del centro de corte, en cm.

y el eje de simetría.

Observación:

Para secciones doble Te de doble simetría puede tomarse en lugar de un análisis más preciso, $C_w = \dfrac{I_y\,h_o^2}{4}$ con h_o = distancia entre centros de gravedad de las alas (cm).

Para secciones Te y doble ángulo para calcular F_{ez} pueden tomarse C_w = 0 y x_o = 0.

> **Comentario C E.4.** Resistencia nominal a compresión por pandeo torsional y flexo-torsional. Las especificaciones de esta Sección se deben aplicar a:
>
> • Miembros con sección de simetría simple o asimétrica y algunos miembros con sección de simetría doble y puntual, tales como columnas cruciformes o barras armadas de Grupos I, II y III, o en general secciones con poca rigidez torsional y/o pequeño C_w solicitadas por compresión axil uniforme.
>
> • Todos aquellos miembros de sección abierta doblemente simétrica, cuando la longitud efectiva torsional lateralmente no arriostrada es mayor que la longitud efectiva flexional lateralmente no arriostrada.
>
> Las especificaciones se deben aplicar directamente a miembros con secciones sin elementos esbeltos. Para miembros comprendidos en los arriba descriptos pero con secciones con elementos esbeltos se aplican las especificaciones de la Sección E.7 con la tensión crítica especificada en esta Sección.
>
> Las expresiones de la Sección E.4. para determinar las tensiones críticas de pandeo elástico torsional o flexotorsional se derivan de textos de estabilidad estructural [por ejemplo, Bleich (1952); Timoshenko y Gere (1961); Galambos (1968a); Chen y Atsuta (1977); Galambos y Surovek (2008); Ziemian (2010)]. Como las expresiones son aplicables para el pandeo elástico, ellas deben ser modificadas para determinar la tensión crítica F_{cr} para pandeo torsional y flexotorsonal en zona inelástica. Esto se hace con la utilización de las expresiones de la curva de columna de la Sección E.3.
>
> El pandeo torsional en secciones de doble simetría y el pandeo flexotorsional en secciones de simetría simple o asimétricas son modos de falla generalmente no considerados en el dimensionamiento de columnas de perfiles laminados en caliente. En ellos, dichos modos no gobiernan el pandeo de la barra o la carga crítica difiere muy poco de la carga crítica de pandeo flexional con respecto al eje más débil. Sin embargo, esos modos de falla pueden ser determinantes de la capacidad de la columna armada cuando ésta tiene sección doble o simplemente simétrica, conformada por placas relativamente delgadas o sección simplemente simétrica o asimétrica con ciertas condiciones de vínculo (longitud no arriostrada para torsión significativamente mayor que la longitud no arriostrada para flexión alrededor del eje débil) y cierta relación de momentos de inercia.
>
> Las expresiones para determinar la resistencia de diseño de las columnas para pandeo torsional o flexotorsional son dadas en la Sección E.4.. La AISC Design Guide Nº 9, Torsional Análisis of Structural Steel Members (Seaburg y Carter, 1997) presenta un resumen de los fundamentos y la teoría básica de la torsión en barras de acero, incluyendo ejemplos de dimensionamiento.
>
> La Tabla C-E.4.1. sirve como guía para seleccionar las fórmulas apropiadas a aplicar.
>
> Para secciones te y doble ángulo en contacto continuo, que sean compactas y no compactas (elementos con relaciones ancho-espesor menores a λ_r) se puede determinar en forma mas simple y aproximada la resistencia de diseño con la expresión (E.4.2) basada en Galambos (1991) en las que la tensión crítica para pandeo flexional respecto al eje y de simetría se determina con las expresiones de la Sección E.3..
>
> **Tabla C-E.4.1. Expresiones para determinar la resistencia de diseño de las columnas para pandeo torsional o flexotorsional**
>
> ![](../figuras/tab-C-E.4.1.jpg)
>
> | Tipos de sección, casos Sección E.4. | Expresiones aplicables en Sección E.4. |
> |---|---|
> | Doble ángulo en contacto continuo y Te - Caso (a) | E.4.2 |
> | Todas las secciones de doble simetría y Z - Caso (b.1) | E.4.4 |
> | Todas las secciones de simple simetría excepto doble ángulo en contacto continuo y Te - Caso (b.2) | E.4.5 |
> | Secciones asimétricas - Caso (b.3) | E.4.6 |
>
> *Descripción de la figura:* la tabla dibuja un ejemplo de cada sección con sus ejes: doble ángulo y Te; doble Te, cruz y Z; omega, doble Te de alas desiguales, canal y ángulo de alas iguales; ángulo de alas desiguales y doble Te asimétrica.
>
> Las expresiones (E.4.4) y (E.4.11) contienen el factor de longitud efectiva para pandeo torsional k_z. Este factor puede tomarse conservadoramente como k_z = 1,0. Si se quiere mayor precisión, cuando ambos extremos de la columna posean una unión que restringe el giro y el alabeo, como por ejemplo rodear el extremo con una sección cajón con una longitud igual o mayor que la altura del miembro, se podrá adoptar k_z = 0,5. Cuando uno de los extremos tenga restringido el alabeo y el otro lo tenga libre se podrá adoptar k_z = 0,7.
>
> En lo puntos donde se supone impedido el desplazamiento lateral o el giro de la columna se deberán colocar arriostramientos según lo especificado en el Apéndice 6.
>
> Las expresiones contenidas en esta Sección son las mismas adoptadas por el Reglamento CIRSOC 301-2005 en las Secciones E.3. y A-E.3..

## E.5. Resistencia nominal a compresión de ángulos simples

La resistencia nominal a compresión para miembros de ángulo simple P_n será determinada de la siguiente manera:

• Si el miembro está axilmente cargado (línea de carga coincide con eje de gravedad del miembro) P_n se obtendrá con las especificaciones de la Sección E.3, la Sección E.4 o la Sección E.7, la que sea aplicable, con la mayor esbeltez resultante del pandeo alrededor de los ejes geométricos y del eje principal débil (radio de giro mínimo).

• Miembros excéntricamente cargados que cumplen las condiciones definidas en las Secciones E.5(a) y E.5(b) podrán ser proyectados como miembros axilmente cargados, si se utiliza la relación de esbeltez efectiva (kL/r)_m especificada en dichas Secciones. Los miembros deberán satisfacer las siguientes condiciones:

(1) el miembro comprimido está cargado a través del mismo ala en ambos extremos. (2) las uniones extremas son por soldadura o por dos pasadores por lo menos, (3) no existen cargas transversales intermedias,

(a) para ángulos de alas iguales o de alas desiguales unidos al cordón o a la chapa de nudo por el ala más larga, que son barras individuales o barras de alma de reticulados planos, con barras de alma adyacentes unidas del mismo lado del cordón o de la chapa de nudo:

(a.1) Cuando $0 \le \dfrac{L}{r_x} \le 80$

$$ \left(\frac{kL}{r}\right)_m = 72 + 0{,}75\,\frac{L}{r_x} \tag{E.5.1} $$

(a.2) Cuando $\dfrac{L}{r_x} > 80$

$$ \left(\frac{kL}{r}\right)_m = 32 + 1{,}25\,\frac{L}{r_x} \le 200 \tag{E.5.2} $$

Para ángulos de alas desiguales, con relación de longitud de alas menor a 1,7, y que están unidos a través del ala corta se agregará $4\,[(b_l/b_s)^2 - 1]$ al $\left(\dfrac{kL}{r}\right)_m$ obtenido de las expresiones (E.5.1) o (E.5.2), pero el $\left(\dfrac{kL}{r}\right)_m$ debe ser mayor o igual a $0{,}95\left(\dfrac{L}{r_z}\right)$.

(b) para ángulos de alas iguales o de alas desiguales unidos a través del ala más larga, que son almas de secciones cajón o de reticulados espaciales, con barras de alma adyacentes unidas del mismo lado del cordón o de la chapa de nudo:

(b.1) Cuando $0 \le \dfrac{L}{r_x} \le 75$

$$ \left(\frac{kL}{r}\right)_m = 60 + 0{,}80\,\frac{L}{r_x} \tag{E.5.3} $$

(b.2) Cuando $\dfrac{L}{r_x} > 75$

$$ \left(\frac{kL}{r}\right)_m = 45 + \frac{L}{r_x} \le 200 \tag{E.5.4} $$

Para ángulos de alas desiguales, con relación de longitud de alas menor a 1,7, y que están unidos a través del ala corta, se agregará $6\,[(b_l/b_s)^2 - 1]$ al $\left(\dfrac{kL}{r}\right)_m$ obtenido por las expresiones (E.5.3) o (E.5.4), pero el $\left(\dfrac{kL}{r}\right)_m$ debe ser mayor o igual a $0{,}82\left(\dfrac{L}{r_z}\right)$.

siendo:

L la longitud del miembro igual a la distancia entre puntos de intersección de su eje con el eje del cordón, en cm.

b_l el ala larga del ángulo, en cm.

b_s el ala corta del ángulo, en cm.

r_x el radio de giro respecto del eje geométrico paralelo al ala unida, en cm.

r_z el radio de giro mínimo de la sección, en cm.

• Barras de ángulo simple con condiciones de carga excéntrica en los extremos distintas de las especificadas en E.5(a) y E.5(b), o de ángulos de alas desiguales con relación de longitud de alas mayor a 1,7, o con cargas transversales aplicadas, deberán ser dimensionados para combinación de carga axil y flexión utilizando las especificaciones del Capítulo H.

> **Comentario C E.5.** Resistencia nominal a compresión de ángulos simples. Cuando un miembro de ángulo simple esté axilmente cargado, su comportamiento será el mismo que el de otras formas seccionales por lo que su resistencia nominal a compresión se podrá obtener con las especificaciones de la Sección E.3. (pandeo flexional), E.4. (pandeo flexotorsional) o E.7. si es con elementos esbeltos. Se deberá determinar la esbeltez dominante entre los ejes geométricos o principales según las condiciones de vínculo. Generalmente el eje principal de menor inercia (radio de giro mínimo) será el que defina la resistencia nominal.
>
> Cuando una barra de ángulo simple esté unida a otra barra o a una chapa de nudo solamente por un ala, la carga se introducirá a través de ella y el miembro quedará cargado excéntricamente. En la Sección E.5. se presenta un procedimiento para proyectar el miembro como si fuera sometido a compresión axil ignorando la excentricidad. Para ello se determina la resistencia nominal con una esbeltez modificada (kL/r)_m mayor que la real. La unión del ala con el otro miembro o con la chapa de nudo debe ser soldada o si es abulonada debe tener al menos dos bulones.
>
> Las expresiones para la esbeltez modificada dadas en esta Sección suponen una significativa restricción alrededor del eje y, que es el eje geométrico perpendicular al ala unida. Esto lleva a que el ángulo tienda a pandear fundamentalmente alrededor del eje x. Por ello se toma como parámetro la esbeltez (L/r_x). La esbeltez modificada considera indirectamente la flexión que se produce en la barra debida a la excentricidad de la carga y los efectos de la restricción en los extremos generada por los cordones del reticulado.
>
> Las expresiones de la esbeltez modificada presuponen un grado de restricción al giro. Las expresiones (E.5.3) y (E.5.4) (caso b) suponen un grado mayor de restricción alrededor del eje x que las expresiones (E.5.1) y (E.5.2) (caso a). Las primeras son equivalentes a las utilizadas en la ASCE 10-97 (ASCE, 2000) para ángulos de alas iguales utilizados como miembros de almas en torres reticuladas de trasmisión de energía eléctrica.
>
> En los reticulados espaciales, los miembros de alma que se unen por una sola cara al cordón, le otorgan una restricción a la torsión en los cordones de los nudos y por ello se produce una restricción significativa al pandeo de la barra angular considerada alrededor del eje x. Para reticulados planos, la restricción al giro del cordón será menor. Las expresiones (E.5.1) y (E.5.2) también pueden ser empleadas para el proyecto de las diagonales comprimidas de ángulo simple de pórticos arriostrados dado que se puede considerar una similar restricción en sus extremos.
>
> El procedimiento de la Sección E.5. también se puede utilizar en ángulos de alas desiguales unidos por su ala corta, dado que la esbeltez equivalente es aumentada en una cantidad función de la relación entre las longitudes de las alas y con un límite inferior en función de L/r_z.
>
> Cuando miembros angulares comprimidos no cumplen las condiciones especificadas para poder utilizar los procedimientos de la Sección E.5. se debe considerar para su proyecto el momento resultante de la excentricidad con las especificaciones del Capítulo H. Para determinar P_n se considerarán las restricciones en los extremos de la barra al determinar la longitud efectiva. Con los valores de los factores de longitud efectiva para los ejes geométricos se puede usar el procedimiento presentado por Luz (1992) para determinar un radio de giro efectivo de la columna. Cuando se quieren usar valores no tan conservadores, se debe considerar también que las restricciones en los extremos reducen la excentricidad de la carga axil en las barras de ángulo simple y con ello los valores de f_{rbw} y f_{rbz} utilizados en los términos de flexión de la expresión (H.2.1).

## E.6. Barras armadas

> **Comentario C E.6.** Barras armadas. Se han mantenido la mayoría de las especificaciones del Reglamento CIRSOC 301-2005.

### E.6.1. Definición y alcance de las especificaciones

Una barra armada está formada por dos perfiles (o dos grupos de perfiles, o un perfil y chapas) longitudinales (cordones), paralelos y de sección uniforme, unidos entre ellos a intervalos regulares mediante pasadores, cordones de soldadura, celosías planas, presillas, combinación de celosías planas y presillas, o platabandas laterales perforadas continuas, a los efectos de obtener un comportamiento conjunto de aquellos frente al pandeo o la flexión alrededor del eje libre de la barra armada.

Los cordones pueden ser piezas simples o bien ser ellos mismos barras armadas en el plano perpendicular.

**Figura E.6.1. Barras armadas comprimidas.**

![](../figuras/fig-E.6.1.jpg)

*Descripción de la figura:* secciones y vistas de los cinco grupos. Grupo I: perfiles unidos en forma continua, con platabandas abulonadas, chapa soldada o ángulos en contacto con soldadura discontinua. Grupo II: (a) dos ángulos separados por forros discontinuos, abulonados o soldados; (b) dos ángulos en cruz. Grupo III: perfiles unidos por platabandas con perforaciones de acceso. Grupo IV: dos canales o cuatro ángulos unidos por celosías. Grupo V: dos canales o cuatro ángulos unidos por presillas.

Las barras armadas cubiertas por este Reglamento se clasifican en cinco grupos (Figura E.6.1).

Grupo I: Los cordones (perfiles y/o chapas planas) están en contacto continuo y unidos en forma discontinua y uniforme por pasadores o cordones de soldadura.

Grupo II: Los cordones están unidos por forros discontinuos de pequeño espesor.

Grupo III: Los cordones están unidos por platabandas laterales perforadas continuas.

Grupo IV: Los cordones están unidos por celosías planas.

Grupo V: Los cordones están unidos por presillas (placas de unión) a intervalos regulares.

Se define como eje material al que une los centros de gravedad de los dos perfiles longitudinales que forman la barra armada. Se define como eje libre el eje perpendicular al eje material que pasa por el centro de gravedad de la barra armada considerada en conjunto. Cuando los cordones son a su vez barras armadas, la pieza tendrá dos ejes libres perpendiculares entre sí. (Figura E.6.2).

**Figura E.6.2. Eje libre y Eje material.**

![](../figuras/fig-E.6.2.jpg)

*Descripción de la figura:* el eje material corta a las barras componentes y el eje libre no. Izquierda: dos ángulos separados; eje libre vertical y eje material horizontal; $h$ es la distancia entre sus centros de gravedad $G_1$ y $G_2$. Centro: dos canales enfrentados, con eje libre vertical, eje material horizontal y $h$ entre centros de gravedad. Derecha: cuatro ángulos en las esquinas; los dos ejes son libres y $h$ se mide entre centros de gravedad de los ángulos. $G$ es el centro de gravedad del conjunto.

Las especificaciones para el proyecto de barras armadas de los Grupos I, II y III se dan en la Sección E.6.2.

Las especificaciones para el proyecto de barras armadas de los Grupos IV y V se dan en la Sección E.6.3.

Cuando no se cumpla alguna de las especificaciones anteriores dadas en esta Sección, se deberá modificar adecuadamente los métodos de cálculo de las resistencias de diseño y de verificación de los cordones y elementos de enlace dados en las Secciones E.6.2. y E.6.3., considerando la influencia de la especificación no cumplimentada en la esbeltez modificada y en las solicitaciones resultantes en los cordones y elementos de enlace.

> **Comentario C E.6.1.** Definición y alcance de las especificaciones. Las barras armadas se han clasificado en cinco Grupos de acuerdo con las características de los enlaces entre los cordones longitudinales.
>
> Las expresiones para definir las resistencias nominales en barras armadas de los Grupos I, II y III y las resistencias requeridas en los cordones y en los elementos de enlace de los Grupos IV y V, solo son válidas mientras se cumplan las especificaciones dadas para cada tipo de barra armada. Si ello no ocurre, el Proyectista o Diseñador Estructural deberá modificar adecuadamente los métodos de cálculo

### E.6.2. Resistencias nominales a compresión y especificaciones particulares y constructivas de barras armadas de los Grupos I, II y III

> **Comentario C E.6.2.** Resistencias nominales a compresión y especificaciones particulares y constructivas de barras armadas de los Grupos I, II y III. La resistencia a compresión de una columna armada está influenciada por la rigidez que aportan los elementos de enlace entre las barras que la componen. La barra al pandear flexionalmente se deforma y aparecen esfuerzos cortantes que deben ser resistidos por los elementos de unión para que la columna armada funcione como una unidad. Los elementos de unión se deforman por corte y ello aumenta la deformación de la columna y disminuye su capacidad a compresión. La Sección E.6.2.1 da expresiones para obtener una esbeltez modificada que refleje la pérdida de rigidez por efecto de la deformación por corte de los enlaces, aplicables a las columnas de los Grupos I, II y III. Las mismas están basadas en el resultado de investigaciones. La expresión (E.6.1), válida para cuando los medios de unión sean bulones ajustados para trabajar a corte y aplastamiento, se basa en resultados de ensayos (Zandonini, 1985). Las expresiones (E.6.2a) y (E.6.2b), que son válidas para uniones intermedias soldadas o con bulones pretensados, se derivan de la teoría y han sido verificadas mediante ensayos (Aslani y Goel, 1991). En ambos casos, la unión extrema entre cordones deberá ser soldada o abulonada con bulones de alta resistencia en unión de deslizamiento crítico o pretensada, con el fin de garantizar la rigidez de la misma. Los enlaces y medios de unión deberán ser dimensionados para resistir las fuerzas de corte que se desarrollarán en la barra pandeada. Estas fuerzas de corte alcanzarán su máximo valor en aquel lugar donde sea máxima la curvatura de la barra pandeada. (Bleich, 1952).
>
> La separación longitudinal de los medios de unión en las barras armadas de los Grupos I, II y III, deberá ser tal que la relación de esbeltez kL/r de las barras de los cordones no supere los 3/4 de la relación de esbeltez de la barra como un conjunto. Requerimientos adicionales son especificados para el Grupo II. Sin embargo estas separaciones mínimas no garantizan que no haya una pérdida de rigidez en la barra armada con respecto a la que tendría una barra maciza de igual momento de inercia con respecto al eje de pandeo.
>
> En barras con componentes en contacto continuo, puede ser necesario un paso longitudinal entre medios de unión menor que el requerido para resistencia, a fin de garantizar un cierre adecuado de las superficies en contacto. Se fijan requerimientos específicos al respecto para barras de acero expuestas a la corrosión atmosférica. (Brockenbrough, 1983).
>
> Las especificaciones para barras armadas del Grupo III (Enlace con platabandas perforadas continuas) están basadas en extensas investigaciones experimentales. (Stang y Jaffe, 1948).
>
> Las especificaciones de esta Sección son prácticamente las mismas contenidas en la Sección E.4. del Reglamento CIRSOC 301-2005. La expresión (E.4.2) del Reglamento CIRSOC 301-2005 ha sido reemplazada por las expresiones (E.6.2a) y (E.6.2b) siguiendo lo establecido en la especificación base AISC 2010.

#### E.6.2.1. Resistencias nominales a compresión

La Resistencia nominal de barras armadas comprimidas de los Grupos I, II y III será determinada de acuerdo a lo especificado en las Secciones E.3., E.4., E.5. o E.7., según corresponda, con las siguientes modificaciones solo para el pandeo alrededor de ejes donde el modo de pandeo implique deformaciones relativas:

Si el modo de pandeo implica deformaciones relativas que producen esfuerzos de corte en los elementos que unen las barras individuales (pasadores, cordones de soldadura, o platabandas perforadas), la relación $\dfrac{kL}{r}$ será reemplazada por $\left(\dfrac{kL}{r}\right)_m$ determinada por las expresiones siguientes:

(a) Para uniones intermedias ejecutadas con bulones en uniones con ajuste sin juego:

$$ \left(\frac{kL}{r}\right)_m = \sqrt{\left(\frac{kL}{r}\right)_o^2 + \left(\frac{a}{r_i}\right)^2} \tag{E.6.1} $$

(b) Para uniones intermedias soldadas o ejecutadas con bulones en uniones pretensadas o de deslizamiento crítico:

(1) Cuando $\dfrac{a}{r_i} \le 20$

$$ \left(\frac{kL}{r}\right)_m = \left(\frac{kL}{r}\right)_o \tag{E.6.2a} $$

(2) Cuando $\dfrac{a}{r_i} > 20$

$$ \left(\frac{kL}{r}\right)_m = \sqrt{\left(\frac{kL}{r}\right)_o^2 + \left(\frac{k_i\,a}{r_i}\right)^2} \tag{E.6.2b} $$

siendo:

$\left(\dfrac{kL}{r}\right)_m$ la esbeltez modificada de la columna armada ($\lambda_m$).

$\left(\dfrac{kL}{r}\right)_o$ la esbeltez de la columna armada actuando como una unidad en la dirección de pandeo considerada.

r el radio de giro de la columna armada actuando como una unidad alrededor del eje de pandeo considerado, en cm.

$\dfrac{a}{r_i}$ la mayor esbeltez de una barra componente.

a la distancia entre: conectores consecutivos (Grupo I); ejes de forros (Grupo II); centros de agujeros consecutivos (Grupo III); en cm.

r_i el radio de giro mínimo de una barra componente.

k_i = 0,50 para ángulos espalda contra espalda en contacto continuo.

= 0,75 para canales espalda contra espalda en contacto continuo.

= 0,86 para otros casos.

#### E.6.2.2. Especificaciones particulares y constructivas

(a) Barras armadas del Grupo I (Figura E.6.3)

(1) En los extremos de las barras armadas, apoyadas en placas bases o en superficies mecanizadas, todos los elementos en contacto se unirán entre sí con bulones en unión del tipo de deslizamiento crítico o cordones de soldadura. Si la unión es abulonada, se extenderá en una distancia igual a 1,5 veces el ancho máximo de la barra armada y el paso longitudinal de los bulones será menor o igual a 4 diámetros. Si la unión es soldada, la longitud de los cordones de soldadura será mayor o igual al ancho máximo de la barra armada. Se deberán cumplir asimismo las especificaciones de la Sección J.1.4.

(2) A lo largo de la barra armada, entre las uniones extremas anteriormente indicadas, se dispondrán soldaduras discontinuas o bulones con las dimensiones y separación necesaria para transmitir las solicitaciones requeridas resultantes de un esfuerzo de corte ideal $V = 0{,}02\,\phi_c\,P_n$ Si se realizan empalmes en los cordones, ellos cumplirán las especificaciones de la Sección J.6.

(3) La distancia a entre uniones será tal que la relación de esbeltez a/r_i de cada uno de los elementos resultantes entre uniones, sea menor o igual que 3/4 de la relación de esbeltez gobernante de la barra armada. Para el cálculo de la relación de esbeltez de los elementos resultantes se usará el radio de giro mínimo r_i.

(4) Cuando los elementos en contacto sean una placa y un perfil, o dos placas, además de lo establecido en el punto anterior, la distancia a entre bulones respetará lo especificado en la Sección J.3.5. en relación a la agresividad del ambiente, al tipo de acero y a su protección.

(5) Cuando alguno de los componentes de los cordones de la barra armada sea una chapa externa, la máxima distancia entre uniones a (sobre una línea), en cm, será:

• Si los bulones o soldaduras discontinuas están en línea

$$ a \le 335\,\frac{t}{\sqrt{F_y}} \quad \text{ó} \quad a \le 30 \text{ cm} $$

• Si los bulones o soldaduras discontinuas están en tres-bolillo

$$ a \le 500\,\frac{t}{\sqrt{F_y}} \quad \text{ó} \quad a \le 45 \text{ cm} $$

siendo:

t el menor espesor de las chapas externas, en cm.

F_y la tensión de fluencia mínima especificada, en MPa.

**Figura E.6.3. Barras armadas del Grupo I.**

![](../figuras/fig-E.6.3.jpg)

*Descripción de la figura:* barras comprimidas por una fuerza $N$, en vista y en corte.

- (a) Unión abulonada de un canal con una platabanda de espesor $t$ y ancho $b$ entre líneas de bulones de diámetro $\phi$. Unión extrema en una longitud $\ge 1{,}5\,b$, con separación entre bulones $\le 4\phi$. Bulones en línea: $a \le 335\,t/\sqrt{F_y}$ y $\le 30$ cm. Bulones en tresbolillo: separación en cada línea $\le 500\,t/\sqrt{F_y}$ y $\le 45$ cm.
- (b) Unión con soldaduras discontinuas. Unión extrema con cordones de longitud $\ge b$. Soldaduras en línea: $\le 335\,t/\sqrt{F_y}$. Soldaduras en tresbolillo: $\le 500\,t/\sqrt{F_y}$ y $\le 45$ cm.
- (c) Doble Te con un canal en cada ala, uno abulonado y el otro soldado, con separación $a$ entre uniones; unión extrema ídem (a) o (b). El eje de $r_i$ (mínimo) es el del canal paralelo a su alma.

Para la separación $a$ entre uniones se indica:

$$ \left(\frac{a}{r_i}\right)_{local} \le \frac{3}{4}\left(\frac{kL}{r}\right)_{global} $$

*Nota de transcripción:* en el dibujo (b), el rótulo del tramo superior dice «bulones en tresbolillo», aunque las uniones son soldadas.

(b) Barras armadas del Grupo II (Figura E.6.4)

(1) Los bulones o cordones de soldadura que unan los cordones de la barra armada a las chapas de nudo o a los forros intermedios deberán ser dimensionadas para transmitir las solicitaciones requeridas resultantes de un esfuerzo de corte ideal:

$$ V = 0{,}02\,\phi_c\,P_n $$

En uniones abulonadas, se colocarán como mínimo dos bulones o por forro.

Si se realizan empalmes en los cordones, ellos cumplirán las especificaciones de la Sección J.6.

(2) Se dispondrán como mínimo dos forros intermedios igualmente distanciados entre puntos fijos para desplazamiento lateral (normal al eje libre).

**Figura E.6.4. Barras armadas del Grupo II.**

![](../figuras/fig-E.6.4.jpg)

*Descripción de la figura:* dos ángulos separados por la chapa de nudo en el extremo y por forros intermedios (mínimo 2) a distancias $a$ entre centros. En corte, unión abulonada y unión soldada; se marca el eje de $r_i$ (mínimo) de cada ángulo. Se indica:

$$ \left(\frac{a}{r_i}\right)_{local} \le \frac{3}{4}\left(\frac{kL}{r}\right)_{global} $$

(3) La distancia a entre forros o entre éstos y chapas de nudo será tal que la relación de esbeltez a_ir de cada uno de los elementos resultantes sea menor o igual que 3/4 de la relación de esbeltez gobernante de la barra armada. Para el cálculo de la relación de esbeltez de los elementos resultantes se usará el radio de giro mínimo r_i.

Si la columna se apoya en sus extremos en placas o superficies mecanizadas se deberán cumplir las especificaciones para barras del Grupo I, punto (1), Sección E.6.2.2. (a)

(c) Barras armadas del Grupo III (Figura E.6.5)

(1) El ancho de platabanda lateral comprendido entre la línea de uniones (bulones o soldadura discontinua) y el borde de los agujeros de acceso podrá ser considerado como parte de la sección de la columna siempre que se cumplan los siguientes requisitos:

(a) La relación ancho-espesor debe cumplir con lo especificado en la Sección B.4.1 (ver Tabla B.4.1a, Caso 9).

(b) La longitud del agujero en la dirección de la fuerza no debe ser mayor que dos veces su ancho.

(c) La distancia libre entre agujeros en la dirección de la fuerza no debe ser menor que la distancia transversal entre líneas de bulones o soldaduras.

(d) El radio mínimo de esquina de agujeros será de 4 cm.

(2) Los bulones o cordones de soldadura que unan las platabandas laterales a los cordones de la barra armada deberán ser dimensionados para transmitir las solicitaciones requeridas resultantes de un esfuerzo de corte ideal:

$$ V = 0{,}02\,\phi_c\,P_n $$

Si se realizan empalmes en los cordones, ellos cumplirán las especificaciones de la Sección J.6.

(3) Si la columna apoya en sus extremos en placas o superficies mecanizadas se deberá cumplir lo especificado para barras armadas del Grupo I, punto (1) Sección E.6.2.2. (a).

(4) La distancia a entre bulones o soldaduras de unión de la platabanda perforada será tal que la relación de esbeltez a_ir de cada uno de los elementos resultantes sea menor o igual que 3/4 de la relación de esbeltez gobernante de la barra armada. Para el cálculo de la relación de esbeltez de los elementos resultantes se usará el radio de giro mínimo r_i.

(5) Además de lo dispuesto en el punto anterior la distancia entre uniones (bulones, o soldaduras) en la dirección de la fuerza deberá cumplir lo establecido para barras armadas del Grupo I, puntos (4) y (5), Sección E.6.2.2. (a).

**Figura E.6.5. Barras armadas del Grupo III.**

![](../figuras/fig-E.6.5.jpg)

*Descripción de la figura:* barra comprimida por $N$ con platabandas perforadas, en vista y en dos cortes: platabandas abulonadas a dos perfiles, arriba, y soldadas a dos canales, abajo. Se acotan el ancho $b$ entre líneas de unión, el espesor $t$ de la platabanda, la separación $a$ entre uniones, la longitud de la perforación $L \le 2D$ ($D$ es su ancho), la distancia entre perforaciones $s \ge b$ y el radio de sus esquinas $r \ge 4$ cm. La parte rayada de la platabanda integra la sección de la columna. Se indica:

$$ \left(\frac{a}{r_i}\right)_{local} \le \frac{3}{4}\left(\frac{kL}{r}\right)_{global} $$

### E.6.3. Resistencia de diseño, verificación de los cordones y de los elementos de enlace y especificaciones particulares y constructivas de barras armadas de los Grupos IV y V

(a) Cuando la barra armada tiene eje material, la resistencia de diseño ($P_d = \phi_c\,P_n$) para el pandeo alrededor de dicho eje, se obtiene de acuerdo con lo especificado en las secciones E.1. y E.3., E.4., E.5. o E.7. según corresponda.

(b) Para el pandeo alrededor de el o los ejes libres, la barra armada se dimensionará incorporando una imperfección geométrica equivalente consistente en una deformación inicial e_o no menor que $\dfrac{kL}{500}$ para el dimensionamiento de las barras de los cordones, y no menor que $\dfrac{kL}{400}$ para el dimensionamiento de los elementos de enlace.

Las solicitaciones requeridas en las barras de los cordones y en los elementos de enlace se determinarán tomando en cuenta la deformación de la barra armada. (efecto de segundo orden).

> **Comentario C E.6.3.** Resistencia de diseño, verificación de los cordones y de los elementos de enlace y especificaciones particulares y constructivas de barras armadas de Grupos IV y V. En relación al Reglamento CIRSOC 301-2005 se ha eliminado la utilización de las expresiones contenidas en la Sección E.4. para las columnas de Grupo IV pues las limitaciones para dibujos y ángulos de las celosías dadas en la Sección E.4.3.4. hacían poco práctica su aplicación para nuestro medio.
>
> Las especificaciones de este Reglamento para los Grupos IV y V son las mismas contenidas en la Sección A-E.4. del Apéndice E del Reglamento CIRSOC 301-2005.
>
> La resistencia de diseño para las barras armadas de los Grupos IV y V está basada en lo especificado en el EUROCODE, 3. Parte 1. (1992).
>
> El procedimiento es válido, en principio, para barras armadas con dos cordones (que pueden a su vez ser armados) de sección uniforme, con enlaces uniformes en toda su longitud. Si alguna de estas condiciones no se cumple se debe modificar el procedimiento planteado lo que implica analizar correctamente la incidencia de esas modificaciones en los fundamentos del procedimiento de cálculo, particularmente en la esbeltez modificada y en las solicitaciones resultantes en los cordones.
>
> Es un procedimiento de verificación de la resistencia local de los cordones. Estos están sometidos a solicitaciones de segundo orden resultantes de considerar la barra armada con una deformación inicial. El momento de segundo orden se obtiene por amplificación del momento de primer orden, P.e_o. Así el problema de inestabilidad se transforma en un problema de resistencia. La amplificación se realiza con la carga de Euler, P_{cm}, obtenida con una esbeltez modificada por la pérdida de rigidez causada por la deformación por corte de los enlaces (λ_m), y considerando la longitud efectiva de pandeo de la barra armada.
>
> Para la determinación del factor de longitud efectiva, k, según lo especificado en el Capítulo C y en el Apéndice 7, se debe considerar un momento de inercia modificado, reducido por la pérdida de rigidez, el que se puede obtener a partir de una relación de esbeltez modificada aplicando la expresión especificada con un valor k=1. De allí se obtiene un radio de giro reducido que, elevado al cuadrado y multiplicado por el área bruta de la sección total, determinará el momento de inercia reducido.
>
> La deformación inicial para obtener las solicitaciones requeridas en los cordones será kL/500.
>
> En las barras del Grupo IV los cordones quedarán sometidos sólo a compresión axil, mientras que para el Grupo V, por la rigidez de nudos, resultarán requeridos a esfuerzo axil, momento flector y corte.
>
> Las expresiones de λ_m reflejan a través de λ_1 la rigidez a corte del enlace. Se derivan de la rigidez a corte S_v (esfuerzo requerido para producir una deformación unitaria). Para barras del Grupo IV dependen del dibujo de la triangulación, de los ángulos y de las áreas de las diagonales y montantes, lo que permite una flexibilidad en el Proyecto. Se suponen nudos articulados en la triangulación. Es aconsejable por razones constructivas que el ángulo esté comprendido entre los 30º y 60º.
>
> Para barras del Grupo V, el valor λ_1 está relacionada con la rigidez a flexión de la presilla lo que se refleja en la expresión a través de θ. A partir de una relación entre los momentos de inercia de la presilla y del cordón el nudo se hace efectivamente rígido.
>
> Para el dimensionado o verificación de los enlaces (barras de la celosía o presillas), se deberán determinar las solicitaciones que genera en ellos la fuerza de corte resultante de la deformación flexional de la barra armada. La deformación inicial, e_o, se ha tomado mayor que para las solicitaciones de los cordones (kL/400) a fin de garantizar que la falla de los elementos de enlace se produzca posteriormente a la de los cordones y asegurar así la permanencia del trabajo conjunto de los mismos hasta la falla.
>
> Las disposiciones constructivas complementan y garantizan las hipótesis de cálculo. Se define una rigidez mínima necesaria para las presillas que rigidizan los extremos de la barra armada.

#### E.6.3.1. Resistencia a compresión. Verificación de los cordones y de los elementos de enlace

(a) Barras armadas del Grupo IV

(1) Solicitaciones requeridas y verificación de las barras de los cordones

El esfuerzo axil requerido en cada barra de la columna armada P_{u1} (kN) será:

$$ P_{u1} = \frac{P_u}{n} + \frac{M_s}{n_1 \cdot h}\,(10^2) \tag{E.6.3} $$

siendo:

P_u la carga axil requerida de la columna armada, en kN.

n el número de barras de la columna armada, (n=2; n=4).

n_1 el número de barras del cordón, (n_1=1; n_1=2).

h la distancia entre centros de gravedad de los cordones medida perpendicularmente al eje de pandeo considerado de la barra armada, en cm.

$$ M_s = \frac{P_u\,e_o}{1 - \dfrac{P_u}{P_{cm}}}\,(10^{-2}) \quad (\text{kNm}) \tag{E.6.4} $$

$$ e_0 = \frac{kL}{500} \quad \text{(deformación inicial), en cm} \tag{E.6.5} $$

k el factor de longitud efectiva; se determinará según la Sección E.2. en función de las condiciones de vínculo de la columna armada.

$$ P_{cm} = \frac{\pi^2\,E\,A_g}{\left(\dfrac{kL}{r}\right)_m^2}\,(10^{-1}) \quad (\text{kN}) \tag{E.6.6} $$

$$ \lambda_m = \left(\frac{kL}{r}\right)_m = \sqrt{\left(\frac{kL}{r}\right)_o^2 + \lambda_1^2} \quad \text{la esbeltez modificada de la columna armada} \tag{E.6.7} $$

$\lambda_o = \left(\dfrac{kL}{r}\right)_o$ la esbeltez de la columna armada actuando como una unidad.

r el radio de giro de la columna armada actuando como una unidad con respecto al eje de pandeo analizado, en cm.

λ_1 el valor auxiliar relacionado con la rigidez a corte de la celosía de enlace, según Figura E.6.6.

A_g la sección transversal bruta total de la barra armada, en cm^2.

Se deberá verificar que $P_{u1} \le P_{d1}$, siendo P_{d1} (kN) la resistencia de diseño local de la barra.

$$ P_{d1} = \phi_c\,F_{cr}\,A_{g1}\,(10^{-1}) \tag{E.6.8} $$

φ_c y F_{cr} serán determinados de acuerdo con las Secciones E.1. y E.3., E.4., E.5. ó E.7. según corresponda con el factor de esbeltez λ_{c1} obtenido como se indica a continuación:

$$ \lambda_{c1} = \left(\frac{L_1}{r_i}\right)\frac{1}{\pi}\sqrt{\frac{F_y}{E}} \quad \text{para pandeo flexional} \tag{E.6.9} $$

$\lambda_{c1} = \lambda_e$ para pandeo torsional o flexotorsional

$$ \lambda_e = \sqrt{\frac{F_y}{F_e}} $$

siendo:

F_e la tensión crítica elástica para pandeo torsional o flexotorsional según la Sección E.4., en MPa.

L_1 a cuando la columna armada tenga eje material y celosías sólo en una dirección, en cm.

L_1 de acuerdo con la Figura E.6.7. cuando hay celosías en planos perpendiculares, en cm.

r_i el radio de giro mínimo de la barra componente, en cm.

A_{g1} el área bruta de la barra componente, en cm^2.

**Figura E.6.6. Valor auxiliar λ₁.**

![](../figuras/fig-E.6.6.jpg)

*Descripción de la figura:* siete tipos de celosía, con la expresión de $\lambda_1$ de cada uno. En todos, $h$ es la distancia entre cordones, $d$ la longitud de la diagonal entre líneas de cordones y $a$ el paso acotado en el dibujo.

| Fila y columna | Celosía | $\lambda_1$ |
|---|---|---|
| 1, izquierda | Diagonales simples en zigzag, sin montantes; $a$ es la distancia entre nudos sucesivos de un mismo cordón | $\pi\sqrt{\dfrac{2\,A_g\,d^3}{n_0\,A_d\,a\,h^2}}$ |
| 1, derecha | Diagonales paralelas y montantes; $a$ es la distancia entre montantes | $\pi\sqrt{\dfrac{A_g}{2\,n_0\,a\,h^2}\left(\dfrac{d^3}{A_d} + \dfrac{h^3}{A_M}\right)}$ |
| 2, izquierda | Diagonales en zigzag y montantes en cada nudo; $a$ es la distancia entre montantes | $\pi\sqrt{\dfrac{A_g\,d^3}{n_0\,A_d\,a\,h^2}}$ |
| 2, derecha | Diagonales cruzadas, sin montantes | $\pi\sqrt{\dfrac{A_g\,d^3}{2\,n_0\,A_d\,a\,h^2}}$ |
| 3, izquierda | Diagonales cruzadas entre montantes; $a$ es la distancia entre montantes | $\pi\sqrt{\dfrac{A_g\,d^3}{2\,n_0\,A_d\,a\,h^2}}$ |
| 3, derecha | Diagonales cruzadas con montantes por los cruces de las diagonales | $\pi\sqrt{\dfrac{2\,A_g\,d^3}{n_0\,A_d\,a\,h^2}}$ |
| 4, izquierda | Diagonales en K y montantes; $a$ es la distancia entre montantes y $d$ va del cordón al centro del montante | $\pi\sqrt{\dfrac{A_g}{2\,n_0\,a\,h^2}\left(\dfrac{d^3}{A_d} + \dfrac{h^3}{A_M}\right)}$ |

$A_g$ = sección bruta total de la barra armada; $n_0$ = número de planos de celosía; $A_d$, $n_M$ [sic, por $A_M$] = sección bruta total de diagonal y de un solo plano.

*Nota de transcripción:* ante la duda sobre el tipo de celosía o las cotas $a$ y $d$, mirar la imagen.

**Figura E.6.7. Determinación de L₁.**

![](../figuras/fig-E.6.7.jpg)

*Descripción de la figura:* longitud de pandeo local $L_1$ del cordón de una columna de cuatro ángulos, con celosías en dos caras adyacentes desplegadas ($\alpha$ es el ángulo entre la diagonal y el cordón).

- Nudos de una cara en la mitad de los tramos de la otra, a $a/2$, con las diagonales de las dos caras inclinadas en el mismo sentido: $L_1 = 0{,}80\,a$.
- Nudos a $a/2$, con otra disposición de las diagonales de la segunda cara (ver imagen): $L_1 = 0{,}65\,a$.
- Nudos de las dos caras en coincidencia: $L_1 = a$.

El último recuadro muestra la sección: cuatro ángulos con centros de gravedad $G_1$ separados $h$ en las dos direcciones, y el eje de $r_i$ (mínimo) de un ángulo, a 45°.

(2) Solicitaciones requeridas y verificación de las barras de la celosía

Las barras de la celosía serán verificadas para las fuerzas axiles requeridas resultantes de un esfuerzo de corte requerido V_{eu} normal al eje de la barra armada.

$$ V_{eu} = \beta\,P_u \tag{E.6.10} $$

con:

$$ \beta = \frac{\pi}{400}\left[\frac{1}{1 - \dfrac{P_u}{P_{cm}}}\right] \tag{E.6.11} $$

La verificación de las barras de la celosía se hará con las especificaciones de los Capítulos D y E según corresponda.

El factor de longitud efectiva k para diagonales y montantes comprimidos será el especificado en el Apéndice 7 para estructuras trianguladas. Las uniones de las barras de celosía con las barras de los cordones se dimensionarán para las fuerzas requeridas resultantes del esfuerzo de corte requerido V_{eu} ,según Capítulo J.

En el caso de uniones abulonadas se deberán verificar las barras de la celosía tanto comprimidas como traccionadas, estas últimas en la sección neta efectiva.

(b) Barras armadas del Grupo V

(1) Solicitaciones requeridas y verificación de las barras de los cordones

Los barras de la columna armada se dimensionarán para el efecto combinado de una fuerza axil requerida, P_{u1} (kN), un momento flexor requerido M_{u1} (kNm), y un esfuerzo de corte requerido, V_{u1} (kN), determinados de la siguiente forma: (ver la Figura E.6.8a)

**Figura E.6.8. Solicitaciones en cordones y presillas.**

![](../figuras/fig-E.6.8.jpg)

*Descripción de la figura:* columna de dos canales con presillas separadas $a$ y cordones separados $h$ entre centros de gravedad $G_1$, y los diagramas de un tramo entre los puntos medios de dos tramos contiguos.

- (a) Solicitaciones en cordones, para $P_u$, $M_s$ y $V_{eu}$:

$$ P_{u1} = \frac{P_u}{2} + \frac{M_s}{h} \qquad M_{u1} = \frac{V_{eu}\,a}{4} \qquad V_{u1} = \frac{V_{eu}}{2} $$

- (b) Solicitaciones en presillas (total), para $V_{eu1}$, con $V_{eu1}/2$ en cada cordón:

$$ M_{up} = \frac{V_{eu1}\,a}{2} \qquad V_{up1} = \frac{2\,M_{up}}{h} $$

*Nota de transcripción:* en (b), el original rotula la primera expresión como $M_{u1}$ [sic]; el diagrama la llama $M_{up}$.

$$ P_{u1} = \frac{P_u}{n} + \frac{M_s}{n_1\,h}\,(10^2) \tag{E.6.12} $$

$$ M_{u1} = \frac{V_{eu}\,a}{4\,n_1}\,(10^{-2}) \tag{E.6.13} $$

$$ V_{u1} = \frac{V_{eu}}{2\,n_1} \tag{E.6.14} $$

siendo:

P_u la carga axil requerida de la columna armada, en kN.

n el número de barras de la columna armada, ( n =2; n = 4).

n_1 el número de barras del cordón, ( n_1 = 1; n_1 = 2).

h la distancia entre centros de gravedad de los cordones medida perpendicularmente al eje de pandeo considerado de la barra armada, en cm.

$$ M_s = \frac{P_u\,e_o}{1 - \dfrac{P_u}{P_{cm}}}\,(10^{-2}) \tag{E.6.15} $$

$e_o = \dfrac{kL}{500}$ (deformación inicial), en cm.

k el factor de longitud efectiva se determinará según la Sección E.2. en función de las condiciones de vínculo de la columna armada.

$$ P_{cm} = \frac{\pi^2\,E\,A_g}{\left(\dfrac{kL}{r}\right)_m^2}\,(10^{-1}) \quad (\text{en kN}) \tag{E.6.16} $$

$\lambda_m = \left(\dfrac{kL}{r}\right)_m = \sqrt{\left(\dfrac{kL}{r}\right)_o^2 + \dfrac{\lambda_1^2}{\theta}}$ = esbeltez modificada de la columna armada.

$\lambda_o = \left(\dfrac{kL}{r}\right)_o$ esbeltez de la columna armada actuando como una unidad.

r el radio de giro de la columna armada actuando como una unidad con respecto al eje de pandeo analizado, en cm.

$\lambda_1 = \dfrac{a}{r_i}$

a la distancia entre ejes de presillas, en cm.

r_i el radio de giro mínimo de la barra, en cm.

$$ \theta = \frac{1{,}20}{1 + \dfrac{2\,I_1\,h}{n_p\,I_p\,a}} \le 1 $$

Si $\dfrac{n_p\,I_p}{h} \ge \dfrac{10\,I_1}{a}$ se tomará $\theta = 1$

n_p el número de planos de presillas.

I_1 el momento de inercia del cordón con respecto al eje paralelo al eje libre analizado, en cm^4.

I_p el momento de inercia de una presilla en su plano, en cm^4.

$$ V_{eu} = \beta_1\,P_u \tag{E.6.17} $$

$$ \beta_1 = \frac{\pi}{500}\left[\frac{1}{1 - \dfrac{P_u}{P_{cm}}}\right] $$

Los cordones (o sus barras componentes) se verificarán de acuerdo con lo especificado en el Capítulo H con una longitud real no arriostrada de la barra igual a a.

La resistencia de diseño a la compresión ($\phi_c\,P_n$) será determinada según las Secciones - E.1. y E.3., E.4., E.5. ó E.7. según corresponda.

El factor de longitud efectiva se tomará k = 1.

En el caso que las uniones de los cordones (o sus barras componentes) con las presillas sean abulonadas, aquellos se deberán verificar en la sección neta o neta efectiva, según corresponda.

(2) Solicitaciones requeridas y verificación de las presillas

Las presillas y sus uniones a las barras de los cordones se verificarán para las solicitaciones requeridas M_{up} y V_{up1} resultantes de la acción de esfuerzo de corte V_{eu1} normal al eje de la barra armada. (ver la Figura E.6.8b)

$$ V_{eu1} = \beta_2\,P_u \tag{E.6.18} $$

con:

$$ \beta_2 = \frac{\pi}{400}\left[\frac{1}{1 - \dfrac{P_u}{P_{cm}}}\right] $$

La verificación de las presillas se realizará de acuerdo con el Capítulo F y el dimensionamiento de las uniones se realizará según el Capítulo J.

En el caso de uniones abulonadas las presillas se verificarán en su sección neta.

#### E.6.3.2. Especificaciones particulares y constructivas

(a) Barras armadas del Grupo IV

(1) En los extremos de la barra armada se dispondrán presillas lo más próximas posibles a dichos extremos. Igualmente se colocarán presillas intermedias en los puntos en que la celosía se interrumpa y en los puntos de unión con otras piezas. Las presillas deberán satisfacer la siguiente condición:

$$ \frac{n_p\,I_p}{h} \ge \frac{10\,I_1}{a} \tag{E.6.19} $$

con n_p, I_p, I_1 definidos en E.6.3.1(b); h y a según la Figura E.6.7.

(2) Las triangulaciones simples situadas en caras opuestas se dispondrán, preferiblemente, en correspondencia (según la Figura E.6.9(a) y no en oposición (según la Figura E.6.9(b) salvo que la deformación por torsión resultante en las piezas principales sea admisible.

(3) Si se combinan presillas con celosías dobles (Figura E.6.10(a) o con celosías simples dispuestas en oposición (Figura E.6.10(b) se determinarán las solicitaciones en los enlaces resultantes de la continuidad de los componentes principales y se tendrán en cuenta para el dimensionamiento de los enlaces y sus uniones extremas.

(4) Las presillas extremas o intermedias estarán rígidamente unidas a los cordones mediante bulones en uniones pretensadas o de deslizamiento crítico (mínimo dos bulones por unión), o mediante cordones de soldadura. Los elementos de la celosía (diagonales y montantes) se unirán a los cordones con soldadura o bulones con ajuste sin juego teniendo en este caso especial atención a la distancia al borde cargado.

(5) Los ejes de las diagonales y los cordones se cortarán en un punto. Se admiten apartamientos del punto de cruce teórico que no excedan la mitad del ancho de las barras que forman las diagonales.

(6) Si se realizan empalmes en los cordones, ellos cumplirán las especificaciones de la Sección J.6.

(b) Barras armadas del Grupo V

(1) En los extremos de la barra armada se dispondrán presillas lo más próximas posibles a dichos extremos. También se colocarán presillas en los puntos intermedios donde existan cargas aplicadas o en los que se disponga un arriostramiento lateral.

(2) Se colocarán presillas intermedias para dividir la longitud de la pieza, como mínimo en tres tramos. Igualmente, entre puntos lateralmente inmovilizados en el plano de las presillas, deberá haber un mínimo de tres tramos.

Las presillas intermedias serán iguales y estarán uniformemente espaciadas a lo largo de la pieza.

**Figura E.6.9. Triangulaciones simples.** — **Figura E.6.10. Celosías combinadas con presillas.**

![](../figuras/fig-E.6.9.jpg)

*Descripción de la figura E.6.9:* diagonales de las caras A y B de una columna de dos doble Te (cordones 1 y 2), vistas cada una desde su lado. (a) En correspondencia: las diagonales de las dos caras son paralelas, cada una es proyección de la otra (recomendado). (b) En oposición: las diagonales de una cara se cruzan en proyección con las de la otra (no recomendado).

*Descripción de la figura E.6.10:* celosías con presillas horizontales. (a) Enlaces en cruz. (b) Enlaces en V opuestos (no recomendados).

(3) Cuando se dispongan planos paralelos de presillas, las presillas de cada plano se colocarán enfrentadas.

(4) Si las presillas reciben cargas en su plano provenientes de barras que apoyan sobre la columna armada, para el dimensionado de las presillas y sus uniones, deberán agregarse a las solicitaciones requeridas definidas en la Sección E.6.3.1(b)(2) las solicitaciones requeridas generadas por esas cargas.

(5) Si se realizan empalmes en los cordones, ellos cumplirán las especificaciones de la Sección J.6.

(6) Las presillas extremas o que reciban carga estarán rígidamente unidas a los cordones mediante bulones en uniones pretensadas o de deslizamiento crítico, o mediante cordones de soldadura. Las presillas intemedias se unirán a los cordones por soldadura o bulones con ajuste sin juego. En todos los casos se colocarán como mínimo dos bulones por unión.

## E.7. Resistencia nominal a compresión de miembros con elementos esbeltos

Las especificaciones de esta Sección son aplicables a miembros sometidos a compresión axil uniforme con secciones con elementos esbeltos, según se define en la Sección B.4.1.

La resistencia nominal a compresión, P_n (kN), será el menor valor obtenido para los estados límites de pandeo flexional, pandeo torsional y pandeo flexotorsional según corresponda.

$$ P_n = F_{cr}\,A_g\,(10^{-1}) \tag{E.7.1} $$

siendo:

P_n la resistencia nominal, en kN.

F_{cr} la tensión crítica de pandeo, en MPa.

A_g el área bruta de la sección del miembro, en cm^2.

La tensión crítica, F_{cr} (MPa), será determinada de la siguiente manera:

(a) Para $\lambda_e\sqrt{Q} \le 1{,}5$:

$$ F_{cr} = Q\left(0{,}658^{Q\lambda_e^2}\right) F_y \tag{E.7.2} $$

equivalentemente:

Para $\left(\dfrac{kL}{r}\right) \le 4{,}71\sqrt{\dfrac{E}{Q\,F_y}}$

$$ F_{cr} = Q\left(0{,}658^{\frac{Q\,F_y}{F_e}}\right) F_y \tag{E.7.2a} $$

(b) Para $\lambda_e\sqrt{Q} > 1{,}5$:

$$ F_{cr} = \left[\frac{0{,}877}{\lambda_e^2}\right] F_y \tag{E.7.3} $$

equivalentemente:

Para $\left(\dfrac{kL}{r}\right) > 4{,}71\sqrt{\dfrac{E}{Q\,F_y}}$

$$ F_{cr} = 0{,}877\,F_e \tag{E.7.3a} $$

siendo:

$$ \lambda_e = \sqrt{\frac{F_y}{F_e}} $$

F_e la tensión crítica de pandeo elástico, calculada con las expresiones E.3.4a o E.4.4 para miembros con simetría doble; con expresiones E.3.4a o E.4.5 para miembros con simetría simple; y E.4.6 para miembros asimétricos, en MPa.

Q el factor de reducción para pandeo local que considera la presencia en las secciones de elementos esbeltos comprimidos.

= 1,0 para miembros con secciones sin elementos esbeltos tal como se define en la Sección B.4.1. para secciones en compresión uniforme.

= Q_s Q_a para miembros con secciones con elementos esbeltos tal como se define en la Sección B.4.1. para secciones en compresión uniforme.

Q_s el factor de reducción por pandeo local para elementos no rigidizados determinado con las especificaciones de la Sección E.7.2.

Q_a el factor de reducción por pandeo local para elementos rigidizados determinado con las especificaciones de la Sección E.7.1.

Si la sección transversal está compuesta solamente por elementos esbeltos no rigidizados, Q = Q_s (Q_a = 1).

Si la sección transversal está compuesta solamente por elementos esbeltos rigidizados, Q = Q_a (Q_s = 1).

Si la sección transversal está compuesta por elementos esbeltos no rigidizados y por elementos esbeltos rigidizados, Q = Q_s Q_a.

Si la sección transversal esta formada por múltiples elementos no rigidizados conservadoramente se puede tomar el menor Q_s (del elemento más esbelto) para determinar la resistencia nominal a compresión.

> **Comentario C E.7.** Resistencia nominal a compresión de miembros con elementos esbeltos. Las especificaciones de esta Sección son las mismas definidas en el Reglamento CIRSOC 301-2005, para la resistencia de diseño a compresión axil contenidas en el Apéndice E, Sección A.E.5 y para el factor de reducción por pandeo local Q, contenidas en el Apéndice B, Sección A.B.5. En las expresiones para la tensión crítica se han incorporado las basadas en la esbeltez (kL/r).
>
> Esta Sección se aplica a secciones que tienen elementos esbeltos o sea cuando la relación ancho-espesor de los elementos planos de la sección o diámetro-espesor en los tubos sea mayor que el límite λ_r definido en la Tabla B.4.1a. En general son pocas las secciones laminadas que contienen elementos esbeltos, pero si suelen utilizarse en nuestro medio secciones armadas que los posean.
>
> Cuando un elemento plano comprimido no sea esbelto, podrá alcanzar la fluencia sin pandear localmente. Cuando una sección contenga elementos esbeltos comprimidos, el factor de reducción, Q, definirá la relación entre la tensión crítica de pandeo local y la tensión de fluencia, F_y. La tensión de fluencia F_y será reemplazada por la tensión crítica de pandeo QF_y en las expresiones de la Sección E.3.. Estas expresiones con dicho reemplazo, son las incluidas en la Sección E.7.
>
> Se distingue en el Reglamento entre elementos no rigidizados y elementos rigidizados. Se consideran dos criterios distintos para su análisis. Para los elementos no rigidizados se supone que llegan a su estado límite cuando se alcanza la tensión teórica de pandeo local, no considerando en principio ninguna resistencia poscrítica. Para los elementos rigidizados se considera la resistencia poscrítica a través del concepto de ancho efectivo. La especificación AISI (base del Reglamento CIRSOC 303-2009) considera el efecto poscrítico a través del concepto de ancho efectivo, tanto para elementos rigidizados como no rigidizados, pero la AISC-2010 mantiene el criterio de no tomarlo en cuenta en los no rigidizados al considerar que la resistencia poscrítica tiene importancia en elementos muy esbeltos que son solo utilizados en secciones conformadas en frío.

### E.7.1. Factor de reducción Q_s para elementos no rigidizados

El factor de reducción Q_s para elementos esbeltos no rigidizados será determinado de la siguiente manera:

(a) Para alas de perfiles laminados doble Te, canales y Tes, alas de pares de ángulos en unión continua, ángulos y placas salientes de perfiles laminados, en compresión axil (Caso 1, Tabla B.4.1a)

Cuando: $\dfrac{b}{t} \le 0{,}56\sqrt{\dfrac{E}{F_y}}$

$$ Q_s = 1{,}0 \tag{E.7.4} $$

Cuando: $0{,}56\sqrt{E/F_y} < (b/t) \le 1{,}03\sqrt{E/F_y}$

$$ Q_s = 1{,}415 - 0{,}74\left(\frac{b}{t}\right)\sqrt{F_y/E} \le 1 \tag{E.7.5} $$

Cuando: $(b/t) > 1{,}03\sqrt{E/F_y}$

$$ Q_s = \frac{0{,}69\,E}{\left[F_y\left(\dfrac{b}{t}\right)^2\right]} \le 1 \tag{E.7.6} $$

(b) Alas de perfiles soldados, ángulos y elementos salientes de elementos armados soldados en compresión (Caso 2, Tabla B.4.1a)

Cuando: $\dfrac{b}{t} \le 0{,}64\sqrt{\dfrac{E\,k_c}{F_y}}$

$$ Q_s = 1{,}0 \tag{E.7.7} $$

Cuando: $0{,}64\sqrt{E\,k_c/F_y} < (b/t) \le 1{,}17\sqrt{E\,k_c/F_y}$

$$ Q_s = 1{,}415 - 0{,}65\left(\frac{b}{t}\right)\sqrt{F_y/k_c E} \le 1 \tag{E.7.8} $$

Cuando: $\dfrac{b}{t} > 1{,}17\sqrt{\dfrac{E\,k_c}{F_y}}$

$$ Q_s = \frac{0{,}90\,E}{\left[F_y\left(\dfrac{b}{t}\right)^2\right]}\,k_c \le 1 \tag{E.7.9} $$

El coeficiente k_c se debe calcular de la siguiente forma:

$$ k_c = \frac{4}{\sqrt{h/t_w}} \qquad 0{,}35 \le k_c \le 0{,}763 $$

siendo:

h la altura del alma, en cm.

t_w el espesor del alma, en cm.

(c) Para ángulos simples o dobles unidos en forma discontinua (Caso 3, Tabla B.4.1a).

Cuando: $\dfrac{b}{t} \le 0{,}45\sqrt{\dfrac{E}{F_y}}$

$$ Q_s = 1{,}0 \tag{E.7.10} $$

Cuando: $0{,}45\sqrt{E/F_y} < (b/t) \le 0{,}91\sqrt{E/F_y}$

$$ Q_s = 1{,}34 - 0{,}76\left(\frac{b}{t}\right)\sqrt{F_y/E} \le 1 \tag{E.7.11} $$

Cuando: $(b/t) > 0{,}91\sqrt{E/F_y}$

$$ Q_s = \frac{0{,}53\,E}{\left[F_y\left(\dfrac{b}{t}\right)^2\right]} \le 1 \tag{E.7-12} $$

siendo:

b el ancho total del ala más larga del ángulo, en cm.

(d) Almas de secciones Te (Caso 4, Tabla B.4.1a).

Cuando: $\dfrac{d}{t} \le 0{,}75\sqrt{\dfrac{E}{F_y}}$

$$ Q_s = 1{,}0 \tag{E.7.13} $$

Cuando: $0{,}75\sqrt{E/F_y} < (d/t) \le 1{,}03\sqrt{E/F_y}$

$$ Q_s = 1{,}908 - 1{,}22\left(\frac{d}{t}\right)\sqrt{F_y/E} \le 1 \tag{E.7.14} $$

Cuando: $(d/t) > 1{,}03\sqrt{E/F_y}$

$$ Q_s = \frac{0{,}69\,E}{\left[F_y\left(\dfrac{d}{t}\right)^2\right]} \le 1 \tag{E.7.15} $$

siendo:

d la altura nominal total de la sección Te, en cm.

En todas las expresiones anteriores:

b el ancho del elemento comprimido no rigidizado, como se define en la Sección B.4.1., en cm.

t el espesor del elemento no rigidizado, en cm.

F_y la tensión de fluencia mínima especificada, en MPa.

> **Comentario C E.7.1.** Factor de reducción Q_s para elementos no rigidizados. En esta Sección se dan los factores de reducción para distintos casos de elementos no rigidizados. El concepto implícito en todos los casos se representa en la Figura C-E.7.1. La curva muestra la relación entre el factor de reducción, Q_s y el parámetro $\dfrac{b}{t}\sqrt{\dfrac{F_y\,12(1-\mu^2)}{E\,\pi^2 k}}$
>
> El ancho b y el espesor t se definen para cada perfil en la Sección B.4.1.; μ =0,3 es el módulo de Poisson para el acero; k es el coeficiente de abolladura de placa que depende del tipo y las restricciones de borde de la placa.
>
> Para ángulos simples se supone el ala articulada en el alma y k = 0,425; para alas de perfiles doble Te y alas de secciones Te laminadas, el alma produce una restricción al giro del ala y se considera k = 0,763. Para alas de perfiles soldados la influencia del alma sobre el giro del ala se considera por el factor $k_c = 4/\sqrt{h_w/t_w}$ siendo h_w la altura del alma y t_w el espesor del alma. k_c para propósitos de cálculo debe tomarse comprendido entre 0,35 y 0,763.
>
> **Figura C-E.7.1. Definición de $Q_s$ para elementos esbeltos no rigidizados.**
>
> ![](../figuras/fig-C-E.7.1.jpg)
>
> *Descripción de la figura:* $Q_s$ en función de $\dfrac{b}{t}\sqrt{\dfrac{F_y}{E}\,\dfrac{12(1-\mu^2)}{\pi^2 k}}$. Es constante hasta $\lambda_r$, sigue con una curva de transición inelástica y después con la curva de pandeo elástico de placa.
>
> La curva indicada, que relaciona la relación de esbeltez adimensional de la placa no rigidizada con el factor Q_s, tiene tres zonas:
>
> (a) una zona para esbelteces menores o iguales que λ_r donde se alcanza la fluencia sin pandear;
>
> (b) una zona donde la placa pandea en el campo elástico a una tensión crítica:
>
> $$ F_{cr} = \frac{\pi^2 E\,k}{12(1-\mu^2)\left(\dfrac{b}{t}\right)^2} $$
>
> (c) una zona de transición donde la placa pandea en zona inelástica por la influencia de las tensiones residuales; en ella la variación de Q_s se supone empíricamente que es lineal, como forma de simplificar el análisis y quedar del lado de la seguridad.
>
> Las especificaciones para los elementos no rigidizados se deben a los trabajos de Winter y sus colaboradores. Las expresiones para secciones armadas (E.7.7) a (E.7.9) se basan en investigaciones de Johnson (1985) con modificaciones posteriores.
>
> En la Figura C-E.7.2. se presenta una curva de variación de Q_s en función de la esbeltez del ala para un perfil laminado de ala ancha.
>
> **Figura C-E.7.2. Curva de variación de $Q_s$ para perfil laminado de ala ancha y $F_y = 345$ MPa.**
>
> ![](../figuras/fig-C-E.7.2.jpg)
>
> *Descripción de la figura:* $Q_s$ (0 a 1,0) en función de la esbeltez $b_f/2t_f$ (0 a 40). La curva de las expresiones (E.7.4) a (E.7.6) vale 1,0 hasta una esbeltez de alrededor de 12, baja en línea recta hasta cerca de 0,68 para 25 y sigue en curva hasta cerca de 0,22 para 43. La de pandeo elástico de placa pasa cerca, algo por debajo en el último tramo.

### E.7.2. Factor de reducción Q_a para elementos rigidizados

El factor de reducción, Q_a, para elementos esbeltos rigidizados será determinado de la siguiente manera:

$$ Q_a = \frac{\text{Área efectiva } (A_{ef})}{\text{Área bruta } (A_g)} \tag{E.7.16} $$

siendo:

A_{ef} = A_g - Σ ( b - b_e) t (la sumatoria comprende todos los elementos rigidizados), en cm^2.

A_g el área bruta de toda la sección de la barra, en cm^2.

b_e el ancho efectivo reducido, en cm.

b el ancho del elemento comprimido rigidizado tal como se define en la Sección B.4.1., en cm.

t el espesor del elemento rigidizado, en cm.

El ancho efectivo reducido b_e se determina de la siguiente manera:

(a) Para elementos esbeltos uniformemente comprimidos excepto caras de tubos cuadrados y rectangulares de espesor uniforme y esquinas redondeadas. (Casos 5 y 8, Tabla B.4-1a).

Cuando: $\left(\dfrac{b}{t}\right) \ge 1{,}49\sqrt{\dfrac{E}{f}}$

$$ b_e = 1{,}91\,t\sqrt{\frac{E}{f}}\left[1 - \frac{0{,}34}{\left(\dfrac{b}{t}\right)}\sqrt{\frac{E}{f}}\right] \le b \tag{E.7.17} $$

siendo:

b el ancho real de un elemento comprimido rigidizado como está definido en la Sección B.4.1., en cm.

b_e el ancho efectivo reducido, en cm.

t el espesor del elemento, en cm.

f = F_{cr} con F_{cr} determinada según la Sección E.7. con Q = 1,0, en MPa.

(b) Caras de tubos de secciones cuadradas o rectangulares, de espesor uniforme y con esquinas redondeadas (Caso 6, Tabla B.4.1a).

Cuando: $\left(\dfrac{b}{t}\right) \ge 1{,}40\sqrt{\dfrac{E}{f}}$

$$ b_e = 1{,}91\,t\sqrt{\frac{E}{f}}\left[1 - \frac{0{,}38}{\left(\dfrac{b}{t}\right)}\sqrt{\frac{E}{f}}\right] \tag{E.7.18} $$

siendo:

f = 10 P_n / A_{ef} (MPa).

A_{ef} = A_g - Σ ( b - b_e) t (la sumatoria comprende todos los elementos rigidizados), en cm^2.

P_n la resistencia nominal a compresión de la columna, en kN.

Observación: en lugar de tomar f = 10 P_n / A_{ef} que exige un procedimiento iterativo, puede tomarse conservadoramente f = F_y

(c) Para elementos tubulares de sección circular cargados axilmente con relación diámetro/espesor dentro de los siguientes límites: (Caso 10, Tabla B.4.1a).

$$ \frac{0{,}11\,E}{F_y} < \left(\frac{D}{t}\right) \le \frac{0{,}45\,E}{F_y} $$

$$ Q = Q_a = \frac{0{,}038\,E}{F_y\,(D/t)} + \frac{2}{3} \tag{E.7.19} $$

siendo:

D el diámetro externo, en cm.

t el espesor de pared, en cm.

> **Comentario C E.7.2.** Factor de reducción Q_a para elementos rigidizados. Para determinar la resistencia a compresión en elementos rigidizados se debe considerar el efecto poscrítico en las placas a través del concepto de ancho efectivo. El método fue propuesto originalmente por Von Kármán, Secheler y Donnell (1932) y posteriormente modificado por Winter (1947) para proveer una transición entre elementos muy esbeltos y elementos de baja esbeltez. De acuerdo con Winter (1947), la relación entre el ancho efectivo y el ancho real de la placa aumenta en la medida que disminuye la tensión de compresión aplicada. La relación fue planteada como: $\dfrac{b_e}{b} = \dfrac{C}{1{,}9}\sqrt{\dfrac{F_{cr}}{F_y}}$
>
> Winter dio una expresión para C, que luego fue ajustada a partir de investigaciones posteriores (Winter, 1970), con lo que finalmente la Especificación AISI adoptó para tubos rectangulares con costura (RHS) la siguiente expresión para el ancho efectivo:
>
> $$ b_e = 1{,}9\,t\sqrt{\frac{E}{f}}\left[1 - 0{,}415\left(\frac{t}{b}\right)\sqrt{\frac{E}{f}}\right] \tag{C-E.7.1} $$
>
> La restricción que el ala o el alma adyacente produce al elemento plano, considerado en los tubos con esquinas redondeadas, espesor uniforme y conformados en frío (con costura) es muy reducida. Mayor es la restricción que se produce en los tubos laminados (sin costura) y mayor aún cuando el elemento plano esbelto forma parte de una sección armada con chapas planas (cara de una sección rectangular o alma de una sección doble Te). Por ello el coeficiente 0,415 se reduce a 0,38 en los tubos rectangulares sin costura (expresión (E.7.18)) y a 0,34 para elementos rigidizados esbeltos de secciones armadas o laminadas (expresión (E.7.17)).
>
> La teoría clásica de tubos circulares uniformemente comprimidos según su eje longitudinal sobrestima la resistencia al pandeo, a menudo en un 200% o más. Las inevitables imperfecciones del tubo y la excentricidad de las cargas son las responsables de la reducción de la resistencia real respecto de la teórica. Los límites y la expresión para Q_a dados en la Sección E.7.2.(c) están basados en evidencia experimental (Sherman,1976). El pandeo local no ocurre y se alcanza la fluencia cuando (D/t) ≤ 0,11 (E/F_y). La reducción por pandeo local está dada por la expresión (E.7.19).
>
> No se permite el uso estructural de tubos circulares con (D/t) > 0,45(E/F_y) porque dada la gran esbeltez de la pared pueden producirse deformaciones importantes en el transporte y montaje que invaliden las expresiones para determinar la resistencia.
