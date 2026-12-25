# Ejemplo 14. Dimensionamiento a flexión y a corte de vigas con secciones compactas, no compactas y esbeltas

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 83–102.*

EJEMPLO N° 14

Dimensionamiento a flexión y a corte de vigas con secciones compactas, no compactas y esbeltas.  
Aplicación Capítulos B, F, G, J, L, Apéndice 6 y Anexo 1

**Enunciado:**

En el entrepiso de la figura dimensionar las vigas V_1, V_2 y V_3.

![](figuras/fig-p083-1.jpg)

*Descripción de la figura:* planta de un entrepiso de 1200 cm × 2000 cm (500 + 1000 + 500 cm) con un vacío central de 1000 cm. Las vigas V1, de 500 cm, están cada 200 cm y apoyan en V2; las V2, de 1200 cm, limitan el vacío y apoyan en las V3, longitudinales, de 2000 cm. Muros con contrafuertes en los extremos. Acero F 24, $F_y$ = 235 MPa. Dimensiones en cm.

**Figura Ej. 14-1**

**I – DIMENSIONAMIENTO DE LA VIGA V_1**

Acciones: -Peso propio entrepiso = 1 kN/m^2 (D)  
nominales -Sobrecarga entrepiso = 3 Kn/m^2 (L)

Se aplica la Sección B.2.2.

![](figuras/fig-p083-2.jpg)

*Descripción de la figura:* viga V1 simplemente apoyada de 500 cm con carga uniforme $q_u$ = 12 kN/m; diagramas de momento M y de corte V.

La Combinación crítica es (B.2-2)

q_u = (1,2 D + 1,6 L)x2 m = (1,2x1+1,6x3)x2 = 1,2 D

**q_u = 12 kN/m**  
**Figura Ej. 14-2**

Las solicitaciones requeridas de Momento y Corte son:

Momento Requerido **M_u = 37,5 kNm**  
Corte Requerido **V_{ux} = 30 kN**

Se dimensionará por flexión y se verificará a corte. Aplicamos Capítulo F y Capítulo G.

**FLEXIÓN**

Estados Límites Últimos a verificar en general:

- (1) Plastificación
- (2) Pandeo Local del Ala (F.L.B.)
- (3) Pandeo Local del Alma (W.L.B.)
- (4) Pandeo Lateral Torsional (L.T.B.)

Se plantean dos casos:

**Caso I – A:** El entrepiso es rígido en su plano y provee arriostramiento lateral contínuo; por lo tanto el Estado Límite de Pandeo Lateral torsional no es aplicable.

Se elije para la viga un perfil laminado doble te normal (IPN). Se supone sección compacta por lo que se aplican Sección F.1(1) y Sección F.2.

**I-A-1) Estado Límite de Plastificación (Sección F.2.1)**

M_n = M_p = Z_x. F_y. (10^{-3}) ≤ 1,5 M_y = 1,5 S_x. F_y. (10^{-3}) Ec. (F.2-1)

Para dimensionar se plantea M_{diseño} = M_d = M_u

Resistencia de Diseño ⇒ M_d = φ M_n = φ. Z_x. F_y. (10^{-3}) = M_u de donde

$$ Z_{x\,nec} = \dfrac{M_{u}}{\phi \cdot F_{y} \cdot 10^{-3}} = \dfrac{37{,}5 \times 10^{3}}{0{,}9 \times 235} = 177{,}3 \text{ cm}^{3} $$

Según IRAM-IAS U 500-511 de tabla de perfiles se elige IPN180, Z_x = 187 cm^3 > Z_{nec}

Se verifica Z_x = 187 < 241,5 = 1,5x161 = 1,5 S_x

**I-A-2) FLB – Pandeo local del ala**

Aplicando Tabla B-4.1b (\*) - caso 11. El espesor del ala es el espesor a la mitad de la distancia entre el borde libre y la cara correspondiente del alma (Sección B.4.1(a), último párrafo)

$$ \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} = \dfrac{82/2}{10{,}4} = 3{,}94 \qquad \lambda_{p} = 170\sqrt{\dfrac{1}{F_{y}}} = 170\sqrt{\dfrac{1}{235}} = 11{,}09 $$

λ_f < λ_p ⇒ ala compacta ⇒ M_n = M_p

**I-A-3) WLB – Pandeo local del alma. (Sección A-F.1)**

Aplicando Tabla B-4.1(b) (\*) - caso 16

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{142}{6{,}9} = 20{,}6 \qquad \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}} = \dfrac{1680}{\sqrt{235}} = 109{,}6 $$

λ_w < λ_p ⇒ alma compacta ⇒ M_n = M_p

Por I-A-2 y I-A-3 vale el dimensionado realizado con I-A-1  
De Tabla IRAM-IAS U 500-511, para el IPN180:

A_g = 27,9 cm^2; Z_x = 187 cm^3  
I_x = 1450 cm^4; S_x = 161 cm^3  
I_y = 81,3 cm^4; S_y = 19,8 cm^3  
J = 7,89 cm^4; r_x = 7,2 cm  
C_w = 5924 cm^4; r_y = 1,71 cm

**CORTE**

V_d = φ_v V_n (Sección G.1) Ec. (G.1-1)

$$ (h/t_{w}) = (14{,}2/0{,}69) = 20{,}6 < 71{,}8 = 492\sqrt{5/235} = 492\sqrt{k_{v}/F_{yw}} \;\Rightarrow\; C_{v} = 1{,}0 \qquad \text{Ec. (G.2-3)*} $$

A_w = Area de alma (Sección G.2.1) = d. t_w

Luego ⇒ V_n = 0,6. F_{yw}. A_w (10^{-1}) = 0,6x235x18x0,69x(10^{-1}) = 175,1 kN Ec. (G.2-1)

La Resistencia de Diseño es

V_d = φ_v V_n = 0,9 x 175,1 kN = 157,6 kN > 30 kN = V_u VERIFICA

**FUERZAS CONCENTRADAS (Sección J.10)**

No se verifica a cargas concentradas debido a la forma de apoyo de la viga V_1 en V_2.

![](figuras/fig-p085-4.jpg)

