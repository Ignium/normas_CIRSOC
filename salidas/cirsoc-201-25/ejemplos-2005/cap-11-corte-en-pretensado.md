# 11. Corte en elementos pretensados

> **Atención: edición 2005.** Estos ejemplos aplican el CIRSOC 201-**2005** (basado en ACI 318-02), reemplazado por el CIRSOC 201-25. Los números de artículo citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplos de Aplicación del CIRSOC 201-2005 (agosto 2005), páginas 181–190.*

**Expresiones generales para el dimensionamiento y verificación de piezas pretensadas**

### 11.1. Generalidades

Las piezas sometidas a esfuerzos de corte deben verificar la condición resistente dada por:

V_u ≤ φ · V_n con (CIRSOC 201-2005, artículos 9.1.1 y 11.1.1)

V_u = Resistencia requerida calculada para cargas mayoradas  
V_n = Resistencia nominal de la sección  
φ = Coeficiente de reducción de resistencia en función del tipo de rotura:

φ = 0,75 (CIRSOC 201-2005, artículo 9.3.2.3)

### 11.2. Expresión general de cálculo y verificación

La expresión genérica de resistencia nominal que da el CIRSOC 201-2005 es del tipo aditivo, es decir, que se obtiene como suma de las colaboraciones del hormigón y el acero:

V_u ≤ φ · V_n = φ · [ V_c + V_s] = 0,75 · [ V_c + V_s]  
donde:  
V_c = Resistencia al corte aportada por el hormigón  
V_s = Contribución de las armaduras (estribos y barras dobladas)  
φ = Coeficiente de reducción de resistencia = 0,75

“V_u” es el esfuerzo de corte solicitante calculado para las cargas mayoradas, determinado a una distancia no menor que “h/2” del filo del apoyo (CIRSOC 201-2005, artículo 11.1.3.2), siempre que se cumplan las siguientes condiciones:

a) Que el apoyo sea directo, es decir, que la reacción de apoyo introduzca compresiones en la cara (generalmente inferior) del elemento.  
b) Que las cargas se apliquen superiormente (no “colgadas”).  
c) Que no existan fuerzas concentradas significativas a una distancia del filo del apoyo menor que “h/2”.

**En caso de que no se cumpla alguna de las condiciones enunciadas, se debe dimensionar con el corte correspondiente al filo del apoyo.**

### 11.3. Determinación de V_c

El CIRSOC 201-2005, artículos 11.4.2 y 11.4.3, brinda dos tipos de expresiones para evaluar “V_c”, simplificada y general. En estos ejemplos se utilizará solamente la expresión simplificada.

