# Capítulo H. Proyecto de miembros sometidos a solicitaciones combinadas y torsión

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 173–180; del PDF de Comentarios: 147–157.*

Las especificaciones de este Capítulo son aplicables al proyecto de miembros solicitados a carga axil y a flexión alrededor de uno o de dos ejes, con o sin torsión, y miembros solicitados a torsión pura.

Su contenido está organizado de la siguiente manera:

- H.1. Miembros de doble y simple simetría solicitados a flexión y a carga axil

- H.2. Miembos de seción asimétrica y otros solicitados a flexión y a carga axil

- H.3. Miembros solicitados a torsión y a combinación de torsión, flexión, corte y/o carga axil

- H.4. Resistencia a la rotura de alas con agujeros, sometidas a tracción

- H.5. Barras armadas sometidas a compresión y flexión.

• Para miembros con almas de altura variable, ver la Recomendación CIRSOC 301-1.

> **Comentario general del Capítulo H.**
>
> Los Capítulos D, E, F y G del Reglamento incluyen las especificaciones para el proyecto de miembros solicitados solamente a un tipo de solicitación: tracción axil, compresión axil, flexión y corte, respectivamente.
>
> El Capítulo H incluye las especificaciones para el proyecto de miembros sometidos a la combinación de dos o más de las solicitaciones citadas, así como también la posible solicitación adicional de torsión.
>
> Las especificaciones de este Capítulo cubren dos situaciones:
>
> (a) la mayoría de los casos que pueden ser tratados por una expresión de interacción que incluye las relaciones entre la resistencia requerida y la resistencia de diseño para cada solicitación;
>
> (b) los casos donde las tensiones debidas a las solicitaciones aplicadas se suman algebraicamente y se comparan con tensiones límites de fluencia o de pandeo.

## H.1. Miembros de doble y simple simetría solicitados a flexión y a carga axil

> **Comentario C H.1.** Miembros de doble y simple simetría solicitados a flexión y a carga axil. Esta Sección comprende las especificaciones para el proyecto de miembros prismáticos con secciones de doble y de simple simetría, sometidos a la combinación de flexión y compresión o de flexión y tracción. Los típicos miembros incluidos en esta Sección son los perfiles laminados y armados doble Te, canales, tubos de sección circular, secciones cajón, ángulos de alas iguales, secciones macizas circulares o rectangulares y cualquier sección armada por combinación de chapas y/o perfiles de doble o simple simetría.
>
> No incluye a las secciones Te, para las que se debe aplicar la Sección H.2. Las expresiones de interacción combinan la flexión alrededor de uno o ambos ejes geométricos (ejes principales en secciones de simple o doble simetría) con la compresión o tracción axil. Las expresiones de interacción son las mismas incluidas en las Secciones H.1.1 y H.1.2 del Capítulo H del Reglamento CIRSOC 301-2005.
>
> Las expresiones (H.1.1a) y (H.1.1b) son el resultado de clarificar y simplificar expresiones similares usadas en la Especificación AISC-ASD (tensiones admisibles) desde 1961. Un nuevo alcance para la interacción entre flexión y fuerza axil fue introducido en la Especificación AISC-LRFD (1986). En los Comentarios de la Especificación AISC-2010 se presenta una explicación de la teoría que fundamenta las curvas de interacción definidas por las expresiones incluidas en el Reglamento. Las expresiones de interacción son muy versátiles y contemplan las distintas situaciones consideradas para la determinación de las resistencias requeridas y las resistencias de diseño.
>
> Cuando la flexión se produce alrededor de un solo eje, la gráfica de las expresiones de interacción adopta la forma indicada en la Figura C-H.1.1. en la que se representa flexión con compresión.
>
> Las expresiones de interacción permiten también considerar la flexión biaxial anulando el término que contiene a la fuerza axil.

### H.1.1. Miembros de doble y simple simetría solicitados a flexión y a compresión

La interacción de flexión y compresión en miembros de doble simetría y miembros de simple simetría que satisfagan la relación 0,1 ≤ ( I_{yc} / I_y) ≤ 0,9, y que estén solicitados únicamente a flexión alrededor de uno o de ambos ejes geométricos (x y/o y) deberá satisfacer las expresiones (H.1.1a) y (H.1.1b). En esta Sección están incluidas las barras armadas de los Grupos I, II y III, siendo:

I_{yc} el momento de inercia del ala comprimida respecto del eje de simetría y, en cm^4.

I_y el momento de inercia de la sección total respecto del eje de simetría y,en cm^4.

(a) Para $\dfrac{P_u}{\phi P_n} \ge 0{,}2$

$$ \frac{P_u}{\phi P_n} + \frac{8}{9}\left[\frac{M_{ux}}{\phi_b\,M_{nx}} + \frac{M_{uy}}{\phi_b\,M_{ny}}\right] \le 1{,}0 \tag{H.1.1a} $$

(b) Para $\dfrac{P_u}{\phi P_n} < 0{,}2$

$$ \frac{P_u}{2\,\phi P_n} + \left[\frac{M_{ux}}{\phi_b\,M_{nx}} + \frac{M_{uy}}{\phi_b\,M_{ny}}\right] \le 1{,}0 \tag{H.1.1b} $$

siendo:

P_u la resistencia requerida a compresión axil en el miembro determinada con las especificaciones del Capítulo C, en kN.

P_n la resistencia nominal a compresión axil determinada de acuerdo con lo especificado en el Capítulo E, en kN.

M_u la resistencia requerida a flexión en el miembro, determinada de acuerdo con lo especificado en el Capítulo C, en kNm.

M_n la resistencia nominal a flexión determinada de acuerdo con lo especificado en el Capítulo F, en kNm.

x el subíndice relativo al eje de flexión correspondiente al eje principal de mayor inercia, (eje fuerte).

y el subíndice relativo al eje de flexión correspondiente al eje principal de menor inercia, (eje débil).

φ = φ_c el factor de resistencia para compresión = 0,85 (ver la Sección E.1.).

