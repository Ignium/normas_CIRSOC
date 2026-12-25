# Capítulo 7. Estructuras con ductilidad limitada

*Reglamento INPRES-CIRSOC 103 Parte II-2021 (abril 2021). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 191–219.*

## 7.0. Simbología

A_b área de la sección de una barra longitudinal individual, en mm^2.

A_c^* área del núcleo confinado de hormigón medida desde el perímetro externo de los estribos, en mm^2.

A_g^* área bruta de la sección transversal, en mm^2.

A_r relación de aspecto de un tabique (A_r = h_w/L_w).

A_s armadura longitudinal inferior en vigas, en mm^2.

A'_s armadura longitudinal superior en vigas, en mm^2.

A_{sh} área total efectiva de estribos y estribos suplementarios de una rama en una de las direcciones principales de la sección transversal, en mm^2.

A_{st} armadura longitudinal total de columna, en mm^2.

A_{te} área de la sección de una rama de estribo, en mm^2.

H altura total de la construcción, en mm.

L_w longitud de un tabique, en mm.

M_E^c momento en columnas producido exclusivamente por la acción sísmica horizontal, en Nmm.

M_{E1} momento producido exclusivamente por la acción sísmica horizontal, en las columnas del primer piso, en Nmm.

M_u resistencia requerida a flexión, o momento último, en Nmm.

P_{oE} esfuerzo axial de una columna, inducido sólo por las fuerzas sísmicas horizontales, en N.

P_G esfuerzo axial de una columna, derivado sólo de las cargas gravitatorias, en N.

P_u esfuerzo axial último en columnas, en N.

R factor de reducción, según el Reglamento INPRES-CIRSOC 103 – Parte I “CONSTRUCCIONES EN GENERAL”.

R_m factor de reducción de momento en columnas.

R_v factor de reducción de carga axial en columnas.

V^{ce} capacidad al corte de columnas elásticas, en N.

V^{cp} capacidad al corte de columnas plásticas, en N.

V_E^c esfuerzo de corte en columnas derivado de las fuerzas sísmicas horizontales, en N.

V_u resistencia requerida a corte, o corte último, en N.

c profundidad del eje neutro, en mm.

c_c profundidad crítica del eje neutro, en mm.

d altura útil de la sección. Distancia entre la fibra comprimida extrema y el baricentro de la armadura longitudinal traccionada, en mm.

d_b diámetro de una barra longitudinal, en mm.

d'' diámetro del núcleo confinado de una columna circular medido desde el eje de los estribos circulares o en espiral, en mm.

f'_c resistencia especificada a la compresión del hormigón, en MPa. Según el Reglamento Argentino de Estructuras de Hormigón – CIRSOC 201 – 2005.

f_y tensión de fluencia especificada de la armadura longitudinal (corresponde al límite de fluencia nominal de la Norma IRAM-IAS), en MPa.

f_{yt} tensión de fluencia especificada de la armadura transversal (corresponde al límite de fluencia nominal de la Norma IRAM-IAS), en MPa.

h'' dimensión del núcleo de hormigón confinado de una sección rectangular, medido perpendicular a la dirección de las ramas de los estribos de confinamiento, en mm.

h_b altura de la viga, en mm.

h_i menor altura de piso, en mm.

k_a factor que depende del tamaño máximo del agregado.

