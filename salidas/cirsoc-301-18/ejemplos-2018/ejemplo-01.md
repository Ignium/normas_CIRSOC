# Ejemplo 1. Miembro sometido a tracción. Unión abulonada a chapa de nudo

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 1–6.*

**EJEMPLO N°1**

Miembro sometido a tracción. Unión abulonada a chapa de nudo.  
Aplicación Capítulos B, D y J.

**Enunciado:**

Dimensionar: un perfil de sección ángulo simple sometido a tracción, la chapa de nudo y la unión abulonada. La unión se plantea con una sola hilera de tres bulones. La longitud del tensor es de 4,00 m. La fuerza de tracción requerida es T_u=180 kN. El acero del perfil y la chapa de nudo tiene F_y=235 MPa. F_u= 370MPa. Los bulones son tipo ASTM A325.

![](figuras/fig-p001-1.jpg)

*Descripción de la figura:* ángulo de 76,2 mm con espesor 6,4 mm unido a una chapa de nudo de 350 mm de alto y 280 mm de largo con tres bulones en una fila; el ángulo se superpone 240 mm con la chapa. Fuerza $T_u$ = 180 kN. El centro de gravedad del ángulo está a 20,9 mm de la cara externa del ala.

**Figura Ej. 1-1**

**1) Dimensionamiento del perfil**

- Para el Estado Límite de fluencia en la sección bruta (Sección D.2.(a)), la mínima área bruta A_g es la que satisface:

T_u=φ_t. P_n  
Con P_n = F_y. A_g. (10^{-1}) Ec.(D.2-1)

$$ A_{g} = \dfrac{T_{u} \cdot 10}{\phi_{t} \cdot F_{y}} \qquad \text{despejando } A_{g} \text{ necesaria} $$

$$ A_{g} = \dfrac{180 \times 10}{0{,}9 \times 235} = 8{,}51 \text{ cm}^{2} \tag{Ej. 1-1} $$

- Para el Estado Límite de rotura en la sección neta (Sección D.2.(b)), la mínima área neta efectiva A_e necesaria resulta con igual razonamiento anterior desde la Ec.(D.2-2)

$$ A_{e} = \dfrac{T_{u} \cdot 10}{\phi_{t} \cdot F_{u}} $$

$$ A_{e} = \dfrac{180 \times 10}{0{,}75 \times 370} = 6{,}49 \text{ cm}^{2} \tag{Ej. 1-2} $$

Se adopta como criterio de proyecto [sección D.3(2)(a)]

$$ U = 1 - \dfrac{\bar{x}}{L} = 0{,}85 < 0{,}9 \qquad \text{Ec. (D.3-2)} $$

El área neta A_n mínima necesaria según Sección D.3 (2)(a) (la fuerza de tracción se trasmite sólo por un ala del ángulo y sólo por bulones)

$$ A_{n} = \dfrac{A_{e}}{U} \qquad \text{de Ec. (D.3-1)} $$

de ecuación (Ej.1-2) y con el valor adoptado para U

$$ A_{n} = \dfrac{6{,}49}{0{,}85} = 7{,}64 \text{ cm}^{2} \tag{Ej. 1-3} $$

De acuerdo a Sección D.1, la esbeltez máxima de un elemento traccionado es 300.  
Luego el radio de giro mínimo del perfil será:

$$ \dfrac{k \cdot L}{r_{mín}} = 300 \qquad k = 1 \qquad L = 400 \text{ cm} $$

$$ r_{mín} = \dfrac{400}{300} = 1{,}34 \text{ cm} $$

Se adopta un perfil ángulo de 76,2x6,4 mm (3”x1/4”) con

A_g = 9,43 cm^2 Area del perfil → mayor a A_g= 8,51 cm^2 de (Ej.1-1) ⇒ (VERIFICA)  
r_{min} = 1,44 cm radio de giro mínimo > r_{min} =1,34 cm ⇒ (VERIFICA)  
t_f = 6,40 mm espesor del ala del ángulo   x̄ = 2,09 cm distancia del centro de gravedad a la cara externa del ala

Se predimensiona la unión abulonada con una fila de 3 bulones A325 de diámetro 5/8” (15,87 mm).  
Se adoptan agujeros normales. De tabla J.3-3 la dimensión nominal del agujero d_{nom} 11/16” (17,5 mm).

![](figuras/fig-p002-5.jpg)