φ_b el factor de resistencia para flexión = 0,90.

• Para miembros sometidos a flexión biaxial se aplicará la expresión (H.1.1b) anulando el término que contiene a la fuerza axil.

• Para la flexión biaxial de tubos circulares sin costura que estén lateralmente no arriostrados a lo largo de su longitud y con condiciones de vínculo tales que el factor de longitud efectiva k sea el mismo en cualquier dirección de flexión, se permite considerar para el dimensionado el momento flector resultante en una dirección $M_{ur} = \sqrt{M_{ux}^2 + M_{uy}^2}$.

> **Comentario C H.1.1.** Miembros de doble y simple simetría solicitados a flexión y a compresión. Las resistencias requeridas P_u (compresión), M_{ux} y M_{uy} serán determinadas por análisis estructural según las especificaciones de la Sección C.1 del Capítulo C.
>
> Los momentos requeridos M_u serán los máximos que se producen en la longitud del miembro.
>
> **Figura C-H.1.1. Expresiones de interacción para vigas-columnas.**
>
> ![](../figuras/fig-C-H.1.1.jpg)
>
> *Descripción de la figura:* diagrama bilineal de $P$ y $M$. Para fuerza axil mayor o igual que $0{,}2\,\phi P_n$: $\dfrac{P_u}{\phi P_n} + \dfrac{8}{9} \cdot \dfrac{M_u}{\phi M_n} = 1$. Para fuerza axil menor: $\dfrac{1}{2}\left[\dfrac{P_u}{\phi P_n}\right] + \dfrac{M_u}{\phi M_n} = 1$. El quiebre está en $0{,}2\,\phi P_n$ y $0{,}9\,\phi_b M_n$ (el original rotula $0{,}9\,\phi_B M_u$ [sic]).
>
> La resistencia nominal a compresión será determinada con las especificaciones del Capítulo E. La resistencia nominal se determinará con la mayor esbeltez efectiva (kL/r) de la barra independientemente de la dirección de la flexión. El factor de longitud efectiva k será el que corresponda considerar según el método de análisis estructural empleado para determinar las resistencias requeridas (por ejemplo método de análisis directo o métodos alternativos del Apéndice 7).
>
> Las resistencias nominales a flexión serán determinadas para cada tipo de miembro según las especificaciones aplicables del Capítulo F.

### H.1.2. Miembros de doble y simple simetría solicitados a flexión y a tracción

La interacción de flexión y tracción en miembros de doble simetría y miembros de simple simetría que satisfagan la relación 0,1 ≤ ( I_{yc} / I_y) ≤ 0,9, y barras armadas de los Grupos I, II y III, y que estén solicitados solamente a flexión alrededor de uno o de ambos ejes geométricos (x y/o y) deberá satisfacer las expresiones (H.1.1a) y (H.1.1b) siendo:

P_u la resistencia requerida a tracción axil en el miembro determinada con las especificaciones del Capítulo C, en kN.

P_n la resistencia nominal a tracción axil determinada de acuerdo con lo especificado en el Capítulo D, en kN.

M_u la resistencia requerida a flexión en el miembro, determinada de acuerdo con lo especificado en el Capítulo C, en kNm.

M_n la resistencia nominal a flexión determinada de acuerdo con lo especificado en el Capítulo F, en kNm.

x el subíndice relativo al eje de flexión correspondiente al eje principal de mayor inercia, (eje fuerte).

y el subíndice relativo al eje de flexión correspondiente al eje principal de menor inercia, (eje débil).

φ = φ_t el factor de resistencia para tracción. Ver la Sección D.2..

φ_b el factor de resistencia para flexión = 0,90.

Se podrá realizar un análisis mas detallado de la interacción entre tracción y flexión en lugar de las expresiones (H.1.1a) y (H.1.1b).

> **Comentario C H.1.2.** Miembros de doble y simple simetría solicitados a flexión y a tracción. Las resistencias requeridas P_u (tracción), M_{ux} y M_{uy} serán determinadas por análisis estructural según las especificaciones de la Sección C.1 del Capítulo C.
>
> Los momentos requeridos M_u serán los máximos que se producen en la longitud del miembro.
>
> No se ha incluido el aumento de C_b por el efecto estabilizante de la tracción en el pandeo lateral, especificado en la versión AISC-2010, por ser su desarrollo muy complejo y a veces de dudosa aplicación y no tener demasiada importancia en el aumento del M_n del miembro.

### H.1.3. Perfiles laminados compactos de doble simetría solicitados a flexión simple y a compresión

Para perfiles laminados compactos de ala ancha de doble simetría con (kL)_z ≤ (kL)_y solicitados a flexión y compresión con momento flector fundamentalmente en un plano (M_{ux} >> M_y), se permite considerar en forma independiente y separada dos estados límite: inestabilidad en el plano y pandeo fuera del plano o pandeo flexo-torsional en lugar de la combinación aproximada especificada en la Sección H.1..

• Para miembros con (M_{uy} / φ_bM_{ny}) ≥ 0,05 se deben aplicar las especificaciones de la Sección H.1.1..

• Para miembros con (M_{uy} / φ_bM_{ny}) < 0,05 o solicitados a flexión simple, se debe aplicar:

(a) Para el estado límite de pandeo en el plano se utilizarán las expresiones (H.1.1a) y (H.1.1b) con (φ_c P_n), M_u y (φ_b M_n) correspondientes al plano de flexión.

(b) Para el estado límite de pandeo fuera del plano y de pandeo flexo-torsional:

$$ \frac{P_u}{\phi_c P_{ny}}\left(1{,}5 - 0{,}5\,\frac{P_u}{\phi_c P_{ny}}\right) + \left(\frac{M_{ux}}{C_b\,\phi_b\,M_{nx}}\right)^2 \le 1{,}0 \tag{H.1.2} $$

siendo:

P_{ny} la resistencia nominal a compresión axil fuera del plano de flexión, en kN.

