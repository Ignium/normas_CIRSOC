# Capítulo F. Proyecto de vigas y otros miembros en flexión

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 127–161; del PDF de Comentarios: 109–135.*

Las especificaciones de este Capítulo son aplicables a miembros prismáticos sometidas a flexión simple alrededor de un eje principal.

Para que haya flexión simple el miembro debe estar cargado en un plano paralelo a un eje principal que pase por el centro de corte, o tener restringidos a la torsión los puntos de aplicación de la carga y los apoyos.

Su contenido está organizado de la siguiente manera:

- F.1. Especificaciones generales

- F.2. Miembros de secciones compactas doble Te de doble simetría y canales, flexados alrededor de su eje fuerte

- F.3. Miembros de sección doble Te de doble simetría y canales con almas compactas y alas no compactas o esbeltas, flexados alrededor de su eje fuerte

- F.4. Otros miembros de sección doble Te con almas compactas o no compactas, canales con almas no compactas, todos con alas compactas, no compactas o esbeltas y flexados alrededor de su eje fuerte.

- F.5. Miembros de sección doble Te de simple y doble simetría con almas esbeltas flexados alrededor de su eje fuerte

- F.6. Miembros de seccion doble te y canales, flexados alrededor de su eje débil

- F.7. Secciones cajón simétricas con alas compactas, no compactas y esbeltas y con almas compactas y no compactas, flexadas alrededor de un eje de simetría

- F.8. Perfiles tubulares sin costura de sección circular

- F.9. Secciones Te y ángulos dobles en unión continua, cargadas en el plano de simetría

- F.10. Miembros de Ángulo simple

- F.11. Barras macizas de sección rectangular y circular

- F.12. Miembros con secciones asimétricas

- F.13. Requisitos dimensionales para vigas y vigas armadas.

• Para el Proyecto de miembros por corte ver el Capítulo G.

• Para miembros sometidos a flexión biaxil o a combinación de flexión y esfuerzo axil ver Secciones H.1. y H.3..

• Para miembros sometidos a torsión y a combinación de torsión, flexión, corte y/o fuerza axil ver Sección H.3..

• Para miembros sometidos a acciones cíclicas (fatiga) ver el Apéndice 3.

• Para miembros flexados con alma de altura variable ver la Recomendación CIRSOC 301- 1.

## F.1. Especificaciones generales

La resistencia de diseño a flexión, φ_bM_n (kNm), será determinada de la siguiente manera:

(1) φ_b = 0,9 Para todos los casos incluidos en este Capítulo.

M_n la resistencia nominal a flexión determinada de acuerdo con las Secciones F.2. a F.12..

(2) Las especificaciones de este Capítulo se basan en que los puntos de apoyo de los miembros flexados están restringidos contra la rotación alrededor del eje longitudinal del miembro.

(3) Para todos los casos de miembros con secciones de doble simetría y para los miembros con secciones de simple simetría con deformada con simple curvatura se tomará:

$$ C_b = \frac{12{,}5\,M_{máx}}{2{,}5\,M_{máx} + 3\,M_A + 4\,M_B + 3\,M_C} \tag{F.1.1} $$

siendo:

C_b el factor de modificación para el estado límite de pandeo lateral-torsional para diagramas de momento flector no uniformes, cuando están restringidos al vuelco ambos extremos del segmento de viga no arriostrado.

M_{máx} el valor absoluto del máximo momento flector en el segmento no arriostrado, en kNm.

M_A el valor absoluto del momento flector en la sección ubicada a un cuarto (1/4) de la luz del segmento no arriostrado, en kNm.

M_B el valor absoluto del momento flector en la sección ubicada a la mitad (1/2) de la luz del segmento no arriostrado, en kNm.

M_C el valor absoluto del momento flector en la sección ubicada a tres cuartos (3/4) de la luz del segmento no arriostrado, en kNm.

Se permite adoptar conservadoramente un valor C_b = 1 para todos los casos de diagramas de momento flector.

Para miembros en voladizo, cuando el extremo libre no esté arriostrado, se deberá tomar C_b= 1 para todos los casos, cualquiera sea el diagrama de momento flector en el voladizo.

(4) Para miembros con secciones de simple simetría con deformada de doble curvatura el estado límite de pandeo lateral-torsional deberá ser verificado para ambas alas. La resistencia de diseño a flexión deberá ser mayor o igual que el máximo momento flector (resistencia requerida) que produce compresión en el ala considerada.

> **Comentario C F.1.** Especificaciones generales. Las especificaciones de este Capítulo son aplicables a miembros sometidos a flexión simple y flexados alrededor de un eje principal de inercia de su sección transversal. Existe flexión simple cuando el plano de carga pasa por el centro de corte y es paralelo a un eje principal de inercia o cuando están restringidos a torsión los puntos de aplicación de las cargas y los apoyos.
>
> En general los Estados límite últimos debidos a la acción del momento flector para la flexión simple son:
>
> (1) Plastificación.
>
> (2) Pandeo lateral-torsional.
>
> (3) Pandeo local del ala (PLF).
>
> (4) Pandeo local del alma (PLW).
>
> En función de las condiciones de arriostramiento para pandeo lateral-torsional, de la forma seccional, y de la esbeltez local de alas y almas del miembro, alguno o algunos de los estados límite citados no son aplicables. En las Secciones F.2 a F.12 se analizan los estados límite aplicables para distintas formas seccionales, distintas condiciones de arriostramiento para pandeo lateral-torsional, diferentes situaciones de esbeltez de alas y almas, y para la flexión alrededor de uno u otro eje principal de inercia de la sección transversal.
>
> Para determinar la resistencia de diseño a flexión M_d, se adopta para todos los casos un factor de resistencia φ_b = 0,9 dado que el grado de incertidumbre en la determinación de la resistencia nominal a flexión es reducido.
>
> Para que se pueda desarrollar la capacidad del miembro a pandeo lateral-torsional es necesario que en los puntos de apoyo de los miembros se tenga impedida la rotación del miembro alrededor de su eje longitudinal.
>
> Las expresiones básicas para obtener el momento crítico elástico o la tensión crítica elástica de pandeo lateral-torsional están basadas en la hipótesis de que el momento flector es uniforme a lo largo de la longitud lateralmente no arriostrada, L_b. Cuando el diagrama de momentos en el segmento no arriostrado es distinto del uniforme, aumenta la capacidad del miembro a pandeo lateral-torsional. La influencia del diagrama de momentos flectores es considerada a través del factor de modificación C_b.
>
> En la Especficación AISC a partir de 1961 se usó para calcular C_b la siguiente expresión:
>
> $$ C_b = 1{,}75 + 1{,}05\left(\frac{M_1}{M_2}\right) + 0{,}3\left(\frac{M_1}{M_2}\right)^2 \tag{C-F.1.1} $$
>
> siendo:
>
> M_1 el menor momento en el extremo de la longitud no arriostrada, en kNm.
>
> M_2 el mayor momento en el extremo de la longitud no arriostrada, en kNm.
>
> (M_1 / M_2) valor positivo cuando los momentos producen doble curvatura y negativo cuando producen simple curvatura.
>
> Sin embargo, esta expresión fue deducida, y por ello solo es aplicable, para diagramas de momento con variación lineal entre puntos arriostrados, lo que rara vez ocurre en la práctica. Esta expresión provee un límite inferior a las soluciones desarrolladas por Salvadori (1956).
>
> La expresión (C-F.1.1) puede ser fácilmente mal interpretada y por ende mal aplicada, para diagramas de momento que no presenten una variación lineal en el segmento no arriostrado. Kirby y Nethercot (1979) presentaron una expresión para C_b que podía ser aplicada a varias formas de diagramas de momento dentro del segmento no arriostrado. La expresión presentada ha sido ligeramente modificada resultando la expresión (C-F.1.2) (expresión (F.1.1) del Reglamento):
>
> $$ C_b = \frac{12{,}5\,M_{max}}{2{,}5\,M_{max} + 3\,M_A + 4\,M_B + 3\,M_C} \ge 1{,}0 \tag{C-F.1.2} $$
>
> Esta expresión da una solución más precisa para vigas con apoyos fijos y da aproximadamente los mismos valores que la expresión (C-F.1.1) para diagramas de momento con variación lineal. Muestra también una buena aproximación con los resultados de aplicar expresiones más precisas, pero también mas complejas, desarrolladas para otras formas del diagrama de momentos en el segmento no arriostrado (Ziemian, 2010). La expresión (C-F.1.2) utiliza los valores absolutos de los momentos correspondientes a los cuartos del tramo y el máximo momento existente en el tramo. Es aceptable el uso de la expresión (C-F.1.1) para calcular C_b para diagramas de momento con variación lineal dentro del segmento no arriostrado.
>
> Cuando el diagrama de momentos sea uniforme resulta C_b = 1,0.
>
> En la Figura C-F.1.1 se observa la relación entre los C_b para diagramas de momentos lineales determinados por las expresiones (C-F.1.1) y (C-F.1.2)
>
> **Figura C-F.1.1. Coeficiente $C_b$ en vigas prismáticas para diagramas de momento lineales.**
>
> ![](../figuras/fig-C-F.1.1.jpg)
>
> *Descripción de la figura:* $C_b$ en función de $M_1/M_2$, de +1,0 a −1,0. Línea llena: $C_b = 1{,}75 + 1{,}05\,(M_1/M_2) + 0{,}3\,(M_1/M_2)^2 \le 2{,}3$. Línea de trazos: $C_b = \dfrac{12{,}5\,M_{máx}}{2{,}5\,M_{máx} + 3\,M_A + 4\,M_B + 3\,M_C}$. Las dos dan alrededor de 2,25 para +1,0 y 1,0 para −1,0. La de trazos es algo menor entre 0 y −1,0.
>
> El C_b dado por la expresión (C-F.1.2) es aplicable para secciones doblemente simétricas (para las que fue desarrollado) y debe ser corregido para aplicarlo en secciones de simple simetría. Trabajos realizados por Helwig y otros (1997) sobre el comportamiento de vigas de sección doble Te de simple simetría sometidas a cargas gravitatorias dieron como resultado la siguiente expresión:
>
> $$ C_b = \left[\frac{12{,}5\,M_{máx}}{2{,}5\,M_{máx} + 3\,M_A + 4\,M_B + 3\,M_C}\right] R_m \le 3{,}0 \tag{C-F.1.3} $$
>
> Para flexión con simple curvatura: R_m = 1,0
>
> Para flexión con doble curvatura:
>
> $$ R_m = 0{,}5 + 2\left(\frac{I_{ytop}}{I_y}\right)^2 \tag{C-F.1.4} $$
>
> siendo:
>
> I_{ytop} el momento de inercia del ala superior (comprimida) respecto del eje de simetría, en cm^4.
>
> I_y el momento de inercia de la sección completa respecto del eje de simetría, en cm^4.
>
> La expresión (C-F.1.3) fue desarrollada para vigas horizontales con carga gravitatoria, por lo que el ala superior se define como el ala situada por encima del centro de gravedad. En la expresión (C-F.1.3), el término entre corchetes es idéntico al de la expresión (C-F.1.2) y R_m es un factor modificador para secciones de simple simetría. Será mayor que 1,0 cuando el ala superior sea la más grande y menor que 1,0 cuando el ala superior sea la más pequeña.
>
> En secciones de simple simetría con doble curvatura por flexión, la resistencia nominal a pandeo lateral-torsional deberá ser determinada tratando en forma separada cada ala como el ala comprimida y comparando la resistencia de diseño resultante con la resistencia requerida que produce compresión en el ala considerada.
>
> El factor C_b está definido para el segmento comprendido entre puntos arriostrados y no entre puntos de inflexión. Sin embargo se presentan muchas situaciones donde una viga flexionada con doble curvatura tiene una de sus alas arriostrada en forma continua, como por ejemplo por un sistema de viguetas poco espaciadas, rígido en su plano o por chapas conformadas de acero con rigidez en su plano. Pese a que el arriostramiento lateral produce un confinamiento significativo a una de las alas, el otro ala puede pandear lateralmente por la compresión debida a la flexión que produce la doble curvatura de la deformada. Para estos casos se han desarrollado una variedad de expresiones para C_b en función del tipo de carga, del diagrama de momentos y las condiciones de apoyo. Por ejemplo, para vigas con carga gravitatoria y con el ala superior lateralmente arriostrada en forma continua se desarrolló la siguiente expresión (Yura, 1995; Yura y Helwig, 2009):
>
> $$ C_b = 3{,}0 - \frac{2}{3}\left(\frac{M_1}{M_o}\right) - \frac{8}{3}\left[\frac{M_{CL}}{(M_o + M_1)*}\right] \tag{C-F.1.5} $$
>
> siendo:
>
> M_o el momento en el extremo de la longitud no arriostrada que produce la mayor compresión en el ala inferior, en kNm.
>
> M_1 el momento en el otro extremo de la longitud no arriostrada, en kNm.
>
> M_{CL} el momento en la mitad de la longitud no arriostrada, en kNm.
>
> (M_o + M_1)* = M_o si M_1 es positivo.
>
> El asterisco en el último término de la expresión (C-F.1.5) indica que M_1 se debe considerar igual a cero si M_1 es positivo.
>
> La longitud lateralmente no arriostrada se define como la distancia entre puntos donde el giro de la sección transversal está impedido.
>
> La convención de signos para los momentos se ilustra en la Figura (C-F.1.2).
>
> **Figura C-F.1.2. Convención de signos de momentos para la expresión (C-F.1.5).**
>
> ![](../figuras/fig-C-F.1.2.jpg)
>
> *Descripción de la figura:* tramo de viga de longitud $L_b$ con el ala superior arriostrada en forma continua y carga hacia abajo. En los extremos actúan los momentos $M_0$ y $M_1$. El momento negativo se dibuja hacia arriba del eje y el positivo hacia abajo. $M_{CL}$ es el momento en el centro.
>
> En el ejemplo indicado en la Figura C-F.1.3. y considerando el diagrama de momentos representado, el valor de C_b resulta:
>
> $$ C_b = 3{,}0 - \frac{2}{3}\left(\frac{+200}{-100}\right) - \frac{8}{3}\left(\frac{+50}{-100}\right) = 5{,}67 $$
>
> (M_o + M_1)* se toma = M_o por ser M_1 positivo.
>
> El valor de C_b= 5,67 puede ser usado para determinar la resistencia nominal a pandeo lateral-torsional de la viga para una longitud L_b= 6,10 m, definida por la posición de los puntos donde está impedido el giro o el desplazamiento lateral de ambas alas.
>
> **Figura C-F.1.3. Diagrama de momentos para el ejemplo de aplicación de la expresión (C-F.1.5).**
>
> ![](../figuras/fig-C-F.1.3.jpg)
>
> *Descripción de la figura:* la misma viga, de 610 cm, con diagrama lineal de momentos: −100 en el extremo de $M_0$, +50 en el centro y +200 en el extremo de $M_1$.
>
> Un problema de pandeo similar ocurre en vigas de techo que son levantadas por la acción del viento. La cubierta de chapa metálica debidamente proyectada generalmente arriostra en forma continúa el ala superior de la viga. Pero la succión del viento genera momentos que comprimen el ala inferior de la viga pudiendo producirse el pandeo lateral de la misma. En la Figura C-F.1.4. se presentan tres situaciones posibles que dependen del signo de los momentos producidos por la acción del viento (Yura y Helwig, 2009). La convención de signos es la misma indicada en la Figura C-F.1.2. La longitud L_b se define por la posición de los puntos donde esté impedido el giro o el desplazamiento lateral de ambas alas.
>
> **Figura C-F.1.4. Factores $C_b$ para cargas de succión en vigas con ala superior con arriostramiento continuo.**
>
> ![](../figuras/fig-C-F.1.4.jpg)
>
> | Caso | $C_b$ |
> |---|---|
> | A: Los momentos extremos son positivos o nulos | $2{,}0 - \dfrac{(M_0 + 0{,}6\,M_1)}{M_{CL}}$ |
> | B: El momento en un extremo es negativo ($M_0$) | $\dfrac{(2\,M_1 - 2\,M_{CL} + 0{,}165\,M_0)}{0{,}5\,M_1 - M_{CL}}$ |
> | C: Ambos momentos extremos son negativos | $2{,}0 - \dfrac{(M_0 + M_1)}{M_{CL}}\left[0{,}165 + \dfrac{1}{3}\,\dfrac{M_1}{M_0}\right]$ |
>
> *Descripción de la figura:* viga de longitud $L_b$ con succión sobre el ala superior arriostrada, rotación restringida en los extremos y el diagrama de momentos de cada caso, con $M_0$, $M_1$ y $M_{CL}$.

## F.2. Miembros de secciones compactas doble Te de doble simetría y canales, flexados alrededor de su eje fuerte

Las especificaciones de esta Sección se aplican a miembros de sección doble te de doble simetría y a canales flexados alrededor del eje fuerte, y con alas y almas compactas para flexión, tal como se definen en la Sección B.4.1..

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límites de plastificación y pandeo lateral-torsional.