Como en elementos no pretensados, se limita: $\sqrt{f'_c} \leq 8{,}3 \text{ MPa}$ (CIRSOC 201-2005, artículo 11.1.2)

La siguiente expresión simplificada puede utilizarse siempre que la fuerza efectiva de pretensado sea mayor o igual que el 40% de la resistencia a tracción de la armadura de flexión (CIRSOC 201-2005, art. 11.4.2 (Exp 11-9)).

$$ V_c = (f'_c{}^{1/2} / 20 + 5 \cdot V_u \cdot d_p / M_u) \cdot b_w \cdot d \quad \begin{cases} \geq f'_c{}^{1/2} \cdot b_w \cdot d / 6 \\ \leq 0{,}40 \cdot f'_c{}^{1/2} \cdot b_w \cdot d \; \text{ ó el valor dado en los artículos 11.4.4 u 11.4.5 del Reglamento} \end{cases} $$

en la expresión anterior se debe considerar: V_u · d_p / M_u ≤ 1,0

donde: M_u = Momento mayorado simultáneo con V_u en la sección analizada  
d_p = Distancia desde la fibra más comprimida por el momento exterior hasta el baricentro de la armadura de pretensado

El valor anterior de “V_c” presenta asimismo un valor tope cuando en un elemento pretensado la sección ubicada a una distancia “h/2” de la cara del apoyo se encuentra más cerca del extremo del elemento que la longitud de transferencia del acero de pretensado (se trata de elementos pretensados por adherencia). En estos casos se debe considerar una reducción en la fuerza de pretensado para la determinación del valor “V_{cw}” que se utiliza como tope de “V_c” y cuyo cálculo se verá a continuación. (CIRSOC 201-2005, artículo 11.4.4)

Cuando el pretensado es por adherencia, se define la longitud de transferencia como la longitud existente entre el extremo del elemento, donde la tensión en el cable es igual a cero, hasta el punto del cable donde el pretensado es totalmente efectivo. Se debe suponer que la fuerza de pretensado varía linealmente desde cero en el extremo del acero de pretensado hasta un valor máximo que se ubica a una distancia, a partir del extremo del acero de pretensado, igual a la longitud de transferencia que se supone de 50 diámetros para los cordones y de 100 diámetros para los alambres individuales. (CIRSOC 201-2005, artículo 11.4.4)

V_{cw} = 0,30 · (f'_c^{1/2} + f_{pc}) · b_w · d_p + V_p (CIRSOC 201-2005, art. 11.4.3.2 (Exp 11-12))

donde:  
f_{pc} = Tensión de compresión en el hormigón a nivel del centro de gravedad de la sección que resiste las cargas exteriores luego de ocurridas las pérdidas o bien a nivel de la unión entre el alma y el ala en aquellas secciones en que el centro de gravedad cae dentro de las alas

V_p = Componente vertical de la fuerza efectiva de pretensado (sólo en aquellos casos en que el cable es poligonal o de trazado curvo)  
d_p = Distancia desde la fibra más comprimida por el momento exterior hasta el baricentro de la armadura de pretensado pero no debe ser menor que 0,80 · h (CIRSOC 201-2005, artículo 11.4.3.2)

### 11.4. Determinación de V_s

La evaluación de “V_s” se hace directamente a partir del equilibrio de una fisura supuesta a 45º. Aún cuando, debido a las situaciones particulares ya descriptas, se deba dimensionar con el valor del corte en el filo del apoyo, el equilibrio de la fisura a 45° puede ser planteado de igual manera ya que la rotura en cualquier caso se producirá a partir de una fisura inclinada.

El criterio de colaboración es simple: las armaduras que contribuyen al equilibrio son todas aquellas que cosen a la fisura en estudio, con la salvedad de que en las barras dobladas solamente se consideran efectivos las 3/4 partes centrales del tramo inclinado (CIRSOC 201-2005, artículo 11.5.7.7), más adelante se verá en detalle.

Finalmente “V_s” puede escribirse como:

**V_s = V_{s(estribos verticales)} + V_{s(armadura inclinada)}**

#### 11.4.1. V_s para estribos verticales

$$ V_s = \frac{A_v \cdot d \cdot f_{yt}}{s} \qquad \text{(CIRSOC 201-2005, artículo 11.5.7.2)} $$

donde:  
d = Altura útil de la sección pero no menor que 0,80 · h  
s = Separación entre planos de estribado medida sobre el eje de la pieza  
f_{yt} = Tensión de fluencia especificada para el acero de los estribos  
A_v = Área de acero contenida en un plano de estribado = n · A_{1v}  
n = Número de ramas  
A_{1v} = Área de una de las ramas de estribo contenida en el plano de estribado

Si una misma fisura cortara estribos de diferentes diámetros y/o con diferentes separaciones, sencillamente se reemplaza el cociente “A_v / s” por la sección total de armadura vertical que corta a la fisura en una longitud “d”.

#### 11.4.2. V_s para barras dobladas y/o cables curvos

Respecto a las barras dobladas vale lo visto en los ejemplos resueltos para hormigón no pretensado. Aquí no volveremos sobre el tema porque en elementos pretensados no es común el uso de barras dobladas.

Las armaduras de pretensado raramente pueden considerarse como parte de la armadura de alma dado que el reglamento no admite la colaboración de armaduras con una inclinación menor que 30º respecto a la horizontal.

#### 11.4.3. Limitación de V_s total

Tal como en elementos no pretensados, el CIRSOC 201-2005 no especifica una verificación directa de la fisuración del alma por efecto del corte ni de la resistencia de las bielas comprimidas, pero sí existe una verificación indirecta a través de la limitación al aporte de la armadura total al “V_n” de la fisura. Debe cumplirse:

$$ V_s \leq \frac{2}{3} \cdot \sqrt{f'_c} \cdot b_w \cdot d \qquad \text{(CIRSOC 201-2005, artículo 11.5.7.9)} $$

#### 11.4.4. Estribado mínimo

Para elementos pretensados con una fuerza de pretensado efectiva mayor o igual que el 40% de la resistencia a la tracción de la armadura de flexión el CIRSOC 201-2005, artículos 11.5.6.3 y 11.5.6.4, establece un área mínima de estribos dada por el menor valor entre (A) y (B):

$$ \frac{A_v}{s} \geq \frac{1}{16} \cdot \sqrt{f'_c} \cdot \frac{b_w}{f_{yt}} \geq 0{,}33 \cdot \frac{b_w}{f_{yt}} \qquad \text{(A)} $$

lo que equivale a decir que, a los efectos prácticos:

$$ \text{Si } f'_c < 30 \text{ MPa} \qquad \frac{A_v}{s} \geq 0{,}33 \cdot \frac{b_w}{f_{yt}} $$

$$ \text{Si } f'_c \geq 30 \text{ MPa} \qquad \frac{A_v}{s} \geq \frac{1}{16} \cdot \sqrt{f'_c} \cdot \frac{b_w}{f_{yt}} $$

$$ \frac{A_v}{s} = \frac{A_{ps} \cdot f_{pu}}{80 \cdot f_{yt} \cdot d} \cdot \sqrt{\frac{d}{b_w}} \qquad \text{(B)} $$

En la expresión (B), “d” es la altura útil de la sección pero no menor que 0,80 · h

Las áreas anteriores, por unidad de longitud, son válidas sólo si no existen o son despreciables los efectos de torsión.

#### 11.4.5. Separación máxima de armaduras de alma

Respecto a la presencia y separación de las armaduras de alma el CIRSOC 201-2005, artículos 11.5.5.1 a 11.5.5.3, indica que:

##### 11.4.5.1. Cualquier línea con las siguientes características:

1) Un extremo sobre la armadura principal de tracción  
2) El otro extremo a “d/2” de la fibra de hormigón más comprimida  
3) Pendiente 45º  
4) El extremo inferior es el más próximo a la reacción que define el corte de proyecto