M_{nx} la resistencia nominal a flexión para pandeo flexo-torsional por flexión alrededor del eje fuerte, determinada según lo especificado en el Capítulo F con C_b= 1,0, en kNm.

C_b el factor de modificación para pandeo flexo-torsional, determinado según la Sección F.1..

> **Comentario C H.1.3.** Perfiles laminados compactos de doble simetría solicitados a flexión simple y a compresión. Para secciones de ala ancha, con doble simetría y solicitadas por momentos flectores alrededor del eje x, las expresiones de interacción lineal (H.1.1) resultan conservadoras para los casos donde el estado límite determinante para fuerza axil de compresión sea el pandeo fuera del plano y el estado límite determinante para flexión sea el pandeo lateral-torsional (Ziemian,2010). La Sección H.1.3. presenta una expresión opcional para verificar la resistencia fuera del plano de la viga-columna.
>
> Las dos curvas de la Figura C-H.1.2. señaladas como expresión (H.1.1) (fuera del plano) y como expresión (H.1.2) (fuera del plano) muestran la diferencia entre las expresiones de interacción bilineal y parabólica para la resistencia fuera del plano de una viga-columna formada por un perfil W27x84 (W678x125 equivalente en mm y Kg/m), L_b= 3,05 m y tensión de fluencia F_y=345 MPa y sometida a un momento flector alrededor del eje fuerte que varía linealmente a lo largo del miembro desde cero hasta un máximo en el otro extremo (C_b=1,67). Además se indica en la mencionada Figura el gráfico de la expresión (H.1.1) de interacción bilineal para pandeo en el plano. Es de hacer notar que el término C_b φ_b M_{nx} puede ser mayor que φ_b M_{px}. La menor ordenada de las curvas de resistencia por pandeo fuera del plano y por pandeo en el plano será la resistencia que define el proyecto.
>
> La expresión (H.1.2) se deduce, desde la forma fundamental, para la resistencia al pandeo lateral-torsional fuera del plano en secciones doble Te de doble simetría que tiene la siguiente estructura:
>
> $$ \left(\frac{M_u}{C_b\,\phi_b\,M_{nx(C_b=1)}}\right)^2 \le \left(1 - \frac{P_u}{\phi_c P_{ny}}\right)\left(1 - \frac{P_u}{\phi_c P_{ez}}\right) \tag{C-H.1.1} $$
>
> La expresión (H.1.2) se obtiene de sustituir una estimación mínima de 2 para la relación entre la resistencia a pandeo torsional elástico y la resistencia nominal a pandeo flexional fuera del plano (P_{ez} / P_{ny}), en secciones W con k_y L_y = k_zL_z. En la especificación AISC 2005 se suponía que la relación (P_{ez} / P_{ny})= ∞ lo que en el desarrollo de la expresión (H.1.2) lleva en ciertos casos a que la resistencia fuera del plano sea sobrestimada.
>
> **Figura C-H.1.2. Comparación entre expresiones de interacción bilineal (expresión (H.1-1) con pandeo fuera del plano), parabólico (expresión (H.1-2) con pandeo fuera del plano) y de interacción bilineal (expresión H.1-1) con pandeo en el plano –caso de un perfil W27x84, $F_y$ = 345 MPa, $L_b$ = 3,05 m, $C_b$ = 1,67).**
>
> ![](../figuras/fig-C-H.1.2.jpg)
>
> *Descripción de la figura:* curvas de $P_u/P_y$ en función de $M_u/M_p$. Expresión H.1.1 en el plano: de 0,9 en el eje vertical a 0,9 en el horizontal, con quiebre cerca de (0,84 ; 0,2). Expresión H.1.1 fuera del plano: de 0,7 a 0,9, con quiebre cerca de (0,78 ; 0,18). Expresión H.1.2 fuera del plano: de 0,7 a alrededor de 0,38 para $M_u/M_p = 1{,}0$. Valores leídos del gráfico, aproximados.
>
> La relación entre las expresiones (H.1.1) y (H.1.2) se muestra en la Figura C-H.1.3. Las curvas relacionan la carga axil requerida P, en ordenadas y el momento requerido M en abcisas, cuando las expresiones de interacción (H.1.1) y (H.1.2) son iguales a la unidad. Los valores positivos de P corresponden a compresión y los negativos a tracción.
>
> Las curvas son para un perfil W16x26 (AISC) con F_y = 345 MPa, una longitud de L = 3,05 m, y sometido a un momento flector uniforme alrededor del eje fuerte (C_b= 1,0). La curva llena en para pandeo en el plano o sea con arriostramientos laterales que impiden el pandeo lateral-torsional. La curva punteada grafica la expresión (H.1.1) cuando no existe arriostramiento lateral entre los extremos de la viga-columna. En la región de tracción axil se modificó la curva con el término $\sqrt{1 + \dfrac{P_d}{P_{ey}}}$ (permitido en la Especificación AISC 2010; no incluido en el Reglamento CIRSOC 301-2017).
>
> La curva segmentada grafica la expresión (H.1.2) para el caso de compresión axil y para el caso de tracción axil grafica la expresión (C-H.1.1) con la relación (P_{ez} / P_{ny}) igual a infinito.
>
> Para un valor dado de fuerza axil P, ya sea en compresión como en tracción, las expresiones (H.1.2) y (C-H.1.1) permiten un mayor momento flector sobre gran parte del rango de aplicación.
>
> **Figura C-H.1.3. Viga columna sometida a fuerza axil de compresión y tracción (valor negativo) (Perfil W16x26 (AISC); $F_y$ = 345 MPa ; L = 3,05 m ; $C_b$ = 1,0).**
>
> ![](../figuras/fig-C-H.1.3.jpg)
>
> *Descripción de la figura:* diagrama de $\phi P_n$ (compresión positiva, tracción negativa) y $\phi M_n$. Línea llena: resistencia en el plano, expresión (H.1.1), entre $\phi P_{nx}$, $\phi M_p$ y $\phi P_y$ en tracción. Línea de trazos largos: resistencia fuera del plano, expresión (H.1.1), desde $\phi P_{ny}$. Línea de trazos cortos: resistencia fuera del plano, expresiones (H.1.2) y (C-H.1.1): pasa por $\phi M_n$, crece con tracción moderada y termina sobre la línea llena.