> **Comentario C F.2.** Miembros de secciones compactas doble Te de doble simetría y canales flexados alrededor de su eje fuerte. La Sección F.2. es aplicable a secciones doble Te de doble simetría y a canales de sección compacta. Por ello los únicos estados límite aplicables son:
>
> (a) Plastificación.
>
> (b) Pandeo lateral-torsional.
>
> Para los perfiles incluidos en esta Sección se ha mantenido la metodología y las expresiones de aplicación contenidas en el Capítulo F del Reglamento CIRSOC 301-2005 en lugar de adoptar las contenidas en la Especificación AISC-2010. Al final del Comentario de esta Sección se dan las razones para ello.
>
> Para el Estado límite de plastificación, el momento nominal a flexión será el momento plástico M_p de la sección transversal. Si la sección tiene un factor de forma grande (factor de forma = relación entre el momento plástico M_p y el momento elástico M_y o sea el correspondiente a la plastificación de la fibra más alejada del eje neutro) y es dimensionada para alcanzar el M_p con cargas mayoradas, se puede producir una deformación inelástica significativa bajo cargas de servicio.
>
> Limitando la resistencia nominal a 1,5 M_y cuando la resistencia requerida es debida a las acciones mayoradas, queda controlada la intensidad de la deformación inelástica bajo cargas de servicio para secciones que tengan factores de forma mayores que 1,5. Si bien las formas seccionales cubiertas por esta Sección difícilmente tengan la relación Z/S mayor que 1,5, se ha mantenido esta exigencia especificada en el Reglamento CIRSOC 301-2005 para cubrir eventuales casos de secciones armadas. Esta condición fue eliminada en la Especificación AISI-2010 porque en ella se hace hincapié en las secciones laminadas pues la variedad disponible en el mercado estadounidense hace innecesario la utilización de secciones armadas compactas.
>
> La exigencia citada no está destinada a limitar el momento plástico en secciones híbridas con el acero del alma de menor tensión de fluencia que la del acero del ala. La plastificación en el alma no produce deformaciones inelásticas significativas. En secciones híbridas M_y = F_{yf}.S.
>
> Dentro de los factores que influyen en la resistencia nominal a pandeo lateral-torsional se encuentran la longitud lateralmente no arriostada L_b y la ubicación de la carga respecto del centro de corte de la sección transversal.
>
> La relación básica entre el momento nominal M_n y la longitud lateralmente no arriostrada L_b, para secciones compactas y con C_b = 1, se representa en la Figura C-F.2.1. Existen cuatro zonas principales definidas sobre la curva base mediante L_{pd}, L_p y L_r.
>
> La expresión (F.2.5a) define la máxima longitud lateralmente no arriostrada que permite que se desarrolle el momento plástico M_p, cuando la barra es solicitada por un momento flexor uniforme y la carga esté aplicada en el centro de corte.
>
> El pandeo lateral-torsional elástico ocurrirá cuando la longitud lateralmente no arriostrada sea mayor que L_r, lo cual está dado por la expresión (F.2.6a) cuando la carga esté aplicada en el centro de corte.
>
> La expresión (F.2.2) define la resistencia nominal para pandeo lateral-torsional inelástico como una línea recta entre los límites definidos por L_p y L_r.
>
> La resistencia nominal al pandeo lateral-torsional en la zona elástica (L_b > L_r) está dada por la expresión (F.2.4a) para cuando la carga esté aplicada en el centro de corte.
>
> La longitud L_{pd} está definida por la expresión (A-1.6) en el Apéndice 1.
>
> **Figura C-F.2-1. Momento nominal en función de la longitud lateralmente no arriostrada y del diagrama de momento.**
>
> ![](../figuras/fig-C-F.2-1.jpg)
>
> *Descripción de la figura:* $M_n$ en función de la longitud no arriostrada. Para $C_b = 1{,}0$ (resistencia básica): $M_p$ hasta $L_p$ (F.2.5a), con el límite para diseño plástico $L_{pd}$ (A.1.6 [sic]); recta de pandeo lateral-torsional inelástico (F.2.2) hasta $M_r$ en $L_r$ (F.2.6a); y curva de pandeo elástico (F.2.4a). La línea de trazos es la resistencia básica multiplicada por $C_b$, limitada a $M_p$.
>
> *Nota de transcripción:* en este Reglamento la expresión de $L_{pd}$ para diseño plástico es la (1.6) del Apéndice 1.
>
> Para otros diagramas de momento, la resistencia al pandeo se obtendrá multiplicando por C_b a la resistencia básica (obtenida con C_b = 1), según se muestra en la Figura C-F.2.1. El máximo momento nominal M_n se limita al valor de M_p.
>
> Es de hacer notar que el valor L_p obtenido de la expresión (F.2.5a) es una definición que sólo tiene significado físico cuando C_b = 1. Para valores de C_b mayores que 1, son permitidas mayores longitudes lateralmente no arriostradas para desarrollar el M_p como lo muestra la curva para C_b > 1. A los efectos del proyecto dicha longitud puede ser calculada igualando la expresión (F.2.2) con M_{p,} utilizando el C_b correspondiente al diagrama de momentos y despejando el valor de L_b.
>
> La expresión propuesta por la especificación base supone que la fuerza es aplicada a lo largo del eje baricéntrico de la viga. Si la fuerza se aplicara sobre el ala superior y ésta no se encontrara arriostrada lateralmente, habría un efecto de vuelco que reduciría el momento crítico. Inversamente si la fuerza se suspendiera del ala inferior y ésta no se encontrara arriostrada lateralmente, existiría un efecto estabilizador que incrementaría el momento crítico.(Galambos 1988).
>
> En los Comentarios de la Especificación AISC 1999 se plantea que para alas superiores cargadas y no arriostradas lateralmente, el momento crítico puede conservadoramente ser obtenido en forma aproximada adoptando el factor de pandeo alabeado X_2 = 0. Sin embargo realizada la comparación de resultados con el momento crítico elástico dado por expresiones más exactas para vigas doble Te (expresiones de Eurocode 3 y H. Resk, XVI Jornadas Argentinas de Ingeniería Estructural) se observa que dicha propuesta es deficitaria. En forma aproximada y dentro de cierto margen de seguridad, puede cubrirse ese déficit afectando por un coeficiente 0,9 a las expresiones resultantes con X_2 = 0. De allí resulta la expresión (F.2.4b). Para cubrir la zona inelástica se baja la recta (ver la Figura C-F.2.1.) en la misma proporción. Para ello se toman L_p y L_r como 0,9 de los correspondientes a carga en el baricentro (Expresiones (F.2.5b) y (F.2.6b).
>
> Para cargas aplicadas en el ala inferior, las expresiones correspondientes al baricentro son conservadoras.
>
> Cuando la carga se aplique por encima del ala superior de la viga (por ejemplo en la mayoría de las vigas carril de puentes grúas) el momento crítico disminuirá. Para esos casos se debe analizar el problema en forma particular. Se puede utilizar el Anexo F del Eurocode 3. Para vigas de sección constante de doble simetría la expresión dada en dicho Anexo para el momento crítico elástico, M_{cr} (KN.m) es:
>
> $$ M_{cr} = C_1\,\frac{\pi^2\,E\,I_y}{(k\,L)^2}\left\{\left[\left(\frac{k}{k_w}\right)^2\frac{C_w}{I_y} + \frac{(k\,L)^2\,G\,J}{\pi^2\,E\,I_y} + (C_2\,y_g)^2\right]^{0{,}5} - C_2\,y_g\right\}(10)^{-3} \tag{C-F.2.1} $$
>
> siendo:
>
> k el factor de longitud efectiva para pandeo flexional; k = 1 para extremos articulados.
>
> k_w el factor de longitud efectiva para alabeo; k_w = 1 para extremo articulado, alabeo libre; k_w = 0,5 para extremo empotrado, alabeo impedido.
>
> y_g la distancia del punto de aplicación de la carga al baricentro de la sección de la viga. Positivo para cargas gravitatorias actuando por encima del ala superior, en cm.
>
> C_1, C_2 los coeficientes que dependen de k y del diagrama de momentos. En la Tabla C F.1.1. se dan algunos valores para k =1. Para otros casos ver la Tabla F.1.2. del Eurocode 3).
>
> Los parámetros restantes tienen el significado y unidades del Reglamento.
>
> Para cubrir la zona inelástica en forma aproximada se puede trasladar la recta en la misma relación que existe entre los L_r resultantes del momento crítico elástico dado por la expresión (C-F.2.1) y del momento crítico elástico para cargas actuando en el baricentro dado por la expresión (F.2.4a). O sea que se trata de multiplicar por la relación citada los valores de L_p y L_r dados por las expresiones (F.2.5a) y (F.2.6a) y aplicar con esos valores la expresión (F.2.2) para obtener el momento nominal para zona inelástica.
>
> **Tabla C-F.1.1. Coeficientes $C_1$ y $C_2$. $k = 1$**
>
> | Diagrama de carga (viga simplemente apoyada) | Diagrama de momentos | $C_1$ | $C_2$ |
> |---|---|---|---|
> | Carga uniformemente distribuida | Parabólico | 1,132 | 0,459 |
> | Carga concentrada en el centro | Triangular | 1,365 | 0,553 |
> | Dos cargas concentradas en los cuartos de la luz | Trapecial | 1,046 | 0,43 |
>
> En las expresiones para los momentos críticos dadas por el Reglamento se adopta un factor de longitud efectiva k igual a 1, para contemplar la peor situación de vínculo del segmento no arriostrado que es cuando el mismo está biarticulado. Cualquier restricción extrema que produzca un segmento adyacente, puede aumentar la resistencia a pandeo lateral-torsional del segmento crítico. Ha sido estudiado el efecto de la continuidad sobre el pandeo lateral-torsional de una viga y se ha propuesto un simple y conservador método de dimensionado, basado en la analogía con columnas de extremos no desplazables y con giro extremo restringido, utilizando en consecuencia un factor de longitud efectiva menor que 1. (Galambos, 1988; Zemian, 2010).
>
> En la Especificación AISC 2010 se adopta para la tensión crítica de pandeo elástico lateraltorsional la siguiente expresión:
>
> $$ F_{cr} = \frac{C_b\,\pi^2\,E}{\left(\dfrac{L_b}{r_{ts}}\right)^2}\sqrt{1 + 0{,}078\,\frac{c\,J}{S_x\,h_o}\left(\frac{L_b}{r_{ts}}\right)^2} \tag{C-F.2.2} $$
>
> que es idéntica a la tensión resultante de la expresión (F.2.4a) del Reglamento con:
>
> F_{cr}= M_{cr} / S_x considerando:
>
> $c = 1{,}0$ ; $r_{ts} = \dfrac{\sqrt{I_y C_w}}{S_x}$ ; $h_o = d - t_f$ ; $\dfrac{2G}{\pi^2 E} = 0{,}078$.
>
> *Nota de transcripción:* $\sqrt{I_y C_w}/S_x$ tiene unidades de longitud al cuadrado (cm²), así que corresponde a $r_{ts}^2$; el original escribe $r_{ts}$, sin exponente.
>
> Para la determinación de L_r para cargas aplicadas en el centro de corte se adoptó otra expresión que da los mismos resultados que la (F.2-6a) excepto para J = 0, donde esta última queda sin definir. Se conservó la expresión (F.2-6a) pues para los perfiles incluidos en esta Sección no se da esa situación. Además la AISC-2010 adoptó para F_L el valor F_L = 0,7 F_y para todos los casos (secciones laminadas y soldadas) o sea considerando para todos los casos una tensión residual F_r = 0,3 F_y, lo cual es deficitario para secciones soldadas de acero F24, comunes en nuestro medio, por lo que se mantuvo la distinción para F_r entre perfiles laminados y soldados. Por todo lo dicho se mantuvieron para los perfiles incluidos en esta Sección la metodología y las expresiones del Reglamento CIRSOC 301-2005, de uso ya extendido y aceptado en el medio.

### F.2.1. Estado límite de plastificación

La resistencia nominal a flexión, M_n (kNm), se determinará con la siguiente expresión:

$$ M_n = M_p = F_y\,Z_x\,(10^{-3}) \le 1{,}5\,M_y \tag{F.2.1} $$

siendo:

M_p el momento plástico, en kNm.

M_y el momento elástico; momento para el cual alcanza la fluencia la fibra más alejada del eje neutro. (= F_y S_x (10^{-3}) para secciones homogéneas; = F_{yf} S_x (10^{-3}) para secciones híbridas), en kNm.

F_y la tensión de fluencia mínima especificada, en MPa.

F_{yf} la tensión de fluencia mínima especificada del acero del ala, en MPa.

Z_x el módulo plástico de la sección respecto del eje fuerte, en cm^3.

S_x el módulo resistente elástico de la sección respecto del eje fuerte, en cm^3.

### F.2.2. Estado límite de pandeo lateral-torsional

La resistencia nominal a flexión, M_n (kNm), se determinará por:

(a) Cuando L_b ≤ L_p M_n = M_p

(b) Cuando L_p < L_b ≤ L_r

para cargas aplicadas en las almas o en las alas de la viga:

$$ M_n = C_b\left[M_p - (M_p - M_r)\left(\frac{L_b - L_p}{L_r - L_p}\right)\right] \le M_p \tag{F.2.2} $$

(c) Cuando L_b > L_r para cargas aplicadas en las almas o en las alas de la viga:

$$ M_n = M_{cr} \le M_p \tag{F.2.3} $$

siendo:

M_p el momento plástico según la expresión (F.2.1), en kNm.

L_b la distancia entre puntos de arriostramiento contra el desplazamiento lateral del ala comprimida, o entre puntos de arriostramiento para impedir la torsión de la sección transversal, en cm.

L_p la longitud lateralmente no arriostrada límite definida mas adelante, en cm.

L_r la longitud lateralmente no arriostrada límite definida mas adelante, en cm.

M_r el momento límite para pandeo lateral-torsional definido mas adelante, en kNm.

M_{cr} el momento crítico elástico determinado de la siguiente manera:

(1) Para cargas aplicadas en el alma o en el ala inferior de la viga:

$$ M_{cr} = (10^{-3})\,C_b\,\frac{\pi}{L_b}\sqrt{E\,I_y\,G\,J + \left(\frac{\pi E}{L_b}\right)^2 I_y\,C_w} = $$

$$ = \frac{(10^{-3})\,C_b\,S_x\,X_1\sqrt{2}}{L_b/r_y}\sqrt{1 + \frac{X_1^2\,X_2}{2\left(L_b/r_y\right)^2}} \tag{F.2.4a} $$

(2) Para cargas aplicadas en el ala superior de la viga:

$$ M_{cr} = \frac{(10^{-3})\,1{,}28\,C_b\,S_x\,X_1}{L_b/r_y} \tag{F.2.4b} $$

$$ X_1 = \frac{\pi}{S_x}\sqrt{\frac{E\,G\,J\,A_g}{2}} \quad (\text{MPa}) \tag{F.2.4c} $$

$$ X_2 = \frac{4\,C_w}{I_y}\left(\frac{S_x}{G\,J}\right)^2 \quad (\text{MPa})^{-2} \tag{F.2.4d} $$

S_x el módulo resistente elástico de la sección con respecto al eje principal de mayor inercia (eje fuerte), en cm^3.

E el módulo de elasticidad longitudinal del acero, en MPa.

G el módulo de elasticidad transversal del acero, en MPa.

I_y el momento de inercia de la sección con respecto al eje principal de menor inercia, en cm^4.

J el módulo de torsión de la sección transversal, en cm^4.

r_y el radio de giro de la sección con respecto al eje principal de menor inercia, en cm.

A_g el área bruta de la sección transversal, en cm^2.

C_w el módulo de alabeo de la sección, en cm^6.

Para determinar la resistencia nominal a flexión cuando la carga esté aplicada por encima del ala superior de la viga, se deberá realizar un análisis que considere la influencia de la distancia del punto de aplicación de la carga al baricentro de la sección.

• La longitud lateralmente no arriostrada límite, L_p (cm), será determinada de la siguiente manera:

(1) Para cargas aplicadas en el alma o en el ala inferior de la viga:

$$ L_p = 1{,}76\,r_y\sqrt{\frac{E}{F_{yf}}} \tag{F.2.5a} $$

(2) Para cargas aplicadas en el ala superior de la viga:

$$ L_p = 1{,}59\,r_y\sqrt{\frac{E}{F_{yf}}} \tag{F.2.5b} $$

siendo:

r_y el radio de giro de la sección con respecto al eje principal de menor inercia, en cm.

• La longitud lateralmente no arriostrada límite, L_r (cm), y el correspondiente momento de pandeo lateral-torsional, M_r (kNm), serán determinadas de la siguiente manera:

(1) Para cargas aplicadas en el alma o en el ala inferior de la viga:

$$ L_r = \frac{r_y\,X_1}{F_L}\sqrt{1 + \sqrt{1 + X_2\,F_L^2}} \tag{F.2.6a} $$

$$ M_r = F_L\,S_x\,(10^{-3}) \tag{F.2.7a} $$

(2) Para cargas aplicadas en el ala superior de la viga:

$$ L_r = 1{,}28\,\frac{r_y\,X_1}{F_L} \tag{F.2.6b} $$

$$ M_r = F_L\,S_x\,(10^{-3}) \tag{F.2.7b} $$