![](figuras/fig-p185-1.jpg)

*Descripción de la figura:* extremo de una viga apoyada, con la armadura principal de tracción abajo y la reacción en el apoyo. Una línea a 45° sube desde la armadura hasta la mitad de la altura útil (d/2). Texto de la figura: «Cualquier línea como ésta debe estar cortada al menos por una armadura de alma».

**Debe ser cortada por, al menos, una línea de armadura de alma.**

##### 11.4.5.2. Separación máxima para estribos normales al eje del elemento

$$ \text{Si: } V_s \leq \frac{1}{3} \cdot \sqrt{f'_c} \cdot b_w \cdot d \qquad s \leq \begin{cases} (3/4) \cdot h \\ 400 \text{ mm} \end{cases} $$

$$ \text{Si: } V_s > \frac{1}{3} \cdot \sqrt{f'_c} \cdot b_w \cdot d \qquad s \leq \begin{cases} (3/8) \cdot h \\ 200 \text{ mm} \end{cases} $$

#### 11.4.6. Elementos sin armadura de alma

Si bien en nuestro medio no es común aceptar vigas sin armaduras de alma (aunque sí losas y zapatas sin armaduras de alma), el CIRSOC 201-2005, artículo 11.5.6.1, indica que si se cumplen algunos requisitos es admisible no colocar armadura de alma. Estos requisitos son:

V_u ≤ φ · V_c / 2

Vigas cuya altura total verifique que: h ≤ máximo (250 mm; 2,5 · h_f; 0,5 · b_w)

donde “h_f” es la altura del ala en vigas tipo “L” ó “T”.

Se transcribe a continuación el comentario C11.5.6.1 del CIRSOC 201-2005: “Aún cuando el esfuerzo de corte mayorado total V_u, sea menor que la mitad (1/2) de la resistencia al corte proporcionada por el hormigón φ · V_c, se recomienda la colocación de alguna armadura en el alma, sobre todo en la totalidad de las almas delgadas de elementos postesados de hormigón .......”.

## Corte en elementos pretensados – ejemplo

#### Ejemplo 11.I

**Enunciado:** Determinar las armaduras de corte para el siguiente elemento prefabricado que será utilizado como parte de una cubierta para una nave industrial. El elemento será pretesado en banco y los elementos tensores serán rectos.

![](figuras/fig-p187-1.jpg)

*Descripción de la figura:* sección doble T (placa con dos nervios), igual a la del Ejemplo 10.I. Ancho total 3,00 m; altura total 0,60 m; espesor de la placa 0,05 m; ancho de cada nervio 0,15 m arriba y 0,10 m abajo. Se indica el centro de gravedad (CG).

**Materiales:**

- Hormigón: H–35 (f'_c = 35 MPa)

E_c = 4700 · f'_c^{1/2} = 27806 MPa  
f'_{ci} = 24,5 MPa (en el momento del tesado)  
E_{ci} = 4700 · f'_{ci}^{1/2} = 23264 MPa  
γ_{H°} = 25 kN/m^3

- Acero:

Armaduras pasivas: ADN 420 (f_y = f_{yt} = 420 MPa) Armaduras activas: C–1900 Grado 270  
d_{nominal} = 12,7 mm  
Tipo: cordón baja relajación  
f_{pu} = 1864 MPa  
f_{py} = 1682 MPa  
E_{ps} = 195000 MPa  
Elementos tensores rectos

Sección transversal: A_g = sección bruta = 0,288 m^2  
Perímetro = 8,202 m  
I_g = momento de inercia = 0,00914 m^4  
y_{inf} = dist. CG a borde inferior = 0,44 m  
y_{sup} = dist. CG a borde sup. = 0,16 m  
W_{inf} = mód. resist. borde inf. = 0,0208 m^3  
W_{sup} = mód. resist. borde sup. = 0,0571 m^3

Esquema y luz de cálculo: Esquema: Viga simplemente apoyada  
Luz entre ejes de apoyos: 15,00 m

Cargas exteriores: t_{D1} = permanentes en el momento del tesado = 0,00 kN/m  
t_{D2} = permanentes luego del tesado = 3,00 kN/m  
t_{L1} = parte de sobrecarga casi-permanente = 0,00 kN/m  
t_{L2} = resto de sobrecarga = 6,00 kN/m

P_e = Fuerza de tesado efectiva (luego de pérdidas) = 1032,9 kN  
e = Excentricidad media de los elementos tensores = 0,25 m

Acero de pretensado (cordones d_b = 12,7 mm): 8 · 98,7 mm^2 = 790 mm^2  
Acero pasivo: 2 d_b12 por nervio

Utilizar estribado uniforme

**Resolución:**

**a) Esfuerzos de corte y momentos flectores concomitantes**

t_{Do} = peso propio de la sección de hormigón = 25 kN/m^3 · 0,288 m^2 = 7,20 kN/m

Carga actuante en el momento del tesado = t_{Do} + t_{D1} = 7,20 kN/m  
Carga semi-permanente = t_{Do} + t_{D1} + t_{D2} + t_{L1} = (7,20 + 3,00) kN/m = 10,20 kN/m  
Carga total máxima = t_{Do} + t_{D1} + t_{D2} + t_{L1} + t_{L2} = (7,20 + 3,00 + 6,00) kN/m = 16,20 kN/m

Carga mayorada: w_u = 1,2 · 10,20 kN/m + 1,6 · 6,00 kN/m = 21,84 kN/m

Llamando “x” a la distancia de una sección al eje del apoyo izquierdo se tiene:

Esfuerzos de corte: V_u (x) = w_u · (L / 2 – x)  
Momentos flectores: M_u (x) = w_u · x · (L – x) / 2

**b) Resistencia aportada por el hormigón**

Expresión (1): V_c = (f'_c^{1/2} / 20 + 5 · V_u · d_p / M_u) · b_w · d con V_u · d_p / M_u ≤ 1  
Expresión (2): f'_c^{1/2} · b_w · d / 6  
Expresión (3): 0,40 · f'_c^{1/2} · b_w · d  
Expresión (4): V_{cw} = 0,30 · (f'_c^{1/2} + f_{pc}) · b_w · d_p + V_p

- En las expresiones (1), (2) y (3), “d” es la distancia desde la fibra extrema comprimida hasta el baricentro de la armadura longitudinal traccionada tesa y no tesa, pero siempre deberá ser mayor o igual que 0,8 · h
- En la expresión (4), “d_p” será el mayor valor entre la distancia desde la fibra comprimida extrema hasta el baricentro de la armadura pretensada y 0,8 · h = 0,48 m
- Se adopta un ancho medio: b_w = 2 · 0,125 m = 0,25 m
- Al tener un cable recto se tiene: V_p = 0
- f_{pc} = Fuerza de pretensado luego de pérdidas / Sección de hormigón
- Se toma siempre (1) ≤ mínimo [(3); (4)]
- Se puede tomar (1) ≥ (2)
- Long. de transferencia = 50 diámetros del cordón = 50 · 12,7 mm = 635 mm (0,635 m)
- En la longitud de transferencia se adopta una variación lineal de f_{pc}

**c) Cálculo del estribado**

V_n = V_u / φ = V_u / 0,75 = V_c + V_s ⇒ V_s = V_n – V_c = n · A_{1v} · d · f_{yt} / s

donde:  
n = número de ramas del estribado = 2 nervios · 1 rama por nervio = 2 ramas  
A_{1v} = área de una rama de estribo  
s = separación longitudinal entre estribos

**d) Tablas resúmenes de operaciones**

| Sección | x [m] | V_u [kN] | M_u [kNm] | V_u · d / M_u | V_u · d / M_u Adoptado |
|---|---|---|---|---|---|
| Extremo | -0,200 | 0,00 | 0,00 | ----- | 1,000 |
| Eje del apoyo | 0,000 | 163,80 | 0,00 | ----- | 1,000 |
| h/2 | 0,300 | 157,25 | 48,16 | 1,3388 | 1,000 |
| 50 · d_b cordón | 0,435 | 154,30 | 69,19 | 0,9144 | 0,914 |
| 1 | 0,750 | 147,42 | 116,71 | 0,5179 | 0,518 |
| 2 | 1,500 | 131,04 | 221,13 | 0,2430 | 0,243 |
| 3 | 2,250 | 114,66 | 313,27 | 0,1501 | 0,150 |
| 4 | 3,000 | 98,28 | 393,12 | 0,1025 | 0,103 |
| 5 | 3,750 | 81,90 | 460,69 | 0,0729 | 0,073 |
| 6 | 4,500 | 65,52 | 515,97 | 0,0521 | 0,052 |
| 7 | 5,250 | 49,14 | 558,97 | 0,0360 | 0,036 |
| 8 | 6,000 | 32,76 | 589,68 | 0,0228 | 0,023 |
| 9 | 6,750 | 16,38 | 608,11 | 0,0110 | 0,011 |
| 10 | 7,500 | 0,00 | 614,25 | 0,0000 | 0,000 |

| Sección | V_c (1) [kN] | f_{pc} [MPa] | V_c (4) [kN] | V_c (3) [kN] | V_c (2) [kN] | V_c adopt | V_n = V_u / φ | V_s = V_n – V_c |
|---|---|---|---|---|---|---|---|---|
| Extremo | 635,50 | 0,00 | 212,98 | 283,97 | 118,32 | 212,98 | 0,00 | -212,98 |
| Eje del apoyo | 635,50 | 1,13 | 253,64 | 283,97 | 118,32 | 253,64 | 218,40 | -35,24 |
| h/2 | 635,50 | 2,82 | 314,64 | 283,97 | 118,32 | 283,97 | 209,66 | -74,31 |
| 50 · d_b cordón | 584,12 | 3,59 | 342,09 | 283,97 | 118,32 | 283,97 | 205,73 | -78,24 |
| 1 | 346,23 | 3,59 | 342,09 | 283,97 | 118,32 | 283,97 | 196,56 | -87,41 |
| 2 | 181,27 | 3,59 | 342,09 | 283,97 | 118,32 | 181,27 | 174,72 | -6,55 |
| 3 | 125,54 | 3,59 | 342,09 | 283,97 | 118,32 | 125,54 | 152,88 | 27,34 |
| 4 | 97,00 | 3,59 | 342,09 | 283,97 | 118,32 | 118,32 | 131,04 | 12,72 |
| 5 | 79,23 | 3,59 | 342,09 | 283,97 | 118,32 | 118,32 | 109,20 | -9,12 |
| 6 | 66,73 | 3,59 | 342,09 | 283,97 | 118,32 | 118,32 | 87,36 | -30,96 |
| 7 | 57,12 | 3,59 | 342,09 | 283,97 | 118,32 | 118,32 | 65,52 | -52,80 |
| 8 | 49,16 | 3,59 | 342,09 | 283,97 | 118,32 | 118,32 | 43,68 | -74,64 |
| 9 | 42,12 | 3,59 | 342,09 | 283,97 | 118,32 | 118,32 | 21,84 | -96,48 |
| 10 | 35,50 | 3,59 | 342,09 | 283,97 | 118,32 | 118,32 | 0,00 | -118,32 |

Los resultados que figuran en las tablas anteriores se han volcado en el gráfico siguiente. Asimismo, de las tablas surge que el máximo valor de fuerza a resistir con armadura de alma es de 27,34 kN por lo que resulta:

A_{1v} / s = V_s / (n · d · f_y) = 27,34 kN · [1000 MN mm^2 / (kN m^2)] / (2 · 0,48 m · 420 MPa) = A_{1v} / s = 68 mm^2/m (d_b6 c/ 0,40 m)

Lo que implica una armadura teórica total de 136 mm^2/m

![](figuras/fig-p190-1.jpg)

*Descripción de la figura:* gráfico de V [kN] en función de la distancia al eje del apoyo [m], de -0,5 a 7,5 m, con tres curvas: V_c adoptado, V_n y V_s. Los números (1) a (4) señalan qué expresión define V_c adoptado en cada tramo: la (4) cerca del extremo, la (3) en el tramo horizontal que sigue, la (1) en el tramo descendente y la (2) desde ahí hasta el centro de la luz. V_n supera a V_c adoptado solo entre 1,5 y 3,5 m, aproximadamente. Los valores son los de las tablas anteriores.

**e) Verificación del área mínima de armadura de corte**