## H.2. Miembros de sección asimétrica y otros solicitados a flexión y a carga axil

Esta Sección cubre la interacción entre tensiones normales por flexión y por fuerza axil para perfiles no incluidos en la Sección H.1.. Para los perfiles incluidos en la Sección H.1. se permite utilizar las especificaciones de esta Sección en lugar de los especificados en ella.

$$ \left[\frac{f_{ua}}{F_{da}} + \frac{f_{ubw}}{F_{dw}} + \frac{f_{ubz}}{F_{dz}}\right] \le 1{,}0 \tag{H.2.1} $$

siendo:

f_{ua} la tensión normal requerida por carga axil en el punto analizado de la sección transversal, producida por las cargas mayoradas, en MPa.

F_{da} = φF_{cr} la resistencia de diseño axil en términos de tensión, determinada con las especificaciones del Capítulo E para compresión y de la Sección D.2. para tracción, en MPa.

f_{ubw}, f_{ubw} la tensión normal requerida por flexión en el punto analizado de la sección transversal, producida por las cargas mayoradas, en MPa.

$F_{dw},\ F_{dz} = \dfrac{\phi_b\,M_n}{S}$ la tensión normal de diseño por flexión determinada con las especificaciones del Capítulo F. Se usará el módulo resistente elástico S correspondiente al punto analizado y se considerará el signo de la tensión, en MPa.

w el subíndice que indica flexión alrededor del eje principal de mayor momento de inercia.

z subíndice que indica flexión alrededor del eje principal de menor momento de inercia.

φ - φ_c el factor de resistencia para compresión según el Capítulo E, igual a 0,85.

- φ_t el factor de resistencia para tracción según la Sección D.2..

φ_b el factor de resistencia para flexión = 0,90.

La expresión (H.2.1) será evaluada utilizando los ejes principales de inercia para considerar el signo de las tensiones normales producidas por la flexión en los puntos críticos de la sección transveral. Las tensiones normales serán sumadas o restadas a las producidas por la fuerza axil. Para fuerzas de compresión se deberán incluir los efectos de segundo orden de acuerdo con las especificaciones del Capítulo C.

Se permite un análisis mas detallado de la interacción de flexión y tracción en lugar de la aplicación de la expresión (H.2.1).

> **Comentario C H.2.** Miembros de sección asimétrica y otros solicitados a flexión y a carga axil. Las especificaciones de la Sección H.1 son aplicables para vigas-columnas con simetría doble y simple. Además existen muchas formas seccionales que son asimétricas, tales como los ángulos de alas desiguales y cualquier tipo de secciones armadas con chapas y/o perfiles que puedan ser fabricadas. Para estas situaciones la expresión de interacción de la Sección H.1 puede no ser apropiada.
>
> La expresión lineal $\left[\dfrac{f_{ua}}{F_{da}} + \dfrac{f_{ubw}}{F_{dw}} + \dfrac{f_{ubz}}{F_{dz}}\right] \le 1$ provee una forma simple y conservadora para tratar esos problemas. Las letras minúsculas (f) corresponden a las tensiones requeridas por fuerza axil y por flexión, determinadas mediante Análisis Elástico de la estructura debidas a las cargas mayoradas, incluyendo los efectos de segundo orden. Las tensiones en letras mayúsculas (F) son las resistencias de diseño expresadas en términos de tensión y correspondientes a los estados límites de fluencia o pandeo, de ambos el que sea crítico. Los subíndices w y z se refieren a los ejes principales de la sección asimétrica.
>
> Las especificaciones de esta Sección (la expresión (H.2.1)) pueden ser usadas para secciones transversales que puedan calificar para el uso de una expresión de interacción más liberal que la de la Sección H.1.
>
> También se puede utilizar la expresión (H.2.1) para fuerzas axiles de tracción.
>
> La expresión (H.2.1) se presenta con formato de tensiones como una ayuda para poder analizar la situación de los varios puntos que pueden ser críticos en las secciones trasversales asimétricas de los miembros. Para secciones asimétricas sometidas a flexión alrededor de uno o de los dos ejes, la condición crítica será dependiente del signo del momento flector. Esto también se verifica para secciones de simple simetría como secciones Te flexadas alrededor del eje x. Al usar las mismas propiedades elásticas de la sección transversal para determinar tanto las tensiones requeridas como las tensiones de diseño, la relación de momentos flectores será la misma que la relación de tensiones.
>
> La expresión (H.2.1) puede ser usada estrictamente para la interacción del momento crítico de cada uno de los ejes principales en cuyo caso existe una única relación de tensiones para cada punto de la sección transversal pues la relación de momentos y tensiones es la misma. En ese caso se suman las relaciones de tensiones para obtener la condición crítica de las fibras extremas.
>
> El uso estricto de la expresión (H.2.1) resulta generalmente conservador y es la expresión recomendada para el proyecto de, por ejemplo, vigas-columnas de ángulos de alas desiguales. La resistencia de diseño a flexión, en términos de tensión para un punto de la sección en particular, (punta del ala corta, o del ala larga, talón de ángulo) está definida por el momento nominal para pandeo lateral-torsional, para la plastificación o el pandeo local, en correspondencia con el signo de las tensiones requeridas. La verificación con la expresión citada se deberá hacer en las puntas del ala corta, del ala larga y en el talón del ángulo.
>
> Para ciertas combinaciones de cargas requeridas y para algunos perfiles donde las tensiones críticas de diseño pueden variar de ser de compresión o de tracción de un punto a otro de la sección transversal, puede ser conveniente analizar dos relaciones de interacción dependiendo de la intensidad de la solicitación. Esto es permitido para combinación de flexión y tracción según el último párrafo de la Sección H.2.
>
> Como ejemplo para una sección Te traccionada y flexada alrededor del eje x y alrededor del eje y, el dimensionado puede ser definido tanto por la compresión en el ala como por la tracción en el alma. Esta última generada por el momento alrededor del eje x. Si la flexión alrededor de y es relativamente mayor que la de alrededor de x, la relación de tensiones se deberá verificar para la compresión en el ala con la expresión (H.2.1), sumando algebraicamente a la relación de tensión de tracción axil, las relaciones de tensiones de compresión. Sin embargo, si la flexión alrededor de y es pequeña con relación a la de alrededor de x, se deberá verificar la punta del alma pues la solicitación en ella será independiente del momento M_{uy}. La expresión de interacción a aplicar será:
>
> $$ \left[\frac{f_{ua}}{F_{da}} + \frac{f_{ux}}{F_{dx}}\right] \le 1{,}0 $$
>
> En los Comentarios al Capítulo H de la Especificación AISC-2010 se puede consultar otro ejemplo del uso de más de una expresión de interacción para miembros sometidos a combinación de tracción y flexión.