siendo:

S_x el módulo resistente elástico de la sección con respecto al eje principal de mayor inercia, en cm^3.

r_y el radio de giro de la sección con respecto al eje principal de menor inercia en cm.

F_L el menor valor de (F_{yf} - F_r) ó F_{yw}, en MPa.

F_r la tensión residual de compresión en ala igual a 69 MPa para secciones laminadas, e igual a 114 MPa para secciones soldadas.

F_{yf} la tensión de fluencia del acero del ala, en MPa.

F_{yw} la tensión de fluencia del acero del alma, en MPa.

## F.3. Miembros de sección doble Te de doble simetría y canales con almas compactas y alas no compactas o esbeltas, flexados alrededor de su eje fuerte

Las especificaciones de esta Sección se aplican a miembros de sección doble te de doble simetría y a canales, flexados alrededor del eje fuerte, y con sus almas compactas y sus alas no compactas o esbeltas para flexión, tal como se definen en la Sección B.4.1..

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límite de pandeo lateral-torsional y pandeo local del ala comprimida.

> **Comentario C F.3.** Miembros de sección doble Te de doble simetría y canales con almas compactas y alas no compactas o esbeltas, flexados alrededor de su eje fuerte. Las especificaciones de esta Sección se aplican a miembros de sección doble Te de doble simetría y a canales, flexados alrededor del eje fuerte, y con sus almas compactas y sus alas no compactas o esbeltas para flexión, tal como se definen en la Sección B.4.1.
>
> La resistencia nominal a flexión M_n, en kNm será el menor valor obtenido para los estados límite de pandeo lateral-torsional y pandeo local del ala comprimida.
>
> Para la resistencia nominal para pandeo lateral-torsional se han adoptado las mismas especificaciones contenidas en la Sección F.2. por lo que valen los Comentarios de dicha Sección.
>
> Para la resistencia nominal para pandeo local del ala se consideran tres zonas en función de la relación de esbeltez del ala comprimida λ_f, las que quedan definidas por las esbelteces límites λ_{pf} y λ_{rf}, dadas en la Tabla B.4.1b. La variación del momento nominal se grafica en la Figura C-F.3.1.
>
> **Figura C-F.3.1. Resistencia nominal a flexión en función de la esbeltez del ala comprimida**
>
> ![](../figuras/fig-C-F.3.1.jpg)
>
> *Descripción de la figura:* momento nominal en función de la esbeltez del ala $\lambda_f$. Ala compacta hasta $\lambda_{pf}$, con valor constante; ala no compacta entre $\lambda_{pf}$ y $\lambda_{rf}$, con variación lineal; ala esbelta desde $\lambda_{rf}$, con curva de pandeo elástico. En el eje vertical el original rotula, de arriba hacia abajo, $M_n$, $M_p$ y $M_r$; por la expresión (F.3.1), las dos primeras ordenadas corresponden a $M_p$ y a $0{,}7\,F_y S_x$.
>
> Si la esbeltez del ala comprimida es menor o igual que λ_p se alcanza el momento plástico. Si es mayor que λ_r, el momento nominal resulta de la tensión elástica de pandeo de placa. Entre ambos límites, se debe adoptar una variación lineal para considerar el pandeo inelástico de placa.

### F.3.1. Estado límite de pandeo lateral-torsional

Se aplican las especificaciones de la Sección F.2.2., para pandeo lateral-torsional.

### F.3.2. Estado límite de pandeo local del ala comprimida

(a) Para alas no compactas (λ ≤ λ_{rf}):

$$ M_n = M_p - (M_p - M_r)\left(\frac{\lambda - \lambda_{pf}}{\lambda_{rf} - \lambda_{pf}}\right) \tag{F.3.1} $$

(b) Para alas esbeltas (λ > λ_{rf}):

• Para secciones laminadas

$$ M_n = \frac{0{,}69\,E\,S_x}{\lambda^2}\,(10)^{-3} \tag{F.3.2a} $$

• Para secciones armadas

$$ M_n = \frac{0{,}9\,E\,k_c\,S_x}{\lambda^2}\,(10)^{-3} \tag{F.3.2b} $$

siendo:

λ la esbeltez del ala: para doble Te = (b_f / 2t_f), para canales (b/t_f).

λ_{pf} la esbeltez límite para ala compacta (Tabla B.4.1b: caso 11).

λ_{rf} la esbeltez límite para ala no compacta (Tabla B.4.1b: caso 11 secciones laminadas; caso 12 secciones armadas).

M_p el momento plástico de la sección transversal, en kNm.

M_r el momento crítico de pandeo elástico = F_LS_x(10)^{-3}, en MPa.

F_L el menor valor entre (F_{yf} - F_r) ó F_{yw}, en MPa.

F_r la tensión residual de compresión en el ala igual a 69 MPa para secciones laminadas e igual a 114 MPa para secciones soldadas.

F_{yf} la tensión de fluencia del acero del ala, en MPa.

F_{yw} la tensión de fluencia del acero del alma, MPa.

S_x el módulo resistente elástico de la sección con respecto al eje principal de mayor inercia, en cm^3.

$k_c = \dfrac{4}{\sqrt{h/t_w}}$ para el cálculo será $0{,}35 \le k_c \le 0{,}763$.

h la altura definida en la Sección B.4.1(b), en cm.

t_w el espesor del alma, en cm.

## F.4. Otros miembros de sección doble Te con almas compactas o no compactas, canales con almas no compactas, todos con alas compactas, no compactas o esbeltas y flexados alrededor de su eje fuerte

Las especificaciones de esta Sección se aplican a: (a) miembros de sección doble Te de doble simetría con almas no compactas; (b) canales con almas no compactas; (c) miembros de sección doble Te de simple simetría con almas unidas a las alas a la mitad del ancho de estas y con almas compactas o no compactas; todos los miembros citados flexados alrededor del eje fuerte y con alas compactas, no compactas o esbeltas.

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límite de fluencia del ala comprimida, pandeo lateral-torsional, pandeo local del ala comprimida y fluencia del ala traccionada.

> **Comentario C F.4.** Otros miembros de sección doble Te con almas compactas o no compactas, canales con almas no compactas, todos con alas compactas, no compactas o esbeltas y flexados alrededor de su eje fuerte. Las especificaciones de esta Sección se aplican a: (a) miembros de sección doble Te de doble simetría con almas no compactas; (b) canales con almas no compactas; (c) miembros de sección doble Te de simple simetría con almas unidas a las alas a la mitad del ancho de estas y con almas compactas o no compactas; todos los miembros citados flexados alrededor del eje fuerte y con alas compactas, no compactas o esbeltas.
>
> La Sección comprende esencialmente vigas armadas soldadas cuyas almas no sean esbeltas. Para vigas de sección doble Te con almas esbeltas se aplicará la Sección F.5.
>
> La resistencia nominal a flexión, M_n (kNm) será el menor valor obtenido para los estados límite de fluencia del ala comprimida, pandeo lateral-torsional, pandeo local del ala comprimida y fluencia del ala traccionada.
>
> El efecto del pandeo inelástico del alma se considera indirectamente al multiplicar por R_{pc} al momento que produce la fluencia en el ala comprimida y por R_{pt} al momento que produce la fluencia en el ala traccionada. Estos dos factores pueden variar desde la unidad hasta 1,6. Conservadoramente pueden tomarse iguales a 1,0.
>
> Para la determinación de R_{pc} y R_{pt} se puede resumir el procedimiento para el caso general con los pasos siguientes:
>
> Paso 1:
>
> Calcular h_p y h_c según se define en la Figura C-F.4.1.
>
> **Figura C-F.4.1. Distribución de tensiones elásticas y plásticas.**
>
> ![](../figuras/fig-C-F.4.1.jpg)
>
> *Descripción de la figura:* sección doble Te de alas desiguales, con áreas $A_c$ (ala comprimida), $A_w$ (alma) y $A_t$ (ala traccionada), $A = A_c + A_t + A_w$, y distancia $y$ del borde comprimido al eje baricéntrico. Distribución elástica de tensiones: $h_c = 2\,(y - t_{fc})$, con $t_{fc} \le y \le (d - t_{fc})$. Distribución plástica, con el eje neutro plástico: $h_p = (A - 2A_c)/t_w$, con $2A_c \le A \le (A_w + 2A_c)$.
>
> *Nota de transcripción:* el original rotula las dos distribuciones como «elástica»; la segunda, con tensión uniforme $F_y$, es la plástica.
>
> Paso 2:
>
> Determinar la esbeltez del alma y los momentos elásticos referidos al ala comprimida y al ala traccionada.
>
> $$ \lambda = \frac{h_c}{t_w} \;;\quad S_{xc} = \frac{I_x}{y} \;;\quad S_{xt} = \frac{I_x}{d - y} \;;\quad M_{yc} = F_y\,S_{xc}\,(10)^{-3} \;;\quad M_{yt} = F_y\,S_{xt}\,(10)^{-3} \tag{C-F.4.1} $$
>
> Paso 3:
>
> Determinación de λ_{pw} y λ_{rw}
>
> $$ \lambda_{pw} = \frac{\dfrac{h_p}{h_c}\sqrt{\dfrac{E}{F_y}}}{\left[\dfrac{0{,}54\,M_p}{M_y} - 0{,}09\right]^2} \le 5{,}70\sqrt{\frac{E}{F_y}} \tag{C-F.4.2a} $$
>
> $$ \lambda_{rw} = 5{,}70\sqrt{\frac{E}{F_y}} \tag{C-F.4.2b} $$
>
> *Nota de transcripción:* en (C-F.4.2a) la relación es $h_p/h_c$; en el caso 17 de la Tabla B.4.1b del Reglamento es $h_c/h_p$.
>
> Si λ >λ_{rw} el alma será esbelta y de deberán aplicar las especificaciones de la Sección F.5.
>
> El máximo momento nominal será R_{pc}M_{yc} = R_{pc} F_y S_{xc} (10)^{-3} si el ala está comprimida y si el ala está traccionada será R_{pt} M_{yt} = R_{pt} F_y S_{xt} (10)^{-3}.
>
> Para el estado límite de pandeo lateral-torsional se han adoptado las expresiones contenidas en la Sección F.4. de la Especificación AISC-2010 para el momento nominal M_n, para la tensión crítica elástica F_{cr}, para L_p y para L_r, correspondientes todas a cargas aplicadas en el centro de corte. En particular para L_r la expresión (F.4.8) presenta la ventaja de quedar definida cuando J = 0, situación que puede darse aproximadamente para vigas doble Te de simple simetría con almas no compactas y alas esbeltas.
>
> La utilización del módulo elástico referido al ala comprimida S_{xc}, en lugar del módulo de la sección completa S_x, es una simplificación algo conservadora cuando el ala comprimida sea menor que el ala traccionada y algo deficitaria en el caso contrario.
>
> Para la tensión residual F_r se han mantenido los valores especificados en el Reglamento CIRSOC 301-2005 por la razón enunciada en el Comentario de la Sección F.2.
>
> Para una solución más precisa, White (2003) presenta para secciones doble Te, las siguientes expresiones alternativas a las expresiones (F.4.3) y (F.4.8) del Reglamento:
>
> $$ M_n = C_b\,\frac{\pi^2\,E\,I_y\,(10)^{-3}}{L_b^2}\left\{\frac{\beta_x}{2} + \sqrt{\left(\frac{\beta_x}{2}\right)^2 + \frac{C_w}{I_y}\left[1 + 0{,}039\,\frac{J}{C_w}\,L_b^2\right]}\right\} \tag{C-F.4.3} $$
>
> $$ L_r = \frac{1{,}38\,E\sqrt{I_y\,J}}{S_{xc}\,F_L}\sqrt{\frac{2{,}6\,\beta_x\,F_L\,S_{xc}}{E\,J} + 1 + \sqrt{\left[\frac{2{,}6\,\beta_x\,F_L\,S_{xc}}{E\,J}\right]^2 + \frac{27\,C_w}{I_y}\left(\frac{F_L\,S_{xc}}{E\,J}\right)^2}} \tag{C-F.4.4} $$
>
> El coeficiente de monosimetría es $\beta_x = 0{,}9\,h\,\alpha\left(\dfrac{I_{yc}}{I_{yt}} - 1\right)$
>
> El módulo de alabeo es $C_w = h^2 I_{yc}\,\alpha$ siendo $\alpha = \dfrac{1}{\dfrac{I_{yc}}{I_{yt}} + 1}$
>
> Para el estado límite de pandeo local del ala comprimida las expresiones son las mismas dadas en la Sección F.3. con el máximo momento nominal correspondiente a los perfiles comprendidos en esta Sección en lugar de M_p, y con la tensión elástica de placa correspondiente a las secciones soldadas.
>
> También será necesario controlar el estado límite de fluencia del ala traccionada cuando el ala traccionada sea más pequeña que el ala comprimida.

### F.4.1. Estado límite de fluencia del ala comprimida

$$ M_n = R_{pc}\,M_{xc} = R_{pc}\,F_{yf}\,S_{xc}\,(10)^{-3} \tag{F.4.1} $$

siendo:

M_{xc} el momento elástico referido al ala comprimida, en KNm.

S_{xc} el módulo resistente elástico de la sección respecto del eje de flexión referido al ala comprimida, en cm^3.

R_{pc} el factor de plastificación del alma que se determina mas adelante.

### F.4.2. Estado límite de pandeo lateral-torsional

(a) Cuando L_b ≤ L_p, el pandeo lateral-torsional no es crítico

(b) Cuando L_p < L_b ≤ L_r

$$ M_n = C_b\left[R_{pc}\,M_{xc} - (R_{pc}\,M_{xc} - F_L\,S_{xc}\,10^{-3})\left(\frac{L_b - L_p}{L_r - L_p}\right)\right] \le R_{pc}\,M_{xc} \tag{F.4.2} $$

(c) Cuando L_b > L_r

$$ M_n = F_{cr}\,S_{xc}\,(10)^{-3} \le R_{pc}\,M_{xc} \tag{F.4.3} $$

siendo:

$$ M_{xc} = F_{yf}\,S_{xc}\,(10)^{-3} \tag{F.4.4} $$

$$ F_{cr} = \frac{C_b\,\pi^2\,E}{\left(\dfrac{L_b}{r_t}\right)^2}\sqrt{1 + 0{,}078\,\frac{c\,J}{S_{xc}\,h_o}\left(\frac{L_b}{r_t}\right)^2} \tag{F.4.5} $$

J el módulo de torsión de la sección transversal, en cm^4. Para (I_{yc} / I_y) ≤ 0,23 se tomará J = 0.

c - para secciones doble Te c = 1,0

\- para canales $c = \dfrac{h_o}{2}\sqrt{\dfrac{I_y}{C_w}}$

I_{yc} el momento de inercia del ala comprimida respecto del eje y (eje débil), en cm^4.

I_y el momento de inercia de la sección transversal total respecto del eje y, en cm^4.

F_L la tensión límite en el ala comprimida determinada mas adelante, en MPa.

r_t el radio de giro efectivo respecto del eje y que se determina mas adelante, en cm.

h_o la distancia entre centro de gravedad de las alas, en cm.

L_b la longitud lateralmente no arriostada, en cm.

L_p la longitud lateralmente no arriostrada límite definida más adelante, en cm.

L_r la longitud lateralmente no arriostrada límite definida más adelante, en cm.

• La tensión límite F_L será determinada de la siguiente manera:

(1) Cuando (S_{xt} / S_{xc}) ≥ 0,7

$$ F_L = \text{el menor valor de } (F_{yf} - F_r) \text{ ó } F_{yw} \quad (\text{MPa}) \tag{F.4.6a} $$

F_r la tensión residual de compresión en el ala igual a 69 MPa para secciones laminadas, e igual a 114 MPa para secciones soldadas.

(2) Cuando (S_{xt} / S_{xc}) < 0,7

$$ F_L = F_{yf}\,(S_{xt}/S_{xc}) \ge 0{,}5\,F_{yf} \tag{F.4.6b} $$

siendo:

S_{xc} el módulo resistente elástico de la sección respecto del eje de flexión referido al ala comprimida, en cm^3.

S_{xt} el módulo resistente elástico de la sección respecto del eje de flexión referido al ala traccionada, en cm^3.

• La longitud lateralmente no arriostrada límite para alcanzar la fluencia, L_p, en cm, será:

$$ L_p = 1{,}10\,r_t\sqrt{\frac{E}{F_{yf}}} \tag{F.4.7} $$

• La longitud lateralmente no arriostrada límite para el pandeo lateral inelástico, L_r en cm, será:

$$ L_r = 1{,}95\,r_t\,\frac{E}{F_L}\sqrt{\left(\frac{c\,J}{S_{xc}\,h_o}\right) + \sqrt{\left(\frac{c\,J}{S_{xc}\,h_o}\right)^2 + 6{,}76\left(\frac{F_L}{E}\right)^2}} \tag{F.4.8} $$

• El factor de plastificación del alma, R_{pc}, será determinado por:

(1) Cuando (I_{yc} / I_y) > 0,23

1.a) Cuando (h_c / t_w) ≤ λ_{pw}

$$ R_{pc} = (M_p/M_{xc}) \tag{F.4.9a} $$

