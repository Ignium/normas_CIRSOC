# Ejemplo 5. Empalme de viga laminada sujeto a flexión y corte. Unión abulonada tipo aplastamiento

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 19–26.*

**EJEMPLO N°5**

Empalme de viga laminada sujeto a flexión y corte. Unión abulonada con unión tipo aplastamiento. Aplicación Capítulos B, D, F, J y H.

**Enunciado**

Dimensionar cubrejuntas y uniones abulonadas del empalme en la viga formada por un perfil IPE 500 sometida a flexión y a corte. El empalme se plantea con cubrejuntas de ala y de alma. La luz de la viga es de 16,00 m, y la sección de empalme se ubica a 4 m del apoyo. El acero del perfil laminado y de la chapa de los cubrejuntas tiene F_y=235 MPa y F_u=370 MPa. Los bulones son del tipo ISO 8.8.  
Las acciones nominales sobre la viga son: D = 2 kN/m y L = 5 kN/m

**1) Determinación de solicitaciones requeridas en la sección de empalme**

![](figuras/fig-p019-1.jpg)

*Descripción de la figura:* viga AB simplemente apoyada de 16 m con carga uniforme $q_u$ y el empalme E a 4 m de A y 12 m de B. Diagramas de corte V (lineal) y de momento M (parabólico) y sección del empalme con cubrejuntas de ala y de alma.

**Figura Ej. 5-1**

Siendo las solicitaciones de flexión y de corte no existen efectos de Segundo Orden por lo que no se consideran imperfecciones iniciales ni reducciones de rigidez en el Análisis Estructural. Se utilizan las ecuaciones de la estática (Sección C.2.1(1)).

De las combinaciones de acciones de la Sección B.2.2 corresponde analizar la (B.2-1) y (B.2-2).

La carga mayorada uniformemente repartida en la viga resulta:

Combinación (B.2-1) q_u= 1,4.D= 1,4 x2 = 2,8 kN/m  
Combinación (B.2-2) q_u= 1,2.D + 1,6.L = 1,2x2 + 1,6x5 = 10,4 kN/m

Los mayores efectos los produce la combinación (B.2-2)

R_{Au} = R_{Bu} = V_u = 10,4 x16 x 0,50 = 83,2 kN  
M_u = 10,4 x 16^2 / 8 = 332,8 kN.m.

M_{Eu} = 83,2 x 4 – 10,4 x 4^2 x 0,5 = 249,6 kN.m  
V_{Eu} = 83,2 – 4 x 10,4 = 41,6 kN

Las características geométricas y mecánicas del perfil IPE 500 según IRAM-IAS U 500-215- 5 son:

![](figuras/fig-p020-1.jpg)

*Descripción de la figura:* perfil IPE 500: $d$ = 500 mm, $b_f$ = 200 mm, $t_f$ = 16 mm, $t_w$ = 10,2 mm.

**Figura Ej. 5-2**

A_g = 116 cm^2 Area del perfil  
I_x = 48200 cm^4 Momento de inercia alrededor del eje x-x  
S_x= 1930 cm^3 Módulo resistente elástico alrededor del eje x-x  
Z_x = 2200 cm^3 Módulo resistente plástico alrededor del eje x-x  
r_x = 20,4 cm radio de giro alrededor del eje x-x  
I_y = 2140 cm^4 Momento de inercia alrededor del eje y-y  
r_y = 4,3 cm radio de giro alrededor del eje y-y

De acuerdo al segundo párrafo de la Sección J.6., se dimensionará el cubrejunta de alma para el corte total (V_{Eu}) y para el momento M_w y el cubrejunta de ala para el momento M_f siendo M_w la parte de momento M_{Eu} que toma el alma del perfil IPE y M_f la parte de momento M_{Eu} que toman las alas del Perfil IPE. Además se verifica que:  
M_{Eu} = 249,6 > 0,5. M_u = 166,4 kN.m; y V_{EU} = 41,6 kN = 0,50. V_u = 41,6 kN.

M_f = M_{Eu}. (I_f / I_x)  
I_f= momento de inercia de las alas

$$ I_{f} = 2 \cdot \left[b \cdot t_{f} . \left(\dfrac{d}{2} - \dfrac{t_{f}}{2}\right)^{2} + \dfrac{b \cdot t_{f}^{3}}{12}\right] = 2 \times \left[20 \times 1{,}6 \times \left(\dfrac{50}{2} - \dfrac{1{,}6}{2}\right)^{2} + \dfrac{20 \times 1{,}6^{3}}{12}\right] = 37495 \text{ cm}^{4} $$