## H.3. Miembros solicitados a torsión y a combinación de torsión, flexión, corte Y/o carga axil

### H.3.1. Resistencia de diseño a torsión de tubos de sección circular (tubos HSS sin costura)

La resistencia de diseño a torsión para tubos de sección circular sin costura, φ_T T_n (kNm), para los estados límite de fluencia por torsión o pandeo por torsión será determinada con:

φ_T = 0,9

T_n la resistencia nominal a la torsión, en kNm.

La resistencia nominal a la torsión, T_n (kNm), se determinará de la siguiente manera:

$$ T_n = F_{cr}\,C\,(10)^{-3} \tag{H.3.1} $$

siendo:

C la constante torsional del tubo, en cm^3, aproximadamente igual a $C = \dfrac{\pi\,(D - t)^2\,t}{2}$. Para expresiones más exactas ver el Anexo II del Reglamento CIRSOC 302-2005.

F_{cr} la tensión crítica de corte por torsión, en MPa.

- F_{cr} será el mayor valor entre:

$$ \frac{1{,}23\,E}{(L/D)^{0{,}5}\,(D/t)^{1{,}25}} \tag{H.3.2a} $$

y

$$ \frac{0{,}6\,E}{(D/t)^{1{,}5}} \tag{H.3.2b} $$

con F_{cr} ≤ 0,6 F_y

L la luz del miembro, en cm.

D el diámetro exterior del tubo, en cm.

t el espesor de la pared del tubo, en cm.

> **Comentario C H.3.1.** Resistencia de diseño a torsión de tubos de sección circular (tubos HSS sin costura). Las especificaciones de esta Sección son las mismas contenidas en el Reglamento CIRSOC 302-2005.
>
> Los tubos son frecuentemente utilizados en la construcción de pórticos espaciales y otras estructuras donde sus elementos estructurales deben resistir momentos torsores significativos.
>
> Al tener los tubos una sección transversal cerrada resultan mucho mas eficientes frente a la torsión que las secciones abiertas como las doble Te o canales. Mientras las tensiones normales y tangenciales debidas al alabeo resultan generalmente significativas en las secciones abiertas, ellas son insignificantes en las secciones cerradas y se puede considerar que el momento torsor total es equilibrado sólo por tensiones tangenciales debidas a la torsión pura o de Saint Venant.
>
> En los tubos se puede suponer que las tensiones tangenciales de la torsión pura se distribuyen uniformemente. Su valor en unidades compatibles será:
>
> τ = ( T_u / C)
>
> siendo:
>
> T_u el momento torsor requerido.
>
> C la constante torsional de corte de la sección transversal.
>
> En el formato de estados límite, el momento torsional resistente nominal será T_n = C. F_{cr}, siendo F_{cr} la tensión crítica de corte.
>
> Para tubos circulares, la constante torsional de corte C será el momento polar de inercia dividido el diámetro externo.
>
> $$ C = \frac{\pi\,(D^4 - D_i^4)}{32\,(D/2)} \cong 0{,}20\,\frac{[D^4 - (D - 2t)^4]}{D} \cong \frac{\pi\,t\,(D - t)^2}{2} \tag{C-H.3.1} $$
>
> siendo:
>
> D el diámetro externo.
>
> D_i el diámetro interno.
>
> Los factores de resistencia utilizados para torsión son los mismos que los definidos para corte por flexión.
>
> La mayor parte de los elementos estructurales tubulares circulares sometidos a torsión son largos o de longitud moderada. Por ello cuando se considere el pandeo local de esos tubos no será aplicable el criterio para cilindros cortos. La resistencia a pandeo local elástica de cilindros largos no es afectada por las condiciones de vínculo extremas por lo que la tensión crítica dada por Galambos (1988; Ziemian, 2010) será:
>
> $$ F_{cr} = \frac{K_t\,E}{(D/t)^{1{,}5}} \tag{C-H.3.2} $$
>
> El valor teórico de K_t es 0,73 pero se recomienda una reducción del 15% para considerar las imperfecciones iniciales (Shilling, 1965), por lo que el valor adoptado será K_t = 0,6.
>
> Shilling (1965), Galambos (1988) y Ziemian (2010), recomiendan una expresión para la tensión crítica local elástica para tubos de longitud moderada ( L > 5,1 D^2 / t) cuando sus extremos no están fijos para el giro:
>
> $$ F_{cr} = \frac{1{,}23\,E}{(L/D)^{0{,}5}\,(D/t)^{1{,}25}} \tag{C-H.3.3} $$
>
> Esta expresión ya incluye el 15% de reducción para considerar las imperfecciones iniciales.
>
> Las expresiones de pandeo local son representadas en la Figura C-H.3.1. con un módulo de elasticidad igual a 200.000 MPa (29.000 ksi).
>
> **Figura C-H.3.1. Tensión crítica de torsión, $F_{cr}$, para tubos circulares.**
>
> ![](../figuras/fig-C-H.3.1.jpg)
>
> *Descripción de la figura:* $F_{cr}$ en ksi en función de $D/t$ (50 a 300), con curvas para $L/D$ = 10, 20, 40 y tubo largo (de trazos) y los límites de fluencia por corte $0{,}6\,F_y$ para $F_y$ = 50 ksi (30 ksi) y 36 ksi (22 ksi). Para $D/t$ = 300, $F_{cr}$ es alrededor de 8,7; 6,2; 4,3 y 3 ksi. Valores leídos del gráfico, aproximados.
>
> Aunque existe alguna inconsistencia en lo relativo a la división entre tubos largos y moderadamente largos, de la observación de la Figura C-H.3.1. surge que la expresión de tensión crítica para tubos con longitud moderada es válida para la mayoría de las longitudes prácticas. Es también evidente que sería antieconómico despreciar el incremento de resistencia torsional para barras de longitud moderada. Por ello se incluye en este Reglamento el efecto de la longitud del tubo para los casos de extremos articulados y se desprecia el incremento de aproximadamente el 10% en la resistencia a pandeo que resulta cuando los extremos están empotrados. El límite en la tensión crítica está planteado para no exceder la tensión de fluencia a corte ( F_{vy} = 0,6 F_y).