1.b) Cuando (h_c / t_w) > λ_{pw}

$$ R_{pc} = \left[\frac{M_p}{M_{xc}} - \left(\frac{M_p}{M_{xc}} - 1\right)\left(\frac{\lambda - \lambda_{pw}}{\lambda_{rw} - \lambda_{pw}}\right)\right] \le \frac{M_p}{M_{xc}} \tag{F.4.9b} $$

(2) Cuando (I_{yc} / I_y) ≤ 0,23

R_{pc} = 1,0

siendo:

M_p el momento plástico; en secciones homogéneas M_p = Z_x F_y(10)^{-3} ≤ 1,5S_{xc} F_y (10)^{-3} (MPa).

λ = (h_c / t_w)

λ_{pw} la esbeltez límite para alma compacta.Tabla B.4.1b.

λ_{rw} la esbeltez límite para alma no compacta. Tabla B.4.1b.

h_c el doble de la distancia entre el centro de gravedad de la sección y: (a) para perfiles laminados la cara interna del ala comprimida menos el radio de encuentro; (b) para secciones armadas abulonadas la línea de bulones más cercana al ala comprimida; (c) para secciones armadas soldadas la cara interna del ala comprimida, en cm.

• El radio de giro efectivo para pandeo lateral-tosional, r_t (cm), será determinado de la siguiente manera:

(1) Para secciones doble Te con el ala comprimida rectangular

$$ r_t = \frac{b_{fc}}{\sqrt{12\left(\dfrac{h_o}{d} + \dfrac{a_w}{6}\,\dfrac{h^2}{h_o\,d}\right)}} \tag{F.4.10} $$

siendo:

h_o la distancia entre el centro de gravedad de las alas, en cm.

h la altura definida en la Sección B.4.1(b), en cm).

d la altura total de la sección transversal, en cm.

a_w = (h_ct_w / b_{fc} t_{fc})

b_{fc} el ancho del ala comprimida, en cm.

t_{fc} el espesor del ala comprimida, en cm.

(2) Para secciones canal

$$ r_t^2 = \frac{\sqrt{I_y\,C_w}}{S_x} \tag{F.4.11} $$

(3) Para secciones doble Te con canales o platabandas unidas al ala comprimida

r_t el radio de giro de los componentes del ala comprimida por flexión más 1/3 del área comprimida del alma debido sólo al momento flector alrededor del eje fuerte, en cm.

a_w relación entre 2 veces el área comprimida del alma debida sólo a la flexión alrededor del eje fuerte y el área de los componentes del ala comprimida, en cm.

### F.4.3. Estado límite de pandeo local del ala comprimida

(a) Para secciones con alas compactas no es aplicable el estado límite de pandeo local del ala comprimida

(b) Para secciones con alas no compactas

$$ M_n = \left[R_{pc}\,M_{xc} - (R_{pc}\,M_{xc} - F_L\,S_x\,10^{-3})\left(\frac{\lambda - \lambda_{pf}}{\lambda_{rf} - \lambda_{pf}}\right)\right] \tag{F.4.12} $$

(c) Para secciones con alas esbeltas

$$ M_n = \frac{0{,}9\,E\,k_c\,S_{xc}}{\lambda^2}\,(10)^{-3} \tag{F.4.13} $$

siendo:

λ la esbeltez del ala = (b_f / 2t_f).

λ_{pf} la esbeltez límite para ala compacta (Tabla B.4.1b: caso 11).

λ_{rf} la esbeltez límite para ala no compacta (Tabla B.4.1b, caso 12 secciones armadas).

M_{xc} el momento elástico referido al ala comprimida, en KNm.

R_{pc} el factor de plastificación del alma definido por las expresiones (F.4.9a) ó (F.4.9b).

F_L el menor valor de (F_{yf} - F_r) ó F_{yw} (MPa).

F_r la tensión residual de compresión en ala igual a 69 MPa para secciones laminadas, e igual a 114 MPa para secciones soldadas.

F_{yf} la tensión de fluencia del acero del ala, en MPa.

F_{yw} la tensión de fluencia del acero del alma, en MPa.

S_{xc} el módulo resistente elástico de la sección con respecto al eje principal de mayor inercia referido al ala comprimida, en cm^3.

$k_c = \dfrac{4}{\sqrt{h/t_w}}$ Para el cálculo será $0{,}35 \le k_c \le 0{,}763$.

h la altura definida en la Sección B.4.1(b), en cm.

t_w el espesor del alma, en cm.

### F.4.4. Estado límite de fluencia del ala traccionada

(a) Cuando S_{xt} ≥ S_{xc}, el estado limite de fluencia del ala traccionada no es crítico.

(b) Cuando S_{xt} < S_{xc}

$$ M_n = R_{pt}\,M_{xt} \tag{F.4.14} $$

siendo:

M_{xt} el momento elástico referido al ala traccionada = F_y S_{xt} (10)^{-3}, en KNm.

S_{xt} el módulo resistente elástico de la sección respecto del eje de flexión referido al ala traccionada, en cm^3.

• El factor de plastificación del alma correspondiente al estado límite de fluencia del ala traccionada, R_{pt}, se determinará de la siguiente manera:

(1) Cuando (h_c / t_w) ≤ λ_{pw}

$$ R_{pt} = (M_p/M_{xt}) \tag{F.4.15a} $$

(2) Cuando (h_c / t_w) > λ_{pw}

$$ R_{pt} = \left[\frac{M_p}{M_{xt}} - \left(\frac{M_p}{M_{xt}} - 1\right)\left(\frac{\lambda - \lambda_{pw}}{\lambda_{rw} - \lambda_{pw}}\right)\right] \le \frac{M_p}{M_{xt}} \tag{F.4.15b} $$

siendo:

M_p el momento plástico; en secciones homogéneas M_p = Z_xF_y(10)^{-3} ≤ 1,5S_{xt} F_y (10)^{-3} (MPa)

λ = (h_c / t_w)

λ_{pw} la esbeltez límite para alma compacta.Tabla B.4.1b.

λ_{rw} la esbeltez límite para alma no compacta. Tabla B.4.1b.

h_c el doble de la distancia entre el centro de gravedad de la sección y: (a) para perfiles laminados la cara interna del ala comprimida menos el radio de encuentro; para secciones armadas abulonadas la línea de bulones mas cercana al ala comprimida; para secciones armadas soldadas la cara interna del ala comprimida, en cm.

## F.5. Miembros de sección doble Te de simple y doble simetría con almas esbeltas flexados alrededor de su eje fuerte

Las especificaciones de esta Sección se aplican a miembros de sección doble Te de doble y simple simetría con almas esbeltas (según se define en la Sección B.4.1. para flexión), unidas a la mitad del ancho del ala, flexadas alrededor del eje fuerte y con secciones homogéneas o híbridas.

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límite de fluencia del ala comprimida, pandeo lateral-torsional, pandeo local del ala comprimida y fluencia del ala traccionada.

> **Comentario C F.5.** Miembros de sección doble Te de simple y doble simetría con almas esbeltas flexados alrededor de su eje fuerte. Las especificaciones de esta Sección se aplican a miembros de sección doble Te de doble y simple simetría con almas esbeltas (según se define en la Sección B.4.1. para flexión), unidas a la mitad del ancho del ala, flexadas alrededor del eje fuerte y con secciones homogéneas o híbridas.
>
> La viga será de alma esbelta si se verifica que: $\lambda_w = h_c/t_w > \lambda_r = 5{,}70\sqrt{E/F_y}$
>
> Los estados límites aplicables son: fluencia del ala comprimida, pandeo lateral-torsional, pandeo local del ala comprimida y fluencia del ala traccionada.
>
> Para el estado límite de pandeo lateral-torsional existe un salto en la resistencia nominal dada por las expresiones de la Sección F.5. y por las de la Sección F.4.
>
> Por ello la resistencia nominal de una viga de acero F 36 con un alma de esbeltez h/t_w = 135, valor apenas menor que λ_r, no resulta tan cercana a la de una viga con alma de esbeltez h/t_w = 135,5, valor apenas mayor que λ_r. La diferencia se debe a la discontinuidad de las resistencias a pandeo lateral-torsional determinadas por la Sección F.5. y por la Sección F.4. Las expresiones de la Sección F.5. tienen implícito un valor J = 0. Sin embargo, para miembros típicos con sección de alma no compacta cercana al límite de alma no compacta, la influencia de J en la resistencia a pandeo lateral-torsional es relativamente pequeña. (Por ejemplo en vigas típicas calculando L_r con J ≠0 y con J =0 los valores difieren en menos del 10%). El uso de J = 0 en la Sección F.5. responde al hecho de considerar la influencia de la flexibilidad distorsional de las almas esbeltas en la resistencia a pandeo lateral-torsional.
>
> La tensión crítica elástica para pandeo lateral torsional resulta de considerar J = 0 en la expresión (F.4.5). La longitud límite L_r resulta de hacer J = 0 en la expresión (F.4.8).
>
> El efecto del pandeo del alma sobre la resistencia nominal es tenido en cuenta a través del factor R_{pg} que es el mismo adoptado por el Reglamento CIRSOC 301-2005 y que está basado en trabajos de Basler. Es aplicable a todas las relaciones A_w / A_f (A_f es el área del ala comprimida). Ese coeficiente ha sido adoptado por la AISC-LRFD versión 1993 porque la aplicación del anteriormente utilizado a secciones con grandes valores de a_w, da resultados poco razonables. Se ha tomado un límite de validez arbitrario de a_w ≤ 10, para que la expresión de R_{pg} no sea aplicable a secciones que se aproximen a una sección Te. Se incluye la posibilidad de adoptar conservadoramente F_{yf} en lugar de F_{crf} para simplificar el cálculo de R_{pg}.
>
> El factor R_e es el adoptado por la Especificación AISC-LRFD de 1993. Su derivación está publicada (Gaylord y Gaylord,1992) y también se ha incluido en el Reglamento CIRSOC 301-2005.
>
> Se ha mantenido en la expresión (F.5.3) lo especificado en el Reglamento CIRSOC 301-2005 como límite para el pandeo elástico, o sea la tensión F_{yf} del ala menos F_L, en lugar de tomar 0,7F_y como especifica la AISC-2010. Esto es para que sea aplicable a todos los aceros. Se adoptaron las expresiones de la AISC-2010 para L_p y L_r con (F_{yf} -F_L) para la tensión límite elástica en esta última.
>
> La tensión crítica elástica para el estado límite de pandeo del ala comprimida será la adoptada por el Reglamento CIRSOC 301-2005.

### F.5.1. Estado límite de fluencia del ala comprimida

$$ M_n = R_e\,R_{pg}\,F_{yf}\,S_{xc}\,(10)^{-3} \tag{F.5.1} $$

### F.5.2. Estado límite de pandeo lateral-torsional

$$ M_n = R_e\,R_{pg}\,F_{cr}\,S_{xc}\,(10)^{-3} \tag{F.5.2} $$

(a) Cuando L_b ≤ L_p el pandeo lateral-torsional no será crítico

(b) Cuando L_p < L_b ≤ L_r

$$ F_{cr} = C_b\left[F_{yf} - (F_{yf} - F_r)\left(\frac{L_b - L_p}{L_r - L_p}\right)\right] \le F_{yf} \quad (\text{MPa}) \tag{F.5.3} $$

(c) Cuando L_b > L_r

$$ F_{cr} = \frac{1970000\,C_b}{(L_b/r_t)^2} \le F_{yf} \quad (\text{MPa}) \tag{F.5.4} $$

siendo:

$$ L_p = 1{,}10\,r_t\sqrt{\frac{E}{F_{yf}}} \quad (\text{cm}) \tag{F.5.5a} $$

$$ L_r = \pi\,r_t\sqrt{\frac{E}{F_{yf} - F_r}} \quad (\text{cm}) \tag{F.5.5b} $$

R_{pg} el factor de reducción

$$ = 1 - \frac{a_w}{1200 + 300\,a_w}\left(\frac{h_c}{t_w} - 5{,}70\sqrt{\frac{E}{F_{crf}}}\right) \le 1{,}0 \tag{F.5.6} $$

$$ a_w = \frac{h_c\,t_w}{b_{fc}\,t_{fc}} \le 10 $$

$R_e = \dfrac{12 + a_w\,(3m - m^3)}{12 + 2\,a_w} \le 1{,}0$. El factor de viga armada híbrida para secciones homogéneas será:

R_e = 1,0)

m la relación entre F_{yw} y F_{yf} o F_{crf}.

r_t el radio de giro efectivo para pandeo lateral, en cm. Para secciones doble Te como se define en la Sección F.4.

h_c el doble de la distancia entre el centro de gravedad de la sección y: (a) para secciones armadas abulonadas la línea de bulones mas cercana al ala comprimida; (b) para secciones armadas soldadas la cara interna del ala comprimida, en cm.

b_{fc} el ancho del ala comprimida, en cm.

t_{fc} el espesor del ala comprimida, en cm.

t_w el espesor del alma, en cm.

F_{crf} la tensión crítica del ala comprimida para estado límite de pandeo lateral o pandeo local del ala, la que sea menor, en MPa. Se permite tomar conservadoramente F_{crf} = F_{yf}

F_{yf}, F_{yw} la tensión de fluencia del acero de las alas y del alma respectivamente, en MPa.

F_r la tensión residual de compresión en el ala, en MPa.

### F.5.3. Estado límite de pandeo del ala comprimida

$$ M_n = R_e\,R_{pg}\,F_{crf}\,S_{xc}\,(10)^{-3} \tag{F.5.7} $$

(a) Cuando λ_f ≤ λ_{pf} el pandeo local del ala comprimida no es aplicable. F_{crf} = F_y

(b) Cuando λ_{pf} < λ_f ≤ λ_{rf}

$$ F_{crf} = \left[F_{yf} - (F_{yf} - F_L)\left(\frac{\lambda_f - \lambda_{pf}}{\lambda_{rf} - \lambda_{pf}}\right)\right] \quad (\text{MPa}) \tag{F.5.8} $$

(c) Cuando λ_f > λ_{rf}

$$ F_{crf} = \frac{180000\,k_c}{(b_f/2t_f)^2} \le F_{yf} \quad (\text{MPa}) \tag{F.5.9} $$

siendo:

λ_f la esbeltez del ala = (b_f /2 t_f).

λ_{pf} la esbeltez límite para ala compacta (Tabla B.4.1b :caso 12).

λ_{rf} la esbeltez límite para ala no compacta (Tabla B.4.1b, caso 12).

S_{xc} el módulo resistente elástico de la sección respecto del eje de flexión referido al ala comprimida, en cm^3.

$k_c = \dfrac{4}{\sqrt{h/t_w}}$ para el cálculo será $0{,}35 \le k_c \le 0{,}763$.

h la altura definida en la Sección B.4.1(b), en cm.

t_w el espesor del alma, en cm.

### F.5.4. Estado límite de fluencia del ala traccionada

(a) Cuando S_{xt} ≥ S_{xc}, la fluencia del ala traccionada no es crítica

(b) Cuando S_{xt} < S_{xc}

$$ M_n = R_e\,F_{yf}\,S_{xt}\,(10)^{-3} \tag{F.5.10} $$

siendo:

S_{xt} el módulo resistente elástico de la sección referido al ala traccionada, en cm^3.

## F.6. Miembros de seccion doble Te y canales, flexados alrededor de su eje débil

Las especificaciones de esta Sección son aplicables a miembros de sección doble Te y canales flexando alrededor de su eje débil.

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límite de plastificación (momento plástico) y pandeo local del ala.

> **Comentario C F.6.** Miembros de seccion doble Te y canales, flexados alrededor de su eje débil. Los miembros de sección doble Te y canales flexados alrededor del eje débil no están sometidos a los estados límite de pandeo lateral-torsional y de pandeo del alma. Los estados límite a considerar son la plastificación y el pandeo local del ala.

### F.6.1. Estado límite de plastificación

$$ M_n = M_p = F_y\,Z_y\,(10)^{-3} \le 1{,}5\,F_y\,S_y\,(10)^{-3} \tag{F.6.1} $$

### F.6.2. Estado límite de pandeo local del ala

(a) Cuando λ_f ≤ λ_{pf} (alas compactas) el pandeo local del ala comprimida no es aplicable.

(b) Cuando λ_{pf} < λ_f ≤ λ_{rf} (ala no compacta)

$$ M_n = \left[M_p - (M_p - 0{,}7\,F_y\,S_y\,10^{-3})\left(\frac{\lambda_f - \lambda_{pf}}{\lambda_{rf} - \lambda_{pf}}\right)\right] \tag{F.6.2} $$

(c) Cuando λ_f > λ_{rf} (ala esbelta)

M_n = F_{cr} S_y (10)^{-3}

siendo:

$$ F_{cr} = \frac{138000}{(b_f/t_f)^2} \quad (\text{MPa}) \tag{F.6.3} $$

λ_f la esbeltez del ala = (b_f/t_f).

λ_{pf} la esbeltez límite para ala compacta (Tabla B.4.b: caso 14).

λ_{r f} la esbeltez límite para ala no compacta (Tabla B.4.1b, caso 14).

