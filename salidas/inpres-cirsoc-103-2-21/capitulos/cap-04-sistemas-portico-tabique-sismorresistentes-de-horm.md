# Capítulo 4. Sistemas pórtico-tabique sismorresistentes de hormigón armado

*Reglamento INPRES-CIRSOC 103 Parte II-2021 (abril 2021). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 173–179.*

## 4.0. Simbología

A_g área bruta de la sección transversal, en mm^2.

H altura total de la estructura, en mm.

L_n longitud libre de un componente, en mm.

M_o^c capacidad en el desarrollo de la sobrerresistencia flexional de una columna, en Nmm.

M_E^c momento en columnas producido exclusivamente por la acción sísmica horizontal, en Nmm.

M_u resistencia requerida a flexión, o momento último, en Nmm.

P_u esfuerzo axial último en columnas, en N.

R factor de reducción, según el Reglamento INPRES-CIRSOC 103 – Parte I “CONSTRUCCIONES EN GENERAL”.

R_m factor de reducción de momentos en columnas.

R_v factor de reducción de carga axial en columnas.

V_E^c esfuerzo de corte en columnas derivado de las fuerzas sísmicas horizontales, en N.

V_{E total} esfuerzo de corte total en la base de la estructura, en N.

V_u resistencia requerida a corte, o corte último, en N.

V_u^{w s. crítica} esfuerzo de corte último en la sección crítica de un tabique, en N.

V_E^{w s. crítica} esfuerzo de corte en la sección crítica de un tabique, provocado por las fuerzas sísmicas horizontales solamente, en N.

V_E^{wi} esfuerzo de corte en la base del tabique i-ésimo, provocado por las fuerzas sísmicas horizontales solamente, en N.

f'_c resistencia especificada a la compresión del hormigón, en MPa. Según el Reglamento Argentino de Estructuras de Hormigón – CIRSOC 201 – 2005.

h_b altura de la viga, en mm.

h_w altura de un tabique, en mm.

l_d longitud de adherencia, en mm.

n número de pisos por encima del nivel considerado.

φ factor de reducción de resistencia.

φ_o^b factor de sobrerresistencia flexional en vigas.

φ_o^w factor de sobrerresistencia flexional en tabiques.

η_v relación de corte en tabiques para sistemas pórtico tabique.

ω factor de amplificación dinámica.

ω_c factor de amplificación dinámica para columnas de sistemas pórtico tabique.

ω_p factor de amplificación dinámica para columnas de sistemas pórtico tabique, cuando los tabiques no poseen la altura total de la estructura.

ω_v factor de amplificación dinámica para tabiques.

ω_v^* factor de amplificación dinámica para tabiques de sistemas pórtico tabique.

## 4.1. Requerimientos generales de diseño

Los requerimientos de diseño establecidos en este Capítulo, deberán aplicarse a los sistemas estructurales donde la resistencia a la acción sísmica horizontal se provea por la contribución combinada de pórticos y tabiques sismorresistentes de hormigón armado. Los requerimientos establecidos en el Capítulo 2, “Pórticos Sismorresistentes de Hormigón Armado” y en el Capítulo 3, “Tabiques Sismorresistentes de Hormigón Armado” deberán aplicarse en su totalidad en tanto no sean modificados por las prescripciones aquí establecidas.

### 4.1.1. Factor de reducción de la estructura

El factor de Reducción R de la estructura se determinará:

(a) Cuando el corte en la base resistido por los tabiques sea menor o igual a 1/3 del corte total en la base, deberá adoptarse el valor del factor de reducción correspondiente a pórticos sismorresistentes de hormigón armado con ductilidad completa.

(b) Cuando el corte en la base resistido por los tabiques sea mayor o igual a 2/3 del corte total en la base, deberá adoptarse el valor del factor de reducción correspondiente a tabiques sismorresistentes de hormigón armado.

(c) Cuando el corte en la base resistido por los tabiques esté comprendido entre 1/3 y 2/3 del corte total en la base, el valor del factor de reducción deberá obtenerse interpolando linealmente entre los valores establecidos precedentemente en (a) y (b).

> **Comentario C 4.1.1.** Factor de reducción de la estructura. La contribución de todos los tabiques a la resistencia ante acciones sísmicas, depende de la relación entre el corte en la base resistido por los tabiques y el corte total en la base. Cuando esta relación es pequeña (≤1/3) la resistencia a acciones sísmicas horizontales está provista principalmente por los pórticos. Cuando, por el contrario, la relación es grande (≥2/3) la resistencia está provista fundamentalmente por los tabiques. En cada una de estas situaciones, el factor de Reducción R de la estructura corresponderá al de pórticos en el primer caso, y al de tabiques en el segundo. En las situaciones intermedias, podrá interpolarse linealmente.