M_w = M_{Eu}. (I_w / I_x)

siendo I_w = I_x – I_f = 48200 – 37495 = 10 705 cm^4

Por lo tanto:

$$ M_{f} = 249{,}6 \times \dfrac{37495}{48200} = 194{,}17 \text{ kN.m} $$

$$ M_{w} = 249{,}6 \times \dfrac{10705}{48200} = 55{,}43 \text{ kN.m} $$

2) Dimensionamiento del cubrejunta de ala (Figura Ej. 5-3)

![](figuras/fig-p021-1.jpg)

*Descripción de la figura:* sección del empalme: cubrejuntas de ala de ancho $b^c_f$ y espesor $t^c_f$, y dos cubrejuntas de alma de altura $h^c_w$ y espesor $t^c_w$.

**Figura Ej. 5-3**

Se puede tomar conservadoramente, que la fuerza que pasa a través del ala es

$$ N_{f} = \dfrac{M_{f}}{d} $$

Se predimensiona el espesor del cubrejunta de ala ($t^c_f$) igual a 1,27 cm.

Con d=50 cm y M_f=194,17 kN.m

$$ N_{f} = \dfrac{194{,}17}{0{,}50} = 388{,}3 \text{ kN} $$

Se proponen 2 filas de 4 bulones cada una

- Para el Estado Límite de fluencia en la sección bruta (Sección D.2.(a)), la mínima área bruta necesaria A_g es:

$$ A_{g} = \dfrac{N_{f} \cdot 10}{\phi_{t} \cdot F_{y}} \qquad \text{de Ec. (D.2-1)} $$

$$ A_{g} = \dfrac{388{,}3 \times 10}{0{,}9 \times 235} = 18{,}36 \text{ cm}^{2} $$

- Para el Estado Límite de rotura en la sección neta (Sección D.1.(b)), la mínima área neta efectiva necesaria es:

$$ A_{e} = \dfrac{N_{f} \cdot 10}{\phi_{t} \cdot F_{u}} \qquad \text{de Ec. (D.2-2)} $$

$$ A_{e} = \dfrac{388{,}3 \times 10}{0{,}75 \times 370} = 13{,}99 \text{ cm}^{2} \tag{Ej. 5-1} $$

Siendo A_g = $b^c_f$. $t^c_f$ = 18,36 cm^2, entonces para $t^c_f$ = 1,27 cm, resulta  
$b^c_f$ = 18,36/1,27= 14,5 cm.

Se adopta por distribución de bulones $b^c_f$= 16 cm.  
Se predimensiona la unión abulonada con dos filas de 4 bulones de diámetro 16 mm, calidad ISO 8.8 con agujeros normales. Según Sección B.4.2.2, el diámetro de cálculo (d_{cal}) es 2mm mayor que el diámetro nominal (d_{nom}) del agujero. De Tabla J.3-3 d_{nom}= 18 mm, ⇒ d_{cal}=18+2=20 mm

El área neta A_n = A_g – 2. d_{cal}. $t^c_f$ = 16 x 1,27 – 2 x 2 x 1,27 = 15,24 cm^2

Según Sección D.3.(1) A_e= A_n A_e=15,24 cm^2 > 13,99 cm^2 (VERIFICA)

Se determinan separación y distancias máximas y mínimas (Sección J.3.3., J.3.4 y J.3.5) S_{min}= 3.d = 3x1,6 = 4,8 cm = 48 mm < 50 mm VERIFICA  
s_{máx} = 24 X12,7 X 0,1= 30,48 cm = 304,8 mm ó 300 mm > 50 mm VERIFICA  
d_{bmin} = 1,75. d = 1,75 X1,6 = 2,8 cm = 28 mm < 40 mm VERIFICA.  
d_{bmáx} = 12 X 1,27 = 15,24 cm = 152,4 mm ó 150 mm > 40 mm. VERIFICA

**Se propone una distribución según Figura Ej. 5-4.**

- Verificación del Estado Límite de rotura de bloque de corte (Sección J.4.3.)

Se verifica el cubrejunta por ser su espesor y su ancho menores que los del ala del perfil. Las áreas brutas y netas de corte y tracción son

A_{nv} = 2x(4 + 3 5 5 – 3,5x2) x 1,27 = 30,48 cm^2 área neta de corte

*Nota de transcripción:* el original escribe «3 5 5»; es 3 x 5, como en la línea siguiente.