*Descripción de la figura:* apoyo de la viga V1 en el alma de la viga armada V2, por medio de una unión al alma de V1 y con el ala superior de V1 a nivel con la de V2.

**Figura Ej. 14-3**

Caso I – B: El entrepiso no provee arriostramiento lateral; por lo tanto el Estado Límite de Pandeo Lateral-torsional es aplicable. ⇒ L_b = 5 m

Se verifica el perfil adoptado para el caso I – A –. Se aplica Sección F.2.2. El tablero apoya en el ala superior.

$$ L_{p} = 709r_{y} \cdot \sqrt{\dfrac{1}{F_{yf}}} = 709 \times 1{,}71 \times \sqrt{\dfrac{1}{235}} = 79{,}1\text{ cm} \qquad \text{Ec. (F.2-5b)*} $$

r_y = 1,71 cm

F_L = F_{yf} – F_r = 235 – 69 =166 MPa

$$ X_{1} = \dfrac{\pi}{S_{x}}\sqrt{\dfrac{E \cdot G \cdot J \cdot A}{2}} = \dfrac{\pi}{161}\sqrt{\dfrac{200000 \times 77200 \times 7{,}89 \times 27{,}9}{2}} = 25.437 \text{ MPa} \qquad \text{Ec. (F.2-4c)} $$

Por actuar la carga en ala superior resulta

$$ L_{r} = \dfrac{1{,}28 \cdot r_{y} \cdot X_{1}}{F_{L}} = \dfrac{1{,}28 \times 1{,}71 \times 25.437}{166} = 335 \text{ cm } < L_{b} = 500 \text{ cm} \qquad \text{Ec. (F.2-6b)} $$

Luego ⇒ Aplicando Sección F.2.2.(c) L_b > L_r

M_n = M_{cr} ≤ M_p Ec. (F.2-3)

$$ M_{cr} = \dfrac{(10^{-3}) \cdot 1{,}28 \cdot C_{b} \cdot S_{x} \cdot X_{1}}{L_{b}/r_{y}} \qquad \text{Ec. (F.2-4b)} $$

Para calcular C_b y debido a que el diagrama de momentos de la viga es parabólico, M_A = 0,75,  
M_B = M_{máx} = 1 y M_C = 0,75

$$ C_{b} = \dfrac{12{,}5 \cdot M_{max}}{2{,}5M_{max} + 3M_{A} + 4M_{B} + 3M_{C}} = \dfrac{12{,}5 \times 1}{2{,}5 \times 1 + 3 \times 0{,}75 + 4 \times 1 + 3 \times 0{,}75} = 1{,}14 \qquad \text{Ec. (F.1-1)} $$

![](figuras/fig-p086-7.jpg)

*Descripción de la figura:* diagrama de momentos parabólico: $M_A$ = 0,75, $M_{máx}$ = 1,0 y $M_C$ = 0,75.

$$ M_{cr} = \dfrac{(10^{-3}) \times 1{,}28 \times 1{,}14 \times 161 \times 25.437}{500/1{,}71} = 20{,}43 \text{ kNm} < M_{p} $$

**M_n = M_{cr}= 20,43 kNm < M_p**

Los Momentos Nominales para los Estados Límites de Plastificación, FLB y WLB son iguales al caso I-A, luego según Sección F.2 la Resistencia Nominal es la correspondiente al Estado Límite de Pandeo Lateral-torsional (Estado límite determinante).

La Resistencia de Diseño

M_d = φ.M_n = 0,9x20,43 kNm = 18,39 kNm < M_u = 37,5 kNm NO VERIFICA

Existen dos maneras de aumentar el Momento Nominal para LTB y por ende la Resistencia de Diseño. Una de ellas es redimensionar la sección para aumentar el Momento Crítico y la otra (que puede resultar más económica), es proveer arriostramientos laterales que disminuyan la longitud L_b.

Para determinar en forma aproximada la longitud de arriostramiento necesario se puede hacer lo siguiente:

Se calcula la longitud L_b necesaria para que se desarrolle el Momento de Diseño necesario, que va a ser mayor que L_p por ser C_b > 1, y menor que L_r por ser M_{cr} < M_p.

En la Ecuación (F.2-2) se iguala M_n a M_u / φ_b y se despeja L_b Se puede adoptar como primera aproximación C_b=1 ( daría un valor mas pequeño), o realizar una hipótesis de ubicación de la riostra y analizando el diagrama de momentos calcular un valor para C_b > 1,0.

$$ M_{n} = C_{b}\left[M_{p} - (M_{p} - M_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] = \dfrac{M_{U}}{\phi_{b}} = \dfrac{37{,}5}{0{,}9} = 41{,}67\text{ kNm} \qquad \text{Ec. (F.2-2)} $$

Si se ubica la riostra en el centro de la luz ( L_b= 250 cm) resulta el siguiente C_b

![](figuras/fig-p087-2.jpg)

*Descripción de la figura:* medio diagrama de momentos parabólico, desde el apoyo hasta la riostra del centro: 0,4375, 0,75 y 0,9375 en los cuartos del segmento y 1,0 en el extremo.

$$ C_{b} = \dfrac{12{,}5 \times 1{,}00}{2{,}5 \times 1{,}00 + 3 \times 0{,}4375 + 4 \times 0{,}75 + 3 \times 0{,}9375} = 1{,}298 $$

M_p = F_y.Z_x.(10)^{-3} = 235x187x0,001 = 43,95 kNm

M_r = F_L.S_x.(10)^{-3} = 166x161x0,001 = 26,73 kNm

$$ M_{n} = 1{,}298\left[43{,}95 - (43{,}95 - 26{,}73)\left(\dfrac{250 - 79{,}1}{335 - 79{,}1}\right)\right] = 42{,}12\text{ kNm } > \dfrac{37{,}5}{0{,}9} = 41{,}67\text{ kNm} $$

Se adopta L_b = 250 cm

La Resistencia de Diseño:

M_d = φ.M_p=0,9x 42,12 kN.m = 37,91 kNm > M_u = 37,5 kNm VERIFICA

El corte se verifica igual que el caso I-A.

**I I – DIMENSIONAMIENTO DE LA VIGA V_2**

**Acciones:**

- Peso propio g = 0,50 kN/m

Nominales - reacción de viga P_D = 1 kN/m^2x2mx5m/2 = 5 kN  
P_L = 3 kN/m^2x2mx5m/2 =15 kN

Aplicando Sección B.2.2. Combinación Crítica (B.2-2).

P_u =1,2. P_D + 1,6. P_L = 1,2 x 5 + 1,6 x 15 = 30 kN  
g_u = 1,2. D = 1,2 x 0,50 = 0,60 kN/m

![](figuras/fig-p088-1.jpg)

*Descripción de la figura:* viga V2 de 1200 cm simplemente apoyada con cinco cargas concentradas $P_u$ = 30 kN cada 200 cm y carga uniforme $g_u$ = 0,60 kN/m.

**Figura Ej. 14-4**

Las Solicitaciones requeridas son:

**Momento requerido M_u = 280,8 kNm Corte requerido V_{ux} = 78,6 kN**

Se dimensionará a flexión y se verificará a corte. Aplicamos Capítulo F y Capítulo G.

Se usará una sección Doble Te armada.

**I I –A) PREDIMENSIONADO**