*Descripción de la figura:* ala del ángulo de 76,2 mm con tres agujeros en una fila, a 36,2 mm del borde superior y 40 mm del inferior. Distancias en la dirección de la fuerza: 35 mm al borde, 85 mm y 85 mm entre centros y 35 mm del último agujero al extremo de la chapa. Dimensiones en mm.

**Figura Ej. 1-2**

Según Sección B.4.2.2, el diámetro de cálculo (d_{cal}) es 2mm más que el diámetro nominal (d_{nom}) del agujero, por lo tanto:

d_{nom}=17,5 mm d_{cal}=17,5+2 =19,5 mm ≅ 20 mm = 2 cm.

El área neta del perfil A_n=A_g–d_{cal}.t_f =9,43 – 2x0,64 = 8,15 cm^2 > (A_n=7,64 cm^2) de (Ej.1-3)  
(VERIFICA) Rotura de sección neta.  
A partir del valor de U adoptado se determina la distancia mínima entre centros de bulones extremos L.

$$ U = 1 - \dfrac{2{,}09}{L} = 0{,}85 $$

de donde

$$ L_{min} = \dfrac{2{,}09}{(1 - 0{,}85)} = 13{,}94 \text{ cm} $$

Se adopta L=170 mm, d_b=35 mm, s = 85 mm

Se verifican separación y distancias mínimas y máximas (Secciones J.3.3., J.3.4 y J.3.5)

s_{mín}= 3.d = 3 x 1,6 = 4,8 cm < 8,5 cm (VERIFICA)  
s_{max} = 24 x 0,64 = 15,36 cm ó 30 cm > 8,5 cm (VERIFICA)  
d_{bmin} = 1,75. d = 1,75 x1,6 = 2,8 cm < 3,5 cm (VERIFICA)  
d_{bmax} = 12 x 0,64 = 7,68 cm ó 150 mm; 7,68 cm > 3,5 cm (VERIFICA)

- Se verifica el perfil dimensionado para el Estado Límite de Rotura de bloque de corte (Sección J.4.3.)

Las áreas netas y brutas de corte y tracción son (Figura Ej.1-3)

A_{nv} = (3,5+8,5+8,5-2 x2,5) x 0,64 = 9,92 cm^2 área neta de corte  
A_{gv} = (3,5+8,5+8,5) x 0,64 = 13,12 cm^2 área bruta de corte  
A_{nt} = (3,62 – 2x0,5) x 0,64 = 1,68 cm^2 área neta a tracción  
A_{gt} = 3,62 x 0,64 = 2,32 cm^2 área bruta a tracción

![](figuras/fig-p003-1.jpg)

*Descripción de la figura:* el ángulo de la figura anterior con el bloque de corte rayado: plano de corte a lo largo de la fila de agujeros (35 + 85 + 85 mm) y plano de tracción desde el último agujero hasta el borde superior (36,2 mm).

**Figura Ej. 1-3**

La Resistencia de Diseño a la rotura de bloque de corte se determina de acuerdo a la siguiente ecuación:

$$ \phi \cdot R_{n} = \phi [(0{,}6F_{u}A_{nv} + U_{bs}F_{u}A_{nt})(10^{-1}) \le (0{,}6F_{y}A_{gv} + U_{bs}F_{u}A_{nt})(10^{-1})] \qquad \text{Ec. (J.4-5)} $$

U_{bs}= 1,0 (tracción uniforme) φ = 0,75

$$ \left[(0{,}6 \times 370 \times 9{,}92 + 1{,}0 \times 370 \times 1{,}68)(10^{-1}) = 282{,}4 \text{ kN}\right] $$

$$ \left[(0{,}6 \times 235 \times 13{,}12 + 1{,}0 \times 370 \times 1{,}68)(10^{-1}) = 247{,}15 \text{ kN} < 282{,}4 \text{ kN}\right] $$

$$ \text{Luego } \phi R_{n} = 0{,}75 \times 247{,}15 \text{ kN} = 185{,}4 \text{ kN } > T_{u} = 180 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

Rotura de bloque de corte

**2) Verificación de los medios de unión**

Se verificarán los bulones predimensionados como unión tipo APLASTAMIENTO. Se propuso 3 bulones de diámetro 5/8” (15,87 mm), tipo A325. Se determinará su largo de manera que la rosca quede excluida del plano de corte (ver Sección J.3.).