b_f para alas de sección doble Te = mitad de la longitud del ala completa; para alas de secciones canal = longitud del ala completa, en cm.

t_f el espesor del ala, en cm.

S_y el módulo resistente elástico de la sección respecto del eje y. Para secciones canal se tomará el módulo mínimo, en cm^3.

## F.7. Secciones cajón simétricas con alas compactas, no compactas y esbeltas y con almas compactas y no compactas, flexadas alrededor de un eje de simetría

Las especificaciones de esta Sección son aplicables a miembros de sección cajón simétrica con alas compactas, no compactas o esbeltas y almas compactas o no compactas, flexando alrededor de un eje de simetría.

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límite de plastificación (momento plástico), pandeo lateral-torsional, pandeo local del ala y pandeo local del alma.

> **Comentario C F.7.** Secciones cajón simétricas con alas compactas, no compactas y esbeltas y con almas compactas y no compactas, flexadas alrededor de un eje de simetría. Los cajones soldados no están específicamente incluidos en la AISC-2010 posiblemente en razón de su poca utilización en el mercado norteamericano dada la disponibilidad de tubos rectangulares de variadas dimensiones y de secciones doble Te laminadas de grandes dimensiones. Como eso no ocurre en nuestro medio se han incluido en el Reglamento las secciones cajón simétricas.
>
> Las especificaciones de esta Sección son aplicables a miembros de sección cajón simétrica con alas compactas, no compactas o esbeltas y almas compactas o no compactas, flexando alrededor de un eje de simetría. No se consideran secciones cajón con almas esbeltas pues su utilización no tiene sentido práctico ni económico, y pueden sufrir daños en su transporte y manipuleo.
>
> Los estados límites aplicables son el de plastificación (momento plástico), pandeo lateraltorsional, pandeo local del ala y pandeo local del alma.
>
> Se han mantenido las especificaciones contenidas en el Reglamento CIRSOC 301-2005 para estas secciones y valen los Comentarios generales de las Secciones C-F.1. y C-F.2.
>
> Las especificaciones para tubos rectangulares y cuadrados con y sin costura están contenidas en el Reglamento CIRSOC 302-2005.

### F.7.1. Estado límite de plastificación (momento plástico)

$$ M_n = M_p = F_y\,Z\,(10)^{-3} \le 1{,}5\,F_y\,S\,(10)^{-3} \tag{F.7.1} $$

siendo:

M_p el momento plástico de la sección transversal, en kNm.

Z el módulo plástico de la sección transversal relativo al eje de flexión, en cm^3.

S el módulo resistente elástico de la sección transversal relativo al eje de flexión, en cm^3.

F_y la tensión de fluencia mínima especificada del acero, en MPa.

### F.7.2. Estado límite de pandeo lateral-torsional

Sólo aplicable para flexión alrededor del eje fuerte

La resistencia nominal a flexión, M_n (kNm), se determinará por:

(a) Cuando L_b ≤ L_p M_n = M_{px}

(b) Cuando L_p < L_b ≤ L_r

para cargas aplicadas en las almas o en las alas de la viga:

$$ M_n = C_b\left[M_{px} - (M_{px} - M_r)\left(\frac{L_b - L_p}{L_r - L_p}\right)\right] \le M_{px} \tag{F.7.2} $$

(c) Cuando L_b > L_r

para cargas aplicadas en las almas o en las alas de la viga:

$$ M_n = M_{cr} \le M_{px} \tag{F.7.3} $$

siendo:

M_{px} el momento plástico referido al eje fuerte, en kNm.

L_b la distancia entre puntos de arriostramiento contra el desplazamiento lateral del ala comprimida, o entre puntos de arriostramiento para impedir la torsión de la sección transversal, en cm.

L_p la longitud lateralmente no arriostrada límite definida más adelante, en cm.

L_r la longitud lateralmente no arriostrada límite definida más adelante, en cm.

M_r el momento límite para pandeo lateral-torsional definido más adelante, en kNm.

M_{cr} el momento crítico elástico (kNm) determinado de la siguiente manera:

(1) Para cargas aplicadas en el alma o en el ala inferior de la viga:

$$ M_{cr} = \frac{2\,(10)^{-3}\,E\,C_b}{L_b/r_y}\sqrt{J\,A_g} \tag{F.7.4} $$

(2) Para cargas aplicadas en el ala superior de la viga:

$$ M_{cr} = \frac{1{,}8\,(10)^{-3}\,E\,C_b}{L_b/r_y}\sqrt{J\,A_g} \tag{F.7.5} $$

E el módulo de elasticidad longitudinal del acero, en MPa.

J el módulo de torsión de la sección transversal, en cm^4.

r_y el radio de giro de la sección con respecto al eje principal de menor inercia, en cm.

A_g el área bruta de la sección transversal, en cm^2.

Para determinar la resistencia nominal a flexión cuando la carga está aplicada por encima del ala superior de la viga, se deberá realizar un análisis que considere la influencia de la distancia del punto de aplicación de la carga al baricentro de la sección.

• La longitud lateralmente no arriostrada límite, L_p (cm), será determinada de la siguiente manera:

(1) Para cargas aplicadas en el alma o en el ala inferior de la viga:

$$ L_p = \frac{1{,}3\,(10^{-4})\,r_y\,E}{M_{px}}\sqrt{J\,A_g} \tag{F.7.6} $$

(2) Para cargas aplicadas en el ala superior de la viga:

$$ L_p = \frac{1{,}2\,(10^{-4})\,r_y\,E}{M_{px}}\sqrt{J\,A_g} \tag{F.7.7} $$

siendo:

r_y el radio de giro de la sección con respecto al eje principal de menor inercia, en cm.

• La longitud lateralmente no arriostrada límite, L_r (cm), y el correspondiente momento de pandeo lateral-torsional M_r (kNm), serán determinadas de la siguiente manera:

(1) Para cargas aplicadas en el alma o en el ala inferior de la viga:

$$ L_r = \frac{2\,(10^{-3})\,r_y\,E}{M_r}\sqrt{J\,A_g} \tag{F.7.8} $$

$$ M_r = F_{yf}\,S_x\,(10^{-3}) \tag{F.7.9} $$

(2) Para cargas aplicadas en el ala superior de la viga:

$$ L_r = \frac{1{,}8\,(10^{-3})\,r_y\,E}{M_r}\sqrt{J\,A_g} \tag{F.7.10} $$

$$ M_r = F_{yf}\,S_x\,(10^{-3}) \tag{F.7-11} $$

siendo:

S_x el módulo resistente elástico de la sección con respecto al eje principal de mayor inercia, en cm^3.

r_y el radio de giro de la sección con respecto al eje principal de menor inercia, en cm. Para secciones soldadas, en MPa.

F_{yf} la tensión de fluencia del acero del ala, en MPa.

### F.7.3. Estado límite de pandeo local del ala

La resistencia nominal a flexión, M_n (kNm), se determinará por medio de las siguientes expresiones:

(a) Para alas compactas y no compactas (λ_f ≤ λ_{rf}):

$$ M_n = M_p - (M_p - M_r)\left(\frac{\lambda_f - \lambda_{pf}}{\lambda_{rf} - \lambda_{pf}}\right) \le M_p \tag{F.7.12} $$

(b) Para alas esbeltas (λ_f > λ_{rf}):

$$ M_n = S\,F_{cr}\,(10)^{-3} \tag{F.7.13} $$

siendo:

M_p el momento plástico de la sección transversal relativo al eje de flexión, en kNm.

S el módulo resistente elástico de la sección transversal relativo al eje de flexión, en cm^3.

λ_f la esbeltez del ala (b_f /t_f).

λ_{pf} la esbeltez límite para ala compacta (Tabla B.4.1b :caso 19).

λ_{r f} la esbeltez límite para ala no compacta (Tabla B.4.1b, caso 19).

b_f el ancho del ala según se define en la Sección B.4.1(b), en cm.

t_f el espesor del ala, en cm.

$$ M_r = F_y\,S\,(10)^{-3} \quad \text{en kNm} \tag{F.7.14} $$

F_{cr} la tensión crítica de pandeo

$$ F_{cr} = F_y\,(S_{eff}/S) \quad \text{en MPa} \tag{F.7.15} $$

S_{eff} el módulo resistente elástico de la sección efectiva relativo al eje de flexión. La sección efectiva se determinará con el ancho efectivo reducido b_e del ala comprimida calculado según lo especificado en la Sección E.7.2. [expresión (E.7.17)] con f = F_y, en cm^3

### F.7.4. Estado límite de pandeo local del alma

La resistencia nominal a flexión, M_n (kNm), se determinará por medio de las siguientes expresiones:

Para almas compactas y no compactas (λ_w ≤ λ_{rw}):

$$ M_n = M_p - (M_p - M_r)\left(\frac{\lambda_w - \lambda_{pw}}{\lambda_{rw} - \lambda_w}\right) \le M_p \tag{F.7.16} $$

*Nota de transcripción:* el denominador está impreso con $\lambda_w$ [sic]. En las demás expresiones de la misma forma, como la (F.7.12) para las alas, el último término es la esbeltez límite de sección compacta, que aquí sería $\lambda_{pw}$.

siendo:

M_p el momento plástico de la sección transversal relativo al eje de flexión, en kNm.

λ_w la esbeltez del alma (h/t_w).

λ_{pw} la esbeltez límite para ala compacta (Tabla B.4.1b :caso 21).

λ_{r w} la esbeltez límite para ala no compacta (Tabla B.4.1b, caso 21).

h_w la altura del alma según se define en la Sección B.4.1(b), en cm.

t_w el espesor del alma, en cm.

$$ M_r = F_y\,S\,(10)^{-3} \quad \text{en kNm} \tag{F.7.17} $$

S el módulo resistente elástico de la sección transversal relativo al eje de flexión, en cm^3.

## F.8. Perfiles tubulares sin costura de sección circular

Las especificaciones de esta Sección son aplicables a miembros tubulares de sección circular con una relación D/t < (0,45 E/F_y).

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límite de plastificación (momento plástico) y pandeo local.

> **Comentario C F.8.** Perfiles tubulares sin costura de sección circular. Los tubos circulares no están sometidos a pandeo lateral-torsional. Por ello los estados límite aplicables son el de plastificación y el de pandeo local de la pared del tubo.
>
> Los modos de falla y el comportamiento pospandeo de tubos circulares se pueden agrupar dentro de tres zonas en función de la relación diámetro-espesor (Sherman, 1992; Ziemian, 2010).
>
> (a) Para valores pequeños de (D/t), ocurre una prolongada meseta plástica en la curva momento-rotación. La sección circular se transforma gradualmente en elíptica, se forman eventualmente ondas en la pared por pandeo local, y la resistencia a momento disminuye lentamente. La resistencia a momento flector puede exceder el momento nominal plástico debido al endurecimiento por deformación.
>
> (b) Para valores intermedios de (D/t), casi se alcanza el momento plástico, se desarrolla solo una onda de pandeo local y la resistencia a flexión cae lentamente con poca o ninguna región de meseta plástica.
>
> (c) Para valores altos de (D/t) se forman sorpresivamente múltiples ondas de pandeo con muy poca variación de la sección transversal y la resistencia a flexión cae rápidamente.
>
> Las especificaciones para la resistencia a flexión de tubos circulares reflejan las tres zonas de comportamiento y están basadas en cinco programas experimentales realizados sobre tubos circulares laminados sin costura y conformados con costura por resistencia eléctrica (Ziemian, 2010).

### F.8.1. Estado límite de plastificación (momento plástico)

$$ M_n = M_p = F_y\,Z\,(10)^{-3} \tag{F.8.1} $$

siendo:

Z el módulo plástico de la sección transversal, en cm^3.

### F.8.2. Estado límite de pandeo local

(1) Para secciones compactas (λ ≤ λ_p) el estado límite de pandeo local no es aplicable.

(2) Para secciones no compactas (λ_p < λ ≤ λ_r):

$$ M_n = \left[\frac{0{,}021\,E}{\left(\dfrac{D}{t}\right)} + F_y\right] S\,(10)^{-3} \tag{F.8.2} $$

(3) Para secciones esbeltas (λ >λ_r)

$$ M_n = \left[\frac{0{,}33\,E}{\left(\dfrac{D}{t}\right)}\right] S\,(10)^{-3} \tag{F.8.3} $$

siendo:

λ = (D / t)

λ_p la esbeltez límite para sección compacta (Tabla B.4.1b :caso 23).

λ_r la sbeltez límite para sección no compacta (Tabla B.4.1b, caso 23).

D el diámetro exterior del tubo, en cm.

t el espesor de la pared del tubo, en cm.

S el módulo resistente elástico de la sección circular, en cm^3.

## F.9. Secciones Te y ángulos dobles en unión continua, cargadas en el plano de simetría

Las especificaciones de esta Sección se aplican a miembros con secciones Te y secciones doble ángulo en contacto continuo, cargadas en el plano de simetría.

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límites de plastificación (momento plástico), pandeo lateral-torsional, pandeo local del ala y pandeo local del alma en secciones Te.