- Alma

Se puede utilizar para predimensionar la fórmula que recomienda Salmon y Johnson “Steel Structures “ Pag. 714.

Seleccionamos λ_w = 140

$$ h = \sqrt[3]{\dfrac{3 \cdot M_{u} \cdot \lambda_{w}}{2 \cdot F_{y}}} = \sqrt[3]{\dfrac{3 \times 280{,}8 \times (10^{3}) \times 140}{2 \times 235}} = 63\text{ cm} $$

$$ \text{Se adopta} \quad h_{w} = 62 \text{ cm} \;\Rightarrow\; t_{w} = \dfrac{h_{w}}{\lambda_{w}} = \dfrac{62 \text{ cm}}{140} = 0{,}44 \text{ cm} $$

Se adopta como placa de alma h_w = 65 cm t_w = 0,47 cm (3/16 ″)

- Ala

Se puede tomar (G. Troglia “Estructuras Metálicas”, Pag.249)

b_f ≅ 0,3.h_w = 19,5 cm ⇒ Se adopta b_f = 20 cm.

Se adopta como criterio de Proyecto un ala no compacta.

Aplicando Tabla B-4.1b(\*) - caso 12

$$ \lambda_{pf} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} = 11{,}09 $$

$$ \lambda_{rf} = 425\sqrt{\dfrac{k_{c}}{F_{L}}} = 425\sqrt{\dfrac{0{,}35}{235 - 114}} = 22{,}9 $$

Siendo:

$$ k_{c} = \dfrac{4}{\sqrt{h/t_{w}}} = \dfrac{4}{\sqrt{65/0{,}47}} = 0{,}34 \;\Rightarrow\; 0{,}35 < k_{c} < 0{,}763 \;\Rightarrow\; \text{adoptamos } k_{c} = 0{,}35 $$

Se adopta (ala no compacta) λ_p < λ_f < λ_r Se adopta λ_f = 13

