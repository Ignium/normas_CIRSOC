=== p443C1
**Figura C 23.1(a). Regiones-D y discontinuidades.**

{{IMG}}

*Descripción de la figura:* (a) discontinuidades geométricas: las regiones-D (sombreadas) se extienden una distancia igual a la altura del elemento ($h$, $h_1$ o $h_2$) a cada lado de la discontinuidad: cambios bruscos de altura (rebajes), aberturas en el alma, esquinas de pórticos y fundaciones bajo columnas.

=== p444C1
**Figura C 23.1(b). Regiones-D y discontinuidades.**

{{IMG}}

*Descripción de la figura:* (b) discontinuidades geométricas y de cargas: extremos de vigas sobre apoyos (región-D de longitud $h$), cargas concentradas (región-D de longitud $2h$ centrada en la carga), vigas de gran altura cargadas uniformemente y columnas con ménsulas cortas, donde la región-D se extiende una distancia $h$ por encima y por debajo de la ménsula.

=== p445C1
**Figura 23.2.1. Descripción del modelo puntal-tensor.**

{{IMG}}

*Descripción de la figura:* viga de gran altura simplemente apoyada con una carga concentrada: puntales de borde e interiores inclinados (ángulo $\theta$) que transmiten la carga a los apoyos, un tensor horizontal inferior entre apoyos y zonas nodales en los encuentros de puntales y tensor.

=== p446C1
**Figura C 23.2.2. Resolución de las fuerzas en una zona nodal.**

{{IMG}}

*Descripción de la figura:* (a) los puntales A-E y C-E pueden reemplazarse por A-C; (b) tres puntales actuando en una zona nodal (zona nodal triangular ABC con el nodo D); (c) cuatro fuerzas actuando en el nodo D; (d) las fuerzas actuando a la derecha en (c) resueltas en una sola resultante.

=== p447C1
**Figura C 23.2.6a. Nodos hidrostáticos.**

{{IMG}}

*Descripción de la figura:* (i) geometría de una zona nodal hidrostática con tres puntales $C_1$, $C_2$, $C_3$ cuyas caras $w_{n1}$, $w_{n2}$, $w_{n3}$ son perpendiculares a los ejes de los puntales; (ii) fuerza de tracción $T$ anclada por una placa: el tensor de ancho $w_t$ se equilibra con los puntales $C_1$ (ancho $w_s$) y $C_2$; (iii) fuerza de tracción anclada por empotramiento: la armadura del tensor se ancla una longitud $\ell_{anc}$ (ver art. C 23.8.2) más allá de la sección crítica para el anclaje.

=== p448C1
**Figura C 23.2.6b. Zona nodal extendida que muestra los efectos de la distribución de la fuerza.**

**Figura C 23.2.6c. Clasificación de nodos.**

{{IMG}}

*Descripción de las figuras:* (b) zona nodal extendida sobre un apoyo de longitud $\ell_b$ con un puntal inclinado $\theta$ y un tensor $T$: (i) una capa de armadura con $w_t = 2c_b$; (ii) armadura distribuida en una altura $w_t$. El ancho del puntal es $w_s = w_t\cos\theta + \ell_b\,\mathrm{sen}\,\theta$; la armadura del tensor se ancla una longitud $\ell_{anc}$ (ver art. C 23.8.2) medida hasta la sección crítica para el anclaje. (c) clasificación de nodos: (i) nodo C-C-C (tres compresiones); (ii) nodo C-C-T (dos compresiones y una tracción); (iii) nodo C-T-T (una compresión y dos tracciones).

=== p449C1
**Figura C 23.2.7. Modelo puntal-tensor de una entalladura ilustrando el ajuste requerido para cumplir con el artículo 23.2.7.**

{{IMG}}

*Descripción de la figura:* (a) modelo puntal-tensor inválido de un extremo con entalladura (nodos a–g): el puntal a-b forma un ángulo menor que 25° con el tensor, lo que no se permite. (b) modelo ajustado para satisfacer el art. 23.2.7: se reubica el nodo b' de modo que el ángulo sea mayor que 25°. Nota: la armadura de suspensión se ancla alrededor de las barras superiores del elemento.

=== p451R1
**Tabla 23.4.3(a). Coeficiente de puntal $\beta_s$**

| Ubicación del puntal | Tipo de puntal | Criterio | $\beta_s$ | |
|---|---|---|---|---|
| Elementos a tracción o zonas a tracción dentro de los elementos | Cualquiera | Todos los casos | 0,40 | (a) |
| Todos los otros casos | Puntales de borde | Todos los casos | 1,00 | (b) |
| Todos los otros casos | Puntales interiores | Armadura que cumple con (a) o (b) de la Tabla 23.5.1 | 0,75 | (c) |
| Todos los otros casos | Puntales interiores | Localizados en regiones que cumplen con 23.4.4 | 0,75 | (d) |
| Todos los otros casos | Puntales interiores | Nudos viga-columna | 0,75 | (e) |
| Todos los otros casos | Puntales interiores | Todos los otros casos | 0,40 | (f) |