> **Comentario C F.9.** Secciones Te y ángulos dobles en unión continua, cargadas en el plano de simetría. La resistencia nominal a pandeo lateral-torsional para vigas Te de simple simetría está dada por una expresión bastante compleja (Galambos 1988, Ziemian, 2010). La expresión (F.9-4) es una expresión simplificada basada en trabajos de Kitipornchai y Trahair (1980). También se puede consultar Ellifritt y otros (1992). La expresión (F.9.4) es la misma adoptada por el Reglamento CIRSOC 301-2005 (Ver expresión F.1.15).
>
> El factor C_b utilizado para vigas doble Te, canales y secciones cajón es deficitario para vigas Te con alma comprimida por flexión. Para estos casos se debe tomar C_b= 1,0. Cuando las vigas flexadas presenten una deformada con doble curvatura, el segmento que tiene el alma comprimida puede determinar la resistencia al pandeo lateral-torsional, aún cuando los momentos flectores sean relativamente pequeños comparados con los de otros segmentos de la longitud no arriostrada y se considere C_b = 1,0. Esto se debe a que la resistencia al pandeo lateral-torsional de un perfil Te con el alma comprimida puede alcanzar solamente alrededor de la cuarta parte de la resistencia del mismo perfil, pero con el alma traccionada. Por ser la resistencia al pandeo lateral muy sensible a la forma del diagrama de momentos, se ha tomado conservadoramente C_b = 1,0. Para los casos de vigas donde el alma esté traccionada por flexión, el detalle de las uniones extremas debe ser proyectado cuidadosamente a fin de minimizar los momentos que puedan resultar por una restricción al giro en los apoyos y que causen compresión en el alma.
>
> El Reglamento CIRSOC 301-2005 no contiene especificaciones para la resistencia al pandeo local del alma de secciones Te o de las alas de ángulos dobles en unión continua sometidas a una variación de tensiones de compresión por flexión. Esto porque la resistencia a pandeo local era tenida en cuenta en la expresión de resistencia a pandeo lateral-torsional (expresión (F.9.4)) cuando la longitud lateralmente no arriostrada L_b se acerca a cero. Si bien esto es un procedimiento correcto, lleva a confusión por parte de los usuarios. Por ello se agregó, en la Especificación AISC-2010, la Sección F.9.4 para considerar el pandeo local de almas de secciones Te comprimidas por flexión, la que ha sido incluida en el Reglamento CIRSOC 301-2017.
>
> El fundamento de las expresiones de aplicación es el siguiente:
>
> La expresión clásica para la tensión crítica de pandeo elástico de placa rectangular es:
>
> $$ F_{cr} = \frac{\pi^2 E\,k}{12(1-\mu^2)(b/t)^2} \tag{C-F.9.1} $$
>
> siendo:
>
> μ = 0,3 (módulo de Poisson).
>
> b/t la relación ancho/espesor de la placa.
>
> k el coeficiente de abolladura.
>
> Para el alma de secciones Te, la relación ancho-espesor será (d / t_w). Las dos placas rectangulares de la Figura C-F.9.1. están empotradas en su borde superior y libres en el borde inferior. Están cargadas respectivamente con una tensión de compresión uniforme y con una tensión de compresión que varía linealmente. Los coeficientes de abolladura k correspondientes son 1,33 y 1,61.(Figura 4.4, Zieman, 2010).
>
> **Figura C-F.9.1. Coeficientes de abolladura para compresión uniforme y compresión linealmente variable.**
>
> ![](../figuras/fig-C-F.9.1.jpg)
>
> *Descripción de la figura:* placa de altura $b$ y espesor $t$ con un borde fijo y el opuesto libre. Con compresión uniforme $F_{cr}$, $k = 1{,}33$. Con compresión que crece linealmente desde el borde fijo hasta $F_{cr}$ en el borde libre, $k = 1{,}61$.
>
> El gráfico de la Figura C-F.9.2. muestra el esquema del criterio para pandeo de placas con borde libre utilizado históricamente por la AISC, también adoptado por el Reglamento CIRSOC 301-2005. Las ordenadas son la relación tensión crítica-tensión de fluencia y las abscisas son una relación ancho-espesor adimensional:
>
> $$ \bar{\lambda} = \frac{b}{t}\sqrt{\frac{F_y}{E}}\sqrt{\frac{12(1-\mu^2)}{\pi^2 k}} \tag{C-F.9.2} $$
>
> El esquema tradicional supone que la tensión crítica será la tensión de fluencia F_y cuando λ̄ ≤ 0,7. El pandeo elástico, con tensión crítica definida por la expresión C-F.9.1., se produce para el valor λ̄ ≥ 1,24 y una tensión crítica F_{cr} ≤ 0,65 F_y. Entre los dos límites se supone una variación lineal para la zona de pandeo inelástico. El límite de F_{cr} = 0,65 F_y toma en cuenta las deformaciones iniciales, las tensiones residuales y la pequeña influencia del efecto poscrítico en los elementos planos no rigidizados. Las hipótesis realizadas son empíricas, pero han probado ser satisfactorias.
>
> **Figura C-F.9.2. Esquema general de las tensiones críticas de pandeo en placas.**
>
> ![](../figuras/fig-C-F.9.2.jpg)
>
> *Descripción de la figura:* $F_{cr}/F_y$ en función de $\dfrac{b}{t}\sqrt{\dfrac{F_y}{E}}\sqrt{\dfrac{12(1-\mu^2)}{\pi^2}}\,\dfrac{1}{\sqrt{k}}$. Tramo de fluencia hasta (0,7 ; 1,0) o hasta (1,0 ; 1,0), rectas de trazos hasta (1,24 ; 0,65) y curva de pandeo elástico, que llega a alrededor de 0,25 para 2,0.
>
> La curva de la Figura C-F.9.3. muestra la gráfica de las expresiones adoptadas para el alma de las secciones Te y las alas de ángulos dobles unidas en forma continua cuando ellas están sometidas a compresión por flexión. El límite de la relación ancho-espesor para la cual F_{cr} = F_y es (usando μ = 0,3 y k = 1,61):
>
> $$ \bar{\lambda} = 0{,}7 = \frac{b}{t}\sqrt{\frac{F_y}{E}}\sqrt{\frac{12(1-\mu^2)}{\pi^2 k}} \rightarrow \frac{b}{t} = \frac{d}{t_w} = 0{,}84\sqrt{\frac{E}{F_y}} $$
>
> La zona de pandeo elástico se ha supuesto gobernada por la misma expresión para el pandeo local de las alas de una viga doble Te flexada alrededor del eje débil, expresión (F.6.3):
>
> $$ F_{cr} = \frac{0{,}69\,E}{\left(\dfrac{d}{t_w}\right)^2} = \frac{0{,}69 \times 200000}{\left(\dfrac{d}{t_w}\right)^2} = \frac{138\,000}{\left(\dfrac{d}{t_w}\right)^2} $$
>
> El coeficiente de abolladura de placa implícito para esta expresión es k = 0,76, lo que resulta una hipótesis conservadora para el alma de secciones Te comprimidas por flexión. La expresión de la recta de transición entre el límite de plastificación y el comienzo del pandeo elástico se da en la Figura C-F.9.3.
>
> **Figura C-F.9.3. Pandeo local del alma de una sección te comprimida por flexión.**
>
> ![](../figuras/fig-C-F.9.3.jpg)
>
> *Descripción de la figura:* $F_{cr}/F_y$ en función de $\dfrac{d}{t_w}\sqrt{\dfrac{F_y}{E}}$. Vale 1,0 hasta 0,84. Entre 0,84 y 1,03, $F_{cr} = F_y\left[2{,}545 - 1{,}839\,\dfrac{d}{t_w}\sqrt{\dfrac{F_y}{E}}\right]$. Desde 1,03, $F_{cr} = 0{,}69\,F_y \Big/ \left[\dfrac{d}{t_w}\sqrt{\dfrac{F_y}{E}}\right]^2$.
>
> La flexión alrededor del eje y de las secciones Te y ángulos dobles unidos en forma continua no está cubierto por el Reglamento, siguiendo a la especificación AISC 2010.
>
> En el Reglamento se ha incorporado una sugerencia planteada en la Especificación AISC 2010 para el estado límite de pandeo local de sus alas funcionando como almas comprimidas por flexión. Conservadoramente, y considerando que el ala es la de un ángulo con la punta comprimida por flexión, puede ser calculado con las especificaciones de la Sección F.10.3., y con las limitaciones para el Momento Nominal dadas por la Sección (F.10.1.).

### F.9.1. Estado límite de plastificación

$$ M_n = M_p \tag{F.9.1} $$

siendo:

(1) Para almas traccionadas

$$ M_n = F_y\,Z_x\,(10)^{-3} \le 1{,}5\,M_y \tag{F.9.2} $$

(2) Para almas comprimidas

$$ M_n = F_y\,Z_x\,(10)^{-3} \le 1{,}0\,M_y \tag{F.9.3} $$

### F.9.2. Estado límite de pandeo lateral-torsional

$$ M_n = M_{cr} = \frac{(10^{-3})\,\pi\sqrt{E\,I_y\,G\,J}}{L_b}\left[B + \sqrt{1 + B^2}\,\right] \tag{F.9.4} $$

siendo:

M_n ≤ 1,5 M_y para almas traccionadas por la flexión.

M_n ≤ 1,0 M_y para almas comprimidas por la flexión.

$$ B = \pm\,2{,}3\,(d/L_b)\sqrt{I_y/J} \tag{F.9.5} $$

d la altura de la sección, en cm.

El signo positivo de B se aplica cuando el alma está traccionada, y el signo negativo cuando el alma está comprimida. Si el borde libre del alma está comprimido en alguna sección de la viga a lo largo de la longitud no arriostrada se deberá usar signo negativo para B.

### F.9.3. Estado límite de pandeo local para alas de sección Te comprimidas

(a) Para secciones Te con alas comprimidas compactas para flexión, el estado límite de pandeo local de ala no es aplicable.

(b) Para secciones Te con alas comprimidas no compactas para flexión:

$$ M_n = \left[M_p - (M_p - 0{,}7\,F_y\,S_{xc}\,10^{-3})\left(\frac{\lambda_f - \lambda_{pf}}{\lambda_{rf} - \lambda_{pf}}\right)\right] \le 1{,}5\,M_y \tag{F.9.6} $$

(c) Para secciones Te con alas comprimidas esbeltas para flexión:

$$ M_n = \frac{0{,}7\,E\,S_{xc}}{\left(\dfrac{b_f}{2t_f}\right)}\,(10)^{-3} \tag{F.9.7} $$

*Nota de transcripción:* el original no eleva al cuadrado la relación $b_f/(2t_f)$ [sic], ni aquí ni en el Anexo 1. En las demás expresiones de pandeo local elástico, como la (F.6.3) para alas esbeltas y la (C-F.9.1) del Comentario de esta misma Sección, la esbeltez va al cuadrado. Verificarlo antes de usar esta expresión.

siendo:

λ_f la esbeltez del ala = (b_f /2 t_f).

λ_{pf} la esbeltez límite para ala compacta (Tabla B.4.1b :caso 11).

λ_{rf} la esbeltez límite para ala no compacta (Tabla B.4.1b, caso 11).

b_f el ancho total del ala de la Te, en cm.

t_f el espesor del ala, en cm.

S_{xc} el módulo resistente elástico de la sección referido al ala comprimida, en cm^3.

Para ángulos dobles con las alas comprimidas el momento nominal M_n (kNm) para el estado límite de pandeo local del ala será determinado con las especificaciones de la Sección F.10.3. con el ancho del ala del ángulo y el límite superior dado por la expresión (F.10.1).

### F.9.4. Estado límite de pandeo local del alma de sección Te comprimida por flexión

$$ M_n = F_{cr}\,S_x\,(10)^{-3} \tag{F.9.8} $$

siendo:

S_x el módulo resistente elástico referido al extremo comprimido del alma, en cm^3.

F_{cr} la tensión crítica de pandeo local del alma, en MPa.

(a) Cuando $\dfrac{d}{t_w} \le 0{,}84\sqrt{\dfrac{E}{F_y}}$

$$ F_{cr} = F_y \tag{F.9.9} $$

(b) Cuando $0{,}84\sqrt{\dfrac{E}{F_y}} < \dfrac{d}{t_w} \le 1{,}03\sqrt{\dfrac{E}{F_y}}$

$$ F_{cr} = \left[2{,}55 - 1{,}84\,\frac{d}{t_w}\sqrt{\frac{F_y}{E}}\,\right] F_y \tag{F.9.10} $$

(c) Cuando $\dfrac{d}{t_w} > 1{,}03\sqrt{\dfrac{E}{F_y}}$

$$ F_{cr} = \frac{0{,}69\,E}{\left(\dfrac{d}{t_w}\right)^2} \tag{F.9.11} $$

Para ángulos dobles y secciones Te con sus alas funcionando como almas comprimidas por flexión alrededor del eje y, el momento nominal M_n para el estado límite de pandeo local del alma será determinado con las especificaciones de la Sección F.10.3. con el ancho del ala del ángulo y el límite superior dado por la expresión (F.10.1).

## F.10. Miembros de ángulo simple

Las especificaciones de esta Sección se aplican a miembros de ángulo simple con o sin restricción al pandeo lateral-torsional continua a lo largo de su longitud.

Los miembros de ángulo simple con restricción al pandeo lateral-torsional continua a lo largo de su longitud, podrán proyectarse en base a la flexión alrededor de sus ejes geométricos (x,y).

Los miembros de ángulo simple sin restricción al pandeo lateral-torsional continua a lo largo de su longitud, deberán proyectarse en base a la flexión alrededor de sus ejes principales (w,z) excepto cuando se permita aplicar las especificaciones para flexión alrededor de sus ejes geométricos.

Si el momento requerido tiene componentes sobre ambos ejes principales, con o sin carga axil, o si el momento requerido es alrededor de uno de los ejes principales y además hay carga axil, se deberá verificar la relación de tensiones combinadas con las especificaciones de la Sección H.2.

Para el proyecto en base a la flexión alrededor de los ejes geométricos se usarán las propiedades de la sección respecto de los ejes x e y, paralelo y perpendicular, respectivamente, al ala del ángulo flexado. Para el proyecto en base a la flexión alrededor de los ejes principales se usarán las propiedades de la sección respecto de los ejes w y z, respectivamente de mayor y de menor inercia.

La resistencia nominal a flexión, M_n (kNm) será el menor valor obtenido para los estados límites de plastificación (momento plástico), pandeo lateral-torsional (cuando sea aplicable) y pandeo local del ala. Para flexión alrededor del eje débil no es aplicable el estado límite de pandeo lateral-torsional.

> **Comentario C F.10.** Miembros de ángulo simple. La resistencia nominal a flexión se establece para los estados límite de plastificación, pandeo local y pandeo lateral-torsional.
>
> Como caso general se consideran los ángulos de alas desiguales y cómo caso especial se consideran los ángulos de alas iguales. Además la flexión de ángulos de alas iguales alrededor de un eje geométrico (eje paralelo a un ala) se trata en forma separada por ser una situación muy común.
>
> Como punta del ángulo se designa a los bordes libres extremos de ambas alas.
>
> En casi todos los casos de flexión donde no exista una restricción, las tensiones que se producen en las dos puntas serán del mismo signo (tracción o compresión). Cuando la flexión, por una restricción al desplazamiento o al giro, se obligue a ser realizada alrededor de un eje geométrico, las tensiones en las puntas van a tener signo contrario.
>
> En general se deberán controlar los estados límite correspondientes a tracción y compresión en ambas puntas, aunque en la mayoría de los casos será evidente cuál es el determinante.
>
> Además para vigas de ángulo único, se deberán considerar apropiados estados límite de servicio. En particular, en barras largas sometidas a flexión no restringida será más probable que sea la deformación y no la resistencia a pandeo local o lateral-torsional lo que defina la dimensión necesaria.
>
> Las especificaciones de esta Sección siguen el formato general para la resistencia nominal para flexión (ver la Figura C-F.2.1.). Hay una zona de plastificación completa, una transición lineal de plastificación parcial y una zona de pandeo elástico.

### F.10.1. Estado límite de plastificación

Para el estado límite de plastificación cuando la punta del ala del ángulo está traccionada: (Figura F.10.1b).

$$ M_n = 1{,}50\,M_y \tag{F.10.1} $$

siendo:

M_y el momento elástico relativo al eje de flexión, en kNm. = F_y S_t (10^{-3})

**Figura F.10.1. Solicitaciones en punta de ala.**

![](../figuras/fig-F.10.1.jpg)

*Descripción de la figura:* ángulos flexados, con la zona comprimida rayada y marcada (−) y la traccionada marcada (+). (a) Flexión alrededor de un eje geométrico, en dos posiciones, y alrededor de un eje principal, con las puntas de las alas comprimidas y el talón traccionado. (b) Los mismos ejes, con la zona rayada del otro lado: alrededor del eje geométrico, el ala vertical; alrededor del eje principal, las puntas de las alas, con el talón hacia arriba.

*Nota de transcripción:* en el dibujo (b) del eje geométrico la zona rayada lleva el signo (+), al revés que en (a). Ante la duda sobre qué punta está comprimida, mirar la imagen y el texto de la Sección F.10.

> **Comentario C F.10.1.** Estado límite de plastificación. La resistencia nominal para el estado límite de plastificación está limitada por el factor 1,50. Esto lleva a una limitación de la resistencia nominal a un valor inferior al momento plástico, para un ángulo flexado alrededor de cualquier eje, ya que la especificación citada es aplicable a todas las condiciones de flexión. El valor 1,25 utilizado anteriormente por la AISC era un valor conservador. Investigaciones posteriores (Earls y Galambos, 1997) demostraron que el factor 1,50 aplicable al momento elástico, representa mejor la limitación aplicable al momento plástico para secciones compactas, a fin de evitar deformaciones plásticas en servicio, dado que el factor de forma de los ángulos es mayor que 1,50.

### F.10.2. Estado límite de pandeo lateral-torsional

Para el estado límite de pandeo lateral-torsional:

(a) Cuando: $M_{ob} \le M_y$

$$ M_n = \left[0{,}92 - 0{,}17\,M_{ob}/M_y\right] M_{ob} \tag{F.10.2} $$

(b) Cuando: $M_{ob} > M_y$

$$ M_n = \left[1{,}92 - 1{,}17\sqrt{M_y/M_{ob}}\,\right] M_y \le 1{,}50\,M_y \tag{F.10.3} $$

siendo:

M_y el momento elástico de la sección relativo al eje de flexión, en kNm.

M_{ob} el momento elástico de pandeo lateral-torsional, en kNm, obtenido de la siguiente manera:

(1) Para flexión de un ángulo de alas iguales alrededor del eje principal de mayor inercia.

$$ M_{ob} = C_b\,\frac{0{,}46\,E\,b^2\,t^2\,(10)^{-3}}{L_b} \tag{F.10.4} $$

(2) Para flexión de un ángulo de alas desiguales alrededor del eje principal de mayor inercia.

$$ M_{ob} = 4{,}9\,E\,(10)^{-3}\,\frac{I_z}{L_b^2}\,C_b\left[\sqrt{\beta_w^2 + 0{,}052\,(L_b\,t/r_z)^2} + \beta_w\right] \tag{F.10.5} $$

siendo:

C_b el factor de modificación calculado con la expresión (F.1.1) con un valor máximo de 1,5.

L_b la longitud lateralmente no arriostrada del miembro, en cm.

b el ancho total de ala con la punta comprimida, en cm.

t el espesor del ángulo, en cm.

I_z el momento de inercia de la sección con respecto al eje principal de menor inercia, en cm^4.

r_z el radio de giro de la sección con respecto al eje principal de menor inercia, en cm.

$\beta_w = \left[\dfrac{1}{I_w}\displaystyle\int_A z\,(w + z^2)\,dA\right] - 2\,z_o$ [sic] propiedad especial de la sección para ángulos de alas desiguales. Es positivo para el ala corta en compresión y negativo para el ala larga en compresión. (Ver en Comentarios de este Capítulo valores de β_w para ángulos de dimensiones comunes). Si el ala larga está en compresión en alguna sección de la longitud de la barra no arriostrada lateralmente se deberá tomar el valor negativo de β_w, en cm.

z_o la coordenada en la dirección del eje z del centro de corte con respecto al centro de gravedad de la sección, en cm.

I_w el momento de inercia de la sección con respecto al eje principal de mayor inercia, en cm^4.

(3) Para flexión alrededor de uno de los ejes geométricos para un ángulo de alas iguales sin compresión axil:

(3.a) sin arriostramiento lateral-torsional

• Cuando la máxima compresión está en la punta del ala del ángulo

$$ M_{ob} = \frac{0{,}66\,E\,b^4\,t\,C_b\,(10)^{-3}}{L_b^2}\left[\sqrt{1 + 0{,}78\,(L_b\,t/b^2)^2} - 1\right] \tag{F.10.6a} $$

• Cuando la máxima tracción está en la punta del ala del ángulo

$$ M_{ob} = \frac{0{,}66\,E\,b^4\,t\,C_b\,(10)^{-3}}{L_b^2}\left[\sqrt{1 + 0{,}78\,(L_b\,t/b^2)^2} + 1\right] \tag{F.10.6b} $$

