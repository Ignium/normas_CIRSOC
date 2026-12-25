# Ejemplo 19 (nave con entrepiso), parte 8: base de la columna C7–C9

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 57–66.*

**DIMENSIONAMIENTO DE LA BASE DE LA COLUMNA C_7 – C_9 ( base empotrada)**

**Solicitaciones requeridas**

Para la determinación de las dimensiones de la base se plantean las combinaciones de acciones más desfavorables:

- 4b) 1,2. D + 1,3.W + L + 0,5.L_r (flexocompresión más desfavorable para la columna)
- 5b) 0,9. G + 1,3.W (flexotracción más desfavorable para la columna)

Las solicitaciones requeridas resultan  
4b) N_u = -96,37 kN (compresión)  
M_u = 188,69 kN.m  
V_u = 76,71 kN

5b) N_u = 44,08 kN (tracción)  
M_u = 178,02 kN.m  
V_u = 71,12 kN

**Determinación de las dimensiones de la Base**

De acuerdo al Capítulo C, se resolverá el esquema estático de la base con análisis global elástico.  
Las columnas transmiten las solicitaciones al suelo de fundación a través de bases metálicas unidas a bases de Hº Aº o pozos de fundación.  
Se supone la base totalmente rígida. Se plantea el equilibrio estático de acciones y reacciones para obtener las solicitaciones en la base.

- Combinación 5b). ( flexotracción)

La excentricidad de la fuerza requerida resulta:

$$ e = \dfrac{M_{u}}{N_{u}} = \dfrac{178{,}02}{44{,}08} = 4{,}04\text{ m} = 404\text{ cm} $$

Dada la gran excentricidad, se supone en estado último una zona de Hormigón comprimida y plastificada, con una longitud igual a ¼ de la longitud útil de la base (h) en la dirección de la flexión y se colocan pernos de anclaje para tomar las tracciones. (ver esquema en Figura Ej.19-30)  
Se predimensiona la longitud de la base (en la dirección de la flexión): d = 60 cm.  
Con h’ = 5 cm resulta h = d – h’ = 60 – 5 = 55 cm.

Para la resistencia al aplastamiento del hormigón se adopta conservadoramente (Sección J.9.):  
f’_H = 0,60. 0,85. f’_c = 0,51 f’_c  
con  
f’_c = 17 MPa resulta  
f’_H = 0,51. 17 = 8,6 MPa = 0,86 kN/cm^2

Se realiza el equilibrio de momentos:

f’_H. (h/4). b. [ h – ( h/8 )] = N_u. [ e – ( d/2 – h’ )] de dónde:

$$ b = \dfrac{N_{u} \cdot \left[e - \left(\dfrac{d}{2} - h'\right)\right]}{f'_{H} \cdot \dfrac{7}{32} \cdot h^{2}} = \dfrac{44{,}08 \cdot \left[404 - \left(\dfrac{60}{2} - 5\right)\right]}{0{,}86 \cdot \dfrac{7}{32} \cdot 55^{2}} \approx 30\text{ cm} $$

Planteando el equilibrio de fuerzas verticales se determina la fuerza requerida en los pernos de anclaje:

Z_u = f’_H. (h/4). b + N_u = 0,86. (55/4). 30 + 44,08 = 398,9 kN (tracción)

![](figuras/fig-p237-2.jpg)

*Descripción de la figura:* arriba, equilibrio de la base en flexotracción: fuerza $T_u$ con excentricidad e respecto del eje de la columna, tracción Z en los pernos a la distancia h' del borde y bloque de compresión en el hormigón de longitud X = h/4 en el borde opuesto. Abajo, planta de la base de lados d y b: perfil de 25,4 × 25,4, cartelas de 1,6 de espesor y vuelos de 9,2; cuatro pernos junto a cada borde, a la distancia h'. Dimensiones en cm.

**Figura Ej.19-30**

Resultan para esta Combinación:

**b = 30 cm d = 60 cm Z_u = 398,9 kN**

- Combinación 4b) (flexocompresión)

La excentricidad de la fuerza requerida resulta:

$$ e = \dfrac{M_{u}}{N_{u}} = \dfrac{188{,}69}{96{,}37} \cong 1{,}96\text{ m} = 196\text{ cm} $$

Con d = 60 cm h’ = 5 cm h = 60 – 5 = 55 cm  
f’_H = 0,86 kN/cm^2

se realiza el equilibrio de fuerzas resultando:

$$ f'_{H} = N_{u} \cdot \dfrac{e + \left(\dfrac{d}{2} - h'\right)}{b \cdot \dfrac{7}{32} \cdot h^{2}} \qquad \text{de dónde} $$