Dado que f'_c ≥ 30 MPa, se debe adoptar el menor valor entre (A) y (B):

$$ \text{(A)} \quad \frac{A_v}{s} \geq \frac{1}{16} \sqrt{f'_c} \, \frac{b_w}{f_{yt}} = (35)^{1/2} \text{ MPa} \cdot 250 \text{ mm} \cdot (1000 \text{ mm/m}) / (16 \cdot 420 \text{ MPa}) = $$

= 220 mm^2/m

(B) A_v / s = A_{ps} · f_{pu} · (d / b_w)^{1/2} / (80 · f_{yt} · d) =  
A_v / s = 790 mm^2 · 1864 MPa · (0,48 m / 0,25 m)^{1/2} / (80 · 420 MPa · 0,48 m) =  
A_v / s = 127 mm^2/m

Por lo tanto la sección de acero calculada es mayor que la mínima requerida.

**f) Verificación de separación de estribos y fisuración del alma**

Dado que: V_s = 27,34 kN < (35)^{1/2} MPa · (1000 kN / MN) · 0,25 m · 0,48 m / 3 = 236,6 kN

corresponde adoptar

s ≤ mínimo (3 · 0,60 m / 4; 0,40 m) = 0,40 m

por lo tanto se adopta como válida la armadura propuesta consistente en una rama vertical por nervio de 6 mm de diámetro con separación 0,40 m en sentido longitudinal.

Se verifica también muy cómodamente la condición de fisuración del alma dado que:  
V_s = 27,34 kN << 2 · (35)^{1/2} MPa · (1000 kN / MN) · 0,25 m · 0,48 m / 3 = 473,3 kN