$$ \text{Resulta} \quad \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} \;\Rightarrow\; t_{f} = \dfrac{20/2}{13} = 0{,}77 \text{ cm} \;\Rightarrow\; \text{Se adopta } t_{f} = 7{,}94 \text{ mm (5/16")} $$

Se verifica la compacidad del Alma (WLB)

Aplicando Tabla B-4.1b (\*) - caso 16

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{65}{0{,}47} = 138 $$

$$ \lambda_{pw} = \dfrac{1680}{\sqrt{F_{y}}} = \dfrac{1680}{\sqrt{235}} = 109{,}6 $$

$$ \lambda_{rw} = \dfrac{2550}{\sqrt{F_{y}}} = \dfrac{2550}{\sqrt{235}} = 166{,}34 $$

Luego: λ_p < λ_w < λ_r alma no compacta

La sección adoptada es (Figura Ej.14-5):

![](figuras/fig-p089-9.jpg)

*Descripción de la figura:* sección doble Te armada de V2: alas de $b_f$ = 20 y $t_f$ = 0,794, alma de $h_w$ = 65 y $t_w$ = 0,47. Dimensiones en cm.

**Figura Ej. 14-5**

A_g = 62,31 cm^2  
I_x = 45.129 cm^4  
S_x = 1355,5 cm^3  
Z_x = 1541,2 cm^3  
I_y = 1059,20cm^4  
r_y = 4,12 cm

**FLEXION**

Se aplica Sección F.4. Se determina la Resistencia Nominal para los Estados Límites:

- FLB (Pandeo Local de ala comprimida) (Sección F.4.3)

$$ \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} = \dfrac{20/2}{0{,}794} = 12{,}60 \;\Rightarrow\; \lambda_{p} < \lambda_{f} < \lambda_{r} \quad \text{ala no compacta} $$

$$ M_{n} = \left[R_{pc}M_{xc} - (R_{pc}M_{xc} - F_{L}S_{x}10^{-3})\left(\dfrac{\lambda - \lambda_{pf}}{\lambda_{rf} - \lambda_{pf}}\right)\right] \qquad \text{Ec. (F.4-12)} $$

$$ F_{L} = F_{y} - F_{r} = 235 - 114 = 121\text{ MPa} $$

I_{yc}/I_y = 0,5 > 0,23 Sección doblemente simétrica  
h_c/t_w > λ_{pw} alma no compacta

$$ R_{pc} = \left[\dfrac{M_{p}}{M_{xc}} - \left(\dfrac{M_{p}}{M_{xc}} - 1\right)\left(\dfrac{\lambda - \lambda_{pw}}{\lambda_{rw} - \lambda_{pw}}\right)\right] \le \dfrac{M_{p}}{M_{xc}} \qquad \text{Ec. (F.4-9b)} $$

M_p = F_y.Z_x.(10)^{-3} = 235x1541,2x0,001= 362,2 kNm  
M_{xc} = F_y.S_x.(10)^{-3} = 235x1355,5x0,001 = 318,5 kNm

$$ R_{pc} = \left[\dfrac{362{,}2}{318{,}5} - \left(\dfrac{362{,}2}{318{,}5} - 1\right)\left(\dfrac{138 - 109{,}6}{166{,}34 - 109{,}6}\right)\right] = 1{,}069 < 1{,}137 = \dfrac{M_{p}}{M_{xc}} \qquad \text{Ec. (F.4-9b)} $$

$$ M_{n} = \left[1{,}069 \times 318{,}5 - (1{,}069 \times 318{,}5 - 121 \times 1355{,}5 \times 10^{-3})\left(\dfrac{12{,}60 - 11{,}09}{22{,}9 - 11{,}09}\right)\right] = 317{,}9\text{ kNm} $$

M_n = 317,9 kNm (Ej. 14-1)

- LTB (Pandeo Lateral Torsional) (Sección F.4.2)

$$ L_{p} = 492 \cdot r_{t} \cdot \sqrt{\dfrac{1}{F_{yf}}} \qquad \text{Ec. (F.4-7)*} $$

$$ r_{t} = \dfrac{b_{fc}}{\sqrt{12\left(\dfrac{h_{o}}{d} + \dfrac{a_{w}}{6}\dfrac{h^{2}}{h_{o}d}\right)}} \qquad \text{Ec. (F.4-10)} $$

h_o = 65+0,794 = 65,794 cm  
h = 65 cm  
d = 65 + 0,794x2 = 66,588 cm  
a_w = h_c.t_w/b_{fc}.t_{fc} = 65x0,47/20x0,794 = 1,924

$$ r_{t} = \dfrac{20}{\sqrt{12\left(\dfrac{65{,}794}{66{,}588} + \dfrac{1{,}924}{6} \times \dfrac{65^{2}}{65{,}794 \times 66{,}588}\right)}} = 5{,}06 $$

$$ L_{p} = 492 \times 5{,}06 \times \sqrt{\dfrac{1}{235}} = 162{,}4\text{ cm} $$

$$ L_{r} = 390.000\,r_{t}\dfrac{1}{F_{L}}\sqrt{\left(\dfrac{c\,J}{S_{xc}h_{o}}\right) + \sqrt{\left(\dfrac{c\,J}{S_{xc}h_{o}}\right)^{2} + 6{,}76\left(\dfrac{F_{L}}{E}\right)^{2}}} \qquad \text{Ec. (F.4-8)*} $$

siendo  
c = 1,0 para secciones doble te  
J = Σ (l_i t_i^3)/3 = 2x20x0,794^3 + 65x0,47^3 = 26,77 cm^4  
S_{xc} = 1355,5 cm^3  
h_o = 65,794 cm  
F_L = 121 MPa

$$ L_{r} = 390000 \times 5{,}06 \times \dfrac{1}{121}\sqrt{\left(\dfrac{1 \times 26{,}77}{1355{,}5 \times 65{,}794}\right) + \sqrt{\left(\dfrac{1 \times 26{,}77}{1355{,}5 \times 65{,}794}\right)^{2} + 6{,}76\left(\dfrac{121}{200000}\right)^{2}}} = $$

**L_r = 711,2 cm**

Se colocan cruces de San Andrés como se indica en la Figura Ej.14-12 L_b= 200 cm

Resulta L_p < L_b < L_r La Resistencia Nominal es:

$$ M_{n} = C_{b} \cdot \left[R_{pc}M_{xc} - (R_{pc}M_{xc} - F_{L}S_{x}10^{-3})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \qquad \text{Ec. (F.4-2)} $$

$$ M_{n} = 1{,}0 \times \left[1{,}069 \times 318{,}5 - (1{,}069 \times 318{,}5 - 121 \times 1355{,}5 \times 10^{-3})\left(\dfrac{200 - 162{,}4}{711{,}2 - 162{,}4}\right)\right] = 328{,}4\text{ kNm} $$

M_n = 328,4 kNm (Ej.14-2).

- No son aplicables los Estados Límites de Fluencia del ala comprimida (por ser sección no compacta) y Fluencia del ala traccionada (sección doblemente simétrica). De (Ej. 14-1) y (Ej. 14-2) la menor Resistencia Nominal corresponde al Estado Límite de pandeo del ala comprimida. Por ello según Sección F.4 la Resistencia Nominal a flexión de la viga es:

**M_n = 317,9 kNm**

- Según Sección F.1(1) la Resistencia de Diseño M_d = φ. M_n = 0,9 x317,9 = 286,1 kN m

**M_d = 286,1 kNm > M_u = 280,8 kNm VERIFICA**

**CORTE**

Según Sección G.1: V_d = φ_v V_n Ec. (G.1-1)

Según Sección G.2.1: V_n = 0,6. F_{yw}. A_w. C_v. (10)^{-1} Ec. (G.2-1)

$$ \text{Cuando} \quad (h/t_{w}) > 613\sqrt{k_{v}/F_{yw}} \qquad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} \qquad \text{Ec. (G.2-5)*} $$

$$ (65/0{,}47) = 138{,}3 > 613\sqrt{5/235} = 89{,}41 \qquad C_{v} = \dfrac{302.000 \times 5}{(138{,}3)^{2} \times 235} = 0{,}336 $$

V_n = 0,6x235x65x0,47x0,336x0,1 = 144,7 kN

La Resistencia de Diseño V_d = φ_v V_n = 0,9x144,7 kN = 130,3 kN > V_u = 78,6 kN VERIFICA

**CARGAS CONCENTRADAS (Sección J-10)**

No se verifica a cargas concentradas debido a la forma de apoyo de la viga V_2 en V_3.  
(Igual que V_1 en V_2) (Figura Ej.14-3)

**VERIFICACIÓN ESTADOS LÍMITES DE SERVICIO**

DEFORMACIONES ( Capítulo L, Sección L.3)

Acciones: -Peso propio g = 0,50 kN/m  
Nominales - reacción de viga P_D =5 kN

**P_L = 15 kN**

Aplicando Sección B.2.3, la combinación Crítica a aplicar es la Ec.(B.2-8).

P_n = D + L = 5 +15 = 20 kN  
g_n = D = 0,5 kN/m

Las cargas actuantes en servicio sobre la viga se indican en la Figura Ej.14-6.

**M_{máx. P} = 180 kN m**

![](figuras/fig-p092-4.jpg)

*Descripción de la figura:* viga V2 de 1200 cm con las cargas de servicio: cinco cargas concentradas $P_n$ = 20 kN cada 200 cm y carga uniforme $g_n$ = 0,50 kN/m.

**Figura Ej.14-6**

La flecha máxima resulta:

$$ f_{máx} = \dfrac{M_{máxP} \cdot L^{2}}{9{,}81 \cdot E \cdot I_{x}} + \dfrac{5}{384} \cdot \dfrac{q \cdot L^{4}}{E \cdot I_{x}} = \dfrac{180 \times (1200)^{2} \times (10^{3})}{9{,}81 \times 200000 \times 45129} + \dfrac{5}{384} \cdot \dfrac{0{,}50 \times (10^{-1}) \times (1200)^{4}}{200.000 \times 45129} $$

$$ f_{máx} = 3{,}08 \text{ cm} \approx \dfrac{L}{390} < \dfrac{L}{250} \text{ (de Tabla L.3-1)} \;\Rightarrow\; \text{VERIFICA} $$

**III – DIMENSIONAMIENTO DE LA VIGA V_3**

Acciones Nominales: g_1 = 1,2 kN/m P_{G1} = 15,5 kN

**g_2 = 1 kN/m P_{L1} = 37,5 kN**  
**L_1 = 3 kN/m P_{L2} = 50 kN**

Se aplica la Sección B.2.2. La Combinación crítica es la (B.2-2)

q_{u1} = 1,2 x (1,2 + 1 ) + 1,6 x 3 = 7,44 kN/m  
q_{u2} = 1,2 x 1,2 = 1,44 kN/m  
P_{u1} = 1,2 x15,5 + 1,6 x 37,5 = 78,6 kN  
P_{u2} = 1,6 x 50 = 80 kN

![](figuras/fig-p093-3.jpg)

*Descripción de la figura:* viga V3 simplemente apoyada de 2000 cm. Arriba, cargas nominales: $g_1$ en toda la luz; $g_2$ y $L_1$ en los 500 cm de cada extremo; $P_2$ a 250 cm y $P_1$ a 500 cm de cada apoyo. Al medio, cargas mayoradas $q_{u1}$ (500 cm de cada extremo), $q_{u2}$ (tramo central), $P_{u1}$ y $P_{u2}$. Abajo, los diagramas, simétricos. Dimensiones en cm.

| Sección (desde el apoyo) | M (kNm) | V (kN) |
|---|---|---|
| Apoyo | 0 | 203 |
| 250 cm (carga $P_{u2}$) | 484,25 | 184,4 a la izquierda; 104,4 a la derecha |
| 500 cm (carga $P_{u1}$) | 722 | 85,8 a la izquierda; 7,2 a la derecha |
| 1000 cm (centro) | 740 | 0 |

**Figura Ej.14-7**

Solicitaciones Requeridas:

**Momento Requerido M_u = 740 kNm**  
**Corte Requerido V_u = 203 kN**

Se dimensiona una viga armada de alma esbelta a flexión y se verifica a corte. Aplicamos Capítulo F; Capítulo G, Capítulo J y Anexo 1.

**PREDIMENSIONADO**

- Alma

Se puede utilizar para predimensionar la fórmula que recomienda Salmon y Johnson “Steel Structures “ Pág. 714.

$$ \text{Seleccionamos } \lambda_{w} > \lambda_{rw} \text{ (alma esbelta) con } \lambda_{rw} = \dfrac{2550}{\sqrt{F_{y}}} = \dfrac{2550}{\sqrt{235}} = 166{,}34 $$

$$ \text{Seleccionamos } \lambda_{w} = 180 \qquad h = \sqrt[3]{\dfrac{3 \cdot M_{u} \cdot \lambda_{w}}{2 \cdot F_{y}}} = \sqrt[3]{\dfrac{3 \times 740 \times (10^{3}) \times 180}{2 \times 235}} = 94{,}8 \text{ cm} $$

$$ \text{Se adopta} \quad h_{w} = 95 \text{ cm} \;\Rightarrow\; t_{w} = \dfrac{h_{w}}{\lambda_{w}} = \dfrac{95 \text{ cm}}{180} = 0{,}53 \text{ cm} $$

Se adopta como placa de alma h_w = 95 cm t_w = 0,476 cm (3/16 ″)

- Ala

Se puede tomar (G. Troglia “Estructuras Metálicas”, Pag.249)

b_f ≅ 0,3.h_w = 28,5 cm ⇒ Se adopta b_f = 35 cm.

Se adopta como criterio de Proyecto un ala compacta. λ_f ≤ λ_{pf}

Aplicando Tabla B-4.1b(\*) - caso 12

$$ \lambda_{pf} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} = 11{,}08 \;\Rightarrow\; t_{f\,min} = \dfrac{\dfrac{35}{2}}{11{,}08} = 1{,}579 $$