m relación definida como: m = f_y/(0,85 f'_c).

s separación de la armadura transversal tomada en dirección paralela al eje longitudinal del componente, en mm.

v_b tensión de corte básica, en MPa.

v_c tensión nominal de corte provista por el hormigón, en MPa.

v_n tensión de corte nominal total, en MPa.

φ factor de reducción de resistencia.

φ_o^b factor de sobrerresistencia flexional de vigas.

φ_o^w factor de sobrerresistencia flexional en tabiques.

ω_v factor de amplificación dinámica para tabiques.

ρ_l cuantía de la armadura vertical del sector considerado en tabiques.

ρ_s cuantía volumétrica de estribos circulares o en espiral.

ρ_t cuantía de la armadura longitudinal total de columna (ρ_t = A_{st}/A_g).

## 7.1. Campo de validez

Las prescripciones contenidas en este Capítulo deberán aplicarse al diseño de estructuras o elementos estructurales en los que se pueda aceptar demandas de ductilidad reducidas: R ≤ 3,5.

El diseñador puede optar por este recurso cuando la estructura posea una resistencia mayor a la mínima estipulada para estructuras con ductilidad completa, o no posea suficiente capacidad de ductilidad de desplazamiento, o sea inapropiada como para poder considerarla con ductilidad completa.

> **Comentario C 7.1.** Campo de validez. Se espera que los diseñadores estén familiarizados con las estructuras con ductilidad completa actuando como sistemas principales resistentes a las acciones sísmicas horizontales tales como pórticos, tabiques sismorresistentes en voladizo y acoplados, y combinaciones de pórticos y tabiques. Ciertas estructuras o elementos individuales pueden considerarse y diseñarse con ductilidad limitada si el comportamiento bajo estas condiciones se adapta mejor a la naturaleza estructural de los edificios.
>
> Las estructuras con ductilidad limitada están diseñadas para, o poseen una resistencia suficiente para, soportar acciones sísmicas entre los niveles correspondientes a la respuesta elástica y la respuesta con ductilidad completa. Para los propósitos establecidos en este Reglamento, a las estructuras o a los elementos estructurales con ductilidad limitada se les asigna un factor de reducción R mayor que 1,50 pero no mayor que 3,50 (1,50 < R ≤ 3,50).
>
> Hay muchas estructuras con resistencia mayor que la requerida para estructuras con ductilidad completa, por ejemplo:
>
> (a) Estructuras con tabiques sismorresistentes de los tipos mostrados en la Figura C7.1.(b) y (e), las que a menudo tienen importante resistencia en exceso disponible para resistir las acciones sísmicas horizontales.
>
> (b) El diseño de componentes de pórticos, como los que se muestran en la Figura C7.1.(d), a menudo es controlado por el estado de carga gravitatoria, en vez de la acción sísmica.
>
> En tales situaciones, el diseñador puede sacar ventaja de la resistencia en exceso disponible y utilizar simplificaciones, en el diseño y detallado, apropiadas para una demanda de ductilidad reducida.
>
> El diseño de estructuras del tipo que se muestra en la Figura C7.1.(a), puede no cumplir con el concepto de “columna fuerte-viga débil”. Los requerimientos arquitectónicos y/o el predominio de la carga gravitatoria puede resultar en importantes vigas con sobrerresistencias muy grandes para ser absorbidas por columnas significativamente menores. En tales situaciones puede preferirse, o incluso ser inevitable, la adopción de un mecanismo de colapso de traslación lateral de piso (piso débil) y diseñar la estructura con ductilidad limitada.
>
> Existen también ciertos tipos de estructuras o elementos dentro de la estructura que no pueden, o no deberían, ser diseñados para responder con ductilidad completa. Un diseño basado en una capacidad limitada de ductilidad, puede ser más apropiado para estos tipos de estructuras. Esto puede compensar también las incertidumbres en el modelo analítico de la estructura y en el comportamiento esperado bajo altas demandas de ductilidad. Tales sistemas incluyen a tabiques sismorresistentes con aberturas dispuestas en forma irregular, como el que se muestra en la Figura C7.1.(d), o el de la Figura C7.1.(b) donde no es fácil distinguir entre el comportamiento de un pórtico o el de un tabique con aberturas.
>
> El tabique en la Figura C7.1.(d), controla la deformación lateral de la estructura. El pórtico mostrado en la misma figura, en virtud de su posición, está soportado lateralmente por el tabique y se deformará típicamente requiriendo sólo una capacidad limitada de ductilidad.
>
> Las acciones requeridas que controlan el comportamiento para ciertas estructuras ubicadas en zonas de baja sismicidad, o incluso en zonas de mediana sismicidad, como la que se muestra en la Figura C7.1.(f), pueden resultar las correspondientes al viento y no al sismo. Aún en construcciones altas en zonas de alta sismicidad puede ocurrir que las exigencias de rigidez para controlar las deformaciones impidan desarrollar ductilidad completa. En estos casos, el exceso de resistencia provista sobre la requerida para una respuesta sísmica con ductilidad completa, podría conducir a demandas reducidas de ductilidad en las zonas de formación potencial de rótulas plásticas. Por lo tanto, se justifica relajar los requerimientos de detallado.
>
> **Figura C7.1. Sistemas estructurales con ductilidad limitada.**
>
> ![](../figuras/fig-C7.1.jpg)
>
> *Descripción de la figura:* seis ejemplos de elevaciones: (a) pórtico de tres pisos; (b) tabique de tres pisos con aberturas; (c) edificio con un cuerpo cerrado con ventanas apoyado sobre columnas en la planta baja; (d) tabique con aberturas unido a un pórtico de dos pisos; (e) tabique bajo con una abertura; (f) edificio alto con aberturas pequeñas en el eje y numerosas vigas a ambos lados.

## 7.2. Requisitos generales

> **Comentario C 7.2.** Requisitos generales. Para disipar energía sísmica por deformaciones inelásticas, el diseñador debe establecer un mecanismo de colapso cinemáticamente admisible. Más aún, si los elementos individuales de las estructuras se detallan de acuerdo con lo especificado en este Capítulo, el diseñador deberá asegurar que las demandas de ductilidad en los elementos se satisfagan.
>
> Hay diferentes métodos para cuantificar las demandas de ductilidad. La habilidad de un sistema estructural de soportar desplazamientos inelásticos, típicamente se cuantifica por la ductilidad global. En las rótulas plásticas, las rotaciones plásticas que se desarrollan en los componentes pueden cuantificarse por la ductilidad de curvatura. Sin embargo, los requerimientos de detallado en las zonas de formación potencial de rótulas plásticas que se prescriben en este Reglamento, son tales que es innecesario evaluar las ductilidades de curvatura, como regla general. Si el sistema estructural elegido está dentro de los especificados en el artículo 7.2.2., se puede admitir que las demandas de ductilidad del sistema, o de los componentes específicos, estarán cubiertas por las prescripciones establecidas en este Capítulo.

**7.2.1.** El diseño de estructuras o elementos estructurales con ductilidad limitada, deberá satisfacer los requerimientos especificados en los Capítulos 1 al 6 de esta Parte II, a menos que sean expresamente modificados en este Capítulo.

**7.2.2.** Los sistemas estructurales siguientes, podrán diseñarse de acuerdo con las condiciones establecidas en este Capítulo:

(a) Sistemas de tabiques sismorresistentes (individuales o acoplados).

(b) Pórticos sismorresistentes con mecanismo de colapso de vigas (rotulación plástica sólo en vigas con excepción de las columnas del último piso y de la sección inferior de las columnas del primer piso).

(c) Pórticos sismorresistentes con mecanismo de colapso de viga parcial (rotulación plástica en capitel y base de algunas columnas).

(d) Pórticos sismorresistentes con mecanismo de colapso de piso débil (rotulación plástica en capitel y base de todas las columnas del piso).

(e) Sistemas pórtico-tabique sismorresistentes.

## 7.3. Pórticos sismorresistentes

### 7.3.1. Mecanismo de colapso

#### 7.3.1.1. Pórticos con mecanismo de colapso de vigas

En el caso de pórticos donde el mecanismo de colapso elegido se basa en el desarrollo de rótulas plásticas en vigas solamente, con la excepción de las columnas del último piso y de la sección inferior de las columnas del primer piso, las resistencias requeridas en las columnas deberán tener en cuenta los efectos siguientes:

(a) Sobrerresistencia posible de las vigas.

(b) Simultaneidad de las acciones sísmicas en dos direcciones ortogonales.

(c) Amplificación de los momentos en las columnas debido a los efectos dinámicos.

Las prescripciones contenidas en este Capítulo podrán aplicarse cuando el factor de reducción R no sea mayor que 3,5 (R ≤ 3,5). El factor de reducción R deberá tener en cuenta el aumento en la demanda de ductilidad local en las rótulas plásticas de vigas que no se desarrollen en la cara de las columnas (ver artículo C 7.3.1.1.).

> **Comentario C 7.3.1.1.** Pórticos con mecanismo de colapso de vigas. El diseño de pórticos con un mecanismo de tipo “columna fuerte−viga débil” usando un factor de reducción R ≤ 3,5, debería basarse en los mismos principios que se aplican para las estructuras con ductilidad completa con el mismo mecanismo de colapso. Se admite que se cumple con lo requerido en este artículo cuando las solicitaciones requeridas en las columnas se determinan como en el caso de estructuras con ductilidad completa.
>
> Cuando a causa del predominio de la carga gravitatoria en una viga, o por una opción de diseño, las rótulas plásticas se desarrollan en el tramo, alejadas de la cara de la columna, se incrementarán las demandas de ductilidad local en las rótulas plásticas. Dos ejemplos de este caso se muestran en la Figura C7.2.
>
> **Figura C7.2. Vigas con rótulas plásticas ubicadas en el tramo.**
>
> ![](../figuras/fig-C7.2.jpg)
>
> *Descripción de la figura:* dos vigas de luz L entre columnas que giran un ángulo θ_c. En la primera hay una rótula plástica en el tramo y otra en el extremo; en la segunda, las dos están en el tramo. La distancia entre rótulas es L*, y la rotación en la viga es θ_b.
>
> Las rotaciones de las rótulas plásticas (θ_b) pueden aproximarse por las rotaciones de los nudos rígidos (θ_c) amplificadas por el factor:
>
> $$ m = \frac{L}{L^*} \ge 1{,}0 $$
>
> donde L es la luz de la viga (medida entre ejes de las columnas), y L* es la distancia entre las rótulas plásticas.
>
> De la relación entre los ángulos θ_c y θ_b, resulta la relación entre la demanda de ductilidad local efectiva en las rótulas plásticas ubicadas en el tramo de la viga, μ_m y la correspondiente a las rótulas plásticas ubicadas en las caras de las columnas μ:
>
> $$ \mu_m = m\,\mu $$
>
> La demanda de ductilidad local efectiva en las rótulas plásticas ubicadas en el tramo de la viga μ_m, se debe mantener dentro del orden de la demanda de ductilidad local que se produciría si las rótulas plásticas se ubicaran en las caras de las columnas Considerando que una mayor resistencia a las fuerzas laterales dará como resultado una reducción proporcional en la demanda de ductilidad, se debería adoptar un factor de reducción de resistencia efectivo:
>
> $$ R_m = \frac{R}{m} $$
>
> Se considera suficiente aproximación, utilizar el valor promedio de las relaciones m para todas las vigas del sistema estructural.
>
> Esto significa que:
>
> (i) Cuando la estructura aporticada, con mecanismo de colapso del tipo “columna fuerte– viga débil”, se diseñe para desarrollar ductilidad completa (R > 3,5) según el Capítulo 2, el factor de reducción efectivo de la estructura deberá limitarse a:
>
> $$ R_m \le \frac{7}{m} \le 7 $$
>
> (ii) Cuando la estructura aporticada, con mecanismo de colapso del tipo “columna fuerte– viga débil”, se diseñe para desarrollar ductilidad limitada (R ≤ 3,5) según el Capítulo 7, el factor de reducción efectivo de la estructura deberá limitarse a:
>
> $$ R_m \le \frac{3{,}5}{m} \le 3{,}5 $$
>
> (iii) Cuando la estructura aporticada, con mecanismo de colapso del tipo “columna fuerte– viga débil”, se diseñe para desarrollar ductilidad limitada (R ≤ 3,5), y las rótulas en vigas se desarrollen alejadas de las caras de las columnas de forma que R m > 3,5, las vigas deberán detallarse para ductilidad completa según el Capítulo 2.

#### 7.3.1.2. Pórticos con mecanismo de colapso de piso débil

En estructuras aporticadas donde se prevea la formación de un mecanismo de colapso del tipo piso débil, con rotulación plástica en capitel y base de todas las columnas del piso, excepto el último, el número de pisos no podrá ser mayor que 3 y la altura máxima no podrá superar 12 m. Se permitirá un piso adicional liviano, siempre que su peso total no exceda 1,50 kPa por el área del piso tipo.

Para mecanismos de colapso tipo piso débil, el factor de reducción R, deberá ser:

$$ R \le 1 + 2{,}5\,\frac{h_i}{H} \tag{7-1} $$

a menos que se detalle la estructura de acuerdo con lo especificado en el Capítulo 2 de esta Parte II, en cuyo caso el factor de reducción R, deberá ser:

$$ R \le 1 + 5\,\frac{h_i}{H} \tag{7-2} $$

Donde h_i es la menor altura de piso, y H es la altura total de la construcción, medida desde la base hasta el máximo nivel que posea un diafragma de hormigón.

> **Comentario C 7.3.1.2.** Pórticos con mecanismo de colapso de piso débil. Las limitaciones en la altura de una estructura con mecanismo de colapso tipo “piso débil” se basan en el comportamiento insatisfactorio observado ante terremotos destructivos que a menudo resulta en colapso.
>
> El diseño de los componentes de pórticos con mecanismo de colapso tipo “piso débil” puede hacerse de acuerdo con lo establecido en este Capítulo 7, o con lo establecido en el Capítulo 2. La utilización de uno u otro depende de la relación entre la altura menor de piso y la altura total h_i/H, del factor de reducción R, y de la opción de detallado.
>
> Nótese que un “piso débil” puede ocurrir en cualquier piso, a menos que la estructura sea específicamente diseñada para que esto no ocurra. Por lo tanto, es necesario prestar atención a la formación de un “piso débil” y al detallado apropiado. Mientras menor sea la altura del piso, mayor será la demanda de ductilidad local en las columnas y, por lo tanto, esta mayor demanda de ductilidad local controlará la ductilidad global de la estructura.
>
> La aplicación de las expresiones [7-1] y [7-2] muestran que:
>
> (a) Para pórticos de un piso, cualquiera sea su altura, resulta h_i/H = 1,00. Luego:
>
> (i) Si el diseñador quiere utilizar las prescripciones contenidas en este Capítulo 7, según la expresión [7-1], el factor de reducción deberá ser:
>
> $$ R \le 1 + 2{,}5\,\frac{h_i}{H} = 3{,}50 $$
>
> (ii) Si el diseñador quiere utilizar las prescripciones contenidas en el Capítulo 2, según la expresión [7-2], el factor de reducción deberá ser:
>
> $$ R \le 1 + 5\,\frac{h_i}{H} = 6{,}00 $$
>
> (b) Para pórticos de dos pisos, por ejemplo, con una altura máxima de 7,70 m y una altura menor de piso de 3,00 m, resulta h_i/H = 0,39. Luego:
>
> (i) Si el diseñador quiere utilizar las prescripciones contenidas en este Capítulo 7, según la expresión [7-1], el factor de reducción deberá ser:
>
> $$ R \le 1 + 2{,}5\,\frac{h_i}{H} = 2{,}00 $$
>
> (ii) Si el diseñador quiere utilizar las prescripciones contenidas en el Capítulo 2, según la expresión [7-2], el factor de reducción deberá ser:
>
> $$ R \le 1 + 5\,\frac{h_i}{H} = 3{,}00 $$
>
> Aunque las acciones sísmicas requeridas para este pórtico corresponden a R = 3,00, el detallado establecido en este Capítulo no es suficiente para proveer la capacidad de ductilidad requerida en las columnas del “piso débil”. Por lo tanto, deberá aplicarse el detallado especificado en el Capítulo 2.
>
> (c) Para pórticos de tres pisos, por ejemplo, con una altura máxima de 10,00 m y una altura menor de piso de 3,00 m, resulta h_i/H = 0,30. Luego:
>
> (i) Si el diseñador quiere utilizar las prescripciones contenidas en este Capítulo 7, según la expresión [7-1], el factor de reducción deberá ser:
>
> $$ R \le 1 + 2{,}5\,\frac{h_i}{H} = 1{,}75 $$
>
> (ii) Si el diseñador quiere utilizar las prescripciones contenidas en el Capítulo 2, según la expresión [7-2], el factor de reducción deberá ser:
>
> $$ R \le 1 + 5\,\frac{h_i}{H} = 2{,}50 $$
>
> (iii) El diseñador puede adoptar una respuesta esencialmente elástica, y utilizar los criterios del Reglamento Argentino de Estructuras de Hormigón – CIRSOC 201 – 2005, el factor de reducción deberá ser:
>
> $$ R \le 1{,}50 $$
>
> Este artículo le da al Diseñador Estructural la flexibilidad para elegir la geometría del pórtico, las preferencias en el detallado y los niveles de resistencia ante las acciones sísmicas.

#### 7.3.1.3. Pórticos con mecanismo de colapso de viga parcial

El mecanismo de colapso de viga parcial incorpora algunas columnas que desarrollan en cualquier piso, simultáneamente, rótulas plásticas en capitel y base, mientras que un número suficiente de columnas del mismo piso permanecen elásticas. Las columnas que permanecen elásticas, deberán ubicarse de modo que la estructura conserve capacidad de soportar efectos torsionales.

La capacidad al corte de las columnas inelásticas se determinará considerando la sobrerresistencia flexional desarrollada en las rótulas plásticas en los extremos de las columnas. Las columnas elásticas deberán tener una resistencia flexional adecuada para absorber, sin fluencia, los momentos desarrollados en las rótulas plásticas de las vigas adyacentes, considerando su sobrerresistencia a flexión, y teniendo en cuenta la amplificación dinámica de los momentos en los extremos de las columnas.

El factor de reducción R adoptado, deberá ser:

$$ R \le 12\,\frac{\sum V^{ce}}{\sum V^{ce} + \sum V^{cp}} \tag{7-3} $$

Donde V^{ce} es la capacidad al corte de las columnas elásticas, y V^{cp} es la capacidad al corte de las columnas inelásticas. La sumatoria ∑ se extiende sobre todas las columnas del piso, por lo tanto, el término (∑V^{ce} + ∑V^{cp}) es el corte total de piso a desarrollar. Deberá adoptarse el factor de reducción R como el promedio de los valores obtenidos con la expresión [7-3] para todos los niveles de la estructura.

Podrá utilizarse lo estipulado en este Capítulo 7, sólo cuando el factor de reducción R adoptado no sea mayor que 3,5 (R ≤ 3,5). Para evaluar las solicitaciones de las columnas, deberán aplicarse los procedimientos especificados en el artículo 7.3.3.1.

Deberá utilizarse lo estipulado en el Capítulo 2, cuando el factor de reducción R adoptado sea mayor que 3,5 (R > 3,5), y no deberá adoptarse mayor que 7 (R ≤ 7).

> **Comentario C 7.3.1.3.** Pórticos con mecanismo de colapso de viga parcial. Se permite que un número limitado de columnas en un piso, particularmente en el caso de pórticos dúctiles controlados por la carga gravitatoria, desarrollen rótulas plásticas simultáneas en capitel y base. Debe prevenirse la posible formación de un “piso débil” en cualquier nivel, excepto en el superior, asegurando que un número suficiente de componentes estructurales verticales, tales como columnas y/o tabiques permanezcan elásticos.
>
> El factor de reducción R deberá determinarse según la expresión [7-3]. Donde V^{ce} es el corte que puede desarrollarse en la columna elástica teniendo en cuenta las rótulas plásticas de las vigas adyacentes desarrollando su sobrerresistencia flexional, según el artículo 2.3.8.1.2. para estructuras con ductilidad completa, o según el artículo 7.3.3.1. para estructuras con ductilidad limitada. Y V^{cp} es el corte, determinado por capacidad, en las columnas que desarrollan rótulas plásticas en capitel y base.
>
> El propósito de limitar el factor de reducción R, según la expresión [7-3], es triple:
>
> (1) Los pórticos con mecanismo de colapso de viga parcial pueden necesitar diseñarse con acciones sísmicas mayores que las correspondientes a la máxima ductilidad (R ≤ 7), debiendo aplicarse lo especificado en el Capítulo 2.
>
> (2) Cuando se estima que el factor de reducción del sistema es R ≤ 3,5, puede utilizarse lo especificado en este Capítulo 7 para estructuras con ductilidad limitada.
>
> (3) La expresión [7-3] indica que, cuando en edificios con mecanismo de colapso de viga parcial, la relación entre el corte de las columnas elásticas y el corte total de piso a desarrollar (r_v) es menor o igual que 0,125, debe considerarse la respuesta esencialmente elástica de la estructura.
>
> En la Figura C7.3. se muestran las interpretaciones que conducen a la clasificación de estructuras de acuerdo con este enfoque, a continuación, se da una explicación detallada de cada uno de los ejemplos mostrados.
>
> (a) Las columnas interiores de un pórtico controlado por la carga gravitatoria, ver la Figura C7.3.(a), pueden diseñarse para que desarrollen rótulas plásticas en capitel y base. El corte en la columna basado en criterios de capacidad es V^{cp}.
>
> Las dos columnas exteriores de este pórtico se diseñan para que permanezcan elásticas absorbiendo la capacidad de momentos de las vigas adyacentes cuando estas desarrollan su sobrerresistencia flexional en las rótulas plásticas, teniendo en cuenta también los factores apropiados de amplificación dinámica de los momentos de las columnas. El corte desarrollado por los momentos extremos en estas columnas elásticas es V^{ce}.
>
> El valor correspondiente de la relación entre el corte de las columnas elásticas y el corte total de piso a desarrollar (r_v) se muestra en la Figura C7.3.(a). Típicamente V^{cp} puede ser del orden de 1,50 V^{ce}. Así r_v = 0,40 y R = 4,80. El pórtico debe diseñarse y detallarse para ductilidad completa, según el Capítulo 2, usando las acciones sísmicas correspondientes a R = 5.
>
> (b) Un edificio con más de tres pisos que esté estructurado con un número de pórticos idénticos a los mostrados en la Figura C7.3.(b), no es admisible como regla general. Tales estructuras con menos de 3 pisos o 12 m como máximo, se consideran en el artículo 7.3.1.2.
>
> (c) Un edificio compuesto de pórticos iguales a los de la Figura C7.3.(c), debe diseñarse con un factor de reducción R bajo, porque disminuye la confiabilidad para controlar el desarrollo de un “piso débil” por tener unas pocas columnas elásticas. Por ejemplo, si se supone que V^{cp} = 1,50 V^{ce}, el valor de r_v = 0,25. De esta manera las acciones sísmicas requeridas deberán corresponder a un factor de reducción R = 3. Sin embargo, los componenetes del pórtico pueden diseñarse con ductilidad limitada, de acuerdo con lo establecido en este Capítulo 7.
>
> (d) En sistemas pórticos–tabiques, en general, se pueden lograr mecanismos de colapso con rótulas plásticas en los extremos de las columnas. La Figura C7.3.(d) muestra un número n de pórticos interiores con rótulas plásticas en capitel y base de todas las columnas de todos los pisos, y dos tabiques sismorresistentes exteriores con rótulas plásticas en sus bases. El valor de r_v, teniendo en cuenta alguna estimación para la capacidad al corte de los tabiques V^{we}, probable sea mayor que 0,50 (r_v > 0,50).
>
> Así, puede utilizarse el máximo factor de reducción R del sistema, controlado por el factor de reducción de los tabiques. También pueden utilizarse tabiques junto con pórticos como los mostrados en las Figuras C7.3.(a) y (c).
>
> **Figura C7.3. Pórticos con mecanismo de colapso de viga parcial.**
>
> ![](../figuras/fig-C7.3.jpg)
>
> *Descripción de la figura:* cinco casos de un piso con columnas que permanecen elásticas (corte V^{ce}), columnas con rótulas plásticas (corte V^{cp}) y, en el caso (d), tabiques (corte V^{we}).
>
> | Caso | Componentes | r_v |
> |---|---|---|
> | (a) | Dos columnas exteriores elásticas y dos interiores plásticas | r_v = 2 V^{ce} / [2 (V^{ce} + V^{cp})] |
> | (b) | Tres columnas plásticas (piso débil) | r_v = 0 |
> | (c) | Dos columnas exteriores elásticas y cuatro interiores plásticas | r_v = 2 V^{ce} / (2 V^{ce} + 4 V^{cp}) |
> | (d) | «2 tabiques», cada uno con corte V^{we}, y «n pórticos» de tres columnas plásticas | r_v = 2 V^{we} / (2 V^{we} + 3n V^{cp}) > 0,50 |
> | (e) | «2 pórticos» de cinco columnas elásticas (dos exteriores con V^{ce1} y tres interiores con V^{ce2}) y «n pórticos» de tres columnas plásticas | r_v = 2 (2V^{ce1} + 3V^{ce2}) / (4V^{ce1} + 6V^{ce2} + 3n V^{cp}) |
>
> (e) Una alternativa particularmente ventajosa combina un número n de pórticos interiores controlados por la carga gravitatoria, con dos pórticos exteriores perimetrales controlados por la acción sísmica y, por lo tanto, del tipo “columna fuerte–viga débil”. Un ejemplo de esto se muestra esquemáticamente en la Figura C7.3.(e). Si, en este ejemplo particular, se supone que los esfuerzos de corte en las columnas tienen los valores siguientes: V^{cp} = 1,00, V^{ce1} = 0,60, V^{ce2} = 1,20, y n = 3, resultará r_v = 0,52. La estructura entonces podrá diseñarse con un factor de reducción R = 6.
>
> En el proceso rutinario de diseño se determinará primero la resistencia de las columnas rotuladas a fin de satisfacer los requerimientos de corte inducidos por la carga gravitatoria y por la acción sísmica. De esta manera, se tendrán disponibles los valores de V^{cp}. Si se ha elegido un factor de reducción R para la estructura para la determinación de las acciones sísmicas requeridas, puede encontrase rápidamente la resistencia total requerida para los componentes verticales elásticos ∑V^{ce} que satisfaga la expresión [7-3]:
>
> $$ \sum V^{ce} \ge \frac{R}{12 - R} \sum V^{cp} $$
>
> Alternativamente, puede evaluarse la resistencia de las columnas elásticas en términos de los esfuerzos de corte V^{ce} y los correspondientes a las columnas rotuladas V^{cp} y determinarse el factor r_v. A continuación, puede encontrase el factor de reducción R y compararlo con el que corresponde al sistema estructural adoptado.
>
> Los componentes verticales elásticos provistos para prevenir el desarrollo de un piso flexible, deberían ubicarse, preferentemente, en la periferia del sistema estructural para asegurar una adecuada estabilidad torsional durante la respuesta dúctil.
>
> El diseño de las columnas, que se intenta permanezcan elásticas, deberá tener en cuenta los efectos enunciados en el artículo 7.3.1.1.

#### 7.3.1.4. Consideraciones en el diseño de vigas

Cuando se espera que las columnas desarrollen rótulas plásticas, se pueden presentar dos situaciones respecto a las vigas adyacentes:

(a) Vigas adyacentes con rótulas plásticas, deberán diseñarse según el artículo 7.3.2. para estructuras con ductilidad limitada (R ≤ 3,5), o según el artículo 2.2. para estructuras con ductilidad completa (R > 3,5).

(b) Vigas cuya resistencia nominal a flexión es mayor que la resistencia requerida por el momento impartido por las rótulas plásticas de las columnas en el desarrollo de su sobrerresistencia flexional. En este caso las vigas podrán diseñarse de acuerdo con lo especificado en el Reglamento Argentino de Estructuras de Hormigón – CIRSOC 201 – 2005.

> **Comentario C 7.3.1.4.** Consideraciones en el diseño de vigas. Si la resistencia de las vigas que concurren a columnas con rótulas plásticas en sus extremos es comparable con la resistencia de las columnas, es también posible que se plastifiquen las vigas. Tales vigas deberán entonces diseñarse, si el factor de reducción R > 3,5, de acuerdo con lo estipulado en el Capítulo 2. Cuando el factor de reducción R ≤ 3,5, podrán emplearse las modificaciones introducidas en este Capítulo 7.
>
> Cuando las vigas se hayan diseñado a partir de la capacidad de las columnas y, por lo tanto, tengan una resistencia mayor que las solicitaciones impartidas por éstas al desarrollar su sobrerresistencia flexional, se elimina la posibilidad de rotulación bajo las situaciones más adversas. Tales vigas pueden diseñarse de acuerdo con lo estipulado en el Reglamento Argentino de Estructuras de Hormigón – CIRSOC 201 – 2005.
>
> Los esfuerzos de corte inducidos por la acción sísmica en las vigas, deberán basarse en los momentos impartidos por las rótulas plásticas de las columnas adyacentes sin amplificación dinámica.
>
> Los nudos viga-columna deberán diseñarse de acuerdo con lo estipulado en el Capítulo 2, o en este Capítulo 7, según corresponda.
>
> Cuando se permitan rótulas plásticas en columnas, los empalmes por yuxtaposición deberán ubicarse a mitad de altura en la columna.

### 7.3.2. Diseño de vigas

#### 7.3.2.1. Resistencia nominal a flexión - M_n^b -

La resistencia nominal a flexión M_n^b de las secciones transversales de vigas, deberá basarse en lo establecido en el artículo 10.2. del Reglamento Argentino de Estructuras de Hormigón – CIRSOC 201 – 2005.

#### 7.3.2.2. Limitaciones dimensionales

Las dimensiones de las vigas deberán limitarse de acuerdo con el artículo 2.2.1.

#### 7.3.2.3. Longitud de las zonas de formación potencial de rótulas plásticas (zonas críticas)

Las zonas de formación potencial de rótulas plásticas en vigas, deberán ser las especificadas en el artículo 2.2.4.

#### 7.3.2.4. Armadura longitudinal

> **Comentario C 7.3.2.4.** Armadura longitudinal. Se requiere armadura longitudinal de compresión para mejorar la capacidad de ductilidad de curvatura de las zonas de formación potencial de rótulas plásticas y para proveer alguna capacidad a tracción por inesperadas reversiones de momentos. No es necesario en vigas con ductilidad limitada, la misma cantidad de armadura comprimida que en vigas con ductilidad completa. En todo lo demás, es aplicable lo especificado en el artículo 2.2.5.

**7.3.2.4.1.** La armadura longitudinal en vigas deberá cumplir:

(a) En cualquier sección de una viga dentro de una zona de potencial formación de rótulas plásticas, el área de la armadura longitudinal comprimida (A'_s) deberá ser al menos igual a 3/8 veces el área de la armadura longitudinal traccionada (A_s). Se exceptúa el caso de secciones de vigas T o L coladas in situ con la losa, cuando la armadura de compresión se ubique dentro de la altura del ala en compresión en una sección sometida a momento positivo. Se exceptúa el caso de vigas con armadura distribuida en las caras laterales.

(b) Con lo especificado en los artículos 2.2.5.(a), (c), (d), y (e).

**7.3.2.4.2.** Las vigas de sección T y L construidas monolíticamente con las losas deberán diseñarse de acuerdo con los artículos 2.2.3.2.2., 2.2.3.2.3., y 2.2.3.2.4.

#### 7.3.2.5. Armadura transversal en zonas de formación potencial de rótulas plásticas

Deberá disponerse armadura transversal en las zonas de formación potencial de rótulas plásticas en vigas de acuerdo con lo siguiente:

(a) En las zonas de formación potencial de rótulas plásticas definidas en los artículos 2.2.4.

(a) y (b), la separación entre ejes de estribos, cerrados y de una rama, a lo largo de cualquier barra longitudinal en compresión a ser restringida para evitar el pandeo, no deberá ser mayor que d/4 o 10 veces el diámetro de la menor barra longitudinal (10 d_b).

(b) En la zona de formación potencial de rótula plástica definida en el artículo 2.2.4. (c), la separación entre ejes de estribos, cerrados y de una rama, no deberá ser mayor que d/3 o 10 veces el diámetro de la menor barra longitudinal (10 d_b) a ser restringida.

(c) En todos los otros aspectos, deberá cumplirse con lo especificado en el artículo 2.2.6.

> **Comentario C 7.3.2.5.** Armadura transversal en zonas de formación potencial de rótulas plásticas. Como en el caso de vigas con ductilidad completa la armadura transversal tiene la función, entre otras, de prevenir el pandeo de las barras longitudinales cuando estén sometidas a compresión y proveer confinamiento. Como se esperan reducciones en las deformaciones inelásticas del acero en las zonas de formación potencial de rótulas plásticas en vigas con ductilidad limitada, se ha relajado la separación de la armadura transversal. En todo lo demás, la armadura transversal deberá cumplir con lo especificado en el artículo 2.2.6.

#### 7.3.2.6. Diseño a corte

##### 7.3.2.6.1. Resistencia requerida a corte - V_u -

Para la determinación de los esfuerzos de corte último (V_u) en vigas, se seguirán los criterios del diseño por capacidad. Deberán considerarse las solicitaciones correspondientes al desarrollo de la sobrerresistencia flexional, junto con las cargas gravitatorias según las combinaciones de estados de carga del artículo 1.3. El procedimiento es el detallado en el Capítulo 2.

> **Comentario C 7.3.2.6.1.** Resistencia requerida a corte - V_u -. El diseño de vigas con ductilidad limitada para corte sigue los criterios generales para vigas con ductilidad completa según los artículos 2.2.7.1. y C 2.2.7.1.

##### 7.3.2.6.2. Máxima resistencia requerida a corte

El esfuerzo de corte último (V_u) en vigas no necesita ser mayor que el correspondiente a la respuesta esencialmente elástica de la estructura (R = 1,50). En este caso, se utilizará en conjunto con el factor de reducción de resistencia (φ) definido según el artículo 1.5.1.2. para solicitación de corte. Adicionalmente, deberá cumplirse con el artículo 2.2.7.2.(a).

> **Comentario C 7.3.2.6.2.** Máxima resistencia requerida a corte. Para la resistencia requerida a corte en vigas, resultante de la acción gravitatoria mayorada y del desarrollo de la sobrerresistencia flexional frente al sismo, se ha tomado un límite superior igual al correspondiente a la respuesta esencialmente elástica de la estructura (R = 1,50). Adicionalmente, deberá cumplirse con lo especificado en el artículo 2.2.7.2.(a).

##### 7.3.2.6.3. Contribución del hormigón a la resistencia a corte

En las zonas de formación potencial de rótulas plásticas definidas en el artículo 2.2.4., cuando el factor de reducción R no sea mayor que 3,5, la tensión nominal de corte provista por el hormigón deberá tomarse como:

$$ v_c = 0{,}50\,k_a\,v_b \ge 0 \tag{7-4} $$

> **Comentario C 7.3.2.6.3.** Contribución del hormigón a la resistencia a corte. En las zonas de formación potencial de rótulas plásticas de componentes con ductilidad limitada, la degradación de la resistencia al corte se espera que sea menos severa que en zonas similares de componentes con ductilidad completa. Se acepta que la tensión nominal de corte provista por el hormigón v_c sea igual a la mitad de la correspondiente a situaciones no sísmicas (k_av_b).

##### 7.3.2.6.4. Armadura diagonal en zonas de formación potencial de rótulas plásticas

Cuando se apliquen los requerimientos establecidos en este Capítulo, no es necesario cumplir con lo establecido en el artículo 2.2.8.2.

### 7.3.3. Diseño de columnas

#### 7.3.3.1. Resistencias requeridas

##### 7.3.3.1.1. Generalidades

El método para la determinación de las resistencias requeridas, o solicitaciones últimas, en columnas de pórticos con ductilidad limitada, es una versión modificada de la presentada en el Capítulo 2 para pórticos con ductilidad completa. Por ello, lo especificado en el Capítulo 2 deberá cumplirse también en el caso de estructuras con ductilidad limitada, a excepción de lo que específicamente se modifique en este Capítulo.

##### 7.3.3.1.2. Resistencia requerida a flexión - M_u -

(i) El momento último (M_u) en las secciones extremas de columnas donde no se espera el desarrollo de rótulas plásticas, se determinará de acuerdo con:

(a) Para pórticos planos:

$$ M_u = 1{,}10\,\phi_o^b\,M_E^c - 0{,}30\,h_b V_u \tag{7-5} $$

(b) Para pórticos espaciales:

$$ M_u = 1{,}30\,\phi_o^b\,M_E^c - 0{,}30\,h_b V_u \tag{7-6} $$

Donde (φ_o^b M_E^c) no necesita ser mayor que la suma del momento correspondiente a la respuesta esencialmente elástica de la estructura, y el momento producto de las cargas gravitatorias en la columna (M_G^c) según las combinaciones de estados de carga del artículo 1.3., esto es (R/1,50) M_E^c + M_G^c.

En todos los casos

$$ R_m = 1{,}00 $$

(ii) Columnas donde se permite la formación de rótulas plásticas

El momento último (M_u) se determinará conforme a 2.3.4.1.1

##### 7.3.3.1.3. Esfuerzo axial requerido - P_u -

El esfuerzo axial inducido en cualquier nivel, sólo por las acciones sísmicas horizontales se determinará con la expresión [2.3-13] con R_v = 1,00.

El esfuerzo axial último P_u, se obtendrá a partir de los esfuerzos axiales inducidos sólo por las acciones sísmicas horizontales P_{oE}, en conjunto con los derivados de las cargas gravitatorias P_G mayoradas según las combinaciones de estados de carga establecidas en el artículo 1.3., según la expresión [2.3-14].

##### 7.3.3.1.4. Resistencia requerida a corte - V_u -

El esfuerzo de corte último (V_u) en columnas donde no se prevea la formación de rótulas plásticas en sus extremos, se determinará de acuerdo con:

(a) Para pórticos planos:

$$ V_u = 1{,}10\,\phi_o^b\,V_E^c + V_G^c \tag{7-9} $$

(b) Para pórticos espaciales:

$$ V_u = 1{,}30\,\phi_o^b\,V_E^c + V_G^c \tag{7-10} $$

Donde (φ_o^b V_E^c) no necesita ser mayor que V_E^c correspondiente a la respuesta esencialmente elástica de la estructura (R = 1,50).

Para las columnas del primer piso de pórticos planos o espaciales, V_u deberá determinarse con la expresión [2.3-23].

#### 7.3.3.2. Resistencia nominal a flexión y esfuerzo axial

La resistencia nominal a flexión y esfuerzo axial de las secciones transversales de columnas, deberá basarse en lo establecido en el artículo 10.2. del Reglamento Argentino de Estructuras de Hormigón – CIRSOC 201 – 2005 cuando se considera que toda la sección transversal contribuye a la resistencia del componente.

Cuando se considera que solamente contribuye el núcleo de hormigón confinado, la resistencia del componente deberá basarse en las relaciones tensión-deformación para el acero y el hormigón confinado.

#### 7.3.3.3. Limitaciones dimensionales

Las dimensiones de las columnas deberán limitarse de acuerdo con el artículo 2.3.1.

#### 7.3.3.4. Longitud de la zona de formación potencial de rótulas plásticas

Las zonas de formación potencial de rótulas plásticas en columnas y pilotes, deberán cumplir con lo especificado en el artículo 2.3.5.

#### 7.3.3.5. Armadura longitudinal

La armadura longitudinal en columnas deberá cumplir:

(a) La separación entre ejes de barras longitudinales a través de la sección transversal no será mayor que el mayor valor entre 200mm y 1/3 de la dimensión de la sección transversal en la dirección considerada para columnas rectangulares, o 1/3 del diámetro de la sección transversal para columnas circulares.

(b) Con lo especificado en los artículos 2.3.6.(a), (b), y (c).

#### 7.3.3.6. Armadura transversal

Las columnas donde, según el mecanismo de colapso elegido, se espera la formación potencial de rótulas plásticas en al menos uno de los extremos, se identificará como columna plástica. Las columnas donde, según el mecanismo de colapso elegido, no se prevea la formación potencial de rótulas plásticas, se identificará como columna elástica.

La armadura transversal en columnas deberá disponerse según los siguientes artículos.

> **Comentario C 7.3.3.6.** Armadura transversal. Como en el caso de columnas con ductilidad completa, se requiere que en las zonas de formación potencial de rótulas plásticas en columnas con ductilidad limitada el núcleo de hormigón esté confinado, se prevenga el pandeo de las barras longitudinales comprimidas, y que tengan una capacidad al corte provista por la armadura transversal. El diseño de la armadura transversal sigue el enfoque general especificado en el artículo 2.3.7.
>
> Los artículos 7.3.3.6.1.1.(a) y 7.3.3.6.2.1.(a) reflejan las demandas reducidas de ductilidad de curvatura en las zonas de formación potencial de rótulas plásticas de componentes con ductilidad limitada. La armadura transversal provista por los artículos 7.3.3.6.1.1.(a) y 7.3.3.6.2.1.(a) se relaciona con el confinamiento del núcleo de hormigón en presencia de compresión axial, y permite una ductilidad de curvatura del orden de sólo 10 en las zonas de formación potencial de rótulas plásticas, y la prevención del pandeo de la armadura comprimida. La cantidad o fuerza por unidad de longitud que restringe la armadura comprimida es la misma que para componentes con ductilidad completa. Sin embargo, la separación entre capas de estribos puede ser mayor.
>
> Las columnas por encima del primer piso tienen una baja probabilidad de que se formen rótulas plásticas si han sido diseñadas por capacidad. Tales columnas tienen una reducida necesidad de armadura transversal de confinamiento ya que sólo podría ocurrir, en el peor de los casos, fluencia limitada.
>
> En columnas con ductilidad limitada, el grado de confinamiento requerido es significativamente menor que en columnas con ductilidad completa:
>
> (a) En zonas de formación potencial de rótulas plásticas, la máxima cantidad de armadura transversal puede reducirse a un 70% de la requerida en columnas con ductilidad completa por las expresiones [2.3-18] y [2.3-20]. El confinamiento puede reducirse, sin embargo, la prevención del pandeo de las barras permanece como un prerrequisito por lo que esta cantidad no se reduce por debajo de la requerida para columnas con ductilidad completa. Sin embargo, la separación máxima puede ser mayor que la requerida por el artículo 2.3.7.
>
> (b) En columnas donde no se espera la formación de rótulas plásticas, la cantidad de armadura transversal para prevención del pandeo de las barras longitudinales, no será menor que la requerida por las expresiones [7-13] y [7-16] según corresponda.
>
> (c) En las secciones comprendidas entre las zonas de formación potencial de rótulas plásticas, la cantidad de armadura transversal necesita cumplir con lo especificado en el artículo 7.3.3.6. para zonas normales.
>
> En las zonas adyacentes a las zonas de formación potencial de rótulas plásticas, lo mismo que para el diseño con ductilidad completa, la reducción de la armadura transversal debe ser gradual, a fin de prevenir una reducción abrupta de la resistencia y posiblemente una falla frágil si la rótula plástica se extendiera fuera de la zona extrema donde se espera.
>
> Algunas barras de la columna pueden no estar adecuadamente restringidas para el pandeo porque la distancia entre el primer estribo en la columna y el del nudo puede ser excesiva. Éstas son las ubicadas en las esquinas de columnas interiores donde el ancho de las vigas es menor que el ancho de la columna o aquéllas que están en las caras de columnas donde no existe viga. En tales casos es necesario disponer estribos inmediatamente adyacentes a la armadura de la viga para asegurar que la longitud no soportada no sea mayor que 10 veces el diámetro de la menor barra longitudinal de la columna.

##### 7.3.3.6.1. Columnas rectangulares

###### 7.3.3.6.1.1. Columnas rectangulares plásticas

(a) Zonas Críticas: en las zonas donde, según el mecanismo de colapso elegido, se espera la formación potencial de rótulas plásticas cuya extensión se define en el artículo 2.3.5., cuando se usen estribos rectangulares con o sin estribos suplementarios de una rama:

(i) El área total efectiva de estribos y estribos suplementarios de una rama, en cada una de las direcciones principales de la sección transversal, no será menor que:

$$ A_{sh} = \frac{(1{,}00 - \rho_t m)\,s\,h''}{3{,}30}\,\frac{A_g}{A_c}\,\frac{f'_c}{f_{yt}}\,\frac{P_u}{\phi f'_c A_g} - 0{,}0065\,s\,h'' \tag{7-11} $$

Donde A_g/A_c no deberá ser adoptado menor que 1,20, y cuando A_g/A_c ≥ 1,50 deberá aplicarse lo especificado en el artículo 2.3.7.3.; (ρ_t m) no deberá tomarse mayor que 0,40; y deberá considerarse m = f_y/(0,85 f'_c).

(ii) El área de una rama de estribo en la dirección del pandeo potencial de la barra longitudinal no deberá ser menor que:

$$ A_{te} = \frac{\sum A_b}{96}\,\frac{f_y}{f_{yt}}\,\frac{s}{d_b} \tag{7-12} $$

siendo ∑A_b, la suma de las áreas de las barras longitudinales que se encuentran restringidas, por esa rama, para prevenir el pandeo.

(iii) La separación vertical entre capas de estribos no deberá exceder el menor valor entre: 10 veces el diámetro de la barra longitudinal que restringe (10 d_b), y el mayor entre 1/4 de la menor dimensión de la sección transversal de la columna y 150mm.

(iv) Cada barra longitudinal (o conjunto de barras) deberá estar restringida lateralmente de acuerdo con lo especificado en el artículo 2.3.7.1.1.(a)(iv).

(b) Zonas Normales: la zona central de las columnas rectangulares plásticas, fuera de la extensión dada por el artículo 2.3.5., la armadura transversal a disponer deberá cumplir:

(i) La cantidad de armadura trasversal no será menor que la requerida por la expresión [7-11], ni menor que:

$$ A_{te} = \frac{\sum A_b}{135}\,\frac{f_y}{f_{yt}}\,\frac{s}{d_b} \tag{7-13} $$

(ii) La separación vertical entre capas de estribos no deberá exceder el menor valor entre: 10 veces el diámetro de la barra longitudinal que restringe (10 d_b), y el mayor entre 1/3 de la menor dimensión de la sección transversal de la columna y 150mm.

(iii) Cada barra longitudinal (o conjunto de barras) deberá estar restringida lateralmente por la esquina de un estribo cerrado con un ángulo menor que 135° o por un estribo suplementario de una rama, con excepción de los dos casos siguientes:

1- Las barras (o conjunto de barras) que se encuentren entre dos barras (o conjunto de barras) lateralmente restringidas por el mismo estribo, cuando la distancia entre las barras (o conjunto de barras) lateralmente restringidas no supere el mayor valor de 1/3 de la dimensión lateral adyacente de la sección transversal o 200 mm. El área tributaria de las barras longitudinales exceptuadas deberá incluirse en ∑A_b de la expresión [7-13].

2- Las capas internas de barras dentro del núcleo de hormigón espaciadas más de 75 mm de la cara interna de los estribos.

###### 7.3.3.6.1.2. Columnas rectangulares elásticas

(a) Zonas Críticas: en las columnas rectangulares donde, según el mecanismo de colapso elegido, no se prevea la formación potencial de rótulas plásticas, la armadura transversal a disponer en la extensión dada por el artículo 2.3.5. en ambos extremos, deberá cumplir:

(i) Lo especificado en el artículo 7.3.3.6.1.1.(b).(i). En el capitel de las columnas del primer piso y en la base de las columnas del último piso, en lugar de la expresión [7-13] deberá utilizarse la expresión [7-12].

(ii) La separación vertical entre capas de estribos no deberá exceder el menor valor entre: 10 veces el diámetro de la barra longitudinal que restringe (10 d_b), y el mayor entre 1/4 de la menor dimensión de la sección transversal de la columna y 150mm.

(iii) Cada barra longitudinal (o conjunto de barras) deberá estar restringida lateralmente de acuerdo con lo especificado en el artículo 2.3.7.1.1.(a)(iv).

(b) Zonas Normales: la zona central de las columnas rectangulares elásticas, fuera de la extensión dada por el artículo 2.3.5., la armadura transversal a disponer deberá cumplir lo especificado en el artículo 7.3.3.6.1.1.(b).

##### 7.3.3.6.2. Columnas circulares

###### 7.3.3.6.2.1. Columnas circulares plásticas

(a) Zonas Críticas: en las zonas donde, según el mecanismo de colapso elegido, se espera la formación potencial de rótulas plásticas cuya extensión se define en el artículo 2.3.5., cuando se usen estribos circulares o en espiral:

(i) La cuantía volumétrica ρ_s no deberá ser menor que el mayor valor que se obtenga de la aplicación de las expresiones [7-14] y [7-15].

$$ \rho_s = \frac{(1{,}00 - \rho_t m)}{2{,}40}\,\frac{A_g}{A_c}\,\frac{f'_c}{f_{yt}}\,\frac{P_u}{\phi f'_c A_g} - 0{,}0084 \tag{7-14} $$

Donde A_g/A_c no deberá ser adoptado menor que 1,20, y cuando A_g/A_c ≥ 1,50 deberá aplicarse lo especificado en el artículo 2.3.7.3.; (ρ_t m) no deberá tomarse mayor que 0,40; y deberá considerarse m = f_y/(0,85 f'_c).

$$ \rho_s = \frac{A_{st}}{110\,d''}\,\frac{f_y}{f_{yt}}\,\frac{1}{d_b} \tag{7-15} $$

(iii) La separación vertical de estribos circulares o en espiral, no deberá exceder el menor valor entre: 10 veces el diámetro de la barra longitudinal que restringe (10 d_b), y el mayor entre 1/4 del diámetro de la sección transversal del componente y 150mm.

(b) Zonas Normales: la zona central de las columnas circulares plásticas, fuera de la extensión dada por el artículo 2.3.5., la armadura transversal a disponer deberá cumplir:

(i) La cantidad de armadura trasversal no será menor que la requerida por la expresión [7-14], ni menor que:

$$ \rho_s = \frac{A_{st}}{155\,d''}\,\frac{f_y}{f_{yt}}\,\frac{1}{d_b} \tag{7-16} $$

(ii) La separación vertical de estribos circulares o en espiral, no deberá exceder el menor valor entre: 10 veces el diámetro de la barra longitudinal que restringe (10 d_b), y el mayor entre 1/3 del diámetro de la sección transversal del componente y 250mm.

###### 7.3.3.6.2.2. Columnas circulares elásticas

(a) Zonas Críticas: en las columnas circulares donde, según el mecanismo de colapso elegido, no se prevea la formación potencial de rótulas plásticas, la armadura transversal a disponer en la extensión dada por el artículo 2.3.5. en ambos extremos, deberá cumplir:

(i) Lo especificado en el artículo 7.3.3.6.2.1.(b).(i). En el capitel de las columnas del primer piso y en la base de las columnas del último piso, en lugar de la expresión [7-16] deberá utilizarse la expresión [7-15].

(ii) La separación vertical de estribos circulares o en espiral, no deberá exceder el menor valor entre: 10 veces el diámetro de la barra longitudinal que restringe (10 d_b), y el mayor entre 1/4 del diámetro de la sección transversal del componente y 150mm.

(b) Zonas Normales: la zona central de las columnas circulares elásticas, fuera de la extensión dada por el artículo 2.3.5., la armadura transversal a disponer deberá cumplir lo especificado en el artículo 7.3.3.6.2.1.(b).

##### 7.3.3.6.3. Ubicación del estribo

La distancia entre el primer espiral o estribo en la columna, y el correspondiente dentro del nudo viga-columna, no excederá 10 veces el diámetro de la barra longitudinal de la columna (10 d_b) que restringe.

##### 7.3.3.6.4. Contribución a la resistencia al corte

Se admite que los estribos dispuestos de acuerdo con los artículos 7.3.3.6.1., y 7.3.3.6.2. contribuyen, además, a la resistencia al corte de la columna.

#### 7.3.3.7. Diseño a corte

##### 7.3.3.7.1. Resistencia requerida a corte - V_u -

Para la determinación del esfuerzo de corte último (V_u) en columnas, se seguirán los criterios del diseño por capacidad establecidos en el artículo 7.3.3.1.4.

##### 7.3.3.7.2. Contribución del hormigón a la resistencia a corte

En los extremos de todas las columnas y pilotes, en la extensión dada por el artículo 2.3.5., cuando el factor de reducción R no sea mayor que 3,5, la tensión nominal de corte provista por el hormigón deberá tomarse como:

$$ v_c = k_a\,v_b \left[ 0{,}50 + 3 \left( \frac{P_u}{f'_c A_g} - 0{,}10 \right) \right] \ge 0 \tag{7-17} $$

Donde P_u/(f'_c A_g) no deberá adoptarse mayor que 0,30, y P_u deberá tomarse con signo negativo para tracción.

> **Comentario C 7.3.3.7.2.** Contribución del hormigón a la resistencia a corte. La expresión [7-17] reemplaza a la expresión [2.3-31.a]. La contribución del hormigón a la resistencia al corte v_c, calculada con la expresión [7-17], reconoce la degradación reducida en las zonas de formación potencial de rótulas plásticas en componentes con ductilidad limitada.

## 7.4. Tabiques sismorresistentes

### 7.4.1. Requerimientos generales de diseño

Los tabiques sismorresistentes con ductilidad limitada deberán cumplir con los requerimientos siguientes:

(a) Los tabiques sismorresistentes en voladizo o acoplados, deberán considerarse como unidades integrales. La resistencia de las alas, elementos de borde y almas, deberán evaluarse sobre la base de una interacción homogénea compatible usando análisis racionales. Deberán tenerse en cuenta la presencia de aberturas.

(b) Deberán ser capaces de disipar energía por fluencia en flexión de las armaduras longitudinales.

(c) Deberán diseñarse por capacidad a fin de asegurar que la resistencia nominal a corte sea mayor que el esfuerzo de corte cuando se alcance la sobrerresistencia a flexión, teniendo en cuenta los efectos dinámicos. La resistencia nominal a corte deberá determinarse de acuerdo con lo establecido en el artículo 7.4.6.2.

(d) Cuando dos o más tabiques en voladizo se conecten en el mismo plano por vigas dúctiles, parte de la energía sísmica a disipar deberá asignarse al sistema de acoplamiento. Deberán utilizarse criterios de diseño por capacidad a fin de asegurar que la ductilidad del sistema de acoplamiento pueda mantenerse cuando se desarrolle la sobrerresistencia flexional. Si fuera necesario utilizar armadura diagonal para resistir la flexión y el corte inducidos por la acción sísmica, deberá cumplir lo establecido en el artículo 7.4.8.

(e) El factor de reducción R a adoptar, no deberá ser mayor que 3,5 (R ≤ 3,5).

> **Comentario C 7.4.1.** Requerimientos generales de diseño. (a) Esta parte resalta que los componentes de los tabiques sismorresistentes con ductilidad limitada, deben seguir los mismos procedimientos racionales de diseño y los principios básicos establecidos que son de aplicación a los tabiques sismorresistentes con ductilidad completa.
>
> (b) Todos los tabiques sismorresistentes con ductilidad limitada, deben disipar energía por fluencia de la armadura flexional. Los mecanismos de corte tales como el deslizamiento de un panel sobre un componente de fundación no son tan predecibles como la fluencia flexional y, por lo tanto, deben evitarse.
>
> Se debe prestar atención particular al detallado, lo mismo que para los tabiques con ductilidad completa, en la sección crítica donde se espera la plastificación. Pero, como la demanda de ductilidad es limitada, los requerimientos de detallado, como regla general, no son tan onerosos. Deberán considerarse los efectos de los empalmes en el comportamiento dúctil.
>
> No debe permitirse que las zonas de formación potencial de rótulas plásticas se ubiquen fuera de donde se quiere o donde se ha previsto el detallado respectivo de acuerdo con la demanda esperada de ductilidad. Un inapropiado detallado de la unión del tabique con la fundación puede hacer que la rótula plástica se desplace hacia arriba en el tabique, posiblemente llegando hasta zonas donde el detallado no es suficiente para soportar la ductilidad de curvatura requerida.
>
> (c) La estrategia general de diseño para tabiques sismorresistentes con ductilidad limitada es la misma que para aquéllos con ductilidad completa. El procedimiento de diseño por capacidad permite que se eviten las indeseables fallas por corte, asegurando que la disipación de energía sísmica se desarrolle por medio de fluencia flexional controlada mientras se mantenga la resistencia y estabilidad de la sección. Los aspectos relacionados con la sobrerresistencia y los efectos dinámicos deberán evaluarse de acuerdo con lo estipulado en el Capítulo 3 para tabiques sismorresistentes con ductilidad completa, debido a la falta de evidencia relacionada con una reducción de estos requerimientos en el caso de tabiques sismorresistentes con ductilidad limitada.

### 7.4.2. Limitaciones dimensionales

Deberán aplicarse las limitaciones dimensionales establecidas en el artículo 3.3., con excepción de las expresiones [3-2] y [3-6], que deberán ser reemplazadas por las expresiones [7-18] y [7-19] respectivamente.

$$ b_{cr} = \frac{5\,k_{cr}\,(A_r + 2)\,L_w}{1700\,\sqrt{\xi}} \tag{7-18} $$

$$ \frac{b}{L_n} \ge 0{,}05 \le \frac{b_1}{L_n} \tag{7-19} $$

> **Comentario C 7.4.2.** Limitaciones dimensionales. Las limitaciones dimensionales de acuerdo con el artículo 3.3. se establecen con el propósito de controlar el pandeo prematuro del tabique fuera del plano en la zona de rótula plástica. Usualmente en tabiques con ductilidad limitada (R ≤ 3,5) la inestabilidad no representa un grave problema.

### 7.4.3. Armadura longitudinal

El diámetro máximo de las barras verticales en cualquier zona del tabique, no deberá ser mayor que 1/8 del espesor del tabique en la zona en que se ubica la barra. En todo lo demás, deberá aplicarse lo establecido en el artículo 3.5.4.

> **Comentario C 7.4.3.** Armadura longitudinal. El diámetro máximo permitido de la armadura longitudinal en tabiques sismorresistentes con ductilidad limitada es un poco mayor que el correspondiente a ductilidad completa. Los requerimientos establecidos en el artículo 3.5.4. cubren la cuantía de la armadura longitudinal y limitan la disposición de la misma.

### 7.4.4. Armadura transversal para control del pandeo de las barras longitudinales

Los tabiques sismorresistentes con ductilidad limitada (R ≤ 3,5) deberán cumplir con lo especificado en el artículo 3.5.6.2. con las excepciones siguientes:

(i) El límite crítico de cuantía de armadura longitudinal ρ_l para la aplicación de lo especificado en el artículo 3.5.6.2. deberá tomarse igual a 3/f_y.

(ii) La separación de estribos a lo largo de las barras longitudinales, en la zona de formación potencial de rótula plástica cuando ρ_l >3/f_y, no deberá ser mayor que 10 veces el diámetro de la barra longitudinal que restringe (10 d_b).

> **Comentario C 7.4.4.** Armadura transversal para control del pandeo de las barras longitudinales. En ciertas circunstancias, se necesita armadura transversal para proveer soporte lateral a la armadura principal longitudinal. Cuando un tabique tiene sólo una capa de armadura, lo que se permite cuando el factor de reducción R ≤ 4, no puede disponerse armadura transversal. En las zonas donde ρ_l ≤ 3/f_y no se requiere armadura transversal para prevenir el pandeo. Sin embargo, los requerimientos establecidos en el artículo 7.4.5. para confinamiento pueden ser determinantes, en cuyo caso deberán disponerse al menos dos capas de armadura en la zona a confinar.

### 7.4.5. Confinamiento de la zona comprimida

Los tabiques sismorresistentes con ductilidad limitada (R ≤ 3,5) deberán cumplir con lo especificado en el artículo 3.5.6.3. con las excepciones siguientes:

(a) Si la profundidad del eje neutro en la zona de formación potencial de rótula plástica, calculada con los esfuerzos requeridos correspondientes, no excede 0,80 veces el valor obtenido de la expresión [7-20], se permitirá la utilización de sólo una capa de armadura longitudinal en la zona de compresión, no necesitándose cumplir con los demás requerimientos especificados en el artículo 3.5.6.3.

$$ c_c = 0{,}10\,\phi_o^w L_w \tag{7-20} $$

(b) Si la profundidad del eje neutro en la zona de formación potencial de rótula plástica es igual o mayor que 0,80 veces el valor obtenido de la expresión [7-20], deberá cumplirse:

(i) Deberán proveerse dos o más capas de armadura longitudinal dentro de la zona de compresión por flexión, con al menos una capa ubicada cerca de cada una de las caras del tabique sismorresistente.

(ii) La extensión horizontal de la zona a confinar deberá tener una longitud igual a la profundidad del eje neutro c.

(iii) Deberá disponerse armadura transversal para confinamiento en cada una de las dos direcciones ortogonales de la sección a confinar, tal que:

$$ A_{sh} = 0{,}175\,s_h h'' \,\frac{A_g^*}{A_c^*}\,\frac{f'_c}{f_{yt}} \left( \frac{c}{L_w} - 0{,}07 \right) \tag{7-21} $$

(iv) La separación de los estribos a lo largo de las barras longitudinales no deberá ser mayor que 10 veces el diámetro de la barra longitudinal (10 d_b), el espesor del tabique en la zona confinada, o 200 mm.

> **Comentario C 7.4.5.** Confinamiento de la zona comprimida. La expresión [7-20] reemplaza, para tabiques con ductilidad limitada, a la expresión [3-13].
>
> La expresión [7-21] reemplaza, para tabiques con ductilidad limitada, a la expresión [3-15].
>
> Para tabiques con ductilidad completa se exponen las relaciones entre la profundidad del eje neutro, el grado de confinamiento requerido y la disposición de la armadura longitudinal. Las modificaciones introducidas en este artículo, reflejan el relajamiento admitido para tabiques con ductilidad limitada.

### 7.4.6. Diseño a corte

#### 7.4.6.1. Resistencia requerida a corte - V_u -

El esfuerzo de corte último (V_u) en tabiques sismorresistentes con ductilidad limitada deberá determinarse según el artículo 3.6.1., y no necesita ser mayor que el correspondiente a la respuesta esencialmente elástica de la estructura.

> **Comentario C 7.4.6.1.** Resistencia requerida a corte - V_u -. Para las solicitaciones últimas, resultantes del desarrollo de la sobrerresistencia, se ha tomado un límite superior igual al correspondiente a la respuesta esencialmente elástica de la estructura. Por lo tanto ω_w φ_w^o [sic], no necesita ser mayor que R/1,5.

#### 7.4.6.2. Resistencia nominal a corte - V_n -

La resistencia nominal a corte (V_n) en tabiques sismorresistentes con ductilidad limitada deberá determinarse según el artículo 3.6.3., a excepción de la tensión nominal de corte provista por el hormigón v_c en la zona de formación potencial de rótula plástica, que deberá tomarse como:

$$ v_c = 0{,}135\sqrt{f'_c} + \frac{P_u}{4\,A_g} \ge 0 \tag{7-22} $$

Donde P_u deberá tomarse negativo cuando sea de tracción.

La altura de la zona de formación potencial de rótula plástica, deberá tomarse de acuerdo con el artículo 3.5.3.

> **Comentario C 7.4.6.2.** Resistencia nominal a corte - V_n -. La expresión [7-22] reemplaza, para tabiques con ductilidad limitada, a la expresión [3-26].
>
> Se reconoce en la expresión [7-22] los efectos benéficos en la resistencia al corte de tabiques sismorresistentes sometidos a limitadas demandas de ductilidad.

#### 7.4.6.3. Armadura de corte

La armadura de corte en tabiques sismorresistentes con ductilidad limitada deberá cumplir con lo especificado en los artículos 3.6.2. y 3.6.4., con excepción de la expresión [3-21] que deberá ser reemplazada por la expresión [7-23]:

$$ V_u \le \left( \frac{\phi_o^w}{3} + 0{,}15 \right) \sqrt{f'_c}\,(0{,}80\,b_w L_w) \tag{7-23} $$

> **Comentario C 7.4.6.3.** Armadura de corte. La expresión [7-23] permite un incremento del límite máximo para la resistencia requerida a corte (V_u) en la zona de formación potencial de rótula plástica, respecto a la expresión [3-21], lo que refleja el relajamiento admitido para tabiques con ductilidad limitada.

### 7.4.7. Empalmes

Los empalmes de la armadura longitudinal en tabiques sismorresistentes con ductilidad limitada, deberán satisfacer lo especificado en el artículo 3.7. a excepción de las modificaciones siguientes:

(a) En la medida de lo posible se deben evitar, los empalmes por yuxtaposición de la armadura vertical de flexión en la zona de formación potencial de rótula plástica. En esta zona no se deberá empalmar más de la mitad de dicha armadura en la misma sección.

(b) Toda la armadura longitudinal podrá empalmarse en una misma sección, en la zona de formación potencial de rótula plástica, si el empalme es mecánico o soldado.

### 7.4.8. Tabiques acoplados

El diseño de tabiques acoplados con ductilidad limitada, deberá cumplir con lo especificado en el artículo 3.8., con excepción de la expresión [3-33] que deberá ser reemplazada por la expresión [7-24]:

$$ V_u \le 0{,}20\,\frac{L_n}{h_b}\sqrt{f'_c}\,(b_w d) \tag{7-24} $$

> **Comentario C 7.4.8.** Tabiques acoplados. Se reconoce que, en vigas de acoplamiento pertenecientes a tabiques con ductilidad limitada, es probable que la degradación sea menor que la esperada en vigas con ductilidad completa. No se necesita armadura diagonal en las vigas de acoplamiento cuando la resistencia requerida a corte (V_u) no es mayor que el valor establecido por la expresión [7-24]. Si no se requiere armadura diagonal, las vigas de acoplamiento deberán diseñarse como vigas convencionales con armadura longitudinal y transversal, usando los principios del diseño por capacidad, según lo especificado en el artículo 2.2.

### 7.4.9. Tabiques poco esbeltos

El diseño de tabiques poco esbeltos con ductilidad limitada, deberá cumplir con lo especificado en el artículo 3.9.

> **Comentario C 7.4.9.** Tabiques poco esbeltos. Los tabiques sismorresistentes poco esbeltos que posean fundaciones adecuadas para posibilitar el desarrollo de una rótula plástica en la base, deberán diseñarse de manera de asegurar que no ocurra una falla de corte por deslizamiento en la base antes que se desarrolle la capacidad de ductilidad asignada. La respuesta de tabiques sismorresistentes poco esbeltos puede estar controlada por corte cuando, a causa del exceso de resistencia flexional, no puedan desarrollarse rotulas plásticas. Tales tabiques parece que se comportan mejor en relación con la reducción de daños si se los diseñan con ductilidad limitada.

## 7.5. Sistemas portico tabique

### 7.5.1. Requisitos generales de diseño

El diseño de sistemas estructurales donde la resistencia a la acción sísmica horizontal se provea por la contribución combinada de pórticos y tabiques sismorresistentes de hormigón armado, con ductilidad limitada, deberá satisfacer los requerimientos especificados en el Capítulo 4, con las modificaciones indicadas en los artículos 7.3., 7.4., y 7.5.2.

### 7.5.2. Factor de reducción de la estructura

En sistemas pórtico tabique, deberá adoptarse:

(a) Cuando los pórticos sismorresistentes se diseñen con mecanismo de colapso de vigas (rotulación plástica sólo en vigas con excepción de las columnas del último piso y de la sección inferior de las columnas del primer piso), un factor de reducción R no mayor que 3,5 (R ≤ 3,5).

(b) Cuando los pórticos sismorresistentes se diseñen con mecanismo de colapso de piso débil (rotulación plástica en capitel y base de todas las columnas del piso), un factor de reducción R según la expresión [7-3], pero no mayor que 3,5 (R ≤ 3,5).

(c) Cuando los pórticos sismorresistentes se diseñen con mecanismo de colapso de viga parcial (algunas columnas desarrollan en cualquier piso, simultáneamente, rótulas plásticas en capitel y base, mientras que un número suficiente de columnas del mismo piso permanecen elásticas), un factor de reducción R según la expresión [7-3], pero no mayor que 3,5 (R ≤ 3,5).

## 7.6. Nudos viga-columna

Los nudos viga-columna en estructuras con ductilidad limitada, deberán cumplir con los requisitos especificados en el artículo 2.4.

> **Comentario C 7.6.** Nudos viga-columna. Dado que el diseño de nudos viga-columna en estructuras con ductilidad completa sigue un criterio de confinamiento, este mismo criterio debe aplicarse a los nudos de estructuras con ductilidad limitada.

## 7.7. Diafragmas

El diseño de diafragmas correspondientes a estructuras con ductilidad limitada, deberá cumplir con lo especificado en el Capítulo 5.