## 4.2. Diseño de pórticos

### 4.2.1. Diseño de vigas

Deberán cumplirse los requerimientos establecidos en el artículo 2.2.

### 4.2.2. Diseño de columnas

Deberán cumplirse los requerimientos establecidos en el artículo 2.3., salvo los expresamente modificados en este apartado.

#### 4.2.2.1. Resistencia requerida a flexión - M_u -

Los momentos últimos (M_u) en las secciones extremas de columnas donde no se espera el desarrollo de rótulas plásticas, se determinarán con la expresión [2.3-12]. En este caso, se utilizarán en conjunto con un factor de reducción de resistencia (φ) igual a 1,00.

El factor de reducción de momento R_m, deberá determinarse de acuerdo con:

$$ 0{,}75 \le R_m = 1{,}00 + 0{,}50\,(\omega - 1{,}00) \left( 10\,\frac{P_u}{f'_c A_g} - 1{,}00 \right) \le 1{,}00 \tag{4-1} $$

Donde: -0,15 ≤ P_u/(f'_c A_g) ≤ 0,10, P_u deberá tomarse con signo negativo cuando sea de tracción.

El factor de amplificación dinámica ω deberá tomarse de acuerdo con la Figura 4.1.(a), cuando el tabique se extienda en toda la altura, y de acuerdo con la Figura 4.1.(b) cuando el tabique no se extienda en toda la altura. En este último caso, deberá tomarse:

$$ \omega_p = \omega - \left( \frac{h_w}{H} \right) (\omega - 1{,}20) \tag{4-2} $$

Donde ω está dado por la expresión [2.3-9].

**Figura 4.1. Factor de amplificación dinámica ω para momentos de columnas en sistemas pórtico tabique.**

![](../figuras/fig-4.1.jpg)

*Descripción de la figura:* variación del factor ω en la altura total H de un sistema pórtico tabique. En los tramos sin valor constante, ω varía linealmente.

| Zona | (a) Tabique sismorresistente con altura h_w total | (b) Tabique sismorresistente con altura h_w parcial |
|---|---|---|
| Nivel superior | 1,00 | 1,00 |
| Desde el nivel inmediato inferior al superior hacia abajo | 1,20 | ω_p, hasta el nivel inmediato inferior al extremo superior del tabique |
| Desde allí hasta 0,30 H | 1,20 | 1,20 |
| 0,30 H | 1,20 | 1,20 |
| Base | 1,00 | 1,00 |

> **Comentario C 4.2.2.1.** Resistencia requerida a flexión - M_u -. La expresión [4-1] modifica a la Tabla 2.3. para el caso de estructuras pórtico tabique.
>
> La Figura 4.1. modifica, para el caso de estructuras pórtico tabique, a la Figura 2.12.
>
> Como es sabido, el propósito fundamental del factor de amplificación dinámica ω es incrementar las demandas de momentos por encima y por debajo de una viga debido a la participación de los modos superiores de vibración durante la respuesta dinámica. Las formas modales en los sistemas pórtico tabique están fuertemente controladas por las deformaciones de los tabiques. Por esta razón, los tabiques que cubren toda la altura, protegen a las columnas de grandes demandas locales de momentos debidos a los efectos de los modos superiores. Los análisis dinámicos demuestran que en el caso de sistemas pórtico tabique, un valor de ω = 1,20 es suficiente para proteger a las columnas de rotulaciones plásticas en los niveles superiores, cuando los tabiques cubren toda la altura.
>
> Como consecuencia de que el factor de amplificación dinámica para las columnas de sistemas pórtico tabique, cuando los tabiques cubren toda la altura, es relativamente bajo, la reducción de los momentos requeridos debido a una compresión axial pequeña o a una tracción axial, rara vez excederá del 20%. Para simplificar los cálculos, se puede tomar R_m = 1,00.
>
> Columnas de sistemas pórtico tabique que se extienden por encima del nivel superior de tabiques con altura parcial, están menos protegidas de rotulaciones plásticas. Por lo tanto, en estas columnas es deseable resistencias flexionales mayores si se quiere mantener el criterio de “columna fuerte–viga débil” en los niveles donde los tabiques están ausentes. Sin embargo, en comparación con el caso de pórticos solos, sin tabiques, existe alguna protección para las secciones de columnas ubicadas por encima del nivel superior del tabique de altura parcial. Por lo tanto, el valor máximo del factor de amplificación dinámica ω_p está dado por la expresión [4-2] que resulta de una interpolación lineal entre el valor de ω correspondiente a pórticos y 1,20.

#### 4.2.2.2. Esfuerzo axial requerido - P_u -

Los esfuerzos axiales inducidos en cualquier nivel, sólo por las acciones sísmicas horizontales, que deberán utilizarse junto con los derivados de las cargas gravitatorias y con los momentos últimos para determinar la resistencia de la sección de la columna, deberán determinarse con la expresión [2.3-13] con R_v igual a:

$$ R_v = \left( 1{,}00 - \frac{n}{67} \right) \ge 0{,}70 \tag{4-3} $$

> **Comentario C 4.2.2.2.** Esfuerzo axial requerido - P_u -. La expresión [4-3] modifica a la Tabla 2.4. para el caso de estructuras pórtico tabique.
>
> La expresión [4-3] arroja los mismos valores de la Tabla 2.4. cuando el factor de amplificación dinámica ω es 1,30 o menos.

#### 4.2.2.3. Resistencia requerida a corte - V_u -

El esfuerzo de corte último (V_u) en columnas donde no se prevea la formación de rótulas plásticas en sus extremos, deberá evaluarse de acuerdo con:

$$ V_u = \omega_c\,\phi_o^b\,V_E^c + V_G \tag{4-4.a} $$

Donde el factor de amplificación dinámica ω_c, deberá tomarse igual a: ω_c = 2,50 para el piso inferior; ω_c = 2,00 para el piso superior; y ω_c = 1,30 para los pisos intermedios.

Para las columnas del piso inferior deberá además cumplirse:

$$ V_u \ge \frac{M_o^{c\,base} + 1{,}30\,\phi_o^b\,M_E^{c\,capitel}}{L_n + 0{,}50\,h_b} + V_G \tag{4-4.b} $$

Cuando se utilice el factor de reducción de momento R_m de acuerdo con la expresión [4-1], el esfuerzo de corte V_u, podrá reducirse proporcionalmente.

> **Comentario C 4.2.2.3.** Resistencia requerida a corte - V_u -. Las expresiones [4-4] reemplazan a las expresiones [2.3-23], [2.3-26] y [2.3-27], para el caso de estructuras pórtico tabique.
>
> El procedimiento para la evaluación de los esfuerzos de corte últimos en columnas, es muy similar al utilizado para el diseño por capacidad de pórticos. Refleja un grado mayor de protección para evitar una falla por corte en la columna ante cualquier evento sísmico. A pesar de la aparente severidad de las expresiones [4-4] los requerimientos de corte para columnas rara vez son críticos, como consecuencia del muy bajo valor de V_E^c que se obtiene del análisis elástico.

## 4.3. Diseño de tabiques

Deberá cumplirse con lo especificado en el Capítulo 3 “Tabiques Sismorresistentes de Hormigón Armado”, con las modificaciones que se introducen en este artículo.

### 4.3.1. Interrupción en altura de la armadura longitudinal

La armadura longitudinal podrá interrumpirse en altura de manera de proveer una resistencia flexional al menos igual a la que se obtiene del diagrama envolvente de momentos dado en la Figura 4.2.

Las barras longitudinales deberán prolongarse desde la sección donde se requieren que desarrollen su resistencia una longitud al menos igual a l_d.

**Figura 4.2. Diagrama envolvente de la resistencia requerida a flexión para tabiques en sistemas pórtico tabique.**

![](../figuras/fig-4.2.jpg)

*Descripción de la figura:* tabique de n niveles y longitud L_w cuyo diagrama de momento flector cambia de signo en los niveles superiores. La variación supuesta de momento es una recta que va desde la resistencia nominal M_n^{w s. crítica} en la base hasta, en el nivel superior, un valor igual al mayor momento de signo contrario de los niveles superiores. La resistencia requerida a flexión es constante e igual a M_n^{w s. crítica} hasta una altura L_w desde la base; desde allí disminuye en forma paralela a la variación supuesta, hasta la resistencia a flexión con armadura mínima en los niveles superiores.

> **Comentario C 4.3.1.** Interrupción en altura de la armadura longitudinal. La envolvente de momentos que muestra la Figura 4.2. es similar, pero no la misma, que la especificada para tabiques en voladizo (Figura 3.4.). Se especifica aquí una resistencia flexional ligeramente mayor en los pisos superiores. Se relaciona el momento en el extremo superior del tabique al máximo momento revertido, resultante del análisis elástico original. Es importante destacar que la envolvente está relacionada con la resistencia nominal a flexión del tabique en su sección crítica, tal cual está detallado, en vez de hacerlo con el momento requerido producto del análisis elástico ante fuerzas sísmicas horizontales. La envolvente se refiere a la resistencia nominal a flexión efectiva. Por lo tanto, las barras verticales deberán extenderse por encima de los niveles indicados por la envolvente, al menos una longitud igual a la longitud de anclaje l_d.

### 4.3.2. Resistencia requerida a corte - V_u -

**4.3.2.1.** El esfuerzo de corte último (V_u) en la sección crítica del tabique, deberá evaluarse según:

$$ V_u = V_u^{w\ s.\,crítica} = \omega_v^*\,\phi_o^w\,V_E^{w\ s.\,crítica} \tag{4-5} $$

$$ \omega_v^* = 1{,}00 + (\omega_v - 1{,}00)\,\eta_v \tag{4-6} $$

Siendo ω_v el factor de amplificación dinámica dado por las expresiones [3-18], [3-19] y [3-20], y la relación de corte en tabiques η_v determinada con la siguiente expresión:

$$ \eta_v = \left( \frac{\sum_{i=1}^{m} V_E^{wi}}{V_{E\,total}} \right)_{s.\,crítica} \tag{4-7} $$

> **Comentario C 4.3.2.1.** En la sección crítica del tabique, este artículo modifica, para el caso de estructuras pórtico tabique, al artículo 3.6.1.
>
> El enfoque adoptado para el diseño al corte de sistemas pórtico tabique es una extensión de la metodología adoptada para tabiques en voladizo. En la primera etapa, el esfuerzo de corte se incrementa sobre el valor inicial al correspondiente al desarrollo de la sobrerresistencia flexional de la rótula plástica en la sección crítica del tabique. Esto se logra con la introducción del factor de sobrerresistencia flexional φ_o^w. En la próxima etapa, se amplifica nuevamente para tener en cuenta la respuesta dinámica inelástica de la estructura.
>
> Por otro lado, se ha demostrado que, para un registro de un terremoto dado, los esfuerzos de corte en la sección crítica inducidos dinámicamente en sistemas pórtico tabique, aumentan a medida que aumenta la participación de los tabiques al corte total en la sección crítica (expresiones [4-5] y [4-6]). Esto se tiene en cuenta a través de la relación de corte η_v dada en la expresión [4-7]. La expresión [4-6] muestra que a medida que η_v aumenta, ω_v^* aumenta hasta llegar a ser igual a ω_v, cuando η_v = 1,00.

**4.3.2.2.** El esfuerzo de corte último (V_u) en las secciones ubicadas por encima de la sección crítica del tabique, no deberá ser menor que el que resulta del diagrama envolvente de la Figura 4.3.

**Figura 4.3. Diagrama envolvente de la resistencia requerida a corte para tabiques en sistemas pórtico tabique.**

![](../figuras/fig-4.3.jpg)

*Descripción de la figura:* variación de la resistencia requerida a corte en la altura h_w del tabique:

| Altura | Resistencia requerida a corte |
|---|---|
| Base | V_u^{w s. crítica} |
| De la base a 1/3 h_w | Varía linealmente entre ambos valores |
| De 1/3 h_w al extremo superior (2/3 h_w) | 0,50 V_u^{w s. crítica} |

> **Comentario C 4.3.2.2.** El diagrama envolvente de la Figura 4.3. modifica las expresiones [3-17] y [3-39] para el caso de estructuras pórtico tabique.
>
> En las secciones ubicadas por encima de la sección crítica del tabique, este artículo modifica, para el caso de estructuras pórtico tabique, al artículo 3.6.1.
>
> Como es dable esperar, durante la respuesta a un sismo severo, pueden generarse esfuerzos de corte mucho mayores que los provenientes de un análisis elástico ante fuerzas sísmicas horizontales. Un escalamiento lineal del diagrama de esfuerzos de corte, de acuerdo con la expresión [4-5], daría predicciones erróneas de las demandas de corte en los pisos superiores en sistemas pórtico tabique. Por esta razón, se estipula el diagrama envolvente dado en la Figura 4.3. Se observa que la envolvente citada da el esfuerzo de corte último (V_u), en términos del corte en la sección crítica V_u^{w s. crítica} (expresión [4-5]).