**Se adopta t_f = 1,588 cm (5/8”)**

Se verifica la compacidad del Alma (WLB)

Aplicando Tabla B-4.1b (\*) - caso 16

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{95}{0{,}476} = 199 < 260 \text{ (Sección F.13.2)} $$

λ_w = 199 > λ_{rw} = 166,34 (alma esbelta)

Con lo cual la sección queda predimensionada:

**A_g = 156,38cm^2**  
**I_x = 293.292 cm^4**  
**S_{xt}= S_{xc}= 5.974 cm^3**

![](figuras/fig-p095-1.jpg)

*Descripción de la figura:* sección doble Te armada de V3: alas de $b_f$ = 35 y $t_f$ = 1,588, alma de $h_w$ = 95 y $t_w$ = 0,476. Dimensiones en cm.

**Figura Ej.14-8**

**FLEXIÓN**

Estados Límites (Sección F.5)

Siendo sección simétrica no se analiza el Estado Límite de Fluencia del Ala traccionada.

III- 1) Estado Límite de Pandeo del ala comprimida (Sección F.5.3)

Siendo el ala compacta (λ_f ≤ λ_{pf}) no es aplicable el Estado Límite

III- 2) Estado Límite de Pandeo lateral Torsional (Sección F.5.2)

L_b = 1000 cm ( tramo central)

M_n = R_e R_{pg}F_{cr}S_{xc} (10)^{-3} Ec. (F.5-2)