A_{gv} = 2x(4+3 x 5 ) x 1,27 = 48,26 cm^2 área bruta a corte  
A_{nt} = 2x (3 – 2x 0,5) x 1,27 = 5,08 cm^2 área neta a tracción  
A_{gt} = 2.x3,00 x1,27 = 7,62 cm^2 área bruta a tracción

La Resistencia de Diseño a la rotura de bloque de corte se determina de acuerdo a la siguiente ecuación:

$$ \phi \cdot R_{n} = \phi [(0{,}6F_{u}A_{nv} + U_{bs}F_{u}A_{nt})(10^{-1}) \le (0{,}6F_{y}A_{gv} + U_{bs}F_{u}A_{nt})(10^{-1})] \qquad \text{Ec. (J.4-5)} $$

U_{bs}= 1,0 (tracción uniforme) φ = 0,75

$$ \left[(0{,}6 \times 370 \times 30{,}48 + 1{,}0 \times 370 \times 5{,}08)(10^{-1}) = 864{,}6 \text{ kN}\right] $$

$$ \left[(0{,}6 \times 235 \times 48{,}26 + 1{,}0 \times 370 \times 5{,}08)(10^{-1}) = 868{,}4 \text{ kN} > 864{,}6 \text{ kN}\right] $$

$$ \text{Luego } \phi R_{n} = 0{,}75 \times 864{,}6 \text{ kN} = 648{,}5 \text{ kN } > N_{f} = 388{,}3 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

Rotura de bloque de corte

**3) Verificación de la unión abulonada del ala**

![](figuras/fig-p022-4.jpg)

*Descripción de la figura:* cubrejunta de ala de ancho $b^c_f$ = 160 mm sobre el ala de $b_f$ = 200 mm, con dos filas de cuatro bulones a cada lado del eje del empalme: 40, 50, 50, 50 y 40 mm en la dirección de la fuerza (230 mm en total) y 30 mm del borde del cubrejunta a cada fila, con 50 mm de cada fila al eje.

**Figura Ej. 5-4**

Se verificarán los bulones adoptados como unión tipo aplastamiento. Se propuso 2 dos filas de 4 bulones de diámetro 16 mm, tipo ISO 8.8 (con rosca no excluida del plano de corte). (ver sección J.3.).

- La Resistencia de Diseño al corte es (Sección J.3.6.)

R_d = φ. F_n. A_b .0,1

De tabla J.3.2: φ = 0,75 y F_n = F_{nv} = 330 MPa  
El área del bulón es A_b=2,011 cm^2  
R_d = 0,75 x 330 x 2,011 x 0,1 = 49,8 kN por bulón (Ej. 5-2)

- La Resistencia de Diseño al aplastamiento de la chapa en los agujeros (ver sección J.3.10.) es:

Por ser los agujeros normales y al considerar en el proyecto la deformación alrededor del agujero para cargas de servicio (deformación no permitida), se adopta la siguiente ecuación (Sección J.3.10(a))

R_d = φ.R_n φ = 0,75  
R_n = 1,2. L_c. t. F_u. 0,1 ≤ 2,4. d. t. F_u. 0,1 por cada bulón Ec. (J.3-6a)

Para bulón extremo:

R_n = 1,2x(4 – 0,5x1,8)x1,27 x 370x 0,1= 174,80 kN < 180,44 = 2,4 x 1,6 x1,27x370 x 0,1

R_d = 0,75x174,80 = 131,1 kN (Ej. 5-3)

Para bulones internos:

R_n = 1,2 x (5 – 1,8)x1,27x 370x 0,1= 180,44 kN = 180,44 = 2,4x1,6 x1,27x370 x 0,1

R_d = 0,75x180.44 = 135,3 kN (Ej. 5-4)

La Resistencia efectiva de cada bulón es la menor entre la Resistencia al corte y la Resistencia al aplastamiento de la chapa

Para bulón extremo De (Ej. 5-2) y (Ej. 5-3) R_{d1} = 49,8 kN  
Para bulones internos De (Ej. 5-2) y (Ej. 5-4) R_{d2} = 49,8 kN

Para la unión la Resistencia Efectiva del grupo de bulones es la suma de las Resistencias efectivas de los bulones individuales. (Sección J.3.10).

$$ R_{d} = 2 \cdot R_{d1} + 6 \cdot R_{d2} = 2 \times 49{,}8 + 6 \times 49{,}8 = 398{,}4 \text{ kN } > N_{f} = 388{,}3 \text{ kN} \;\Rightarrow\; \text{VERIFICA} $$

**4) Dimensionamiento del cubrejunta de alma**

Según Sección J.7., debe cumplirse la siguiente relación de momentos de inercia del perfil y los cubrejuntas:

$$ \dfrac{I_{w}}{I_{f}} = \dfrac{I_{w}^{c}}{I_{f}^{c}} $$

Los momentos de inercia del perfil son: I_w = 10705 cm^4 e I_f = 37495 cm^4  
El momento de inercia de los cubrejuntas de ala despreciando el momento de inercia propio resulta:  
I_f ≅ 2x16x1,27x(25+1,27.0,5)^2 = 26706,7 cm^4.

Entonces el momento de inercia del cubrejunta de alma resulta igual a:

$$ I_{w}^{c} = \dfrac{I_{w}}{I_{f}} \cdot I_{f}^{c} = \dfrac{10705}{37495} \times 26706{,}7 \cong 7625 \text{ cm}^{4} $$

Se adoptan 2 cubrejuntas de espesor $t^c_w$ = 7,95 mm = 0,795 cm. La altura mínima necesaria resulta:

$$ h_{w}^{c} = \sqrt[3]{\dfrac{I_{w}^{c} \cdot 12}{2 \cdot t_{w}^{c}}} = \sqrt[3]{\dfrac{7625 \times 12}{2 \times 0{,}795}} \cong 38{,}61 \text{ cm} $$

Se adopta $h^c_f$ = 39 cm < distancia entre inicios de radios de encuentro ala-alma. = 42,6 cm Se deberá verificar a flexión y corte la sección crítica del cubrejunta (Ver Punto 6).

**5) Dimensionamiento de la unión abulonada del alma**

Se propone el siguiente esquema de unión: 4 bulones iguales a los utilizados en el ala

![](figuras/fig-p024-4.jpg)

*Descripción de la figura:* cubrejunta de alma de 390 mm de alto con cuatro bulones a cada lado del eje del empalme, en dos filas y dos columnas: 50 mm al borde superior, 290 mm entre filas (145 + 145 respecto del centro de gravedad CG) y 50 mm al borde inferior; 40, 180 y 40 mm en horizontal (260 mm), con las columnas a 90 mm del CG.

**Figura Ej. 5-5**

De acuerdo a Sección (1) del Ejemplo Nº5, las fuerzas a transmitir son V_{Eu} = 41,6 kN y  
M_{Ew} = 55,43 kNm al centro del empalme. Se adopta la distribución de la Figura Ej.5-5. Al centro de gravedad de la unión (CG), resulta

**V_{Eu} = 41,6 kN**

M_{wg} = M_{Ew} + V_{Eu}. 0,13 = 55,43 + 41,6 x 0,13 = 60,84 kNm.

Se utiliza Análisis Elástico Lineal para obtener las solicitaciones requeridas en los bulones (Sección J.1.1.)

La fuerza de corte por bulón es:

$$ P_{Vi} = \dfrac{V_{Eu}}{n_{b}} = \dfrac{41{,}6}{4} = 10{,}4 \text{ kN} $$

La fuerza a transmitir debida al momento depende de las distancias de los bulones al centro de gravedad de la unión:

$$ e_{i} = e_{imax} = \sqrt{9^{2} + 14{,}5^{2}} \cong 17{,}07 $$

$$ P_{Mi} = \dfrac{M_{w} \cdot e_{imax}}{\sum e_{i}^{2}} = \dfrac{60{,}84 \times 17{,}07 \times 100}{4 \times 17{,}07^{2}} = 89{,}6 \text{ kN} $$

La acción resultante sobre el bulón resulta aplicando el teorema del coseno:

$$ P_{R} = \sqrt{P_{Vi}^{2} + P_{Mi} \text{ [sic]} + 2 \cdot P_{Vi} \cdot P_{Mi} \cdot \cos(\alpha)} = \sqrt{10{,}4^{2} + 89{,}6^{2} + 2 \times 10{,}4 \times 89{,}6 \times \cos(58{,}17)} = 95{,}5 \text{ kN} $$

*Nota de transcripción:* en la primera raíz el original omite el cuadrado de $P_{Mi}$; la cuenta lo tiene.

Para bulón diámetro 16 mm, las Resistencias de Diseño son:

- La Resistencia de Diseño a corte por bulón es (siendo dos las secciones de corte) (Sección J.3.6.)

R_d = φ. R_n = φ. F_n. A_b .0,1 = 0,75 x 320 x2,011x2x 0,1 = 96,53 kN por bulón (Ej. 5-5)

- La Resistencia de Diseño al Aplastamiento de la chapa en los agujeros (ver Sección J.3.10.) es:

2t_w^c= 2. 0,795 = 1,59 cm t_w= 1,02 cm < 1,59 cm (corresponde espesor del perfil)