- La Resistencia de Diseño a corte por bulón es (Sección J.3.6.)

R_d = φ. R_n = φ. F_n. A_b .0,1 Ec. (J.3-1)

De tabla J.3.2: φ = 0,75 y F_n = F_{nv} = 415 MPa  
El área del bulón es A_b=1,98 cm^2

R_d = 0,75 x 415 x 1,98 x 0,1 = 61,63 kN por bulón (Ej. 1-4)

- La Resistencia de Diseño al Aplastamiento de la chapa en los agujeros (ver Sección J.3.10.) es:

Por ser los agujeros normales y al considerar en el proyecto la deformación alrededor del agujero para cargas de servicio (deformación no permitida), se adopta la siguiente ecuación (Sección J.3.10(a))

R_d = φ.R_n φ = 0,75  
R_n = 1,2. L_c. t. F_u. 0,1 ≤ 2,4. d. t. F_u. 0,1 por cada bulón Ec.(J.3-6a)

Para bulón extremo (en perfil y en chapa de nudo que tienen igual espesor):

R_n = 1,2 x (3,5 – 0,5x1,75) x 0,64 x 370x 0,1= 74,6 kN < 90,25 = 2,4 x 1,587 x0,64x370 x 0,1

R_d = 0,75x74,6 = 55,95 kN (Ej. 1-5)

Para bulones internos (en perfil y en chapa de nudo que tienen igual espesor):

R_n = 1,2 x (8,5 – 1,75) x 0,64 x 370x 0,1= 191,8 kN > 90,25 = 2,4 x 1,75 x0,64x370 x 0,1

*Nota de transcripción:* 2,4 × 1,75 × 0,64 × 370 × 0,1 da 99,5; el valor 90,25 corresponde al diámetro real del bulón (1,587 cm).


R_d = 0,75x90,25 = 67,69 kN (Ej. 1-6)

La Resistencia efectiva de cada bulón es la menor entre la Resistencia al corte y la Resistencia al aplastamiento de la chapa

Para bulón extremo De (Ej. 1-4) y (Ej. 1-5) R_{d1} = 55,95 kN  
Para bulones internos De (Ej. 1-4) y (Ej. 1-6) R_{d2} = 61,63 kN

Para la unión la Resistencia Efectiva del grupo de bulones es la suma de las Resistencias efectivas de los bulones individuales. (Sección J.3.10).

R_d = R_{d1} + 2. R_{d2} = 55,95 + 2x61,63 = 179,2 kN ≅ T_u=180 kN ⇒ VERIFICA

**3) Dimensionamiento de la chapa de nudo**

Se propone para la chapa de nudo las dimensiones indicadas en la Figura Ej.1-1.

El ancho de cálculo b_c de la chapa en la sección crítica (fuerza de distribución a 30°) es  
(ver Figura Ej. 1-4)

b_c = 8,5 x 2 x tg.30° x 2 + 1,587 = 21,2 cm  
A_g = 21,2 x 0,64 = 13,57 cm^2  
A_n = (21,2 - 2) x 0,64 = 12,29 cm^2

$$ \dfrac{A_{n}}{A_{g}} = \dfrac{12{,}29}{13{,}57} = 0{,}9 > 0{,}85 $$

![](figuras/fig-p005-1.jpg)

*Descripción de la figura:* ancho de cálculo $b_c$ de la chapa de nudo en la línea del último bulón: la fuerza se distribuye a 30° a cada lado desde el primer bulón. Superposición de 240 mm; largo de la chapa 280 mm; ala del ángulo de 76,2 mm.

**Figura Ej.1-4**

Según Sección J.4.1.se debe adoptar como área neta efectiva  
A_e=0,85. A_g = 0,85 x13,57 = 11,53 cm^2

Las Resistencias de Diseño son (ver Sección J.4.1)

a) Fluencia sección bruta  
R_d = φ. R_n = φ. A_g. F_y. 0,1 Ec. (J.4.1)

$$ R_{d} = \phi \cdot R_{n} = 0{,}9 \times 13{,}57 \times 235 \times 0{,}1 = 287 \text{ kN } > T_{u} = 180 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

b) Rotura en sección neta  
φ R_n = φ. A_e. F_u. 0,1 Ec. (J.4-2)

$$ R_{d} = 0{,}75 \times 11{,}53 \times 370 \times 0{,}1 = 320 \text{ kN } > T_{u} = 180 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$