$$ b = N_{u} \cdot \dfrac{e + \left(\dfrac{d}{2} - h'\right)}{f'_{H} \cdot \dfrac{7}{32} \cdot h^{2}} = 96{,}37 \cdot \dfrac{196 + \left(\dfrac{60}{2} - 5\right)}{0{,}86 \cdot \dfrac{7}{32} \cdot 55^{2}} \cong 38\text{ cm.} $$

Las dimensiones necesarias resultan mayores que para la Combinación 5b) En función de las dimensiones necesarias para colocar los pernos de anclaje (ver Figura 19-  
30) se adopta:

**b = 47 cm d = 60 cm**

**Tensiones de contacto y fuerza de tracción en pernos de anclaje**

Con las dimensiones adoptadas para la base resultan las siguientes tensiones de contacto (f’_H) y fuerzas de tracción en los pernos (Z_u)

- Combinación 4b)

$$ f'_{H} = \dfrac{96{,}37 \cdot \left[196 + \left(\dfrac{60}{2} - 5\right)\right]}{47 \cdot \dfrac{7}{32} \cdot 55^{2}} = 0{,}69\text{ kN/cm}^{2} $$

$$ Z_{u} = f'_{H} \cdot \dfrac{h}{4} \cdot b - N_{u} = 0{,}69 \cdot \dfrac{55}{4} \cdot 47 - 96{,}37 = 349{,}5\text{ kN} \qquad \text{(Tracción)} $$

- Combinación 5b)

$$ f'_{H} = \dfrac{44{,}08 \cdot \left[404 - \left(\dfrac{60}{2} - 5\right)\right]}{47 \cdot \dfrac{7}{32} \cdot 55^{2}} = 0{,}54 \text{ kN/cm}^{2} $$

Z_u = 0,54 ⋅ (55/4) ⋅ 47 + 44,08 = 393,1 kN (Tracción)

**Dimensionamiento del perno de anclaje.**

Al ser mayor la fuerza de tracción producida por la flexotracción en la Combinación 5b) se dimensionan los pernos con:

Z_u = 393,1 kN

Se utilizan pernos de acero F 26 ( equivalentes a bulones tipo ASTM A307) con:

F_u = 390 MPa F_y = 245 MPa

Se proponen 4 pernos de cada lado de φ25 mm.  
Se verificarán los pernos a tracción y corte combinados (Sección J.3.7.).

(a) resistencia a tracción  
La resistencia de diseño a tracción de un perno sometido a corte y tracción  
combinados es  
R_{d1} = φ_t. F_t. A_b. 0,1  
Donde φ_t = 0,75  
F_t = resistencia a tracción nominal según Tabla J.3.5 en función de f_v (Tensión requerida al corte en el perno).  
A_b = área del perno = 4,91 cm^2  
La tensión elástica requerida al corte es (sección circular maciza)

$$ f_{v} = \dfrac{V_{u1}}{0{,}75 \cdot A_{b} \cdot 10^{-1}} $$

$$ V_{u1} = \text{corte que toma cada perno} = \dfrac{V_{u}}{n} = \dfrac{71{,}12}{8} = 8{,}89\text{ kN} $$