**Tabla 23.4.3(b). Factor de modificación para confinamiento de puntales y nodos $\beta_c$**

| Ubicación | | $\beta_c$ | |
|---|---|---|---|
| • Extremo de un puntal conectado a un nodo que incluye una superficie de apoyo; • Nodo que incluye una superficie de apoyo | Menor de | $\sqrt{A_2/A_1}$, donde $A_1$ se define por la superficie de apoyo | (a) |
| | | 2,0 | (b) |
| Otros casos | | 1,0 | (c) |

=== p452R1
$$ V_u \le \phi\,0{,}42\tan(\theta)\,\lambda\,\lambda_s\sqrt{f'_c}\,b_w d \tag{23.4.4} $$

=== p452R2
$$ \lambda_s = \sqrt{\frac{2}{(1 + 0{,}004\,d)}} \tag{23.4.4.1} $$

=== p452R3
**Tabla 23.5.1. Armadura distribuida mínima**

| Restricción lateral del puntal | Configuración de la armadura | Cuantía mínima de la armadura distribuida | |
|---|---|---|---|
| Sin restricción | Disposición ortogonal | 0,0025 en cada dirección | (a) |
| Sin restricción | Armadura en una dirección cruzando el puntal con un ángulo $\alpha_1$ | $\dfrac{0{,}0025}{\mathrm{sen}^2\alpha_1}$ | (b) |
| Restringido | No se requiere armadura distribuida | | (c) |

=== p453C1
**Figura C 23.5.1. Armadura distribuida cruzando puntales interiores.**

{{IMG}}

*Descripción de la figura:* ménsula corta con carga $V_u$ y $N_{uc}$, dos puntales interiores inclinados que forman ángulos $\alpha_1$ con la armadura distribuida horizontal. Notar que $\alpha_1$ es diferente para los dos puntales; la cantidad mínima de armadura distribuida es controlada por el menor ángulo $\alpha_1$.

=== p456C1
**Figura C 23.8.2. Zona nodal extendida de anclaje de dos tensores.**

{{IMG}}

*Descripción de la figura:* nodo en el que se anclan un tensor vertical y uno horizontal ($T$) equilibrados por un puntal inclinado $C$ y una compresión $C$; se indican la zona nodal, la zona nodal extendida, el eje del puntal, el ancho del tensor $w_t$ y las longitudes de anclaje disponibles $\ell_{anc}$ de cada tensor dentro de la zona nodal extendida.

=== p457R1
**Tabla 23.9.2. Coeficiente $\beta_n$ para zonas nodales**

=== p457R2
| Configuración de la zona nodal | $\beta_n$ | |
|---|---|---|
| Zonas nodales limitadas por puntales, áreas de apoyo, o ambas | 1,0 | (a) |
| Zonas nodales que anclan un tensor | 0,80 | (b) |
| Zonas nodales que anclan dos o más tensores | 0,60 | (c) |

=== p458C1
**Figura C 23.10.2. Nodo CCT utilizando tensores anclados con dobleces de 180°.**

{{IMG}}

*Descripción de la figura:* nodo C-C-T con barras del tensor (ancho $w_t$) ancladas mediante dobleces de 180° alrededor del nodo; ver art. C 23.10.2(b) para el radio mínimo de doblado.

=== p458C2
**Figura C 23.10.4. Nodo de barra curva con dos capas de armadura (la zona nodal está sombreada).**

{{IMG}}

*Descripción de la figura:* esquina de pórtico con dos capas de barras curvas (área $A_{ts}$, radio de doblado $r_b$) que equilibran las tracciones $T$ de ambos elementos con los puntales de compresión $C$; la zona nodal (sombreada) se ubica en la esquina entre los puntos a y b.

=== p458R3
$$ r_b \ge \frac{2\,A_{ts} f_y}{b_s f'_c} \tag{23.10.2a} $$

=== p458R4
$$ r_b \ge \frac{A_{ts} f_y}{w_t f'_c} \tag{23.10.2b} $$

=== p459C1
**Figura C 23.10.5. Zona donde debe localizarse el centro de curvatura en un nodo de barra curva en la esquina de un pórtico.**

{{IMG}}

*Descripción de la figura:* barra curva en un nodo C-T-T de esquina de pórtico; el centro de curvatura de la barra debe estar ubicado dentro del nudo (área sombreada).

=== p460C1
**Figura C 23.10.6. Fuerzas que actúan en un nodo de barra curva donde hay una diferencia en las fuerzas de los tensores.**

{{IMG}}

*Descripción de la figura:* barra curva de un nodo con fuerzas en sus extremos $A_{ts} f_y$ y $A_{ts} f_y \tan\theta_c$. A lo largo del doblez (longitud $\ell_{cb}$ medida a lo largo del eje de la barra) actúan esfuerzos radiales de compresión y esfuerzos circunferenciales de adherencia; su resultante es $C_3 = \dfrac{A_{ts} f_y}{\cos\theta_c}$.