### H.3.2. Miembros tubulares de sección circular sometidos a combinación de torsión, corte, flexión y carga axil

• Cuando la resistencia requerida a torsión, T_u, sea menor o igual que el 20% de la resistencia de diseño a torsión, T_d (φ_T T_n), los efectos torsionales serán despreciados y la interacción entre torsión, corte, flexión y/o carga axil será verificada según las especificaciones de la Sección H.1..

• Cuando la resistencia requerida a torsión, T_u, sea mayor que el 20% de la resistencia de diseño a torsión, T_d (φ_T T_n), la interacción entre torsión, corte, flexión y/o carga axil será verificada en la sección considerada mediante la siguiente expresión:

$$ \left(\frac{P_u}{P_d} + \frac{M_{ux}}{M_{dx}}\right) + \left(\frac{V_u}{V_d} + \frac{T_u}{T_d}\right)^2 \le 1{,}0 \tag{H.3.3} $$

siendo:

P_u la resistencia axil requerida producida por las acciones mayoradas determinada con las especificaciones del Capítulo C, en kN.

P_d = φ P_n la resistencia de diseño a fuerza axil determinada por las especificaciones del Capítulo E para compresión y del Capítulo D para tracción, en kN.

M_{ux} la resistencia a flexión requerida producida por las acciones mayoradas determinada con las especificaciones del Capítulo C, en kNm.

M_{dx} = φ M_{nx} el menor valor entre (φ F_y S_x 10^{-3}) y la resistencia de diseño a flexión determinada por las especificaciones del Capítulo F, en kNm.

S_x el módulo elástico de la sección transversal referido al eje de flexión, en cm^3.

V_u la resistencia a corte requerida producida por las acciones mayoradas determinada con las especificaciones del Capítulo C, en kN.

V_d = φ_v V_n la resistencia de diseño a corte determinada por las especificaciones del Capítulo G, en kN.

T_u la resistencia requerida a torsión producida por las acciones mayoradas determinada con las especificaciones del Capítulo C, en kNm.

T_d = φ_T T_n la resistencia de diseño a torsión determinada por las especificaciones de la Sección H.3.1., en kNm.

> **Comentario C H.3.2.** Miembros tubulares de sección circular sometidos a combinación de torsión, corte, flexión y carga axil. Las especificaciones de esta Sección son las mismas contenidas en el Reglamento CIRSOC 302-2005.
>
> Se han propuesto diversas formas de expresión de la interacción para combinaciones de acciones que producen tensiones normales y tangenciales. En una primera forma usual la tensión normal y la tensión tangencial son combinadas elípticamente con la suma de sus cuadrados (Felton y Dobbs, 1967):
>
> $$ \left(\frac{f}{F_{cr}}\right)^2 + \left(\frac{f_v}{F_{crv}}\right)^2 \le 1 \tag{C-H.3.4} $$
>
> En una segunda forma se utiliza la primera potencia de la tensión normal
>
> $$ \left(\frac{f}{F_{cr}}\right) + \left(\frac{f_v}{F_{crv}}\right)^2 \le 1 \tag{C-H.3.5} $$
>
> Estas expresiones se representan en la Figura C-H.3.2. La segunda expresión es más conservadora, aunque no demasiado (Shilling, 1965), y es la base para la expresión de interacción usada en el Reglamento, en el formato de estados límites:
>
> $$ \left(\frac{P_u}{P_d} + \frac{M_{ux}}{M_{dx}}\right) + \left(\frac{V_u}{V_d} + \frac{T_u}{T_d}\right)^2 \le 1{,}0 \tag{C-H.3.6} $$
>
> Los efectos de la flexión y de la fuerza axil se combinan linealmente y ellos se combinan con el cuadrado de la combinación lineal de los efectos del corte y de torsión. Cuando esté presente la fuerza axil, la resistencia requerida a flexión M_u se deberá obtener por análisis de segundo orden cuando la fuerza axil sea de compresión y se podrá obtener de la misma manera cuando sea de tracción. Como la interacción se basa en la combinación de tensiones elásticas, la resistencia nominal a flexión, M_n, no podrá superar el momento elástico, M_y.
>
> Cuando las tensiones normales debidas a las cargas axiales y a la flexión sean nulas, el cuadrado de la suma de las relaciones de tensiones cortantes debidas al corte y a la torsión subestimara la interacción real. Más confiable será no elevar al cuadrado dicha suma.
>
> **Figura C-H.3.2. Interacción de tensiones normales y tangenciales.**
>
> ![](../figuras/fig-C-H.3.2.jpg)
>
> *Descripción de la figura:* curvas de $f_v/F_{vcr}$ en función de $f/F_{cr}$, entre 1,0 y 1,0: la exterior es $\left[\dfrac{f}{F_{cr}}\right]^2 + \left[\dfrac{f_v}{F_{vcr}}\right]^2 \le 1$ y la interior $\left[\dfrac{f}{F_{cr}}\right] + \left[\dfrac{f_v}{F_{vcr}}\right]^2 \le 1$.

