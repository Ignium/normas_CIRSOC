# Capítulo G. Proyecto de miembros sometidos a corte

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 163–171; del PDF de Comentarios: 137–145.*

Las especificaciones de este Capítulo son aplicables al proyecto de almas de miembros de doble y simple simetría incluyendo vigas híbridas, de ángulos simples y de tubos de sección circular sin costura, solicitados a corte en el plano del alma por flexión alrededor del eje fuerte. Tambien se aplican a perfiles de doble y simple simetría solicitados a corte por flexión alrededor del eje débil.

Su contenido está organizado de la siguiente manera:

- G.1. Especificaciones generales

- G.2. Miembros con almas no rigidizadas y con almas rigidizadas

- G.3. Resistencia al corte con acción del campo a tracción

- G.4. Ángulos simples

- G.5. Tubos de sección circular sin costura

- G.6. Corte por flexión alrededor del eje débil de secciones de doble y simple simetría

- G.7. Interacción entre flexión y corte

- G.8. Vigas con aberturas en el alma.

• Para corte en secciones asimétricas ver la Sección H.3.3..

• Para la resistencia de diseño al corte de elementos afectados del miembro y elementos auxiliares de una unión ver la Sección J.4.2..

• Para solicitaciones de corte en paneles nodales ver la Sección J.10.6..

• para resistencia de diseño al corte de tubos circulares con costura (CHS) y tubos RHS (rectangulares y cuadrados) ver el Reglamento CIRSOC 302-2005 y sus versiones posteriores.

• Para miembros con alma de altura variable sometidos a corte ver la Recomendación CIRSOC 301-1.

## G.1. Especificaciones generales

Se presentan dos métodos para determinar la resistencia nominal a corte, V_n, para miembros de doble y simple simetría (incluyendo vigas híbridas) y canales solicitados a corte en el plano del alma por flexión alrededor del eje fuerte:

(a) El especificado en la Sección G.2. que no utiliza la resistencia pospandeo del miembro (acción del campo a tracción).

(b) El especificado en la Sección G.3. que utiliza la acción del campo a tracción.

Para cualquier miembro la resistencia de diseño a corte, V_d (kN), será:

$$ V_d = \phi_v\,V_n \tag{G.1.1} $$

siendo:

V_n la resistencia nominal a corte determinada con las Secciones G.2., G.3., G.4., G.5., o G.6., según corresponda, en kN.

φ_v el factor de resistencia = 0,9.

> **Comentario C G.1.** Especificaciones generales. Las especificaciones de este Capítulo son aplicables al proyecto de almas de miembros de doble y simple simetría incluyendo vigas híbridas, de ángulos simples y de tubos de sección circular sin costura, solicitados a corte en el plano del alma por flexión alrededor del eje fuerte. También se aplican a perfiles de doble y simple simetría solicitados a corte por flexión alrededor del eje débil.
>
> En esta Sección se presentan dos métodos para determinar la resistencia nominal a corte V_n, para miembros de doble y simple simetría (incluyendo vigas híbridas) y canales solicitados a corte en el plano del alma por flexión alrededor del eje fuerte. El método especificado en la Sección G.2. no utiliza la resistencia pospandeo del miembro (acción del campo a tracción) mientras que el especificado en la Sección G.3. utiliza la resistencia pospandeo. Se define la resistencia de diseño al corte para todas las secciones cubiertas por esta Capítulo.
>
> El factor de resistencia se adopta igual a 0,9 para todos los casos manteniendo lo especificado en el Reglamento CIRSOC 301-2005. La resistencia nominal será la especificada para cada caso en las respectivas Secciones.

## G.2. Miembros con almas no rigidizadas y con almas rigidizadas

> **Comentario C G.2.** Miembros con almas no rigidizadas y con almas rigidizadas. Esta Sección especifica la resistencia nominal al corte de miembros de doble y simple simetría (incluyendo vigas híbridas) y canales solicitados a corte en el plano del alma por flexión alrededor del eje fuerte. Incluye las vigas de sección doble Te y Te, laminadas y armadas, secciones cajón armadas y secciones canal. Incluye el caso de almas no rigidizadas y rigidizadas para los estados límite de fluencia por corte y por pandeo por corte en función de la esbeltez del alma. No considera la resistencia pospandeo por acción del campo a tracción. También incluye las condiciones de rigidez a flexión y los detalles constructivos que deben cumplir los rigidizadores transversales para aumentar la resistencia a pandeo del alma.
>
> Se han adoptado las mismas especificaciones contenidas en las Secciones F.2. y A-F.2. del Reglamento CIRSOC 301-2005 pero siguiendo a la Especificación base AISC-2010, resumidas en las expresiones mas generales contenidas en el Apéndice F, Sección A-F.2. del Reglamento CIRSOC 301-2005.

### G.2.1. Resistencia nominal al corte

Las especificaciones de esta Sección se aplican a miembros de doble y simple simetría (incluyendo vigas híbridas) y canales solicitados a corte en el plano del alma por flexión alrededor del eje fuerte.

La resistencia nominal al corte, V_n (kN), de almas no rigidizadas y rigidizadas para el estado límite de fluencia por corte y pandeo por corte será:

$$ V_n = 0{,}6\,F_{yw}\,A_w\,C_v\,(10)^{-1} \tag{G.2.1} $$

siendo:

F_{yw} la tensión de fluencia especificada del acero del alma, en MPa.

A_w el área del alma