**R_e = 1,0**

$$ R_{pg} = 1 - \dfrac{a_{w}}{1200 + 300a_{w}}\left(\dfrac{h_{c}}{t_{w}} - 2.550\sqrt{\dfrac{1}{F_{crf}}}\right) \le 1{,}0 \qquad \text{Ec. (F.5-6)*} $$

h_c = 95 cm (sección doble simetría)  
h_o = 95+1,588 = 96,588 cm  
d = 95+2x1,588 =98,176

$$ a_{w} = \dfrac{h_{c}t_{w}}{b_{fc}t_{fc}} = \dfrac{95 \times 0{,}476}{35 \times 1{,}588} = 0{,}814 < 10 $$

$$ r_{t} = \dfrac{b_{fc}}{\sqrt{12\left(\dfrac{h_{o}}{d} + \dfrac{a_{w}}{6}\dfrac{h^{2}}{h_{o}d}\right)}} = \dfrac{35}{\sqrt{12\left(\dfrac{96{,}588}{98{,}176} + \dfrac{0{,}814}{6} \times \dfrac{95^{2}}{96{,}588 \times 98{,}176}\right)}} = 9{,}58 \text{ cm} \qquad \text{Ec. (F.4-10)} $$

$$ L_{p} = 492\,r_{t} \cdot \sqrt{\dfrac{1}{F_{yf}}} = 492 \times 9{,}58 \times \sqrt{\dfrac{1}{235}} = 307{,}4 \text{ cm} \qquad \text{Ec. (F.5-5a)} $$

$$ L_{r} = 1.405\,r_{t} \cdot \sqrt{\dfrac{1}{F_{yf} - F_{r}}} = 1.405 \times 9{,}58 \times \sqrt{\dfrac{1}{235 - 114}} = 1.223{,}6 \text{ cm} \qquad \text{Ec. (F.5-5a)*} $$

Resulta L_p = 307,4 cm < L_b = 1000 cm < L_r = 1223,6 cm

$$ F_{cr} = C_{b}\left[F_{yf} - (F_{yf} - F_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \le F_{yf} \qquad \text{Ec. (F.5-3)} $$

C_b ≈ 1 (ver Figura Ej.14-7 ) Diagrama M en tramo central prácticamente uniforme.

$$ F_{cr} = 1 \times \left[235 - (235 - 114)\left(\dfrac{1000 - 307{,}4}{1223{,}6 - 307{,}4}\right)\right] = 143{,}5\text{ MPa } < 235\text{ MPa} $$

Luego resulta la tensión crítica del ala para Pandeo Lateral-torsional $F_{crf}$ = 143,5 MPa < $F_{yf}$

$$ R_{pg} = 1 - \dfrac{0{,}814}{1200 + 300 \times 0{,}814}\left(\dfrac{95}{0{,}476} - 2.550\sqrt{\dfrac{1}{143{,}5}}\right) = 1{,}007 > 1{,}0 \;\Rightarrow\; R_{pg} = 1{,}0 \qquad \text{Ec. (F.5-6)*} $$

La Resistencia Nominal para el Estado Límite analizado resulta

M_n = R_e R_{pg}F_{cr}S_{xc} (10)^{-3} = 1x1x143,5x5.974x0,001 = 857,2 kNm Ec. (F.5-2)

III- 3) Estado Límite de Fluencia del ala comprimida (Sección F.5.1)

M_n = R_e R_{pg}F_{yf} S_{xc} (10)^{-3} Ec. (F.5-1)

Siendo el ala compacta se alcanza la tensión de Fluencia F_{yf} por lo que el Mometo Nominal resulta mayor que para el Estado Límite de Pandeo Lateral-torsional.

De III-1, III-2 y III-3 la menor tensión Crítica y por ende el menor Momento Nominal corresponden al Estado Límite de Pandeo Lateral-torsional.

**La Resistencia Nominal es M_n = 857,2 MPa**

La Resistencia de Diseño a Flexión es (Sección F.1):

M_d = φ_b.M_n = 0,9x857,2 = 771,4 kNm > M_u = 740 kNm VERIFICA A FLEXIÓN

**CORTE**

Según Sección G.1 V_d = φ_v V_n Ec. (G.1-1)

Según Sección G.2.1 V_n = 0,6.F_{yw}.A_w. C_v. (10)^{-1} Ec. (G.2-1

$$ \text{Cuando} \quad (h/t_{w}) > 613\sqrt{k_{v}/F_{yw}} \qquad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} \qquad \text{Ec. (G.2-5)*} $$

$$ (95/0{,}476) = 199{,}5 > 613\sqrt{5/235} = 89{,}41 \qquad C_{v} = \dfrac{302.000 \times 5}{(199{,}5)^{2} \times 235} = 0{,}161 $$

V_n = 0,6x235x95x0,476x0,161x0,1 = 102,9 kN y la Resistencia de Diseño es:

V_d =φ_vV_n = 0,9x102,9 kN = 92,7 kN < V_u = 203 kN NO VERIFICA

Desde al apoyo hasta una sección ubicada entre los puntos de aplicación de las carga P_2 y P_1 el corte requerido supera la resistencia al corte de la sección. Para aumentarla se colocarán rigidizadores transversales.  
Se ubica la sección desde donde el corte requerido es igual o menor a la Resistencia de Diseño (V_u ≤ V_d):

x_1 = 2,50 + (104,4 – 92,7)/7,44 = 4,08 m = 408 cm

En el tramo central de la viga entre las secciones ubicadas a 408 cm desde cada apoyo no es necesario colocar rigidizadores (Sección G.2.2)  
Por razones prácticas se plantea para todo el tramo donde se colocarán rigidizadores igual separación entre ellos. Por ello se determinará la separación necesaria a_{mín} con el corte máximo.

$$ V_{nec} = \dfrac{V_{u}}{\phi_{v}} = \dfrac{203}{0{,}9} = 225{,}6 \text{ kN} \qquad \text{Se hace } V_{n} = 225{,}6 \text{ kN} = 0{,}6 \cdot F_{yw} \cdot A_{w} \cdot C_{v} \cdot (10)^{-1} \tag{Ej. 14-3} $$

Remplazando en la Ecuación (Ej.14-3) el valor de C_v dado por la Ecuación (G.2-5)\* y despejando el k_v resulta:

$$ k_{v} = \dfrac{\left(h/t_{w}\right)^{2} \cdot V_{n}}{18120 \cdot A_{w}} = \dfrac{\left(95/0{,}476\right)^{2} \times 225{,}6}{18120 \times 95 \times 0{,}476} = 10{,}96 $$

siendo:

$$ k_{v} = 5 + \dfrac{5}{\left(a/h\right)^{2}} \quad \qquad \text{Ec. (G.2-6)} \;\Rightarrow\; 10{,}96 = 5 + \dfrac{5}{\left(a/95\right)^{2}} \;\Rightarrow\; a_{min} = 87 \text{ cm} $$

A los fines de hacer coincidir un rigidizador con la ubicación de la carga P_2 se divide el tramo de 250 cm en tres partes.  
Resulta a = 250/3 = 83,33 cm < a_{mín} = 87 cm

**Se adopta a = 83,33 cm**

Con dos paños mas rigidizados se llega a una sección ubicada a

x_a = 250 + 2x83,33 = 417 cm > x_1 = 408 cm VERIFICA ZONA RIGIDIZADA

Dimensionamiento de los rigidizadores transversales (Sección G.2.2)

Se colocaran los rigidizadores de un lado del alma.

$$ \text{Para Corte} \;\Rightarrow\; I_{st} \ge a \cdot t_{w}^{3} \cdot j \qquad \text{Ec. (G.2-7)} $$

$$ j = \dfrac{2{,}5}{\left(a/h\right)^{2}} - 2 = \dfrac{2{,}5}{\left(83{,}33/95\right)^{2}} - 2 = 1{,}25 > 0{,}5 \;\Rightarrow\; j = 1{,}25 \qquad \text{Ec. (G.2-8)} $$

$$ I_{st} \ge 83{,}33 \times (0{,}476)^{3} \times 1{,}25 = 11{,}24 \text{ cm}^{4} \qquad I_{st} = (h_{st}^{3} \cdot t_{st})/3 $$

$$ \text{fijando } t_{st} = 0{,}476 \text{ cm} \;\Rightarrow\; h_{st} = \sqrt[3]{\dfrac{3 \cdot I_{st}}{t_{st}}} = \sqrt[3]{\dfrac{3 \times 11{,}24}{0{,}476}} = 4{,}14 \text{ cm} $$

Se adoptan Rigidizadores h_{st} = 5 cm (2″) t_{st} = 0,476 cm c/ 83,33 cm

**Figura Ej.14-9**

![](figuras/fig-p098-5.jpg)

*Descripción de la figura:* rigidizador transversal de 5 cm de ancho y 0,476 cm de espesor soldado de un solo lado del alma.

CARGAS CONCENTRADAS (Sección J.10)

Se debe verificar en dos secciones la acción de cargas concentradas:

(1) Apoyo  
(2) En Tramo la sección donde actúa P_2

**(1) APOYO**

Debido a la reacción de apoyo de la viga deben verificarse los siguientes Estados Límites:

(1 -a) Fluencia local del alma (Sección J.10.2)

$P_u$ = 203 kN (reacción)

$$ R_{n} = (2{,}5k + N) \cdot F_{yw} \cdot t_{w} \cdot (10^{-1}) \qquad \text{Ec. (J.10-3)} $$

Considerando que la viga V_3 apoya 20 cm en el Tabique.

$$ \left.\begin{array}{l} N = 20 \text{ cm} \\ k = t_{f} + 0{,}5 \end{array}\right\} \quad R_{n} = (2{,}5 \times 2{,}08 + 20) \times 235 \times 0{,}476 \times (10^{-1}) = 282{,}1 \text{ kN} $$