$$ f_{v} = \dfrac{8{,}89}{0{,}75 \cdot 4{,}91 \cdot 0{,}1} \cong 24\text{ MPa} $$

de acuerdo a Tabla J.3.5, para los pernos del tipo adoptado, la tensión F_t es igual a:  
F_t = (338 – 2,5 f_v) = (338 – 2,5. 24) = 278 MPa y F_t ≤ 260 MPa, por lo tanto:

**F_t = 260 MPa**

Entonces R_{d1}= 0,75. 260. 4,91. 0,1= 95,8 kN

$$ \text{Cantidad de pernos } n = \dfrac{Z_{u}}{R_{d1}} = \dfrac{393{,}1}{95{,}8} \cong 4 \;\longrightarrow\; n = 4 \text{ necesarios en los extremos.} $$

Se disponen los pernos de la manera, indicada en la Figura 19-31, verificando las distancias mínimas y máximas (Secciones J.3.3, J.3.4 y J.3.5).

d_{bmín} = 1,75d = 1,75. 2,5 = 4,375 cm < 4,6 cm (VERIFICA)

d_{bmax} = 12t = 12. 1,59 = 19,08 cm o 15 cm > 4,6cm (VERIFICA)

(b) Resistencia a corte:  
La resistencia de diseño al corte según Tabla J.3.2  
φ. F_v = 0,75. (140) = 105 MPa  
Tensión requerida de corte f_v = 24 MPa < φ. F_v = 105 MPa (VERIFICA)

![](figuras/fig-p240-1.jpg)

*Descripción de la figura:* planta de la base de 60 × 47 con ocho bulones φ 25 mm, cuatro junto a cada borde corto. En la dirección de 60: 5 – 50 – 5. En la de 47: 4,6 del borde al primer bulón y 4,6 de éste a la cartela, a cada lado de la cartela. Dimensiones en cm.

**Figura Ej.19-31**

(c) Resistencia al aplastamiento de la chapa en los agujeros (ver Sección J.3.10):  
Por ser los agujeros normales y al considerar en el proyecto la deformación alrededor del agujero para cargas de servicio, se adopta la siguiente ecuación:

R_n = 1,2. L_c. t. F_u. 0,1 ≤ 2,4. d. t. F_u. 0,1 por cada perno (J.3-2a)

Para la unión la resistencia al aplastamiento de la chapa es la suma de las resistencias al aplastamiento de la chapa en todos los agujeros de la unión. (Sección J.3.10).  
R_{n1} = 1,2 .( 4. (5,0 – 2,5. 0,5 ) ) .3,8. 370. 0,1 ≈ 2531 kN

R_d = φ . R_{n1} = 0,75 . 2531 = 1898 kN > V_u = 76,71 kN ⇒ **VERIFICA**

R_{n2} = 2,4. 2,5. 3,8. 370. 0,1 = 844 kN para un perno  
La resistencia de diseño total es:

R_d = φ . R_{n2} . n = 0,75 . 844 . 8 = 5062 kN > V_u = 76,71 kN ⇒ **VERIFICA**

**Se deberá determinar la longitud de anclaje necesaria del perno en la base de hormigón.**

**Observación:** según como se realice el anclaje puede ser necesario verificar el perno a flexotracción en la zona embebida en el hormigón, considerando la zona de máximo efecto por la combinación de flexión y tracción.  
Puede también adoptarse una nariz de corte para trasmitir la fuerza de corte.

**Dimensionamiento de la placa de apoyo**

Acero F24 F_y = 235 MPa

Se dimensiona para zona de contacto con hormigón y para zona de pernos.

(a) En zona de contacto con hormigón:

La mayor tensión de contacto corresponde a Combinación 4b) f’_H = 0,69 kN/cm^2  
Se resuelve mediante las ecuaciones de la estática (Ver Capítulo C) considerando un esquema de losa de fajas independientes de 1 cm de ancho, con la acción de la tensión de contacto (q= f’_H). La placa se apoya en cartelas (ver esquema en Figura Ej.19 - 32)