En este caso M_y en las expresiones (F.10.2) y (F.10.3) deberá tomarse como el 80% del momento elástico calculado con el módulo resistente elástico de la sección con respecto al eje geométrico.

(3.b) Para flexión alrededor de un eje geométrico de un ángulo de alas iguales con arriostramiento para pandeo lateral-torsional sólo en el punto de máximo momento:

• M_{ob} se tomará como 1,25 veces el valor de M_{ob} calculado con las expresiones (F.10.6a) o (F.10.6b) según corresponda.

• M_y se tomará como el momento elástico calculado usando el módulo resistente elástico de la sección.

> **Comentario C F.10.2.** Estado límite de pandeo lateral-torsional. Las expresiones de aplicación son las mismas contenidas en el Reglamento CIRSOC 301-2005 con un ordenamiento mas claro, siguiendo a la Especificación AISC- 2010.
>
> El pandeo lateral-torsional puede limitar la resistencia nominal a flexión de una viga de ángulo simple. Según se muestra en la Figura C-F.10.1., la expresión (F.10.2) representa la zona de pandeo elástico en que la resistencia nominal, M_n, varía entre el 75% y el 92% del momento teórico de pandeo M_{ob}. La expresión (F.10.3) representa la zona de transición de pandeo inelástico entre 0,75 M_y y 1,50 M_y. La expresión (F.10.3) ha sido modificada con respecto a la AISC-LRFD 1993 para que refleje mejor el uso del límite superior adoptado de 1,5 M_y. La máxima resistencia flexional de la viga M_n = 1,5 M_y ocurrirá cuando el momento teórico de pandeo M_{ob} alcance o supere el valor 7,7 M_y como se ilustra en la Figura C-F.10.1. (1 / 0,13 = 7,7).
>
> Las expresiones citadas están basadas en investigaciones realizadas en Australia sobre vigas de ángulos simples y en un modelo analítico de la sección formado por dos elementos rectangulares de ancho igual al real del ala menos la mitad de su espesor. (Leigh y Lay, 1984; Australian Institute of Steel Construction, 1975; Leigh y Lay, 1978; Madugula y Kennedy, 1985).
>
> **Figura C-F.10.1. Límites para pandeo lateral-torsional de una viga de ángulo simple.**
>
> ![](../figuras/fig-C-F.10.1.jpg)
>
> *Descripción de la figura:* $M_n/M_y$ en función de $M_y/M_{ob}$. Plastificación total: 1,50 hasta $M_y/M_{ob} = 0{,}13$. Zona inelástica, expresión (F.10.3): pasa por 1,0 para 0,67 y llega a 0,75 para 1,0. Zona elástica, expresión (F.10.2), desde 1,0.
>
> Una viga de ángulo simple cargada paralelamente a un ala, va a flexarse y deformarse en la dirección del ala sólo si el ángulo está lateralmente arriostrado en toda su longitud. En este caso se produce flexión simple alrededor de un eje geométrico sin que exista rotación ni desplazamiento lateral de la sección. Por ello para la determinación de la resistencia de diseño y para las deformaciones se deberán usar las propiedades de la sección referidas al eje geométrico.
>
> Si sólo la sección de máximo momento está lateralmente arriostrada, los efectos del pandeo lateral-torsional en los segmentos no arriostrados bajo la flexión simple deberán ser considerados con el procedimiento indicado en la Sección F.10.2.3(b).
>
> Cuando una viga de ángulo simple no arriostrada lateralmente, sea cargada paralelamente a un ala se desplazará tanto en la dirección de la carga como lateralmente. Su comportamiento podrá ser analizado descomponiendo la carga y/o los momentos en las direcciones de los ejes principales y componiendo o sumando los efectos de la flexión alrededor de esos ejes principales. La subsección (a) de la Sección F.10.2.3. se incorpora para simplificar y hacer expeditivo el cálculo para ángulos de alas iguales en esta situación, muy común en la práctica.
>
> En una viga de ángulo simple de alas iguales, lateralmente no arriostrada, y para la condición de carga indicada, la tensión normal máxima en la punta del ala (en la dirección de la flexión) va a ser aproximadamente un 25% mayor que la calculada usando el módulo resistente elástico de la sección referido al eje geométrico. La utilización del valor de M_{ob} obtenido de la expresión (F.10.6a) y (F.10.6b) y el cálculo del M_y usando el 0,80 del módulo resistente elástico de la sección con respecto al eje geométrico, representan la flexión real alrededor del eje inclinado que se indica en la Figura C-F.10.2.
>
> **Figura C-F.10.2. Flexión alrededor de un eje geométrico de ángulo de alas iguales lateralmente no arriostrado.**
>
> ![](../figuras/fig-C-F.10.2.jpg)
>
> *Descripción de la figura:* ángulo de alas iguales con carga de flexión paralela a un ala. El eje neutro queda inclinado respecto del eje geométrico $x$. La sección se desplaza en vertical $\delta_v = 1{,}56\,\delta$ y en horizontal $\delta_h = 0{,}94\,\delta$, siendo $\delta$ la deformación calculada utilizando el momento de inercia respecto al eje geométrico.
>
> La deformación total real será aproximadamente un 82% mayor que la deformación calculada usando el momento de inercia de la sección respecto del eje geométrico de flexión. La deformación tiene dos componentes: uno vertical (en la dirección de la carga aplicada) de 1,56 veces el valor calculado, y uno horizontal de 0,94 veces el valor calculado. La deformación total resultante tiene en general dirección normal al eje principal de menor inercia. ( ver la Figura C- F.10.2.). Esta deformación debida a la flexión sin restricciones al giro y/o al desplazamiento lateral deberá ser considerada en el estudio de los estados límite de servicio, que a menudo definen las dimensiones necesarias del perfil en lugar del estado límite último de pandeo lateral-torsional.
>
> El hecho de que la componente horizontal de la deformación sea aproximadamente el 60% de la componente vertical (0,94/1,56 ≈ 0,6) significa que la fuerza de arriostramiento necesaria para asegurar una deformación sólo vertical (ver Sección F.5.2.1.) deberá ser el 60% de la fuerza vertical aplicada (o equivalentemente producir un momento del 60% del momento aplicado), lo que resulta un valor muy significativo.
>
> El pandeo lateral-torsional está limitado por el momento crítico elástico M_{ob} (Leigh y Lay. 1984 y 1978) dado por la expresión (F.10.6a). Esta expresión está basada en la siguiente expresión general del momento crítico para un perfil de alas iguales:
>
> $$ M_{cr} = \frac{2{,}33 \cdot E \cdot b^4 \cdot t}{(1 + 3\cos^2\theta)(k \cdot L)^2}\left[\sqrt{\operatorname{sen}^2\theta + \frac{0{,}156\,(1 + 3\cos^2\theta)(k \cdot L)^2\,t^2}{b^4}} + \operatorname{sen}\theta\right] \tag{C-F.5.1} $$
>
> *Nota de transcripción:* el número (C-F.5.1) es el del original; el texto del Comentario la cita también como (C-F.10.1).
>
> La expresión (F.10.6a) se basa en la expresión (C-F.5.1) para la condición mas severa, que es cuando la punta del ala del ángulo está en compresión y corresponde a θ = -45º. (ver la Figura C-F.10.3.).
>
> **Figura C-F.10.3. Angulo de alas iguales en caso general de flexión.**
>
> ![](../figuras/fig-C-F.10.3.jpg)
>
> *Descripción de la figura:* ángulo de alas iguales $b$ y espesor $t$, con el centro de corte, el centro de gravedad y los ejes principales mayor ($W$) y menor ($Z$). El momento $M_{cr}$ forma con el eje $W$ el ángulo $+\theta$.
>
> El pandeo lateral torsional también puede limitar la resistencia a flexión de la sección transversal cuando la máxima tensión en la punta del ángulo sea de tracción para la flexión alrededor de un eje geométrico, especialmente cuando se utilice la capacidad límite dada en la Sección F.10.2. Usando θ = 45º en la expresión (C-F.10.1) se obtiene la expresión (F.10.6b) con +1 en lugar de (–1) en el último término.
>
> El factor de corrección C_b para considerar los casos con diagramas de momentos no uniformes ha sido analizado en el Comentario de la Sección F.1. En forma conservadora y sin realizar un análisis más detallado, para vigas formadas por un sólo angular se limita su valor a un máximo de 1,5 para considerar la flexión disimétrica que resulta en ese tipo de secciones.
>
> Cuando el ángulo simple sometido a flexión no esté lateralmente arriostrado, la tensión resultante en la punta del ala paralela al eje de la flexión aplicada será del mismo signo que la máxima tensión en la punta de la otra ala. Para ángulos de alas iguales, la tensión en la punta del ala paralela al eje de la flexión aplicada es del orden de la tercera parte de la tensión máxima. Por ello cuando se analice un ángulo de este tipo sólo será necesario comparar con la resistencia nominal a flexión correspondiente a la punta del ala donde se produzca la máxima tensión. Dado que la resistencia nominal, según la Sección F.10.2.3. considera la combinación de los momentos con respecto a los dos ejes principales y la expresión (F.10-6a) representa el momento crítico para esa combinación de momentos flexores, cuando se considere la combinación de solicitaciones axiles y de flexión, sólo será necesario considerar un término simple de flexión.
>
> En los ángulos de alas desiguales y ángulos de alas iguales sin arriostramiento lateral, las fuerzas o momentos aplicados en todos los casos deberán ser descompuestas en sus componentes según los ejes principales y se deberá considerar la flexión disimétrica resultante usando las expresiones de interacción del Capítulo H.
>
> Para ángulos de alas iguales sometidos a flexión alrededor del eje principal de mayor momento de inercia, la expresión (F.10.4) en combinación con las expresiones (F.10.2) o (F.10.3) definen el momento resistente nominal para el estado límite de pandeo lateral-torsional. Ello se basa en el momento crítico M_{cr} dado por la extensión (C-F.10.1) considerando θ = 0.
>
> El momento nominal por pandeo lateral-torsional será inferior a 1,5 M_y sólo para kL/t ≥ 50.600 / F_y (F_y en MPa). (Corresponde a M_{ob} = 7,7 M_y). Si el parámetro (kL).t / b² es pequeño (menor aproximadamente a 0,87 C_b para este caso) el pandeo local va a definir el momento nominal resistente de la sección y el estado límite de pandeo lateral-torsional no necesitará ser verificado. La resistencia nominal para pandeo local será determinada con las especificaciones de la Sección F.10.3.
>
> En un perfil ángulo de alas desiguales el pandeo lateral-torsional alrededor del eje principal de mayor inercia (w) será controlado por M_{ob} dado por la expresión (F.10.5).
>
> El factor β_w es una propiedad de la sección. Refleja la posición relativa del centro de corte con respecto al eje principal de inercia y la dirección de la flexión cuando la barra es sometida a un momento flexor uniforme. Un valor β_w positivo y un valor máximo de M_{ob}, ocurren cuando el centro de corte está en compresión por efecto de la flexión, mientras que un β_w negativo y un valor mínimo de M_{ob} resultan cuando el centro de corte está en tracción por acción de la flexión. (Ver la Figura C-F.10.4.). El efecto de β_w es consistente con el comportamiento de las vigas con secciones doble Te de simple simetría, que son más estables cuando el ala comprimida es más grande que el ala traccionada.
>
> En la flexión de ángulos de alas iguales alrededor del eje principal w, el valor de β_w resulta igual a cero debido a la simetría y para ese caso la expresión (F.10.5) queda reducida a la expresión (F.10.4).
>
> En el caso de flexión con doble curvatura, parte de la longitud no arriostrada tiene β_w positivo, y el resto β_w negativo, por lo que conservadoramente se considera el valor negativo para todo el segmento lateralmente no arriostrado.
>
> El parámetro β_w es esencialmente independiente del espesor del ángulo (menos del 1% de variación respecto del valor medio) y depende fundamentalmente de los anchos de las alas. Para el cálculo se pueden utilizar los valores medios indicados en la Tabla C-F.5.1.
>
> **Figura C-F.10.4. Ángulos de alas desiguales en flexión.**
>
> ![](../figuras/tab-C-F.5.1.jpg)
>
> *Descripción de la figura:* ángulo de alas desiguales con sus ejes principales $W$ y $Z$, el centro de corte y el momento $M_{ob}$ alrededor de $W$. En (a), con el centro de corte en la zona comprimida, corresponde $+\beta_w$; en (b), con el momento en sentido contrario, $-\beta_w$. Caso especial: para alas iguales, $\beta_w = 0$.
>
> **Tabla C-F.5.1. Valores de $\beta_w$ para ángulos**
>
> | Tamaño del Ángulo (cm) | $\beta_w$ (cm)* |
> |---|---|
> | 22,86 x 10,16 | 16,61 |
> | 20,32 x 15,24 | 8,41 |
> | 20,32 x 10,16 | 13,92 |
> | 17,78 x 10,16 | 11,10 |
> | 15,24 x 10,16 | 7,98 |
> | 15,24 x 8,89 | 9,37 |
> | 12,7 x 8,89 | 6,10 |
> | 12,7 x 7,62 | 7,59 |
> | 10,16 x 8,89 | 2,21 |
> | 10,16 x 7,62 | 4,19 |
> | 8,89 x 7,62 | 2,21 |
> | 8,89 x 6,35 | 4,11 |
> | 7,62 x 6,35 | 2,18 |
> | 7,62 x 5,08 | 3,96 |
> | 6,35 x 5,08 | 2,16 |
> | Alas iguales | 0,00 |
>
> \* $\beta_w$ tiene un valor negativo o positivo dependiendo de la dirección de la flexión (ver la Figura C-F.10.4.)

### F.10.3. Estado límite de pandeo local del ala

Para el estado límite de pandeo local, cuando la punta del ala del ángulo está comprimida: (Figura F.10.1a):

Cuando: $\dfrac{b}{t} \le 0{,}54\sqrt{\dfrac{E}{F_y}}$

$$ M_n = 1{,}50\,F_y\,S_c\,(10^{-3}) \tag{F.10.7} $$

Cuando: $0{,}54\sqrt{\dfrac{E}{F_y}} < \dfrac{b}{t} \le 0{,}91\sqrt{\dfrac{E}{F_y}}$

$$ M_n = F_y\,S_c\,(10^{-3})\left[1{,}50 - 0{,}93\left(\frac{b/t}{0{,}54\sqrt{E/F_y}} - 1\right)\right] \tag{F.10.8} $$

Cuando: $\dfrac{b}{t} > 0{,}91\sqrt{\dfrac{E}{F_y}}$

$$ M_n = 1{,}34\,Q_s\,F_y\,S_c\,(10^{-3}) \tag{F.10.9} $$

siendo:

M_n la resistencia nominal a flexión, en kNm.

b el ancho total del ala del ángulo con la punta comprimida, en cm.

t el espesor del ala del ángulo con la punta comprimida, en cm.

F_y la tensión de fluencia mínima especificada, en MPa.

Q_s el factor de reducción para ángulos simples dado en Capítulo E, Sección E.7.1..

S_c el módulo resistente elástico de la sección relativo al eje de flexión y correspondiente a la punta comprimida, en cm^3.

Para flexión de un ángulo de alas iguales alrededor de un eje geométrico sin arriostramiento para pandeo lateral-torsional, S_c se tomará como 0,80 del módulo resistente elástico de la sección respecto del eje geométrico.

> **Comentario C F.10.3.** Estado límite de pandeo local del ala. Los límites de b/t han sido modificados con respecto a la versión 1993 de la AISC-LRFD. Anteriormente se utilizaron los correspondientes a ángulos simples sometidos a compresión centrada o sea con compresión uniforme en toda la sección. Los ahora adoptados son más representativos de la situación que se produce en la flexión. Generalmente las tensiones de compresión por flexión son variables a lo largo del ala, lo que permite el uso de límites mayores que para la tensión uniforme. Aún en el caso de flexión alrededor del eje geométrico que produce tensión uniforme en el ala, por la influencia del ala traccionada los límites adoptados resultan conservadores lo que se ha probado por su comparación con los resultados obtenidos de los ensayos realizados por Earls y Galambos (1997).

## F.11. Barras macizas de sección rectangular y circular

Las especificaciones de esta Sección son aplicables a barras macizas de sección rectangular y circular flexadas alrededor de cualquiera de sus ejes geométricos.

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límite de plastificación (momento plástico) y de pandeo lateral-torsional.

> **Comentario C F.11.** Barras macizas de sección rectangular y circular. Las especificaciones de la Sección F.11. son aplicables a barras macizas de sección rectangular o circular. El estado límite que prevalece para dichas barras es la plastificación, con el momento nominal igual al momento plástico M_{p .} Dado que el factor de forma de una sección rectangular es 1,5 y el de una sección circular es 1,7, se debe limitar el momento nominal para el estado límite de plastificación a 1,5 M_y, con el fin de controlar la deformación excesiva o permanente para las solicitaciones de servicio.
>
> Una excepción a lo dicho ocurre en las barras rectangulares con altura mayor a su ancho, sin arriostramiento lateral continuo y con flexión alrededor del eje fuerte. En ellas puede ser determinante el estado límite de pandeo lateral-torsional.
>
> Las especificaciones son las mismas contenidas en el Reglamento CIRSOC 301-2005 en la Tabla A-F.1.1.