Resistencia de Diseño R_d = φ.R_n =1x 282,10 kN = 282,1 > P_u = 203 kN ⇒ VERIFICA

(1-b) Pandeo localizado del alma (Sección J.10.3 - caso b)

P_u = 203 kN (reacción)

$$ \dfrac{N}{d} = \dfrac{20}{98{,}176} = 0{,}204 > 0{,}2 $$

$$ R_{n} = 17{,}9\,t_{w}^{2} \cdot \left[1 + \left(\dfrac{4 \cdot N}{d} - 0{,}2\right) \cdot \left(\dfrac{t_{w}}{t_{f}}\right)^{1{,}5}\right] \cdot \sqrt{\dfrac{F_{yw} \cdot t_{f}}{t_{w}}} \qquad \text{Ec. (J.10-5b)*} $$

$$ R_{n} = 17{,}9 \times (0{,}476)^{2} \times \left[1 + \left(\dfrac{4 \times 20}{98{,}176} - 0{,}2\right)\left(\dfrac{0{,}476}{1{,}588}\right)^{1{,}5}\right] \times \sqrt{\dfrac{235 \times 1{,}588}{0{,}476}} = 125{,}02 \text{ kN} $$

Resist. de diseño R_d = φ.R_n=0,75x125,02= 93,8 kN < P_u =203 kN NO VERIFICA

Se deben colocar rigidizadores. Se aplica la Sección J.10.8 (Figura Ej. 14-10)

$$ \text{(1)} \quad h_{st} + \dfrac{t_{w}}{2} \ge \dfrac{1}{3} \cdot b_{f} \;\Rightarrow\; h_{st\,min} = \dfrac{1}{3} \cdot b_{f} - \dfrac{t_{w}}{2} = \dfrac{1}{3} \times 35 - \dfrac{0{,}476}{2} = 11{,}43 \text{ cm} $$

Se adopta h_{st} = 11,43 cm (4 1/2 ″)

$$ \text{(2)} \quad t_{st} \ge \dfrac{t_{f}}{2} \;\Rightarrow\; t_{s\,min} = \dfrac{1{,}588}{2} = 0{,}794 $$

Se adopta t_{st} = 0,794 cm (5/16″)

$$ \dfrac{h_{st}}{t_{st}} \le 0{,}56 \cdot \sqrt{\dfrac{E}{F_{yw}}} = 0{,}56 \times \sqrt{\dfrac{200000}{235}} = 16{,}33 \;\Rightarrow\; \dfrac{11{,}43}{0{,}794} = 14{,}4 < 16{,}33 \quad \text{VERIFICA} $$