Se predimensiona el espesor de la cartela

e_c =1,59 cm  
l_t = longitud del tramo =25,4 + 1,59 ≅ 27 cm

$$ l_{v} = \text{longitud del voladizo} = \dfrac{47 - 27}{2} = 10\text{ cm} $$

![](figuras/fig-p241-1.jpg)

*Descripción de la figura:* faja de placa de 1 cm de ancho apoyada en las dos cartelas, con carga q = 0,69: voladizos de 10, tramo de 27 y longitud total de 47 (cm). Diagrama M: 34,5 en los apoyos y 28,4 en el centro del tramo.

M_v = momento de voladizo  
M_t = momento de tramo

$$ M_{v} = 0{,}69 \cdot \dfrac{10^{2}}{2} = 34{,}5\text{ kNcm/cm} $$

$$ M_{t} = 0{,}69 \cdot \dfrac{27^{2}}{8} - 34{,}5 = 28{,}4\text{ kNcm/cm} $$

**Figura Ej.19-32**

(b) En zona de pernos de anclaje ( Figura 19-33):

![](figuras/fig-p241-4.jpg)

*Descripción de la figura:* la misma faja con cuatro fuerzas $Z_{u1}$ de los pernos, a 5,4 cm a cada lado de las cartelas: voladizos de 10, tramo de 27 (5,4 – 16,2 – 5,4). Diagrama M: 530,8 en los apoyos y cero en los pernos. Dimensiones en cm.

Z_{u1} = 393,1/4 = 98,3 kN  
M_v = 98,3. 5,4 = 530,8 kN cm  
M_t = 98,3 .5,4 – 530,8 = 0

**Figura Ej.19-33**

Se obtiene el ancho colaborante de la placa (Figura 19-34) en la hipótesis mas desfavorable  
de no colocar una arandela de distribución.

![](figuras/fig-p241-5.jpg)

*Descripción de la figura:* ancho colaborante de la placa: desde el perno de diámetro $d_b$, a la distancia $n_1$ de la cartela, la carga se reparte a 45º en un ancho 2 $n_1$ + $d_b$.

b_1 = 2 n_1 + d_p = 2. 5,4 + 2,54 = 13,3 cm

El momento flexor por cm de ancho es:

M_{v1} = 530,8/13,3 = 39,91 kNcm/cm

**Figura Ej.19-34**

Comparando los momentos flexores máximos obtenidos en (a) y (b) resulta mayor la solicitación requerida en zona de pernos.

Se dimensiona la placa de apoyo con:

**M_u = 39,91 kNcm para b = 1cm**

Por razones de rigidez se adopta M_n = M_y = S_x .F_y

M_u = φ_b. M_n = φ_b. S_x. F_y = φ_b ( b. h_p^2/6 ). F_y  
el espesor necesario de la placa h_p es igual a:

$$ h_{p} = \sqrt{\dfrac{6 \cdot M_{u}}{\phi_{b} \cdot b \cdot F_{y}}} = \sqrt{\dfrac{6 \cdot 39{,}91}{0{,}9 \cdot 1 \cdot 235 \cdot (10^{-1})}} = 3{,}37\text{ cm} $$

**Se adopta una placa de espesor 3,81 cm (1 ½ “)**

**Dimensionamiento de la cartela.**

El esquema estático de la cartela es el indicado en la Figura 19-35

![](figuras/fig-p242-2.jpg)

*Descripción de la figura:* cartela apoyada en A y B (las alas de la columna), separados 25,40, con voladizos de 17,3. La fuerza $Z_u$ actúa a 5 del borde izquierdo; la presión q, en los últimos 13,75 del borde derecho; entre ambas hay 41,25. Diagrama M con máximos $M_A$ y $M_B$ en los apoyos, de signo contrario. Dimensiones en cm.