### H.3.3. Miembros no tubulares sometidos a combinación de torsión, corte, flexión y carga axil

La resistencia de diseño del miembro, φ F_n (MPa), expresada en términos de tensión, deberá ser mayor o igual que la resistencia requerida, expresada en términos de tensión normal f_{un}, o tensión de corte f_{uv}, determinadas ambas mediante análisis estructural global y seccional elástico cuando la estructura esté sometida a las acciones mayoradas.

(a) Para el estado límite de plastificación bajo tensiones normales:

$$ f_{un} \le \phi F_n = \phi F_y \tag{H.3.4} $$

φ = 0,90

(b) Para el estado límite de plastificación bajo tensiones de corte:

$$ f_{uv} \le \phi F_n = 0{,}6\,\phi F_y \tag{H.3.5} $$

φ = 0,90

(c) Para el estado límite de pandeo:

$$ f_{un} \text{ ó } f_{uv} \le \phi F_n = \phi_c F_{cr} \quad \text{el que resulte aplicable} \tag{H.3.6} $$

φ_c = 0,85

Se permiten algunas plastificaciones locales restringidas, adyacentes a áreas que permanezcan elásticas.

> **Comentario C H.3.3.** Miembros no tubulares sometidos a combinación de torsión, corte, flexión y carga axil. Esta Sección cubre todos los casos no cubiertos por las otras Secciones del Capítulo H. Los ejemplos son las vigas armadas de sección asimétrica o de forma irregular. Las resistencias requeridas en términos de tensión serán determinadas mediante análisis elástico basado en las teorías establecidas de mecánica estructural. Los tres estados límites a considerar y las respectivas resistencias nominales en términos de tensión serán los siguientes:
>
> (1) Fluencia bajo Tensión Normal - F_y.
>
> (2) Fluencia bajo tensión de Corte - 0,6 F_y.
>
> (3) Pandeo por tensión normal o de corte - F_{cr}.
>
> En muchos casos será suficiente considerar las tensiones normales y las de corte en forma separada porque los valores máximos muchas veces no ocurrirán en la misma sección del miembro. La Guía AISC de Diseño Nº 9 (Torsional Analysis of Structural Steel Members) (Seaburg y Carter, 1997) presenta una completa discusión sobre el análisis torsional de perfiles abiertos.

## H.4. Resistencia a la rotura de alas con agujeros sometidas a tracción y flexión

En la ubicación de los agujeros para bulones en alas de miembros sometidas a tracción por la combinación de fuerza axil de tracción y de flexión alrededor del eje fuerte, la resistencia a rotura por tracción del ala deberá ser verificada con la expresión (H.4.1). Se deberá verificar por separado cada ala que resulte sometida a tracción por la combinación de flexión y tracción.

$$ \frac{P_u}{P_d} + \frac{M_{ux}}{M_{dx}} \le 1{,}0 \tag{H.4.1} $$

siendo:

P_u la resistencia axil requerida producida por las acciones mayoradas determinada con las especificaciones del Capítulo C, en kN.

P_d = φ_c P_n la resistencia de diseño a fuerza axil para el estado límite de rotura por tracción determinada por las especificaciones de la Sección D.2.(b)., en kN.

M_{ux} la resistencia a flexión requerida producida por las acciones mayoradas determinada con las especificaciones del Capítulo C, en kNm.

M_{dx} = φ_b M_n la resistencia de diseño a flexión determinada por las especificaciones de la Sección F.13.1. o el momento plástico M_p determinado sin considerar los agujeros, lo que sea aplicable, en kNm.

φ_c el factor de resistencia para rotura por tracción = 0,75.

φ_b el factor de resistencia para flexión = 0,90.

> **Comentario C H.4.** Resistencia a la rotura de alas con agujeros sometidas a tracción y flexión. La expresión (H.4.1) se incorpora para evaluar el estado límite de rotura en tracción de las alas de vigas-columnas. Estas especificaciones son solo aplicables en casos donde existan uno o más agujeros en el ala que está sometida a tracción neta bajo los efectos combinados de flexión y fuerza axil. Cuando las tensiones debidas a la flexión y las debidas a la fuerza axil sean de tracción, su efecto será aditivo. Cuando las tensiones sean de signo opuesto el efecto de tracción será reducido por la compresión.

## H.5. Barras armadas de grupos IV y V sometidas a compresión y flexión

Si una barra armada de los Grupos IV o V está sometida a un esfuerzo axil requerido, P_u, a un momento flector requerido, M_u, y a un esfuerzo de corte requerido, V_u, se utilizarán para su dimensionamiento y verificación los procedimientos especificados en la Sección E.6.3. con las siguientes modificaciones y agregados:

(a) Se modifica el momento M_s (kNm) dado por las expresiones (E.6.4) y (E.6.15) por la siguiente expresión :

$$ M_s = \frac{\left(P_u\,e_o\,(10)^{-2} + M_u\right)}{1 - \dfrac{P_u}{P_{cm}}} \tag{H.5.1} $$

M_u el mayor valor del momento flector requerido determinado a lo largo de la barra según las especificaciones del Capítulo C, en kNm.

P_{cm} dado por las expresiones (E.6.6) y (E.6.16) con el factor de longitud efectiva k que corresponda según el método de análisis empleado para determinar M_u, en kN.

k el factor de longitud efectiva será = 1,0 si el M_u fue determinado por el método de análisis directo.

= 1,0 si el M_u fue determinado por el método de análisis de primer orden.

= al valor que resulte de considerar el efecto P-Δ cuando corresponda si el M_u fue determinado por el método de la longitud efectiva.

