# 3. Corte

> **Atención: edición 2005.** Estos ejemplos aplican el CIRSOC 201-**2005** (basado en ACI 318-02), reemplazado por el CIRSOC 201-25. Los números de artículo citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplos de Aplicación del CIRSOC 201-2005 (agosto 2005), páginas 45–64.*

**Expresiones generales para el dimensionamiento y verificación de piezas no pretensadas**

### 3.1. Generalidades

Las piezas sometidas a esfuerzos de corte deben verificar la condición resistente dada por:

V_u ≤ φ · V_n con (CIRSOC 201-2005, artículos 9.1.1 y 11.1.1)

V_u = Resistencia requerida calculada para cargas mayoradas  
V_n = Resistencia nominal de la sección  
φ = Coeficiente de reducción de resistencia en función del tipo de rotura:

φ = 0,75 (CIRSOC 201-2005, artículo 9.3.2.3)

Se estudiarán en este caso los elementos no pretensados.

### 3.2. Expresión general de cálculo y verificación

La expresión genérica de resistencia nominal que da el CIRSOC 201-2005, artículo 11.1.1, es del tipo aditivo, es decir, que se obtiene como suma de las colaboraciones del hormigón y el acero:

V_u ≤ φ · V_n = φ · [V_c + V_s]  
donde:  
V_c = Resistencia al corte aportada por el hormigón  
V_s = Resistencia de las armaduras (estribos y/o barras dobladas)  
φ = Coeficiente de reducción de resistencia = 0,75

“V_u” es es el esfuerzo de corte calculado para las cargas mayoradas, calculado a una distancia “d” del filo del apoyo, para determinar el máximo “V_u” (artículo 11.1.3.1), siempre que se cumplan las siguientes condiciones (artículo 11.1.3):

a) Que el apoyo sea directo, es decir, que la reacción de apoyo introduzca compresiones en la cara (generalmente inferior) del elemento  
b) Que las cargas se apliquen superiormente (no “colgadas”)  
c) Que no existan fuerzas concentradas significativas a una distancia del filo del apoyo menor que “d”

**En caso de que no se cumpla alguna de las condiciones enunciadas, se debe dimensionar con el corte correspondiente al filo del apoyo.**

### 3.3. Determinación de V_c

El CIRSOC 201-2005 brinda dos tipos de expresiones para evaluar V_c, simplificadas y generales (artículos 11.3.1.1 a 11.3.1.3 y 11.3.2.1 a 11.3.2.3 respectivamente). La diferencia estriba en que las primeras dependen solamente de la geometría de la sección y de la resistencia del hormigón, mientras que las últimas permiten considerar la influencia de otras variables, como por ejemplo la armadura longitudinal.

En cualquier caso, se limita $\sqrt{f'_c} \leq 8{,}3$ MPa (artículo 11.1.2)

#### 3.3.1. Cuando no existan fuerzas axiales

1) Expresión simplificada:

$$ V_c = \frac{1}{6} \cdot \sqrt{f'_c} \cdot b_w \cdot d $$

2) Expresión general:

$$ V_c = \left( \sqrt{f'_c} + 120 \cdot \rho_w \cdot \frac{V_u \cdot d}{M_u} \right) \cdot \frac{1}{7} \cdot b_w \cdot d \leq 0{,}3 \cdot \sqrt{f'_c} \cdot b_w \cdot d $$

$$ \text{con} \quad \rho_w = \frac{A_s}{b_w \cdot d} \quad \text{y} \quad \frac{V_u \cdot d}{M_u} \leq 1 $$

donde M_u es el momento mayorado en la sección crítica, en correspondencia con V_u

#### 3.3.2. Cuando existan fuerzas axiales de compresión (no pretensado)

1) Expresión simplificada:

$$ V_c = \left( 1 + \frac{N_u}{14 \cdot A_g} \right) \cdot \frac{1}{6} \cdot \sqrt{f'_c} \cdot b_w \cdot d $$

con N_u / A_g en MPa

2) Expresión general:

$$ V_c = \left( \sqrt{f'_c} + 120 \cdot \rho_w \cdot \frac{V_u \cdot d}{M_m} \right) \cdot \frac{1}{7} \cdot b_w \cdot d \leq 0{,}3 \cdot \sqrt{f'_c} \cdot b_w \cdot d \cdot \sqrt{1 + \frac{0{,}3 \cdot N_u}{A_g}} $$

con A_g = área bruta de hormigón;

$$ M_m = M_u - N_u \cdot \left( \frac{4 \cdot h - d}{8} \right) $$

**sin** el límite $\dfrac{V_u \cdot d}{M_m} \leq 1$

Si se obtiene un valor negativo de M_m se empleará directamente la expresión:

$$ V_c \leq 0{,}3 \cdot \sqrt{f'_c} \cdot b_w \cdot d \cdot \sqrt{1 + \frac{0{,}3 \cdot N_u}{A_g}} $$

#### 3.3.3. Cuando existan cargas axiales de tracción

De existir una tracción axial significativa bien debe dimensionarse la armadura de alma para resistir la totalidad del corte o bien puede calcularse:

$$ V_c = \left( 1 + \frac{0{,}3 \cdot N_u}{A_g} \right) \cdot \frac{1}{6} \cdot \sqrt{f'_c} \cdot b_w \cdot d \geq 0 $$

con N_u negativo (tracción) y N_u / A_g en MPa

En sus Recomendaciones el CIRSOC 201, artículo C11.3.2.3, indica que:“cuando exista incertidumbre sobre la magnitud de la tracción axial y ésta pudiera alcanzar valores significativos se recomienda determinar la armadura de corte para que absorba el corte total”, es decir: V_c = 0.

### 3.4. Determinación de V_s

La evaluación de “V_s” se hace directamente a partir del equilibrio de una fisura supuesta a 45º. Aún cuando, debido a las situaciones particulares ya descriptas, se deba dimensionar con el valor del corte en el filo del apoyo, el equilibrio de la fisura a 45° puede ser planteado de igual manera ya que la rotura en cualquier caso se producirá a partir de una fisura inclinada.

El criterio de colaboración es simple: las armaduras que contribuyen al equilibrio son todas aquellas que cosen a la fisura en estudio, con la salvedad de que en las barras dobladas solamente se consideran efectivos los 3/4 centrales del tramo inclinado (artículo 11.5.7.7), más adelante se verá en detalle.

Finalmente V_s puede escribirse como:

V_s = V_{s(estribos verticales)} + V_{s(barras dobladas)} (artículo 11.5.7.8)

#### 3.4.1. V_s para estribos verticales

$$ V_s = \frac{A_v \cdot d \cdot f_{yt}}{s} \qquad \text{(artículo 11.5.7.2)} $$

donde:  
d = Altura útil de la sección  
s = Separación entre planos de estribado medida sobre el eje de la pieza  
f_{yt} = Tensión de fluencia especificada de los estribos  
A_v = Área de acero contenida en un plano de estribado = n · A_{1v}  
n = Número de ramas (normalmente 2)  
A_{1v} = Área de una de las ramas de estribo contenida en el plano de estribado

Si una misma fisura cortara estribos de diferente diámetro y/o con diferentes separaciones sencillamente se reemplaza el cociente “A_v / s” por la sección total de armadura vertical que corta a la fisura en una longitud “d”.

#### 3.4.2. V_s para barras dobladas

$$ V_s = A_v \cdot f_y \cdot \operatorname{sen}(\alpha) \qquad \text{(artículo 11.5.7.5)} $$

donde:  
A_v = Armadura que cruza la fisura, dentro del ¾ central de la/las barra/s  
f_y = Tensión de fluencia especificada de la armadura  
α = Ángulo de inclinación de la barra

![](figuras/fig-p048-2.jpg)

*Descripción de la figura:* extremo de una viga con una barra doblada. α es el ángulo entre el tramo inclinado de la barra y la horizontal.

Para el caso más corriente de barras dobladas a 45º se tiene:

$$ V_s = 0{,}707 \cdot A_v \cdot f_y $$

Como ya se mencionó, solamente se considera efectivo el tramo de barra inclinada constituido por su ¾ central. Por lo tanto, las dos fisuras a 45° entre las cuales se encuentran todas las que son efectivamente cosidas por la barra doblada se determinan como se muestra en la figura:

![](figuras/fig-p048-4.jpg)

*Descripción de la figura:* extremo de una viga con una barra doblada a 45° que llega abajo a la distancia d_{45} del filo de la columna. La altura entre armaduras es (d – d'). En línea de puntos, las dos fisuras a 45° que limitan la zona cosida por la barra; cortan el borde superior a las distancias d_{45} – 0,75 · (d – d') y d_{45} + 0,75 · (d – d') del filo de la columna.

El CIRSOC 201-2005 establece dos restricciones absolutas a la colaboración de la barra:

- α ≥ 30º. Para ángulos menores se desprecia la colaboración (artículo 11.5.1.2).
- El valor de V_s aportado al equilibrio de una fisura por las barras dobladas

no puede ser superior a:

$$ \frac{1}{4} \cdot \sqrt{f'_c} \cdot b_w \cdot d \qquad \text{(artículo 11.5.7.5)} $$

#### 3.4.3. Limitación de V_s total

El CIRSOC 201-2005 no especifica una verificación directa de la fisuración del alma por efecto del corte ni de la resistencia de las bielas comprimidas, pero sí existe una verificación indirecta a través de la limitación al aporte de la armadura total al “V_n” de la fisura. Debe cumplirse: (artículo 11.5.7.9)

$$ V_s \leq \frac{2}{3} \cdot \sqrt{f'_c} \cdot b_w \cdot d $$

(Además de la limitación particular al aporte de las barras dobladas indicada más arriba)

Si se utilizan las expresiones normales, es fácil demostrar que esta limitación conduce, para cargas axiales nulas o de compresión (no pretensado), a la expresión:

$$ V_n \leq \left( 5 + \frac{N_u}{14 \cdot A_g} \right) \cdot \frac{1}{6} \cdot \sqrt{f'_c} \cdot b_w \cdot d $$

#### 3.4.4. Estribado mínimo

El CIRSOC 201-2005, artículo 11.5.6.3, establece una sección mínima de estribos dada por:

$$ \frac{A_v}{s} \geq \frac{1}{16} \cdot \sqrt{f'_c} \cdot \frac{b_w}{f_{yt}} \qquad \text{y} \qquad \geq 0{,}33 \cdot \frac{b_w}{f_{yt}} $$

lo que equivale a decir que, a los efectos prácticos:

$$ \text{Si } f'_c < 30 \text{ MPa} \qquad \frac{A_v}{s} \geq 0{,}33 \cdot \frac{b_w}{f_{yt}} $$

$$ \text{Si } f'_c \geq 30 \text{ MPa} \qquad \frac{A_v}{s} \geq \frac{1}{16} \cdot \sqrt{f'_c} \cdot \frac{b_w}{f_{yt}} $$

Si se adopta un ADN 420 (f_{yt} = 420 MPa), la sección mínima de estribos por unidad de longitud puede ser calculada para las distintas f'_c solamente en función de b_w, siendo:

$$ \frac{A_v}{s} \left[ \text{mm}^2 / \text{m} \right] \geq \frac{b_w \, [\text{mm}]}{k} $$

| f'_c [MPa] | 20 | 25 | 30 | 35 | 40 | 50 |
|---|---|---|---|---|---|---|
| k | 1,26 | 1,26 | 1,23 | 1,14 | 1,06 | 0,95 |

En cambio si se adopta un AM 500 N (f_{yt} = 500 MPa), el factor k toma los siguientes valores:

| f'_c [MPa] | 20 | 25 | 30 | 35 | 40 | 50 |
|---|---|---|---|---|---|---|
| k | 1,50 | 1,50 | 1,46 | 1,35 | 1,26 | 1,13 |

La sección de acero anterior es válida sólo si no existen o son despreciables los efectos de torsión.

#### 3.4.5. Separación máxima de armaduras de alma

Respecto a la presencia y separación de las armaduras de alma el CIRSOC 201-2005 indica que:

##### 3.4.5.1. Cualquier línea con las siguientes características:

(artículos 11.5.1.2 y 11.5.5.2)

1) Un extremo sobre la armadura principal de tracción  
2) El otro extremo a “d/2” de la fibra de hormigón más comprimida  
3) Pendiente 45º  
4) El extremo inferior es el más próximo a la reacción que define el corte de proyecto

![](figuras/fig-p050-1.jpg)

*Descripción de la figura:* extremo de una viga apoyada, con la armadura inferior terminada en gancho sobre la reacción. Una línea a 45° sale de esa armadura y llega a d/2 de la fibra más comprimida. Texto de la figura: «Cualquier línea como ésta debe estar cortada al menos por una armadura de alma».

**Debe ser cortada por, al menos, una línea de armadura de alma.**

##### 3.4.5.2. Separación máxima para estribos normales al eje del elemento

$$ \text{Si } V_s \leq \frac{1}{3} \cdot \sqrt{f'_c} \cdot b_w \cdot d \qquad s \leq \begin{cases} d / 2 \\ 400 \text{ mm} \end{cases} \qquad \text{(artículo 11.5.5.1)} $$

$$ \text{Si } V_s > \frac{1}{3} \cdot \sqrt{f'_c} \cdot b_w \cdot d \qquad s \leq \begin{cases} d / 4 \\ 200 \text{ mm} \end{cases} \qquad \text{(artículo 11.5.5.3)} $$

#### 3.4.6. Elementos sin armadura de alma

**Si bien en nuestro medio no es común aceptar vigas sin armaduras de alma (aunque sí losas y zapatas sin armaduras de alma), el CIRSOC 201-2005 artículo 11.5.6.1 indica que si se cumplen algunos requisitos es admisible no colocar armadura de alma. Estos requisitos son:**

V_u ≤ φ · V_c / 2

Vigas cuya altura total verifique que: h ≤ máximo (250 mm; 2,5 · h_f; 0,5 · b_w)

donde “h_f” es la altura del ala en vigas tipo “L” ó “T”.

Se transcribe a continuación el comentario C11.5.6.1 del CIRSOC 201-2005: “Aún cuando el esfuerzo de corte mayorado total V_u, sea menor que la mitad (1/2) de la resistencia al corte proporcionada por el hormigón φ · V_c, se recomienda la colocación de alguna armadura en el alma, sobre todo en la totalidad de las almas delgadas de elementos postesados de hormigón .......”.

## Corte en hormigón armado convencional – ejemplos

**Comentarios generales de orden práctico**

En lo que sigue se desarrollan algunos ejercicios de corte aplicando las expresiones normales del CIRSOC 201-2005. En las roturas de corte en hormigón armado no es posible hablar de una “sección de cálculo” en el sentido clásico de una sección transversal, sino que es necesario considerar y comprender el mecanismo resistente establecido por el equilibrio de la fisura inclinada, a partir del cual es sencillo establecer tanto las solicitaciones actuantes como las armaduras que aportan resistencia.

![](figuras/fig-p051-1.jpg)

*Descripción de la figura:* extremo de una viga con carga uniforme w_u, estribos A_v / s y una barra doblada A_{s 45} que llega abajo a la distancia d_{45} del filo de la columna. Arriba, el diagrama de corte mayorado de la pieza (V_u).

- Fisura 1: nace en el filo de la columna, a 45°, y corta la barra doblada. Su V_u se lee en la vertical del punto A.
- Fisura 2: es la primera que ya no corta efectivamente la barra doblada. Su V_u se lee en la vertical del punto B, a d_{45} + 0,75 · (d – d') del filo de la columna.
- El punto P marca el doblado superior de la barra.

Fisura 2

En ese sentido es importante recordar los siguientes conceptos:

- Armaduras resistentes a considerar en una fisura: Todas aquellas (mallas de acero soldada, estribos y/o barras dobladas – artículo 11.5.1) que cosen a la fisura en cuestión. En el caso de las barras dobladas, solamente se consideran aquellas que cortan a la fisura dentro de la ¾ parte central de la porción inclinada de la barra, artículo 11.5.7.7. En lo sucesivo, cuando se indique que una barra corta o cose a una fisura inclinada, se supondrá que lo hace de esta manera en la que resulta efectiva desde el punto de vista resistente, y cuando no lo hace dentro de su ¾ parte central se dirá que no la cose o corta, independientemente de que la intersecte geométricamente.

- Valor de corte que solicita a la fisura: El valor del diagrama de corte correspondiente al punto superior de la fisura (indicado con un punto en la figura). Lo mismo vale para el caso de la verificación: en este caso el corte resistente de la fisura se representa en el mismo punto. El CIRSOC 201-2005 hace alguna salvedades cuando se trata de cargas indirectas o concentradas cerca de los apoyos (ver la Introducción a estos ejemplos)

En la Figura anterior se representan dos fisuras de corte:

- La fisura 1 es la primera fisura de corte, es decir, la que nace en el filo de la columna. En este caso, la resistencia de la fisura 1 está dada por los estribos y las barras dobladas, ya que ambos son cortados por la fisura. El corte solicitante se obtiene del diagrama de V_u, en la vertical del punto “A”, el cual se ubica a una distancia “d” del filo de la columna.

- La fisura 2 es una fisura genérica interior a la pieza. En este caso representa a la primera fisura no cosida por una barra doblada y por lo tanto en su resistencia sólo colaboran estribos. El corte que solicita a esta fisura es el correspondiente al punto “B” en el diagrama de “V_u”.

Si el extremo inferior de la barra doblada se encuentra a una distancia genérica “d_{45}” del filo de la columna, el punto superior de la última fisura cosida por esa barra se encuentra a una distancia [d_{45} + 0,75 · (d – d')] de ese filo, con el valor de corte correspondiente. En la expresión anterior d' es la distancia desde el borde superior del hormigón al eje del tramo superior horizontal de la barra doblada.

Considerando piezas con barras dobladas y el caso normal de piezas en las que el corte aumenta hacia los apoyos (lo contrario requeriría la existencia de cargas hacia arriba), es evidente que desde el punto de vista de la resistencia al corte resulta favorable que las barras dobladas cubran la mayor zona posible de la pieza, o bien expresándolo en términos de solicitaciones, que la ubicación del punto “B” corresponda al menor valor de corte posible. De esta manera se aprovecha al máximo la existencia de la posición doblada. Sin embargo, este principio tiene el límite obvio de mantener la presencia de la barra doblada en la primera fisura de corte. Para cumplir esta premisa, el valor mínimo teórico de d_{45} vale:

d_{45} = d + 0,75 · (d – d')

En el caso de existir momentos negativos de apoyo el doblar barras muy cerca de los mismos conflictúa con la necesidad de cubrir el diagrama de momentos flectores.

#### Ejemplo 3.I

**Enunciado:** Calcular el estribado uniforme necesario para la viga de la figura, considerando:

a) Que no existen barras dobladas.  
b) Que existen las barras dobladas a 45° indicadas en la figura.

**Materiales:**

- Hormigón: H–20 (f'_c = 20 MPa)
- Acero: ADN 420 (f_y = f_{yt} = 420 MPa)

**Sección transversal:**

- b_w = 0,20 m; h = 0,60 m; d' = 0,025 m

![](figuras/fig-p053-1.jpg)

*Descripción de la figura:* media viga, simétrica respecto del eje, con carga uniforme w_u = 72 kN/m. Luz libre (6,00 m / 2); columna (COL) de 0,20 m; sección de 0,20 m × 0,60 m. Armadura inferior: 2 d_b 20. Dos posiciones de barras dobladas de 2 d_b 16 cada una, cuyo extremo inferior está a 0,80 m y a 1,15 m del filo de la columna.

**Resolución:**

**I) Cálculos intermedios**

d = 0,60 m – 0,025 m = 0,575 m (57,5 cm)  
[f'_c]^½ = [20]^½ MPa = 4,472 MPa (< 8,3 MPa artículo 11.1.2)  
[f'_c]^½ · b_w · d = 4472 kN/m^2 · 0,20 m · 0,575 m = 514,3 kN

**II) Cálculo de estribos**

**II.1) Caso a): sin armadura doblada**

**II.1.1) Cálculo de solicitaciones**

Se considera el corte solicitante a una distancia “d” del filo del apoyo. En este caso no es necesario considerar otra fisura de corte más alejada debido a que el estribado es uniforme y por lo tanto existe una única sección crítica. La solicitación resulta entonces:

V_u = w_u · ((L_n / 2) – d) = 72 kN/m · (3 m – 0,575 m) = 174,6 kN

∴ V_n = V_u / φ = 174,6 kN / 0,75 = 232,8 kN

**II.1.2) Verificación de las dimensiones de la sección**

Como se utilizará la expresión simplificada para el cálculo de “V_c” se tiene que verificar:

V_n = 232,8 kN ≤ 5/6 · [f'_c]^½ · b_w · d = 5 · 514,3 kN / 6 = 428,5 kN (Verifica)

**II.1.3) Cálculo del estribado necesario**

La expresión general de la resistencia nominal es: V_n = V_c + V_s

Utilizando la expresión simplificada para la colaboración del hormigón resulta:

V_c = 1/6 · [f'_c]^½ · b_w · d = 514,3 kN / 6 = 85,8 kN

(El lector puede comprobar fácilmente que si se hubiera utilizado la expresión afinada, el valor de “V_c” hubiera sido igual a 81,5 kN, es decir, una diferencia poco significativa)

Queda por resistir con armadura: V_s = V_n – V_c = 232,8 kN – 85,8 kN = 147 kN

El CIRSOC 201-2005, artículo 11.5.7.9, pide que el valor anterior sea menor que  
2/3 · [f'_c]^½ · b_w · d = 2/3 · 514,3 kN = 342,9 kN lo cual ya fue verificado en II.1.2.

Dado que no se utilizarán barras dobladas el estribado se obtiene como:

$$ \frac{A_v}{s} = \frac{V_s}{d \cdot f_{yt}} = \frac{147 \text{ kN}}{0{,}575 \text{ m} \cdot 420 \text{ MPa}} \cdot 1000 \, \frac{\text{MN}}{\text{kN}} \frac{\text{mm}^2}{\text{m}^2} = 609 \, \frac{\text{mm}^2}{\text{m}} \quad \left( 6{,}09 \, \frac{\text{cm}^2}{\text{m}} \right) $$

La armadura a disponer debe ser superior a la mínima. Para H–20 (f'_c = 20 MPa) resulta:

(A_v/s)_{mín} = b_w / 1,26 [mm] = 200 mm / 1,26 = 159 mm^2/m < 609 mm^2/m

Dado que V_s / ([f'_c]^½ · b_w · d) = 0,29 < 1/3 la separación máxima es:

s_{máx} = mín (d/2; 0,4 m) = 0,29 m

Por lo tanto se pueden disponer estribos de 2 ramas d_b 8 c/ 0,17 m (2 · 50,3 mm^2 / 0,17 m = 592 mm^2/m) ó d_b 10 c/ 0,26 m (2 · 78,5 mm^2 / 0,26 m = 604 mm^2/m).  
Diámetros mayores conducen a separaciones mayores que la máxima.

**II.2) Caso b): con armadura doblada**

**II.2.1) Cálculo de solicitaciones**

En este caso, para identificar las secciones críticas y poder calcular las solicitaciones en ellas es necesario considerar la posición de las barras dobladas. De la geometría del problema se obtienen las siguientes conclusiones:

![](figuras/fig-p054-2.jpg)

*Descripción de la figura:* extremo de la viga con las dos posiciones dobladas, que llegan abajo a 0,80 m y 1,15 m del filo de la columna, y cuatro fisuras a 45° numeradas de 1 a 4. Distancias del filo de la columna al extremo superior de las fisuras: 0,74 m (fisura 2), 1,21 m (fisura 3) y 1,56 m (fisura 4). La fisura 1 nace en el filo de la columna.

- La primera fisura de corte (fisura 1 en la figura), corta solamente una posición doblada, situación que se mantiene para todas las fisuras entre 1 y 2, en cuyo equilibrio solamente intervendrá esa posición compuesta por 2 d_b 16.
- Las fisuras comprendidas entre 2 y 3 cortan a las dos posiciones dobladas.
- Las fisuras entre 3 y 4 cortan una posición.
- Las fisuras a la derecha de 4 no tienen barras dobladas que aporten resistencia al corte.

De lo anterior se desprende que es necesario dimensionar el estribado uniforme considerando el equilibrio de las fisuras 1 y 4, debido a las siguientes razones:

- La fisura 1 es la que tiene mayor V_u, con solamente una posición doblada.
- Todas las fisuras comprendidas entre 1 y 4 tienen menor V_u que la 1 y en todos los casos son cortadas por una o dos posiciones dobladas, por lo que conducirían a un estribado menor que la 1.
- La fisura 4 tiene menor V_u que la 1, pero al no tener barras dobladas que la corten, podría conducir a un estribado mayor que la fisura 1.

Se tendrán entonces las siguientes solicitaciones:

**Fisura 1:** Según se calculó en II.1.1): V_u = 174,6 kN  
**Fisura 4:** V_u = w_u · ((L_n / 2) – 1,56 m) = 72 kN/m · (3 m – 1,56 m) = 103,7 kN

**II.2.2) Verificación de las dimensiones de la sección**

Ya realizada en II.1.2.

**II.2.3) Cálculo del estribado necesario**

**Fisura 1:**

V_n = V_u / φ = 174,6 kN / 0,75 = 232,8 kN

En II.1.3) se obtuvo: V_c = 85,8 kN

V_{s 45°} = A_{s 45°} · f_y · sen α  
V_{s 45°} = 2 · 201 mm^2 · 420 MPa · sen (45°) · 1 kN m^2 / (1000 MN mm^2) = 119,4 kN

El valor anterior está limitado a: 1/4 · [f'_c]^½ · b_w · d = 1/4 · 514,3 kN = 128,6 kN (Verifica)

Los estribos deberán aportar entonces:

V_{s est} = V_n – V_c – V_{s 45°} = 232,8 kN – 85,8 kN – 119,4 kN = 27,6 kN

Se adoptará el estribado luego de analizar la fisura 4, ya que, dado que el mismo será uniforme, su valor deberá ser igual al mayor entre los correspondientes a cada una de las fisuras.

**Fisura 4:**

V_u = 72 kN/m · (3 m – 1,56 m) = 103,7 kN ∴ V_n = V_u / φ = 103,7 kN / 0,75 = 138,2 kN

V_{s 45°} = 0

V_s = V_{s est} = V_n – V_c = 138,2 kN – 85,8 kN = 52,4 kN

Considerando lo determinado para las fisuras 1 y 4, se dimensiona el estribado uniforme para V_{s est} = 52,4 kN

$$ \frac{A_v}{s} = \frac{V_{s\,est}}{d \cdot f_{yt}} = \frac{52{,}4 \text{ kN}}{0{,}575 \text{ m} \cdot 420 \text{ MPa}} \cdot 1000 \, \frac{\text{MN}}{\text{kN}} \frac{\text{mm}^2}{\text{m}^2} = 217 \, \frac{\text{mm}^2}{\text{m}} \quad \left( 2{,}17 \, \frac{\text{cm}^2}{\text{m}} \right) $$

Por otra parte (A_v / s)_{mín} = 159 mm^2/m ≤ 217 mm^2/m

Al resultar un valor de “V_s” menor que el calculado en el Caso a) vale la separación máxima calculada para dicho caso:

s_{máx} = mín (d/2; 0,40 m) = 0,29 m

Por lo tanto se pueden disponer estribos de 2 ramas d_b 6 c/ 0,25 m, que aportan 226 mm^2/m (2,26 cm^2/m).

#### Ejemplo 3.II

**Enunciado:**

- Calcular y dibujar el diagrama de “φ · V_n” (Corte Resistente) de la viga de la figura.
- Calcular la máxima carga uniformemente distribuida “w_u” que se puede aplicar a la pieza.
- Considerando un estado de carga consistente en dos cargas “P_u” aplicadas en los tercios de la luz libre entre caras internas de columnas, calcular – utilizando los resultados obtenidos en el primer punto – el valor “P_u” máximo que se puede aplicar a la viga.

**Materiales:**

- Hormigón: H–30 (f'_c = 30 MPa)
- Acero: ADN 420 (f_y = f_{yt} = 420 MPa)

**Sección transversal:**

- b_w = 0,20 m; h = 0,70 m; d' = 0,025 m

![](figuras/fig-p056-2.jpg)

*Descripción de la figura:* media viga, simétrica respecto del eje. Luz libre (8,00 m / 2); columna (COL) de 0,20 m; sección de 0,20 m × 0,70 m. Estribos d_b 6 c/ 0,15 m en los primeros 2,05 m desde el filo de la columna y d_b 6 c/ 0,25 m en los 1,95 m restantes. Una posición doblada de 2 d_b 12, cuyo extremo inferior está a 0,90 m del filo de la columna.

La pieza se encuentra comprimida por un axial N_D = 311 kN; N_L = 250 kN, independiente de las acciones “w_u” o “P_u” actuantes sobre la viga.

**Consideración del esfuerzo axial de compresión**

Dado que los esfuerzos axiales de compresión ejercen un efecto favorable sobre la resistencia al corte y considerando que estos esfuerzos son independientes de las acciones que originan el corte, sólo resulta válido considerar la parte permanente de dicho esfuerzo axial. Por otra parte, el CIRSOC 201-2005 artículo 9.2.1 (ver también C9.2) indica que en estos casos de efectos favorables debidos a cargas permanentes debe considerarse como valor de combinación:

N_u = 0,9 · N_D = 0,9 · 311 kN = 280 kN

**Resolución:**

**a) Cálculos intermedios**

d = 0,70 m – 0,025 m = 0,675 m (67,5 cm)  
[f'_c]^½ = [30]^½ MPa = 5,477 MPa (< 8,3 MPa artículo 11.1.2)  
[f'_c]^½ · b_w · d = 5477 kN/m^2 · 0,20 m · 0,675 m = 739,43 kN

**b) Cálculo de “V_c”**

Se utilizan las expresiones normales con la corrección por el efecto favorable del esfuerzo axial. Al no conocerse “V_u” y “M_u” no existe la opción de utilizar expresiones más afinadas.

V_c = 1/6 · [f'_c]^½ · b_w · d · [1 + N_u / (14 · A_g)] = 1/6 · 739,43 kN · 1,14 = 141 kN = V_c

ya que N_u / A_g = 280 kN / ((1000 kN/MN) · 0,20 m · 0,70 m) = 2 MPa  
∴ [1 + N_u / (14 · A_g)] = 1+ 2 MPa / 14 MPa = 1,14

El valor de “V_c” se considera constante en toda la pieza.

c) Determinación del diagrama de “φ · V_n”

Los valores resistentes nominales “V_n” de cada sección de la pieza dependen de su geometría, cantidad y distribución de armadura para corte, y características de los materiales. Esto significa que en aquellos tramos donde estos parámetros se mantengan constantes, el valor de “V_n” también lo hará. Resulta útil entonces identificar las zonas en las que las secciones y armaduras cambian dando lugar a “secciones críticas” en las que varía la resistencia nominal.

Las fisuras que caracterizan el problema son (ver siguiente figura):

- Fisura 1: Se origina en el filo de la columna y finaliza a “d” de dicho filo. Es cosida por la armadura a 45°, ya que verifica (ver Ejemplo 3.I):

0,90 – 0,75 · (0,675 m – 0,025 m) = 0,41 m < d = 0,675 m

- Fisura 2: Es la primera fisura no cosida efectivamente por la barra doblada. Se encuentra a una distancia del filo de la columna igual a (ver Ejemplo 3.I):

0,90 + 0,75 · (0,675 m – 0,025 m) = 1,39 m

- Fisura 3: Es la última fisura que corta solamente al estribado del primer sector (tiene la misma resistencia que la fisura 2).

- Fisura 4: Es la primera fisura que corta solamente al estribado del segundo sector.

Las fisuras comprendidas entre 3 y 4 cortan un estribado variable, debido a que el cambio de estribado se realiza en una sección normal al eje de la pieza, pero las fisuras de corte tienen una inclinación de 45°. Para esta zona se considerará una variación lineal entre el “V_n” correspondiente a la fisura 3 y el de la fisura 4.

![](figuras/fig-p058-1.jpg)

*Descripción de la figura:* media viga con cuatro fisuras a 45°. Distancias del filo de la columna al extremo superior de cada fisura: 0,68 m (1), 1,39 m (2), 2,05 m (3) y 2,73 m (4). La barra doblada llega abajo a 0,90 m. Estribos d_b 6 c/ 0,15 m en 2,05 m y d_b 6 c/ 0,25 m en 1,95 m.

| Zona | A_s estribos | A_s 45° |
|---|---|---|
| 1 – 2 | d_b 6 c/ 0,15 m | 2 d_b 12 |
| 2 – 3 | d_b 6 c/ 0,15 m | -- |
| 3 – 4 | variable | -- |
| 4 – eje | d_b 6 c/ 0,25 m | -- |

**Fisura 1:**

$$ V_{s\,est} = \frac{A_v}{s} \cdot d \cdot f_{yt} = 2 \cdot \frac{28{,}3 \text{ mm}^2}{0{,}15 \text{ m}} \cdot 0{,}675 \text{ m} \cdot 420 \text{ MPa} \cdot \frac{1}{1000} \frac{\text{kN}}{\text{MN}} \frac{\text{m}^2}{\text{mm}^2} = 106{,}9 \text{ kN} $$

V_{s 45°} = A_{v 45°} · f_y · 0,707  
V_{s 45°} = 2 · 113 mm^2 · 420 MPa · 0,707 · 1 kN m^2 / (1000 MN mm^2) = 67,2 kN

Se debe verificar que:

V_{s 45°} ≤ 1/4 · [f'_c]^½ · b_w · d = 1/4 · 739,4 kN = 185 kN (Verifica)  
V_{s total} ≤ 2/3 · [f'_c]^½ · b_w · d = 2/3 · 739,4 kN = 493 kN (Verifica)

Obteniéndose finalmente:

V_{n fisura 1} = 141 kN + 106,9 kN + 67,2 kN = 315 kN ⇒ φ · V_n = 236 kN

**Fisuras 2 y 3:**

V_{s est} = 106,9 kN  
V_{s 45°} = 0 kN

V_{n fisura 2} = 141 kN + 107 kN = 248 kN ⇒ φ · V_n = 186 kN

**Fisura 4:**

$$ V_{s\,est} = \frac{A_v}{s} \cdot d \cdot f_{yt} = 2 \cdot \frac{28{,}3 \text{ mm}^2}{0{,}25 \text{ m}} \cdot 0{,}675 \text{ m} \cdot 420 \text{ MPa} \cdot \frac{1}{1000} \frac{\text{kN}}{\text{MN}} \frac{\text{m}^2}{\text{mm}^2} = 64 \text{ kN} $$

que obviamente cumple la condición que lo limita dado que es menor que los valores correspondientes a la primera fisura.

V_{n fisura 4} = 141 kN + 64 kN = 205 kN ⇒ φ · V_n = 154 kN

Finalmente el diagrama de “φ · V_n” adopta el aspecto que muestra la figura:

![](figuras/fig-p059-2.jpg)

*Descripción de la figura:* diagrama de corte resistente φ · V_n en media viga, sobre el esquema de las cuatro fisuras. Vale 236 kN desde el filo de la columna hasta la vertical de la fisura 2, donde baja de golpe a 186 kN; se mantiene hasta la vertical de la fisura 3, baja linealmente hasta 154 kN en la de la fisura 4 y sigue constante hasta el eje. Estribos d_b 6 c/ 0,15 m en 2,05 m y d_b 6 c/ 0,25 m en 1,95 m.

**d) Máxima carga uniforme “w_u” que puede aplicarse a la pieza**

Considerando que se trata de una carga uniformemente distribuida y que los apoyos tienen la misma rigidez, se tendrá que:

- El diagrama de corte será lineal pasando por cero en el centro de la viga
- El valor de “φ · V_n” en cada fisura dará lugar a un diagrama diferente de “w_u”
- El diagrama que conduzca al menor valor de “w_u” será el que defina la resistencia de la viga

En función de lo anterior se tiene que:

Fisura 1: 236 kN ≥ w_u · (4,0 m – 0,68 m) ∴ w_u ≤ 71,1 kN/m

Fisura 2: 186 kN ≥ w_u · (4,0 m – 1,39 m) ∴ w_u ≤ 71,2 kN/m

Fisura 4: 154 kN ≥ w_u · (4,0 m – 2,73 m) ∴ w_u ≤ 120,6 kN/m

Finalmente, para el tipo de carga especificado, la resistencia de la pieza está condicionada por la fisura 1 resultando: w_u = 71,1 kN/m

La solución puede verse de manera más elocuente en forma gráfica. En efecto, la solución al problema planteado se reduce a encontrar la recta de mayor pendiente posible (puesto que la pendiente del diagrama de corte es igual al valor de la carga distribuida) que pase por cero en el centro de la viga y que esté por debajo del diagrama de “φV_n” obtenido anteriormente. En el gráfico siguiente se muestran las diferentes rectas para cada una de las fisuras. Efectivamente se comprueba que, de todas las rectas que cumplen la condición anterior, las de menor pendiente – y por lo tanto la que condiciona a la pieza en su conjunto – es la correspondiente a la fisura 1. Por supuesto que la pendiente de esta recta vale 71,1 kN/m.

Como este ejemplo trata un caso de apoyo directo, y no hay cargas concentradas a una distancia menor “d” del apoyo, el punto de chequeo situado más cerca del apoyo es el “C”. En caso de tener que considerar el corte al filo del apoyo, sería necesario chequear también la recta punteada (punto D, al filo de la columna).

![](figuras/fig-p060-1.jpg)

*Descripción de la figura:* el mismo diagrama φ · V_n (236 kN, 186 kN y 154 kN) con las rectas de corte solicitante, que pasan por cero en el eje de la viga y por los puntos A (fisura 4), B (fisura 2), C (fisura 1) y D (filo de la columna, en línea de trazos).

**e) Valor máximo de cargas concentradas ubicadas a tercios de la luz**

En este caso, despreciando el peso propio, el diagrama de corte vale P_u en los tercios externos de la luz, y cero en el tercio central. De esa manera, resulta sencillo establecer tanto analítica como gráficamente que: P_u = 154 kN.

#### Ejemplo 3.III

**Enunciado:** Calcular el máximo valor de “w_u” que puede resistir la viga del Ejemplo 3.I y el estribado uniforme necesario para dicha carga.  
Analizar la armadura de corte utilizando barras de acero ADN 420 y mallas de acero soldada AM 500 N.

**Resolución:**

**a) Determinación del máximo valor de “w_u”**

En el Ejemplo 3.I se encontró que:

V_u = w_u · ((L_n / 2) – d) = w_u · (3 m – 0,575 m) = 2,425 · w_u = φ · V_n = 0,75 · V_n y que  
V_{n máx} = 5/6 · [f'_c]^½ · b_w · d = 5 · 514,3 kN / 6 = 428,58 kN

resultando  
w_u = φ · V_n / (L_n/2 – d) = 0,75 · 428,58 kN / 2,425 m = 132,55 kN/m

b.1) Cálculo del estribado necesario con barras de acero ADN 420 (f_{yt} = 420 MPa)

Dado que se ha calculado la carga de modo de alcanzar el máximo valor posible de “V_s” resulta:

V_s = 2/3 · [f'_c]^½ · b_w · d = 2 · 514,3 kN / 3 = 342,87 kN

de donde

$$ \frac{A_v}{s} = \frac{V_s}{d \cdot f_{yt}} = \frac{342{,}87 \text{ kN}}{0{,}575 \text{ m} \cdot 420 \text{ MPa}} \cdot 1000 \, \frac{\text{MN}}{\text{kN}} \frac{\text{mm}^2}{\text{m}^2} = 1420 \, \frac{\text{mm}^2}{\text{m}} \quad \left( 14{,}20 \, \frac{\text{cm}^2}{\text{m}} \right) $$

Como la armadura obtenida en el Ejemplo 3.I para una acción exterior mucho menor superaba la cuantía mínima se hace innecesaria aquí una verificación al respecto.

Dado que V_s / ([f'_c]^½ · b_w · d) = 0,67 > 1/3 la separación máxima que corresponde es:

s_{máx} = mín (d/4; 0,20 m) = 0,14 m

Se adopta un estribado de dos ramas d_b 10 c/ 0,11 m  
(2 · 78,5 mm^2 / 0,11 m = 1427 mm^2/m)

**b.2) Cálculo del estribado necesario con mallas de acero soldada AM 500 N**

(f_{yt} = 500 MPa)

V_s = 342,87 kN calculado en el punto b.1)

$$ \frac{A_v}{s} = \frac{V_s}{d \cdot f_{yt}} = \frac{342{,}87 \text{ kN}}{0{,}575 \text{ m} \cdot 500 \text{ MPa}} \cdot 1000 \, \frac{\text{MN}}{\text{kN}} \frac{\text{mm}^2}{\text{m}^2} = 1193 \, \frac{\text{mm}^2}{\text{m}} \quad \left( 11{,}93 \, \frac{\text{cm}^2}{\text{m}} \right) $$

Se omite aquí también, por lo motivos expuestos en el punto b.1), la verificación de la cuantía mínima.

Dado que V_s / ([f'_c]^½ · b_w · d) = 0,67 > 1/3 la separación máxima que corresponde es:

s_{máx} = mín (d/4; 0,20 m) = 0,14 m

Se adopta un estribado de dos ramas d_b 10 c/ 0,13 m  
(2 · 78,5 mm^2 / 0,13 m = 1208 mm^2/m)

A tal efecto se adopta una malla especial “T” cuyos alambres en el sentido longitudinal del panel tienen un diámetro de 6 mm separados cada 0,25 m, y en el sentido transversal del panel para absorber el esfuerzo de corte, alambres de 10 mm de diámetro separados cada 0,13 m (norma IRAM-IAS U 500-06, mallas especiales).

#### Ejemplo 3.IV

**Enunciado:** Calcular el valor de “w_u” por debajo del cual la siguiente viga requerirá sólo estribado mínimo. Calcular y adoptar dicho estribado.

**Materiales:**

- Hormigón: H–20 (f'_c = 20 MPa)
- Acero: ADN 420 (f_{yt} = 420 MPa)

**Sección transversal:**

- b_w = 0,35 m; h = 0,70 m; d' = 0,025 m

![](figuras/fig-p062-1.jpg)

*Descripción de la figura:* media viga, simétrica respecto del eje, con carga uniforme w_u = ? (es la incógnita). Luz libre (6,00 m / 2); columna (COL) de 0,20 m; sección de 0,35 m × 0,70 m.

**Resolución:**

**a) Cálculo y adopción del estribado mínimo**

Dado que f'_c = 20 MPa < 30 MPa el estribado mínimo debe verificar:

$$ \frac{A_v}{s} \geq 0{,}33 \cdot \frac{b_w}{f_{yt}} = \frac{350 \text{ mm}}{1{,}26 \text{ m/mm}} = 278 \, \frac{\text{mm}^2}{\text{m}^2} $$

*Nota de transcripción:* el original dice mm²/m² en el resultado; por el cálculo y el uso posterior corresponde mm²/m.

Puesto que se trata de un estribado correspondiente a una solicitación muy baja (luego puede verificarse la validez de esta afirmación) la separación máxima resulta:

s_{máx} = mín (d/2; 0,40 m) = 0,337 m

Suponiendo que se trata de una viga interior de un edificio se adopta un estribado de dos ramas d_b 6 c/ 0,20 m (2 · 28,3 mm^2 / 0,20 m = 283 mm^2/m)

**b) Cálculo del “w_u” máximo resistido por el estribado mínimo**

La expresión simplificada para la colaboración del hormigón resulta:

V_c = 1/6 · [f'_c]^½ · b_w · d = 1/6 · [20]^½ MPa · 0,35 m · 0,675 m · 1000 (kN/MN) = 176,09 kN

Para el estribado adoptado se tiene que:

$$ V_s = \frac{A_v}{s} \cdot d \cdot f_{yt} = 283 \, \frac{\text{mm}^2}{\text{m}} \cdot 0{,}675 \text{ m} \cdot 420 \text{ MPa} \cdot \frac{1}{1000} \frac{\text{kN}}{\text{MN}} \frac{\text{m}^2}{\text{mm}^2} = 80{,}23 \text{ kN} $$

El valor de “V_s” es muy inferior al límite máximo:

2/3 · [f'_c]^½ · b_w · d = 2/3 · [20]^½ MPa · 0,35 m · 0,675 m · 1000 (kN/MN) = 704,36 kN

por lo que vale: V_n = V_c + V_s = 176,09 kN + 80,23 kN = 256,32 kN

operando se llega a que:

w_u = φ · V_n/(L_n / 2 – d) = 0,75 · 256,32 kN / (6 m / 2 – 0,675 m) = 82,68 kN/m

Por lo que cualquier carga menor a ésta requerirá un estribado menor que el mínimo.