**Figura Ej.19-35**

Los momentos flexores y esfuerzos de corte requeridos resultan:

**Combinación 4b)**

Z_u = 349,5. 0,5 = 175 kN q_u = (47.0,5). 0,69 = 16,215 kN/cm  
M_{uA} = 175. 12,3 = 2 152 kNcm M_{uB} = 16,215 .13,75. 10,425 = 2 324 kNcm  
V_{uA} = 175 kN V_{uB} = 16,215. 13,75 = 223 kN

**Combinación 5b)**

Z_u = 393,1. 0,5 = 197 kN q_u = (47. 0,5). 0,54 = 12,69 kN/cm  
M_{uA} = 197. 12,3 = 2 423 kNcm M_{uB} = 12,69 .13,75. 10,425 = 1 819 kNcm  
V_{uA} = 197 kN V_{uB} = 12,69. 13,75 = 175 kN

Se dimensiona con el máximo momento flexor (M_u = 2423 kNcm) considerando por razones de rigidez M_n = M_y = S. F_y  
Si consideramos para simplificar una sección rectangular en lugar de la sección real “te”, la altura de la cartela necesaria por flexión es:

$$ h_{c} = \sqrt{\dfrac{6 \cdot 2423}{0{,}9 \cdot 235 \cdot 1{,}59 \cdot (10^{-1})}} = 20{,}8\text{ cm} $$

Se adoptan cartelas de 21 x 1,59 x 60

Se debe verificar si el estado límite de pandeo lateral no es determinante y si se puede alcanzar el momento M_y. De sección F.1.2.(a) la longitud no arriostrada L_r para secciones rectangulares es:

$$ L_{r} = \dfrac{400 \cdot r_{y}}{M_{r}}\sqrt{J \cdot A} = \dfrac{400 \cdot 0{,}46}{27{,}5}\sqrt{25{,}04 \cdot 33{,}39} \cong 193\text{ cm} \qquad \text{(F.1-10)*} $$

L_r= 193 cm > 17,3. 2 = 34,6 cm ⇒ VERIFICA

Siendo para la sección de la cartela (1,59 cm x 21 cm)  
r_y = 0,46 cm  
S = (1,59. 21^2)/6 = 116,9 cm^3  
M_r = S.F_y .(10)^{-3} = 116,9. 235. (10)^{-3} = 27,5 kN.m  
J = [(1,59)^3. 21] / 3 = 25,04 cm^4 [sic: la cuenta da 28,1]  
A = 1,59. 21 = 33,39 cm^2

Se verifica el corte, determinando la tensión τ. (de acuerdo a Sección H.2.(b))

V_u = 223 kN

$$ \tau = 1{,}5 \cdot \dfrac{V_{u}}{(e_{c} \cdot h_{c})} = 1{,}5 \cdot \dfrac{223}{(1{,}59 \cdot 21)} \cong 10{,}02\text{ kN/cm}^{2} = 100{,}2\text{ MPa} $$

$$ \tau = 100{,}2\text{ MPa} < \phi_{v} \cdot (0{,}6 \cdot 235) = 0{,}9 \cdot 0{,}6 \cdot 235 = 126{,}9 \text{ MPa} \qquad \text{(VERIFICA)} $$

**Dimensionamiento de las uniones soldadas.**

Se dimensionarán las uniones soldadas entre la columna y la cartela (soldadura vertical) (1) y entre la cartela y la placa de apoyo (2). ( Figura 19-36)  
Se utilizará soldadura de filete (Sección J.2). El factor de resistencia y la resistencia nominal se obtienen de la Tabla J.2-5. para corte en el área efectiva.

φ=0,60 F_w=0,6. F_{EXX}

La tensión del electrodo utilizada es F_{EXX} = 480 Mpa, por lo tanto F_w = 0,6. 480 MPa = 288 MPa.

![](figuras/fig-p244-1.jpg)