$$ A_w = d\,t_w \quad \text{en cm}^2 \tag{G.2.2} $$

(para secciones cajón suma de las áreas de las almas).

d - para seciones laminadas = altura total del perfil, en cm.

- para secciones armadas = altura del alma, en cm.

t_w el espesor del alma, en cm.

C_v el coeficiente de corte (relación entre la tensión crítica del alma según la teoría de pandeo y la tensión de fluencia del acero del alma.

(a) Para almas de todos las secciones laminadas o armadas de doble o simple simetría y canales excepto tubos circulares.

a.1. cuando $(h/t_w) \le 1{,}10\sqrt{k_v\,E/F_{yw}}$

$$ C_v = 1{,}0 \tag{G.2.3} $$

a.2. cuando $1{,}10\sqrt{k_v\,E/F_{yw}} < (h/t_w) \le 1{,}37\sqrt{k_v\,E/F_{yw}}$

$$ C_v = \frac{1{,}10\sqrt{k_v\,E/F_{yw}}}{(h/t_w)} \tag{G.2.4} $$

a.3. cuando $(h/t_w) > 1{,}37\sqrt{k_v\,E/F_{yw}}$

$$ C_v = \frac{1{,}51\,E\,k_v}{(h/t_w)^2\,F_{yw}} \tag{G.2.5} $$

siendo:

h - para secciones laminadas: igual a la distancia libre entre alas menos los radios de acuerdo entre ala y alma, en cm.

- para secciones armadas soldadas: igual a la distancia libre entre alas, en cm.

- para secciones armadas abulonadas: igual a la distancia entre líneas de bulones, en cm.

k_v el coeficiente de abolladura del alma.

- para almas sin rigidizadores transversales y con (h/t_w) ≤ 260, k_v = 5 excepto para almas de perfiles Te donde k_v = 1,2.

- para almas rigidizadas

$$ k_v = 5 + \frac{5}{(a/h)^2} \tag{G.2.6} $$

$k_v = 5$ cuando $(a/h) > 3{,}00$ ó $(a/h) > \left[\dfrac{260}{(h/t_w)}\right]^2$

a la distancia entre rigidizadores transversales, en cm.

> **Comentario C G.2.1.** Resistencia nominal al corte. Para los miembros con secciones alcanzadas por las especificaciones de esta Sección, la resistencia nominal al corte se expresa por la expresión (G.2.1). Es el producto de la tensión de fluencia por corte (0,6 F_y) por el área del alma (A_w) y por un factor de reducción (C_v) que varía en función de la esbeltez del alma y que refleja la posibilidad de que el alma alcance la fluencia por corte, que pandee en zona inelástica o que pandee en zona elástica.
>
> El factor C_v es la relación entre la tensión crítica de pandeo por corte del alma y la tensión de fluencia por corte En la Figura C-G.2.1. se representa la variación de la resistencia al corte del alma a través de la variación de C_v = τ_{cr} / τ_y en función de la relación de esbeltez del alma. Quedan definidas tres zonas: plástica, inelástica y elástica.
>
> **Figura C-G.2.1. (Variación de $C_v$ en función de la relación de esbeltez del alma para E = 200 000 MPa).**
>
> ![](../figuras/fig-C-G.2.1.jpg)
>
> *Descripción de la figura:* $C_v = \tau_{cr}/\tau_y$ en función de $h/t_w$. Zona plástica, $C_v = 1$ hasta $\lambda_p = 492\sqrt{k_v/F_{yw}}$; con el otro valor rotulado, $1100\,[1/F_{yw}]^{1/2}$. Zona inelástica hasta $\lambda_r = 613\sqrt{k_v/F_{yw}}$ o $1371\,[1/F_{yw}]^{1/2}$, donde $C_v = 0{,}8$: $C_v = \dfrac{495}{(h/t_w)}\sqrt{\dfrac{k_v}{F_{yw}}}$ [sic]. Zona elástica hasta $h/t_w = 260$, con $\tau_{cre} = 13{,}4$ MPa: $C_v = \dfrac{30200}{(h/t_w)^2}\,k_v$ [sic].
>
> *Nota de transcripción:* los coeficientes 495 y 30200 no coinciden con los de las expresiones (G.2.4)* y (G.2.5)* del Anexo 1: $C_v = \dfrac{492\sqrt{k_v/F_{yw}}}{(h/t_w)}$ y $C_v = \dfrac{302\,000\,k_v}{(h/t_w)^2\,F_{yw}}$. Los dos valores de $\lambda_p$ están rotulados «con rigidiz.»; el segundo es el que resulta de $k_v = 5$, sin rigidizadores. Usar las expresiones del Capítulo G.
>
> Para almas con $(h/t_w) \le 1{,}10\sqrt{E\,k_v/F_{yw}}$ la resistencia nominal al corte, V_n, se basa en la plastificación del alma por corte y está dada por las expresión (G.2.1) con C_v = 1,0. La tensión de fluencia por corte τ_y se adopta igual a 0,6 F_y (≈ F_y / 3 según la teoría de Von Mises). El límite indicado entre zona plástica y zona inelástica se determina en base a la igualación de la expresión para la tensión crítica de pandeo por corte en zona inelástica τ_{cr} con la tensión de plastificación del alma F_{yw}.
>
> Cuando $(h/t_w) > 1{,}10\sqrt{E\,k_v/F_{yw}}$, la resistencia al corte del alma estará determinada por el estado límite de pandeo. Basler (1961) ha propuesto como límite de proporcionalidad τ_p, el 80% de la tensión de fluencia del alma. La relación límite que separa la zona elástica de la inelástica corresponde a:
>
> $(h/t_w) = (1{,}10/0{,}8)\sqrt{E\,k_v/F_{yw}}$ o sea $(h/t_w) = 1{,}37\sqrt{E\,k_v/F_{yw}}$
>
> Cuando la relación de esbeltez del alma supere este límite, la resistencia a corte del alma se obtendrá de la expresión de la tensión crítica de pandeo elástico:
>
> $$ \tau_{cre} = \frac{\pi^2 \cdot E \cdot k_v}{12(1-\mu^2)(h/t_w)^2} \tag{C-G.2.1} $$
>
> El valor de C_v dado por la expresión (G.2.5), resulta de la relación (τ_{cre} / τ_y) y con μ = 0,3.
>
> En la zona inelástica, entre los límites citados, Basler propone para la tensión crítica de pandeo la expresión:
>
> $$ \tau_{cr} = \sqrt{\tau_p \cdot \tau_{cre}} \tag{C-G.2.2} $$
>
> de la que resulta la expresión (G.2.4) para C_v en zona de pandeo inelástico con una variación lineal entre los límites indicados, que son representados en la Figura C-G.2.1 como λ_p y λ_r.
>
> Todas las expresiones anteriores han sido obtenidas de las publicaciones de Timoshenko-Gere (1961) y Cooper y otros (1978).
>
> El limite de (h/t_w) = 260 está dado porque la tensión de pandeo por corte es tan baja para esa esbeltez que resulta antieconómico proyectar almas con esbelteces mayores a ese valor. Además almas con esa esbeltez pueden sufrir apreciables deformaciones en el transporte y montaje que anularían la hipótesis de proyecto de placas planas.
>
> El coeficiente de abolladura k_v para placas solicitados por corte puro con apoyos simples en sus cuatro bordes está dado por (Ziemian, 2011) la siguiente expresión:
>
> $$ k_v = \begin{cases} 4{,}00 + \dfrac{5{,}34}{(a/h)^2} & \text{para } (a/h) \le 1 \\[2ex] 5{,}34 + \dfrac{4{,}00}{(a/h)^2} & \text{para } (a/h) > 1 \end{cases} \tag{C-G.2.3} $$
>
> Con fines prácticos y sin pérdida de exactitud se ha simplificado la expresión de k_v dada por la expresión (C-G.2.3). Se ha adoptado la expresión dada por la Especificación para Puentes Carreteros de la AASHTO (1989), con el mismo criterio utilizado en el Reglamento CIRSOC 301-2005.
>
> $$ k_v = 5 + \frac{5}{(a/h)^2} \tag{C-G.2.4} $$
>
> En las expresiones anteriores a es la distancia entre rigidizadores transversales. Cuando la relación (a/h) se hace grande, ya los rigidizadores no son efectivos para soportar la placa, por lo que se da la misma situación que cuando no existen rigidizadores y se toma en ambos casos k_v =5. La expresión (G.2.6) del Reglamento (expresión C-G.24 de este Comentario) se debe aplicar sólo en el caso en que existan alas de apoyo en ambos bordes del alma. Este no es el caso de las secciones Te que tienen un borde libre, por lo que en este caso se deberá adoptar k_v = 1,2 (JCRC, 1971).
>
> Las especificaciones de la Sección G.2.1. suponen un aumento monótono de las cargas. Si un miembro flexado es sometido a acciones reversibles que causen fluencia cíclica sobre un segmento largo del alma, tal como puede ocurrir en un sismo de gran intensidad, se deberán aplicar consideraciones especiales en el proyecto (Popov, 1980).
>
> En vigas armadas, la conveniencia de usar almas gruesas sin rigidizadores o almas delgadas con rigidizadores resultará del balance económico entre el costo de material y la mano de obra. Si resultara económicamente más conveniente proyectar la viga armada con alma delgada con rigidizadores, el método especificado en la Sección G.3., con la utilización de la acción del campo a tracción, dará menos rigidizadores.

### G.2.2. Rigidizadores transversales

Los rigidizadores transversales no son necesarios en vigas armadas:

• cuando $h/t_w \le 2{,}45\sqrt{E/F_{yw}}$,

ó

• donde $V_u \le 0{,}6\,\phi_v\,A_w\,F_{yw}\,C_v\,(10^{-1})$

siendo:

V_u el esfuerzo de corte requerido determinado por análisis estructural cuando actúan las acciones mayoradas, en kN.

C_v el coeficiente de corte según la Sección G.2.1 (b) calculado con k_v = 5.

φ_v = 0,90

Los rigidizadores transversales utilizados para desarrollar la resistencia nominal al corte especificada en la Sección G.2.1., deberán tener un momento de inercia I_{st} (cm^4) tal que:

$$ I_{st} \ge a\,t_w^3\,j \tag{G.2.7} $$

con:

$$ j = \frac{2{,}5}{\left(\dfrac{a}{h}\right)^2} - 2 \ge 0{,}5 \tag{G.2.8} $$

El momento de inercia I_{st} se determinará con respecto al eje del alma cuando se coloque un par de rigidizadores, y con respecto a la cara del alma en contacto con el rigidizador cuando se coloque sólo uno, (rigidizador simple), (ver la Figura G.2.1(a)).

Los rigidizadores intermedios estarán unidos al ala comprimida y podrán terminar a una cierta distancia del ala traccionada, siempre que no sea necesario transmitir a través de ellos cargas concentradas o reacciones de apoyo, en cuyo caso deberán unirse al ala traccionada. La unión soldada que une el rigidizador con el alma deberá terminarse a una distancia h_1 del borde de la unión soldada de ala y alma tal que 4 t_w ≤ h_1 ≤ 6 t_w, siendo t_w el espesor del alma. (ver la Figura G.2.1(b)).

Cuando se utilicen rigidizadores simples se deberán unir al ala comprimida si ésta es una placa rectangular, a fin de resistir alguna tendencia del ala a elevarse por efecto de torsión.

Cuando una barra de arriostramiento lateral esté unida a un rigidizador o a un par de rigidizadores, éstos deberán unirse al ala comprimida y la unión deberá transmitir el 1% de la fuerza total de compresión del ala.

El espaciamiento máximo de los bulones que unen un rigidizador al alma de una viga armada será de 30 cm.

Si la unión del rigidizador al alma se realiza con soldadura de filete discontinua, la distancia libre entre filetes será menor o igual a 16 veces el espesor del alma ó 25 cm.

**Figura G.2.1. Determinación del momento de inercia I_{st} rigidizadores.**

![](../figuras/fig-G.2.1.jpg)

*Descripción de la figura:* (a) Eje para $I_{st}$: con rigidizadores a ambos lados del alma, el eje del alma; con rigidizador de un solo lado, el eje de la cara del alma en contacto con el rigidizador. (b) Unión soldada rigidizador-perfil: soldadura discontinua al alma de espesor $t_w$; la distancia entre el extremo de la soldadura del rigidizador y el borde del cordón ala-alma es de $4\,t_w$ como mínimo y $6\,t_w$ como máximo.

> **Comentario C G.2.2.** Rigidizadores transversales. Cuando sean necesarios rigidizadores transversales para aumentar la capacidad a pandeo del alma, ellos deberán ser suficientemente rígidos para servir de apoyo al alma y evitar su salida fuera del plano en los bordes del panel. Ello se logra con un momento de inercia mínimo del rigidizador. Para lograr esto se adopta la misma expresión del Reglamento CIRSOC 301-2005. Las expresiones (G.2-7) y (G.2-8) se deducen en el Capítulo 11 de Salmon y Johnson (1996) a partir de la expresión originada en Bleich (1952).
>
> Los rigidizadores se deben unir al ala comprimida para quedar correctamente apoyados y podrán no unirse al ala traccionada pues la tracción evita que salgan fuera del plano.

## G.3. Resistencia al corte con acción del campo a tracción

> **Comentario C G.3.** Resistencia al corte con acción del campo a tracción. Las especificaciones de esta Sección se deberán aplicar cuando se pretenda utilizar la acción del campo a tracción en vigas armadas a fin de aumentar la resistencia a corte más allá de la determinada por el pandeo del alma.

### G.3.1. Limitaciones para el uso de la acción del campo a tracción

Se permite utilizar la acción del campo a tracción en miembros de sección doble Te cuando el alma está apoyada en sus cuatro lados en las alas y rigidizadores transversales.

No se permite utilizar la acción del campo a tracción en los casos siguientes:

• Para paneles extremos en vigas armadas homogéneas con rigidizadores transversales

• Para todos los paneles en vigas armadas híbridas

2

• cuando $a/h > 3$ ó $a/h > \left[\dfrac{260}{(h/t_w)}\right]^2$

• Cuando 2A_w / (A_{fc} + A_{ft}) > 2,5

• Cuando (h/b_{fc}) > 6 o (h/b_{ft}) > 6

siendo:

A_{fc} el área del ala comprimida, en cm^2.

A_{ft} el área del ala traccionada, en cm^2.

b_{fc} el ancho del ala comprimida, en cm.

b_{ft} el ancho del ala traccionada, en cm.

En los casos citados, la resistencia nominal al corte será determinada con las especificaciones de la Sección G.2..

> **Comentario C G.3.1.** Limitaciones para el uso de la acción del campo a tracción. Los paneles del alma de un miembro armado de sección doble Te, delimitado arriba y abajo por las alas y a cada lado por rigidizadores transversales, son capaces de desarrollar una resistencia a corte mayor que la carga crítica de pandeo del alma. Cuando se alcanza el límite de la resistencia a pandeo del alma, los desplazamientos laterales del alma son muy pequeños. Estas deformaciones no son de importancia estructural y existen otros mecanismos que permiten que los miembros desarrollen una resistencia adicional.
>
> Cuando los rigidizadores transversales estén adecuadamente espaciados y tengan la suficiente rigidez para resistir las deformaciones pospandeo fuera del plano del alma, se formarán significativos campos de tracciones diagonales en los paneles del alma antes de alcanzar el límite de resistencia al corte. Al pandear el alma, ella se comportará en forma similar a una viga reticulada tipo Pratt con diagonales traccionadas equilibradas por fuerzas verticales desarrolladas en los rigidizadores transversales que actúan como montantes. Este esquema de viga Pratt permite que se desarrolle una resistencia mayor no considerada por la teoría de pandeo de placa.
>
> La condición clave para que se desarrolle el campo de tracciones en el alma de una viga armada es que los rigidizadores tengan la suficiente rigidez a flexión para estabilizar el alma en la longitud del panel. En el caso de los paneles extremos de una viga simplemente apoyada existe un solo panel a un lado del rigidizador. Por ello el anclaje del campo de tracciones en esa zona es limitado en muchos casos, por lo que no es seguro considerar el efecto en los paneles extremos. Además, la resistencia del campo de tracciones se reduce cuando la relación entre la separación de los rigidizadores y la altura del alma es grande por la inclinación que debería tener la fuerza diagonal. Tampoco se puede considerar la acción del campo a tracción en vigas híbridas.
>
> Para el caso en que el alma se proyecte considerando la acción del campo a tracción, White y otros (2008) han demostrado que la interacción entre corte y flexión resulta despreciable cuando se satisface que 2A_w / (A_{fc} + A_{ft}) ≤ 2,5 y (h/b_{fc}) ≤ 6 o (h/b_{ft}) ≤ 6. Por ello no se permite el uso de la acción del campo a tracción para vigas con proporciones de áreas ala-alma pequeñas, dadas por los citados límites. Límites similares son especificados en AASHTO (2010); donde se permite el uso de una resistencia reducida basada en la acción del campo a tracción para casos donde esos límites no son satisfechos.

### G.3.2. Resistencia nominal al corte con acción del campo a tracción

Cuando se permite utilizar la acción del campo a tracción según se especifica en la Sección G.3.1., la resistencia nominal al corte, V_n (kN), para el estado límite de fluencia será:

(a) Para $\dfrac{h}{t_w} \le 1{,}10\sqrt{\dfrac{k_v\,E}{F_{yw}}}$

$$ V_n = 0{,}6\,A_w\,F_{yw}\,(10)^{-1} \tag{G.3.1} $$

(b) Para $\dfrac{h}{t_w} > 1{,}10\sqrt{\dfrac{k_v\,E}{F_{yw}}}$

$$ V_n = 0{,}6\,A_w\,F_{yw}\left(C_v + \frac{1 - C_v}{1{,}15\sqrt{1 + (a/h)^2}}\right)(10^{-1}) \tag{G.3.2} $$

siendo:

A_w el área del alma, en cm².

F_{yw} la tensión de fluencia del acero del alma, en MPa.

C_v el coeficiente de corte determinado según la Sección G.2.1..

k_v el coeficiente de abolladura de placa según la Sección G.2.1..

> **Comentario C G.3.2.** Resistencia nominal al corte con acción del campo a tracción. Los métodos analíticos basados en la acción del campo a tracción han sido desarrollados (Basler y Thurlimann, 1963; Basler 1961) y corroborados mediante un extensivo programa de ensayos (Basler y otros, 1960). La expresión (G.3.2) se basa en esas investigaciones. El segundo término en el paréntesis refleja el aumento de resistencia al corte por la acción del campo a tracción en relación con la resistencia por pandeo representada por el factor C_v. Los méritos de la expresión (G.3.2) en relación con otras expresiones alternativas de la resistencia al corte son evaluadas en White y Barker (2008) concluyendo en la recomendación de uso de la expresión (G.3.2). La expresión es la misma adoptada por el Reglamento CIRSOC 301-2005.

### G.3.3. Rigidizadores transversales

Los rigidizadores transversales necesarios para desarrollar la acción del campo a tracción deberán cumplir las especificaciones de la Sección G.2.2. y además las siguientes limitaciones:

$$ (1)\quad (b/t)_{st} \le 0{,}56\sqrt{\frac{E}{F_{yst}}} \tag{G.3.3} $$

$$ (2)\quad I_{st} \ge I_{st1} + (I_{st2} - I_{st1})\left[\frac{V_u - V_{d1}}{V_{d2} - V_{d1}}\right] \tag{G.3.4} $$

siendo:

(b/t)_{st} la relación ancho-espesor del rigidizador.

F_{yst} la tensión de fluencia especificada del acero del rigidizador, en MPa.

I_{st} el momento de inercia del rigidizador con respecto al eje del alma si se coloca un par de rigidizadores, y con respecto a la cara del alma en contacto con el rigidizador si se coloca sólo uno. (rigidizador simple), en cm^4.

I_{st1} el mínimo momento de inercia del rigidizador transversal requerido para desarrollar la resistencia al pandeo por corte del alma determinado en la Sección G.2.2., en cm^4.

I_{st2} el mínimo momento de inercia del rigidizador transversal requerido para desarrollar la resistencia total al corte: suma de la resistencia al pandeo por corte mas la resistencia por acción del campo a tracción, en cm^4.

$$ I_{st2} = \frac{h^4\,\rho_{st}^{1{,}3}}{40}\left(\frac{F_{yw}}{E}\right)^{1{,}5} \tag{G.3.5} $$

V_u la mayor resistencia requerida a corte en un panel adyacente al rigidizador, resultante de las acciones mayoradas, en kN.

V_{d1} la menor de las resistencias de diseño a corte de un panel adyacente al rigidizador con V_n determinada por las especificaciones de la Sección G.2.1., en kN.

V_{d2} la menor de las resistencias de diseño a corte de un panel adyacente al rigidizador con V_n determinada por las especificaciones de la Sección G.3.2. en kN.

ρ_{st} el mayor valor entre (F_{yw} /F_{yst}) y 1,0.

F_{yw} la tensión de fluencia especificada del acero del alma, en MPa.

Los rigidizadores transversales cuando se utiliza la acción del campo a tracción deberán estar unidos a ambas alas.

> **Comentario C G.3.3.** Rigidizadores transversales. La componente vertical de la fuerza desarrollada en el panel del alma por el campo de tracciones debe ser resistida por el rigidizador transversal actuando como montante de la viga Pratt. Por ello, además de la rigidez a flexión necesaria para servir de apoyo para el panel al pandear (indicada en la Sección G.2.2), el rigidizador deberá tener un área que sea suficiente para resistir la compresión generada por el campo de tracciones. Sin embargo, numerosos estudios (Horne y Grayson,1983; Rahal y Harding, 1990a, 1990b,1991; Stanway y otros, 1993,1996; Lee y otros, 2002b; Xie y Chapman, 2003; Kim y otros, 2007) han demostrado que los rigidizadores transversales de vigas doble Te proyectadas usando la acción del campo a tracción son solicitadas predominantemente a flexión por la restricción que proveen a la deformación del alma fuera de su plano.
>
> Si bien existe evidencia de cierta compresión axil en los rigidizadores transversales debida a la acción del campo a tracción, el efecto de la compresión axil es típicamente menor al resultante de la flexión generada por la restricción al pandeo de la placa, incluso en placas de alma con la máxima esbeltez permitida por el Reglamento. Por ello, las exigencias de área necesaria para los rigidizadores (incluidas en el Reglamento CIRSOC 301-2005) no son incorporadas en este Reglamento, siguiendo lo planteado en la especificación base AISC 2010. Con igual fundamento se han incrementado las exigencias para la rigidez a flexión de los rigidizadores transversales para los casos en que se utilice la acción del campo a tracción. La expresión (G.3.4) es la misma especificada por la AASHTO(2010).
>
> Los rigidizadores transversales deberán estar unidos a ambas alas para poder funcionar como montantes de la viga reticulada tipo Pratt.

## G.4. Ángulos simples

La resistencia nominal al corte, V_n, de un ala de un ángulo simple será determinada con la expresión (G.2.1) y las especificaciones de la Sección G.2.1(a) con A_w = b t.

siendo:

b el ancho del ala que resiste la fuerza de corte, en cm.

t el espesor del ala, en cm.

h/t_w = b/t

k_v = 1,2

> **Comentario C G.4.** Ángulos simples. Las tensiones de corte en perfiles ángulo debidas a las cargas mayoradas son el resultado de la variación de momento flector a lo largo de su longitud (esfuerzo de corte debido a la flexión) y de la acción del momento torsor.
>
> La máxima tensión tangencial elástica f_v (MPa) producida por el esfuerzo de corte debido a la flexión puede ser determinada mediante la siguiente expresión:
>
> $$ f_v = 1{,}5\,\frac{V_b}{b \cdot t} \cdot (10) \tag{C-G.4.1} $$
>
> siendo:
>
> V_b la componente de la fuerza de corte (kN) paralela a un ala del ángulo de longitud b (cm) y espesor t (cm).
>
> La tensión de corte será constante en todo el espesor del ala, y deberá ser determinada para ambas alas. Luego se adoptará el máximo valor obtenido.
>
> El factor 1,5 corresponde a la teoría elástica para ángulos de alas iguales cargados en un plano que contenga a uno de los ejes principales de inercia.
>
> Para un ángulo de alas iguales cargado en un plano que contenga a uno de sus ejes geométricos (esté o no lateralmente arriostrado) el factor será 1,35. Los factores correspondientes entre ambos límites podrán ser calculados conservadoramente con la fórmula de Jouraski que determina la máxima tensión tangencial en el eje neutro f_v (MPa):
>
> $$ f_v = \frac{V_b \cdot Q}{I \cdot t} \cdot (10) $$
>
> siendo:
>
> Q el momento estático con respecto al eje neutro del área ubicada a un lado de aquél, en cm^3.
>
> I el momento de inercia de la sección con respecto al eje de flexión, en cm^4.
>
> Alternativamente, si sólo se considera el esfuerzo de corte debido a la flexión, y debido al comportamiento inelástico del material y la consiguiente redistribución de tensiones, se podrá adoptar una tensión tangencial uniforme en el ala f_v, en MPa:
>
> $$ f_v = \frac{V_b}{b \cdot t} \cdot (10) $$
>
> Si el perfil ángulo no está lateralmente arriostrado para evitar la torsión, y si el plano de carga no pasa por el centro de corte ubicado en el talón del ángulo, se generará un momento torsor igual al producto de la carga aplicada por la distancia e entre el plano de carga y el centro de corte.
>
> El momento torsor produce dos tipos de respuesta resistente en la sección: torsión pura (torsión uniforme o de Saint Venanat) y torsión por alabeo restringido (torsión no uniforme). (Ver "Torsional Analysis of Structural Steel Members". Guide Nº 9. AISC. 1997). Si los vínculos permiten el libre alabeo de la sección transversal, el momento torsor aplicado M_t será resistido sólo por tensiones tangenciales tal como se indica en la Figura C-G.4.1 (a). Estas tensiones serán constantes a lo largo del ala excepto para regiones localizadas en su punta.
>
> **Figura C-G.4.1. Tensiones tangenciales debidas a torsión.**
>
> ![](../figuras/fig-C-G.4.1.jpg)
>
> *Descripción de la figura:* tensiones tangenciales en un perfil ángulo con carga $P$ de excentricidad $e$, $M_T = P \cdot e$: (a) torsión pura, (b) alabeo en el plano, (c) alabeo transversal en dirección del espesor.
>
> Su valor máximo f_v (MPa) se puede determinar aproximadamente por la siguiente expresión:
>
> $$ f_v = \frac{M_t \cdot t}{J} \cdot (10^3) = 3\,\frac{M_t}{A \cdot t} \cdot (10^3) \tag{C-G.4.2} $$
>
> siendo:
>
> M_t el momento torsor, en kN.m.
>
> J el módulo de torsión de la sección. (Aproximadamente igual a = Σ b.t^3/3 cuando no se dispone de una valor exacto precalculado y tabulado), en cm^4.
>
> t el espesor del ala, en cm.
>
> A el área de la sección transversal del ángulo, en cm².
>
> En la sección donde el alabeo esté restringido, el momento torsor será resistido por tensiones tangenciales por alabeo de dos tipos. (Gjelsvik, 1981). Las del primer tipo se producirán en el plano como se indica en la Figura C-G.4.1 (b)., y variarán desde cero en la punta hasta un máximo en el talón del ángulo. Las del segundo tipo se producirán en la dirección del espesor y suelen designarse como tensiones tangenciales por alabeo secundarias. Variarán desde cero en el talón hasta un máximo en la punta del ala, tal cual se indica en la Figura C-G.4.1 (c).
>
> En un miembro de sección ángulo con condiciones de vínculo típicas y puntos de aplicación de la carga sin restricciones al giro o desplazamiento lateral, el momento torsor generará los tres tipos de tensiones tangenciales descriptas (por torsión pura, por alabeo restringido en el plano y por alabeo restringido secundarias), en proporciones variables a lo largo de su longitud. El momento torsor total aplicado será equilibrado por los momentos torsores internos generados por los tres tipos de tensiones tangenciales. La incidencia de cada uno en el total dependerá de la distancia de la sección considerada a los vínculos que producen la restricción al alabeo.
>
> Para los perfiles ángulo de dimensiones típicas se puede demostrar que las dos tensiones tangenciales debidas a la restricción del alabeo serán aproximadamente del mismo orden y menores que el 20% del valor de las tensiones tangenciales por torsión pura correspondientes al mismo momento torsor. Por ello resulta conservador calcular las tensiones tangenciales debidas a la torsión, usando sólo la expresión correspondiente a la torsión pura con el momento torsor aplicado total, o sea como si no existiera el alabeo restringido.
>
> La tensión tangencial por torsión así obtenida se deberá sumar directamente a la tensión tangencial debida al esfuerzo de corte, obteniendose un máximo que ocurrirá aproximadamente en la mitad de la longitud del ala. Dado que dicha suma es un máximo local, limitar su valor a 0,6 φ_v.F_y adiciona un grado de seguridad en el dimensionamiento de este perfil en relación al de otras formas seccionales.
>
> En general, los momentos torsores debidos a la acción de cargas transversales en miembros lateralmente no arriostradas, también producen tensiones normales cuando el alabeo está restringido o el momento torsor no es uniforme. Estas se suman a las tensiones normales debidas a la flexión. Sin embargo, debido a que la resistencia por alabeo del perfil ángulo es relativamente pequeña, las tensiones normales adicionales debidas a la torsión son despreciables y frecuentemente se ignoran en la práctica.

## G.5. Tubos de sección circular sin costura

La resistencia nominal al corte, V_n, de tubos circulares sin costura será determinada con los estados límite de fluencia por corte y pandeo por corte, con la siguiente expresión:

$$ V_n = F_{cr}\,(A_g/2)\,(10)^{-1} \tag{G.5.1} $$

siendo F_{cr} el mayor valor entre:

$$ F_{cr} = \frac{1{,}60\,E}{\sqrt{\dfrac{L_v}{D}}\left(\dfrac{D}{t}\right)^{\frac{5}{4}}} \tag{G.5.2a} $$

$$ F_{cr} = \frac{0{,}78\,E}{\left(\dfrac{D}{t}\right)^{\frac{3}{2}}} \tag{G.5.2b} $$

pero se deberá verificar que F_{cr} ≤ 0,6 F_y_.

siendo:

A_g el área bruta de la sección del tubo, en cm^2.

D el diámetro exterior del tubo, en cm.

L_v la distancia entre la sección con esfuerzo de corte máximo y la sección con esfuerzo de corte nulo, en cm.

t el espesor de la pared del tubo, en cm.

> **Comentario C G.5.** Tubos de sección circular sin costura. Se dispone de poca información sobre el comportamiento de los tubos circulares sometidos a corte. Las especificaciones se basan en el comportamiento frente al pandeo local de los tubos circulares sometidos a torsión. La torsión es generalmente constante a lo largo de la longitud del miembro, mientras que el esfuerzo de corte es usualmente variable. Por ello se recomienda tomar la tensión crítica tangencial por corte como 1,3 veces la tensión crítica tangencial por torsión (Brockenbrough y Johnston, 1981; Ziemian, 2010). Además las expresiones para torsión son aplicables para la longitud total del miembro, pero para corte transversal resulta razonable usar la distancia entre la sección con máximo esfuerzo de corte y la sección con corte nulo.
>
> Solo las secciones tubulares circulares muy delgadas pueden tener una reducción de la tensión crítica con respecto a la de fluencia por corte. Incluso en este caso el corte solo define el proyecto en secciones delgadas en miembros de longitudes muy cortas.
>
> En la expresión para la resistencia nominal al corte, V_n, para tubos circulares, se supone como F_{cr} la tensión de corte en el eje neutro determinada por F_v = (VQ / Ib). Para tubos delgados de radio R y espesor t, resultan I = π R^3t, Q = 2R^2t y b = 2t. Por ello la tensión tangencial en el eje neutro resulta F_v = V / π R t. El denominador será la mitad del área bruta del tubo circular.

## G.6. Corte por flexión alrededor del eje débil de secciones de doble y simple simetría

• Para secciones con doble y simple simetría, excepto secciones cajón, flexadas alrededor del eje débil y sin torsión, la resistencia nominal al corte, V_n ,para cada elemento de la sección resistente al corte será determinada con la expresión (G.2.1) y con las especificaciones de la Sección G.2.1(a). con:

A_w = b_f t_f

(h/t_w) = b/t_f

k_v = 1,2

siendo:

b - para alas de secciones doble Te igual a la mitad de la longitud total del ala, en cm.

- para alas de canales igual a la dimensión nominal total del ala, en cm.

t_f el espesor del ala, en cm.

• Para secciones cajón rectangulares y cuadradas flexadas alrededor del eje débil y sin torsión, la resistencia nominal al corte V_n será determinada con la expresión (G.2.1) y con las especificaciones de la Sección G.2.1(a). referidas al eje de flexión.

> **Comentario C G.6.** Corte por flexión alrededor del eje débil de secciones de doble y simple simetría. La resistencia nominal al corte para secciones de simetría simple y doble flexadas alrededor del eje débil y no solicitadas a torsión queda definida por las expresiones de la Sección G.2. con un coeficiente de abolladura k_v = 1,2 igual al usado para almas de secciones Te.
>
> Para perfiles laminados doble Te normalizados la esbeltez máxima de ala será (b_f / 2t_f) = 13,8.
>
> Para F_y =355 MPa (F36) la esbeltez límite para que se alcance la fluencia será:
>
> $$ 1{,}1\sqrt{\frac{k_v E}{F_y}} = 1{,}1\sqrt{\frac{1{,}2 \times 200000}{355}} = 28{,}6 $$
>
> Por ello es C_v = 1,0 para los perfiles doble Te y canal normalizados, y sólo para secciones armadas con alas muy esbeltas puede ser C_v < 1,0.

## G.7. Interacción entre flexión y corte

Cuando se verifique que:

0,6 φ V_n ≤ V_u ≤ φ V_n (φ = 0,90) y 0,75 φ M_n ≤ M_u ≤ φ M_n (φ = 0,90)

las vigas armadas con almas proyectadas para desarrollar la acción del campo a tracción deberán satisfacer el siguiente criterio adicional de interacción entre flexión y corte:

$$ \frac{M_u}{\phi M_n} + 0{,}625\,\frac{V_u}{\phi V_n} \le 1{,}375 \tag{G.7.1} $$

siendo:

M_n la resistencia nominal a flexión de la viga armada determinada según el Capítulo F, en kNm.

V_n la resistencia nominal a corte determinada según el Capítulo G, Sección G.3., en kN.

M_u el momento flector requerido, en kNm.

V_u el esfuerzo de corte requerido, en kN.

φ = 0,90.

> **Comentario C G.7.** Interacción entre flexión y corte. En la mayoría de los casos de secciones armadas, la resistencia nominal a momento flector no estará influida por la presencia del corte y tampoco la resistencia nominal a corte será influida por el momento flector. Ello porque la resistencia a momento estará provista fundamentalmente por las alas y la resistencia a corte por las almas. Sin embargo cuando en una misma sección o panel coexistan altas resistencias requeridas a momento y a corte, como puede ser el caso de los paneles adyacentes a los apoyos de vigas continuas, puede existir una interacción entre momento flector y corte. La interacción puede ser controlada con la verificación de la expresión (G.7.1) deducida a partir de un modelo simplificado del problema. Ello será necesario en vigas armadas proyectadas para desarrollar toda la capacidad a corte del alma. Las dos condiciones indicadas, o sea corte requerido mayor o igual que 60% de la resistencia de diseño a corte y momento requerido mayor o igual que 75 % de la resistencia de diseño a momento se deben dar simultáneamente para que sea necesario verificar la interacción.

## G.8. Vigas con aberturas en el alma

Se deberá determinar el efecto en la resistencia de diseño a corte de toda abertura en el alma de una viga de acero. Cuando la resistencia requerida exceda la resistencia de diseño se deberán disponer en la abertura refuerzos adecuados.

> **Comentario C G.8.** Vigas con aberturas en el alma. En algunos miembros estructurales, como vigas de piso, será necesario realizar aberturas en el alma para acomodar instalaciones mecánicas, eléctricas, de aire acondicionado, etc. Los estados límite de resistencia, tales como el pandeo local del ala comprimida o del alma, pandeo local o fluencia de la zona comprimida de secciones Te bajo o sobre la ubicación de la abertura, el pandeo lateral o la interacción corte-flexión o los estados límite de servicio, pueden controlar el proyecto de miembros flexados con aberturas en el alma. Son importantes la ubicación, tamaño y número de aberturas y por ello han sido determinados empíricamente valores límites para dichas características. Un procedimiento general para estimar los efectos de las aberturas en el alma y para proyectar los refuerzos que sean necesarios puede consultarse en ASCE Specification for Structural Steel Beams with Web Penings (ASCE 1999). Los fundamentos se pueden encontrar en diversas publicaciones como Darwin (1990), ASCE Task Commitee on Design Criteria for Composite Structures in Steel and Concrete (1992a, 1992b).