![](figuras/fig-p099-7.jpg)

*Descripción de la figura:* planta del apoyo: dos pares de rigidizadores, a ambos lados del alma, en los extremos del apoyo de 20 cm; cada rigidizador mide 11,43 cm de ancho y 0,794 cm de espesor.

**Figura Ej. 14-10**

**Figura Ej.14-10**

**Verificación de los rigidizadores como columnas**

Aplicación de la Sección J.10.8 y Secciones E.1 y E.3.  
Para rigidizador extremo.

Longitud de pandeo k.h =0,75 x 95 = 71,25 cm  
Area transversal: A_g = (11,43 x 0,794)x2 + 12 x 0,476x0,476 = 20,87 cm^2

$$ \text{Momento de inercia} \quad I = \dfrac{(11{,}43 \times 2 + 0{,}476)^{3} \times 0{,}794}{12} = 840{,}8 \text{ cm}^{4} $$

$$ \text{Radio de giro} \qquad r = \sqrt{\dfrac{I}{A_{g}}} = \sqrt{\dfrac{840{,}8}{20{,}87}} = 6{,}35 $$

$$ \lambda_{c} = \dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}}\left(\dfrac{k \cdot h}{r}\right) = \dfrac{1}{\pi}\sqrt{\dfrac{235}{200000}}\left(\dfrac{71{,}25}{6{,}35}\right) = 0{,}123 < 1{,}5 $$

$$ F_{cr} = (0{,}658^{\lambda_{c}^{2}}) \cdot F_{y} = (0{,}658)^{0{,}123^{2}} \times 235 = 233{,}5\text{ MPa} $$

P_n = F_{cr}. A_g. (10^{-1}) = 233,5 x 20,87x (10^{-1}) = 487,3 kN

Resistencia de Diseño:

P_d = φ_c.P_n = 0,85x 487,3 kN = 414,2 kN > P_u = (203/2) = 101,5 kN ⇒ VERIFICA

**(2) TRAMO**

La fuerza P_{u2} está actuando sobre el ala inferior de la viga. Corresponde analizar:

(2-a) Flexión local del ala (Sección J.10.1)

**P_u = 80 kN**

R_n = 0,625. t_f^2.F_{yf} = 0,625x1,588^2x235 = 370,3 kN

La Resistencia de Diseño R_d = φ. R_n= 0,9x370,3 = 333,3 kN > P_u = 80 kN VERIFICA

En base a lo desarrollado se adopta para la V_3 el siguiente esquema de rigidizadores transversales.

![](figuras/fig-p100-4.jpg)

*Descripción de la figura:* esquema de rigidizadores de V3 desde el apoyo: dos en el apoyo y uno cada 83,33 cm hasta los 417 cm; la carga $P_{u2}$ actúa en el ala inferior a 250 cm del apoyo.

**Figura Ej. 14-11**

El esquema general de la estructura del entrepiso para el caso I-B (entrepiso no provee arriostramiento lateral) se muestra en la Figura Ej.14-12

![](figuras/fig-p101-1.jpg)

*Descripción de la figura:* planta del entrepiso para el caso I-B: la misma de la Figura Ej. 14-1 con montantes M, tensores, tensor T1 a mitad de las V1 y cruces de San Andrés en los paños de 200 cm × 250 cm de los dos sectores de 500 cm; en el corte se indican las barras T2 en los niveles de las V2. Acero F 24, $F_y$ = 235 MPa. Dimensiones en cm.

**Figura Ej. 14-12**

M actúa como montante ante el pandeo lateral de V1 y V3  
T1 es un tensor para acortar la longitud lateralmente no arriostrada de V2  
tensor limita la longitud no arriostada de V1  
Las vigas V1 deben tomar la compresión generada por el pandeo lateral de V2 y trasmitirla a los contrafuertes.

Para obtener la fuerza de compresión que deben tomar las vigas V1 se aplican las especificaciones del Apéndice 6, Sección 6.3.1(a)

P_{br} = [0,008. M_u. C_d. (10)^2]/h_o = [0,008x280,8x1x100]/65,794= 3,42 kN

- Hay que verificar la V1 para el caso I-B sometida a flexo compresión con el Capítulo H, Sección H.1.1.

**M_u = 37,5 kNm P_u = 3,42 kN M_d = 37,91 kNm**

Se determina la Resistencia de Diseño a compresión de la Viga V1.(IPN 180)

kL_y = 500/2 = 250 cm; kL_x = 500 cm; r_y = 1,71 cm; r_x = 7,2 cm

λ_y = (250/1,71) = 146,2 > 69,4 = λ_x = (500/7,2) Manda pandeo alrededor de y-y

$$ \lambda_{cy} = \dfrac{1}{\pi} \times 146{,}2 \times \sqrt{\dfrac{235}{200000}} = 1{,}6 > 1{,}5 \qquad F_{cr} = \left[\dfrac{0{,}877}{\lambda_{c}^{2}}\right] \cdot F_{y} = \left[\dfrac{0{,}877}{1{,}6^{2}}\right] \times 235 = 80{,}5 \text{ MPa} $$

P_d = φ_c.F_{cr}.A_g.(10)^{-1}= 0,85x80,5x27,9 x0,1= 190,9 kN

$$ P_{u}/\phi_{c}P_{n} = 3{,}42/190{,}9 = 0{,}02 < 0{,}2 $$

$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \left[\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}}\right] \le 1{,}0 \qquad \text{Ec. (H.1-1b)} $$

$$ \dfrac{3{,}42}{2 \times 190{,}9} + \left[\dfrac{37{,}5}{37{,}91} + 0\right] = 0{,}998 < 1{,}0 \qquad \text{VERIFICA} $$

El tensor debe tomar ambas alas del Perfil IPN 180. (ver Figura Ej. 14-13)

![](figuras/fig-p102-3.jpg)

*Descripción de la figura:* el tensor atraviesa la V1 (IPN 180) a media altura, unido a chapas verticales que toman las dos alas a cada lado del alma.

**Figura Ej. 14-13**