### F.11.1. Estado límite de plastificación

Para:

• barras macizas rectangulares con $\dfrac{L_b\,d}{t^2} \le \dfrac{0{,}08\,E}{F_y}$ flexadas alrededor de su eje fuerte.

• barras macizas rectangulares flexadas alrededor de su eje débil.

• barras macizas circulares:

$$ M_n = M_p = F_y\,Z\,(10)^{-3} \le 1{,}5\,M_y \tag{F.11.1} $$

### F.11.2. Estado límite de pandeo lateral-torsional

(a) barras macizas rectangulares con $\dfrac{0{,}08\,E}{F_y} < \dfrac{L_b\,d}{t^2} \le \dfrac{1{,}9\,E}{F_y}$ flexadas alrededor de su eje fuerte

$$ M_n = C_b\left[1{,}52 - 0{,}274\left(\frac{L_b\,d}{t^2}\right)\frac{F_y}{E}\right] M_y \le M_p \le 1{,}5\,M_y \tag{F.11.2} $$

(b) barras macizas rectangulares con $\dfrac{L_b\,d}{t^2} > \dfrac{1{,}9\,E}{F_y}$ flexadas alrededor de su eje fuerte

$$ M_n = F_{cr}\,S_x\,(10)^{-3} \le M_p \le 1{,}5\,M_y \tag{F.11.3} $$

con:

$$ F_{cr} = \frac{1{,}9\,E\,C_b}{(L_b\,d)/t^2} \tag{F.11.4} $$

siendo:

L_b la longitud entre puntos arriostrados contra desplazamiento lateral de la zona comprimida, o entre puntos arriostrados para prevenir el giro de la sección, en cm.

d la altura de la barra rectangular (perpendicular al eje de flexión), en cm.

t el ancho de la barra rectangular (paralelo al eje de flexión), en cm.

M_p el momento plástico de la sección, en kNm.

M_y el momento elástico de la sección, en kNm.

S_x el módulo resistente elástico de la sección respecto del eje fuerte, en cm^3.

(c) Para barras rectangulares flexadas alrededor del eje débil y para barras macizas de sección circular, no es aplicable el estado límite de pandeo lateral-torsional.

## F.12. Miembros con secciones asimétricas

Las especificaciones de esta Sección se aplican a todos los miembros con secciones asimétricas excepto miembros de ángulo simple.

La resistencia nominal a flexión, M_n (kNm), será el menor valor obtenido para los estados límite de fluencia (momento elástico), de pandeo lateral-torsional y de pandeo local siendo:

$$ M_n = F_n\,S_{mín}\,(10)^{-3} \tag{F.12.1} $$

siendo:

S_{mín} el menor módulo resistente elástico de la sección respecto del eje de flexión, en cm^3.

F_n la tensión nominal para cada estado límite, en MPa.

> **Comentario C F.12.** Miembros con secciones asimétricas. Cuando en el proyecto estructural aparecen vigas con secciones sin ejes de simetría o cualquier otra forma seccional para la cual no existen especificaciones en el Capítulo F del Reglamento, las tensiones producidas por la flexión se deberán limitar a la tensión de fluencia o a la tensión crítica de pandeo local o de pandeo lateral-torsional. La distribución de tensiones y/o la tensión de pandeo deberá ser determinada con los principios de la Mecánica Estructural obtenida de libros de texto o manuales, tales como la Guía SSRC (Zemian,2010), publicaciones en revistas de calidad técnica reconocida o análisis por elementos finitos. Como alternativa, el Proyectista o Diseñador Estructural puede solucionar el problema eligiendo un perfil dentro de los especificados en las Secciones F.2. a F.11. del Reglamento.

### F.12.1. Estado límite de fluencia

$$ F_n = F_y \tag{F.12.2} $$

### F.12.2. Estado límite de pandeo lateral-torsional

$$ F_n = F_{cr} \le F_y \tag{F.12.3} $$

siendo:

F_{cr} la tensión crítica de pandeo lateral-torsional de la sección, determinada mediante análisis, en MPa.

Para secciones Z se tomará F_{cr} igual al 50% de la tensión crítica F_{cr} correspondiente a una sección canal con las mismas propiedades de ala y alma.

### F.12.3. Estado límite de pandeo local

$$ F_n = F_{cr} \le F_y \tag{F.12.4} $$

siendo:

F_{cr} la tensión crítica de pandeo local de la sección, determinada mediante análisis, en MPa.

## F.13. Requisitos dimensionales para vigas y vigas armadas

### F.13.1. Reducciones en la resistencia de miembros con agujeros en las alas traccionadas

Las especificaciones de esta Sección se aplican a vigas laminadas, vigas armadas, vigas armadas de alma esbelta y vigas con platabandas, que presenten agujeros en sus alas traccionadas y sean dimensionadas en base a la resistencia flexional de la sección bruta.

Además de los estados límite especificados en otras Secciones de este Capítulo, la resistencia nominal a flexión quedará limitada por el estado límite de rotura del ala traccionada.

(a) Cuando F_u A_{fn} ≥ Y_t F_y A_{fg} no es aplicable, el estado límite de rotura del ala traccionada.

(b) Cuando F_u A_{fn} < Y_t F_y A_{fg}, la resistencia nominal a flexión, M_n (kNm), en la sección de los agujeros del ala traccionada se tomará:

$$ M_n \le \frac{F_u\,A_{fn}}{A_{fg}}\,S_x\,(10)^{-3} \tag{F.13.1} $$

siendo:

A_{fg} el área bruta del ala traccionada calculada con las especificaciones de la Sección D.3.1., en cm^2.

A_{fn} el área neta del ala traccionada calculada con las especificaciones de la Sección D.3.2., en cm^2.

Y_t = 1,0 para (F_y / F_u) ≤ 0,8 = 1,1 para los otros casos.

F_y la tensión de fluencia mínima especificada del acero del ala traccionada, en MPa.

F_u la tensión de rotura a tracción del acero del ala traccionada, en MPa.

> **Comentario C F.13.1.** Reducciones en la resistencia de miembros con agujeros en las alas traccionadas. Históricamente, las especificaciones para reducción de resistencia en vigas laminadas y soldadas con agujeros en el ala traccionada estaban basadas tanto en un porcentaje de reducción independiente de la resistencia del material como por una relación entre las resistencias del ala a rotura por tracción y a fluencia, con factores de resistencia diferenciados. En ambos casos las especificaciones fueron desarrolladas en base a ensayos con vigas de acero con tensión de fluencia mínima especificada menor o igual que 248 MPa. Las especificaciones del Reglamento CIRSOC 301-2005 responden al segundo criterio enunciado.
>
> Ensayos más recientes (Dexter y Alstadt, 2004; Yuan y otros, 2004) indican que la resistencia a tracción del ala con agujeros por flexión, y por ende el momento nominal, puede ser determinada más exactamente por la comparación de F_y A_{fg} y F_u A_{fn}, con un pequeño ajuste cuando la relación F_y / F_u sea mayor que 0,8. Si la sección que disminuye los agujeros es suficiente para afectar la resistencia nominal, la tensión crítica se reducirá en el valor F_u (A_{fn} / A_{fg}) y éste se deberá multiplicar conservadoramente por el módulo elástico S_x.
>
> El factor de resistencia utilizado para el Capítulo F (φ = 0,9) es el normalmente aplicado para las resistencias de los estados límite de fluencia. En el caso de rotura del ala traccionada por la presencia de agujeros, las especificaciones de esta Sección utilizan el mismo factor de resistencia. Dado que los efectos de la expresión (F.13.1) dan que hay que multiplicar el módulo elástico por una tensión que es siempre menor que la tensión de fluencia, se puede demostrar que aplicar ese factor de resistencia entrega siempre un resultado conservador cuando (Z/S) ≤ 1,2. También se puede demostrar, utilizando un adecuado modelo para la resistencia a la rotura, que la utilización del citado factor de resistencia puede ser conservador cuando (Z/S) > 1,2 (Geschwindner, 2010).
>
> Por todo lo anterior se ha adoptado para este Reglamento lo establecido por la Especificación AISC-2010 en reemplazo de lo establecido en el Reglamento CIRSOC 301-2005.

### F.13.2. Valores límites de las dimensiones de miembros de sección doble Te

• Los miembros de sección doble Te de simple simetría deben satisfacer el límite siguiente:

$$ 0{,}1 \le \frac{I_{yc}}{I_y} \le 0{,}9 \tag{F.13.2} $$

siendo:

I_{yc} el momento de inercia del ala comprimida respecto del eje de simetría y, en cm^4.

I_y el momento de inercia de la sección total respecto del eje de simetría y, en cm^4.

• Los miembros armados de sección doble Te con alma esbelta (homogéneas o hibridas) deben satisfacer los límites siguientes:

(a) Para a/h ≤ 1,5

$$ \frac{h}{t_w} \le 11{,}7\sqrt{\frac{E}{F_{yf}}} \tag{F.13.3} $$

(b) Para a/h > 1,5

$$ \frac{h}{t_w} \le \frac{0{,}48\,E}{\sqrt{F_{yf}\,(F_{yf} + 114)}} \tag{F.13.4} $$

siendo:

a la distancia libre entre rigidizadores transversales, en cm.

h para secciones laminadas: distancia libre entre alas menos los radios de acuerdo entre el alma y cada ala; para secciones armadas con pasadores: distancia entre líneas adyacentes de bulones; para secciones armadas soldadas: distancia libre entre alas, en cm.

t_w el espesor del alma, en cm.

F_{yf} la tensión de fluencia mínima especificada del acero del ala, en MPa.

En vigas armadas con almas no rigidizadas h/t_w deberá ser menor o igual a 260. La relación entre el área del alma y el área del ala comprimida debe ser menor o igual a 10.

> **Comentario C F.13.2.** Valores límites de las dimensiones de miembros de sección doble Te. Las especificaciones de esta Sección son las mismas que las del Reglamento CIRSOC 301-2005 en su Sección A-G.1. del Apéndice G, basadas en la AISC- LRFD (1999). Se han mantenido los valores para las tensiones residuales de perfiles laminados y soldados.

### F.13.3. Chapas y platabandas adicionadas a las alas

Las alas de vigas armadas soldadas pueden variar su ancho o espesor, ya sea por el empalme de chapas o por el uso de platabandas.

El área total de las platabandas no superará el 70 % del área total del ala, en vigas y vigas armadas abulonadas.

Los bulones de alta resistencia o cordones de soldadura que vinculan el alma con el ala, o el ala con las platabandas, deberán ser dimensionados para resistir los esfuerzos tangenciales resultantes de la flexión de la viga. Su distribución longitudinal será función de la intensidad y variación de las tensiones tangenciales. No obstante dicha separación longitudinal no excederá los máximos permitidos para barras comprimidas o traccionadas especificados en las Secciones E.6. y D.4. respectivamente. Los bulones o cordones de soldadura que unan ala y alma serán también dimensionados para transmitir al alma cualquier carga aplicada directamente al ala, excepto que se tomen los recaudos para transmitir dichas cargas por apoyo directo en el alma.

Platabandas que no tengan la longitud total de la barra, deberán extenderse mas allá del punto teórico necesario y el tramo excedente se unirá a la viga laminada o viga armada con bulones de alta resistencia con uniones del tipo de deslizamiento crítico o cordones de soldadura. La unión debe ser dimensionada para tener la resistencia de diseño aplicable según las Secciones J.2.2., J.3.8., o B.3.9., y de manera que se desarrolle en el punto final teórico, la parte de la resistencia de diseño a flexión de la viga o viga armada correspondiente a la platabanda.

Para platabandas soldadas, la unión soldada que une el tramo final de la platabanda a la viga laminada o viga armada deberá tener cordones continuos de longitud a' (definida mas adelante) a lo largo de ambos bordes de la platabanda y dimensionados según corresponda para tener la resistencia de diseño necesaria para desarrollar a la distancia a' del extremo de la platabanda, la parte correspondiente a la platabanda de la resistencia de diseño de la viga armada. (ver la Figura F.13.1.).

**Figura F.13.1. Determinación de a'.**

![](../figuras/fig-F.13.1.jpg)

*Descripción de la figura:* extremo de una platabanda soldada al ala de una viga, de ancho $b_p$ y espesor $t_p$, con cordones de lado $z$. La longitud $a'$ se mide desde el punto teórico de interrupción (A) hasta el extremo de la platabanda:

| Caso | $a'$ |
|---|---|
| $z \ge (3/4)\,t_p$ y existe cordón frontal | $b_p$ |
| $z < (3/4)\,t_p$ y existe cordón frontal | $1{,}5\,b_p$ |
| No existe cordón frontal | $2\,b_p$ |

(a) Cuando en el extremo de la platabanda existe un cordón de soldadura transversal continuo de lado z mayor o igual que 3/4 del espesor t_p de la platabanda:

$$ a' = b_p \tag{F.13.5} $$

siendo:

b_p el ancho de la platabanda, en cm.

(b) Cuando en el extremo de la platabanda existe un cordón de soldadura transversal continuo de lado z menor que 3/4 del espesor t_p de la platabanda:

$$ a' = 1{,}5\,b_p \tag{F.13.6} $$

(c) Cuando en el extremo de la platabanda no existe cordón transversal:

$$ a' = 2\,b_p \tag{F.13.7} $$

> **Comentario C F.13.3.** Chapas y platabandas adicionadas a las alas. Las platabandas no necesitan extenderse en toda la longitud del perfil o viga armada. La unión de los extremos entre la platabanda y la viga se deben proyectar para resistir la totalidad de la fuerza en la platabanda. Las uniones entre la platabanda y el ala de la viga deben trasmitir la fuerza tangencial entre el ala y la platabanda generada por la resistencia requerida.
>
> Las especificaciones para las longitudes mínimas de los cordones de soldadura en los extremos de la platabanda, mas allá del punto teórico, reflejan la distribución irregular de tensiones en las soldaduras debida al retardo de corte en las uniones cortas.

### F.13.4. Vigas de miembros apareados

Cuando dos o más miembros (perfiles doble Te, canales o vigas armadas) son apareados para formar un solo miembro flexado, ellos deberán unirse de manera que los mismos trabajen en conjunto. Cuando existen cargas concentradas que son llevadas de un miembro a otro o distribuidas entre ellos, deberán soldarse o abulonarse diafragmas con la suficiente rigidez y resistencia para distribuir la carga entre los miembros.

### F.13.5. Longitud lateralmente no arriostrada para redistribución de momentos

Cuando se realice la redistribución de momentos en vigas según las especificaciones de la Sección B.3.5., la longitud lateralmente no arriostrada del ala comprimida L_b, adyacente a la sección del momento redistribuido, deberá ser menor o igual a L_{pd} (cm), siendo:

(a) Para miembros con secciones doble Te de doble y simple simetría, con el ala comprimida de área igual o mayor que el área del ala traccionada (incluyendo secciones híbridas), y cargados en el plano del alma:

$$ L_{pd} = \left[0{,}12 + 0{,}076\left(\frac{M_1}{M_2}\right)\right]\left(\frac{E}{F_y}\right) r_y \tag{F.13.8} $$

(b) Para miembros de sección rectangular maciza y de sección cajón simétrica:

$$ L_{pd} = \left[0{,}17 + 0{,}10\left(\frac{M_1}{M_2}\right)\right]\left(\frac{E}{F_y}\right) r_y \ge 0{,}10\left(\frac{E}{F_y}\right) r_y \tag{F.13.9} $$

siendo:

F_y la tensión de fluencia mínima especificada para el acero del ala comprimida, en MPa.

M_1 el menor momento flexor en valor absoluto en un extremo del segmento no arriostrado considerado, en kNm.

M_2 el mayor momento flexor en valor absoluto en un extremo del segmento no arriostrado considerado, en kNm.

r_y el radio de giro de la sección con respecto al eje principal de menor inercia, en cm.

M_1 / M_2 se tomará positivo cuando los momentos producen doble curvatura y negativo cuando producen simple curvatura.

No hay límite para L_b para miembros con secciones transversales cuadradas o circulares. Tampoco hay límite para L_b en vigas de cualquier sección transversal flexadas alrededor del eje principal de menor momento de inercia.

> **Comentario C F.13.5.** Longitud lateralmente no arriostrada para redistribución de momentos. Las especificaciones sobre redistribución de momentos de la Sección B.3.5. refieren a esta Sección para establecer la máxima longitud no arriostrada necesaria para que los momentos puedan ser redistribuidos. Partes de los miembros que necesitan rotar inelásticamente cuando se redistribuyen momentos, necesitan una separación menor de los arriostramientos que en casos similares de vigas continuas. Las expresiones (F.13.8) y (F.13.9) definen las longitudes máximas no arriostradas permitidas en las cercanías de las secciones donde se redistribuyen momentos para secciones de doble simetría y secciones doble Te de simple simetría con el ala comprimida de sección mayor que el ala traccionada, todas flexadas alrededor del eje fuerte. Estas expresiones son las mismas incluídas en el Reglamento CIRSOC 301-2005 y están basadas en investigaciones realizadas por Yura y otros (1978).