Por ser los agujeros normales y al considerar en el proyecto la deformación alrededor del agujero para cargas de servicio (deformación no permitida), se adopta la siguiente ecuación (Sección J.3.10(a))

R_d = φ.R_n φ = 0,75  
R_n = 1,2. L_c. t. F_u. 0,1 ≤ 2,4. d. t. F_u. 0,1 por cada bulón Ec.(J.3-6a)

R_n = 1,2 x(4 – 1,8x0,5 )x1,02 x370 x0,1 = 140,4 kN< 144,92 =2,4 x1,6 x1,02x 370 x0,1  
R_d = φ. R_n = 0,75x140,4 = 105,3 kN (Ej. 5-6)

La Resistencia efectiva de cada bulón es la menor entre la Resistencia al corte y la Resistencia al aplastamiento de la chapa

De (Ej. 5-5) R_{d1} = 96,53 kN > P_R = 95,5 kN VERIFICA

De (Ej. 5-6) R_{d2} = 105,3 kN > R_{d1}

**6) Verificación de los cubrejuntas de alma a resistencia**

Están solicitados en la sección crítica a M_u= 60,84 kN V_u= 41,60 kN

Dimensiones según Figura Ej. 5-6

Por simplicidad se pueden descontar los agujeros en tracción y compresión para obtener los parámetros de la sección. Resulta para cada cubrejunta:

A= 27,825 cm^2 I_a= 3.261,3 cm^4 S_x=167,25 cm^3 J= (0,795^3 x 39)/3= 6,53 cm^4  
Z_x= 250,9 cm^3 r_y=0,23 cm

![](figuras/fig-p026-1.jpg)

*Descripción de la figura:* cubrejuntas de alma con ocho bulones: columnas a 18 cm entre sí y 8 cm entre los grupos de cada lado del empalme. La sección crítica pasa por la columna de bulones más cercana al empalme. Corte: 39 cm de altura; 4 cm al borde, agujero de 2 cm, 27 cm, agujero de 2 cm y 4 cm.

**Figura Ej. 5-6**

- Verificación a flexión (Sección F.11) y ANEXO 1

- Para pandeo lateral (Sección F.11.2) para sección rectangular (L_b=8 cm)

$$ \dfrac{0{,}08E}{F_{y}} = \dfrac{16000}{235} = 68{,}08 < \dfrac{L_{b}d}{t^{2}} = \dfrac{8 \times 39}{0{,}795^{2}} = 493{,}7 < 1617 = \dfrac{380000}{235} = \dfrac{1{,}9E}{F_{y}} $$

$$ M_{n} = C_{b}\left[1{,}52 - 0{,}274 \cdot \left(\dfrac{L_{b}d}{t^{2}}\right)\dfrac{F_{y}}{E}\right]M_{y} \le M_{p} \le 1{,}5\,M_{y} \qquad \text{(F.11-2)*} $$

M_p= Z_x. F_y .10^{-3} = 250,9 x 235 x 10^{-3} = 58,96 kN.m

M_y = F_y. S_x. 10^{-3} = 235 x 167,25 x10^{-3} = 39,30 kN.m

Se adopta C_b =1,0

$$ M_{n} = 1 \times \left[1{,}52 - 0{,}274 \times \left(\dfrac{8 \times 39}{t^{2}}\right)\dfrac{F_{y}}{E}\right] \times 39{,}3 = 53{,}5 \text{ kNm} < M_{p} = 58{,}96 \text{ kNm} = 1{,}5\,M_{y} = 58{,}96 \text{ kNm} $$

Luego M_n = 53,5 kNm para un cubrejunta. Para los dos cubrejuntas

M_d = 2. φ. M_n = 2 x 0,9 x 53,5= 96,3 kN.m > M_u= 60,84 kNm (VERIFICA)

- Verificación a corte

Se aplica para secciones rectangulares Sección H.3.3.

La máxima tensión de corte es para cada cubrejunta

La máxima tensión de corte es para cada cubrejunta

$$ f_{uv} = 1{,}5 \cdot \dfrac{V_{u1} \cdot 10}{h_{w}^{c} \cdot t_{w}^{c}} = 1{,}5 \cdot \dfrac{(41{,}60/2) \times 10}{39 \times 0{,}795} = 10{,}06 \text{ MPa} $$

Debe ser f_{uv} ≤ 0,6. φ. F_y Ec. (H.2-5)

0,6. φ. F_y= 0,6 .x 0,9 x 235 =126,9 MPa > 10,06 MPa = f_u (VERIFICA)