*Descripción de la figura:* unión de la columna con la base. En la vista, $M_u$ y $N_u$ se transforman en fuerzas $N_{u1}$ en las alas, que pasan por soldaduras verticales de altura $h_s$ = 19 cm a las cartelas de altura $h_c$ = 21 cm. En la planta, soldaduras horizontales de las cartelas a la placa.

**Figura Ej.19-36**

- Soldadura (1) (vertical)

La cantidad de cordones de soldadura (n_t) es 4  
Los esfuerzos requeridos en el cordón más solicitado son:

$$ N_{u1} = \dfrac{M_{u}}{2 \cdot 0{,}254} + \dfrac{N_{u}}{4} $$

$$ N_{u1} = \dfrac{188{,}69}{2 \cdot 0{,}254} + \dfrac{96{,}37}{4} \cong 395{,}5 \text{ kN} $$

$$ V_{u1} = \dfrac{V_{u}}{n_{c}} = \dfrac{76{,}71}{4} = 19{,}2 \text{ kN} $$

Se determina el lado mínimo de la soldadura, de acuerdo a Tabla J.2-4 Sección J.2.2.(b) El lado mínimo para espesor de cartela 15,9 mm y ala de columna 14,2 mm es 6 mm (0,6cm). La resistencia de diseño de un cordón de soldadura de 1 cm de lado y 1cm de longitud será de acuerdo a la Sección J.2.4  
R_d = φ. F_w. Δ_w. 0,1 = φ. F_w. 1. e_g. 0,1  
Siendo e_g = espesor de garganta efectiva e igual a 0,707 .d_w, por lo tanto  
R_d = 0,60. 288. 1. (0,707. 1). 0,1 =12,22 kN para d_w = 1 cm y L_w = 1 cm

$$ \text{La fuerza combinada actuante es } N_{u} = \sqrt{N_{u1}^{2} + V_{u1}^{2}} = \sqrt{395{,}5^{2} + 19{,}2^{2}} = 396\text{ kN} $$

Se adopta como longitud del cordón L_w = 19cm.  
El espesor d_w necesario es:  
d_w = 396 / (12,22. 19) = 1,70 cm  
Se adopta d_w = 1,7 cm > 0,6 cm ( lado mínimo )

- Soldadura (2) (horizontal)

Se supone que no se mecaniza la cartela para una trasmisión directa de las compresiones.

Las longitudes de trasmisión son:

En zona de contacto con hormigón L_w = 13,75 cm ( ¼ de la altura útil de la base)  
En zona de pernos de anclaje L_w = 13,3 cm ( ancho colaborante de la chapa)

En base a lo anterior se puede suponer que en cada cordón horizontal se trasmitirá aproximadamente 1/8 de la fuerza horizontal V_u

Por ello las fuerzas requeridas a trasmitir son:

En zona de contacto con hormigón:  
N_u = 223/2 = 111,5 kN; V_u = 76,71/8 = 9,6 kN ( de Combinación 4b) )

$$ \text{Combinada } P_{u} = \sqrt{111{,}5^{2} + 9{,}6^{2}} = 112\text{ kN} \qquad \text{por cm de longitud} = 112/13{,}75 = \mathbf{8{,}15 \text{ kN/cm}} $$

En zona de pernos de anclaje:  
N_u = 197/2 = 98,5 kN; V_u = 71,12/8 = 8,89 kN ( de Combinación 5b) )

$$ \text{Combinada } P_{u} = \sqrt{98{,}5^{2} + 8{,}89^{2}} = 98{,}9\text{ kN} \qquad \text{por cm de longitud} = 98{,}9/13{,}3 = 7{,}5 \text{ kN/cm} $$

Para un cordón de d_w = 1cm, la Resistencia de diseño resultaba R_d = 12,22 kN /cm.cm El lado necesario resulta d_c = 8,15/12,22 = 0,67 cm.

**Se adopta d_w = 1cm**