(b) En barras armadas del Grupo IV cuando la barra armada tenga eje material y la flexión se produzca sólo alrededor del eje libre, la determinación de la resistencia de diseño local a compresión de la barra P_{d1}, se hará con el mayor factor de esbeltez resultante entre el λ_{c1} determinado según la Sección E.6.3.1. y el λ_c correspondiente al pandeo alrededor del eje material.

(c) En barras armadas del Grupo IV cuando la barra armada tenga eje material y la flexión se produzca sólo alrededor del eje material, en la determinación de la resistencia de diseño a compresión axil, P_d, del cordón para la verificación especificada en el Capítulo H, se considerará la posibilidad de pandeo en ambas direcciones, adoptándose el menor valor resultante. Para el pandeo alrededor del eje libre se adoptará la esbeltez modificada λ_m o la que resulte de la longitud de pandeo local con kL_1 = a, la que sea mayor. Para el pandeo alrededor del eje material se adoptará la longitud de pandeo kL correspondiente a esa dirección.

(d) En barras armadas del Grupo IV con los dos ejes libres y cuando la flexión se produzca alrededor de sólo uno de ellos (por ejemplo el eje x), el esfuerzo axil requerido en cada barra P_{u1} (kN) será:

$$ P_{u1} = \frac{P_u}{n} + \frac{M_{sx}}{v_{1x}\,h_x}\,(10^2) + \frac{M_{sy}}{n_{1y}\,h_y}\,(10^2) \tag{H.5.2} $$

*Nota de transcripción:* el original imprime $v_{1x}$ [sic]; en la expresión (H.5.3), de la misma forma, dice $n_{1x}$.

donde M_{sx} (kNm) se determinará con la expresión (H.5.1) (considerando el momento M_{ux} y la excentricidad e_{ox}) y M_{sy} (kNm) con la expresión (E.6.4) (considerando la excentricidad e_{oy}).

(e) En barras armadas del Grupo V cuando la barra tenga eje material y la flexión se produzca sólo alrededor del eje libre, en la determinación de la resistencia de diseño local a compresión axil, P_{d1}, para la verificación especificada en el Capítulo H, se considerará la posibilidad de pandeo en ambas direcciones, adoptándose el menor valor resultante. Para el pandeo alrededor del eje paralelo al eje libre se adoptará como longitud de pandeo kL_1 = a. Para el pandeo alrededor del eje material se adoptará la longitud de pandeo kL correspondiente a esa dirección.

(f) En barras armadas del Grupo V cuando la barra armada tenga eje material y la flexión se produzca sólo alrededor del eje material, en la determinación de la resistencia de diseño a compresión axil, P_d, del cordón para la verificación especificada en el Capítulo H, se considerará la posibilidad de pandeo en ambas direcciones, adoptándose el menor valor resultante. Para el pandeo alrededor del eje libre se adoptará la esbeltez modificada, λ_m, o la que resulte de la longitud de pandeo local con kL_1 = a, de ambas la que resulte mayor. Para el pandeo alrededor del eje material se adoptará la longitud de pandeo kL correspondiente a esa dirección.

(g) En barras armadas del Grupo V con los dos ejes libres y cuando la flexión se produzca alrededor de sólo uno de ellos (por ejemplo el eje x), el esfuerzo axil requerido en cada barra P_{u1} (kN) será:

$$ P_{u1} = \frac{P_u}{n} + \frac{M_{sx}}{n_{1x}\,h_x}\,(10^2) + \frac{M_{sy}}{n_{1y}\,h_y}\,(10^2) \tag{H.5.3} $$

donde M_{sx} (kNm) se determinará con la expresión (H.5.1) (considerando el momento M_{ux} y la excentricidad e_{ox}) y M_{sy} (kNm) con la expresión (E.6.15) (considerando la excentricidad e_{oy}).

La barra se verificará con el Capítulo H sometida a la compresión P_{u1} y a los momentos flexores M_{u1x} y M_{u1y} resultantes de los esfuerzos de corte V_{eux} y V_{euy}.

(h) Se modifica el esfuerzo de corte requerido, V_{eu}, utilizado para el dimensionamiento y verificación de los enlaces en las barras armadas del Grupo IV, y de los cordones y presillas en las barras armadas del Grupo V, de la siguiente forma:

• Barras armadas del Grupo IV.

La expresión (E.6.10) se reemplaza por:

$$ V_{eu} = \beta\,P_u + V_u \quad (\text{kN}) \tag{H.5.4} $$

• Barras armadas del Grupo V.

La expresión (E.6.17) se reemplaza por:

$$ V_{eu} = \beta_1\,P_u + V_u \quad (\text{kN}) \tag{H.5.5} $$

La expresión (E.6.18) se reemplaza por:

$$ V_{eu1} = \beta_2\,P_u + V_u \quad (\text{kN}) \tag{H.5.6} $$

siendo:

V_u el mayor valor del esfuerzo de corte requerido a lo largo de la barra por las acciones mayoradas, en kN.

> **Comentario C H.5.** Barras armadas de grupos IV y V sometidas a compresión y flexión. El método planteado es aproximado y se basa en agregar al momento resultante de la excentricidad inicial supuesta, el mayor momento requerido actuante en toda la longitud de la barra, producido por las acciones mayoradas. Este momento resultante es amplificado utilizando la carga de Euler como para las columnas armadas sometidas a compresión axil, con el factor k correspondiente a la deformada de la barra según sus condiciones de vínculo y el método de análisis utilizado para determinar los momentos requeridos. Las restricciones extremas de la barra y la ubicación de la sección donde se produce el máximo momento determinarán la mayor o menor aproximación a la solicitación real. El adoptar el mayor momento producido en toda la barra y el factor k resultante de las condiciones de vínculo y del método de análisis según el Capítulo C, cubre conservadoramente las distintas situaciones posibles.
>
> Las fuerzas de corte que solicitan los enlaces, se deben dimensionar adicionando al corte producido por la deformada, el mayor esfuerzo de corte en la barra generado por las acciones mayoradas.
