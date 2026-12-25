# Ejemplo 12. Columna armada del Grupo V (con presillas) sometida a compresión axil

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 69–76.*

**EJEMPLO N°12**

Columna armada del Grupo V (con presillas) sometida a Compresión axil.  
Aplicación Capítulos E, F y H.

**Enunciado**

Verificar una columna armada sometida a una compresión axil P_u=800 kN. La sección está formada por cuatro perfiles ángulos 89x89x9,5 (3 1/2”x3/8”) unidos por presillas planas soldadas (planchuelas). El acero del perfil ángulo y de la planchuela tiene F_y=235 MPa y F_u=370 MPa.  
La altura de la columna es de 800 cm y se encuentra biarticulada con extremos indesplazables para el pandeo alrededor de ambos ejes x-x (k_x =1) y eje y-y (k_y =1). (ver Figura Ej.12-1)

La columna tiene la siguiente configuración:

![](figuras/fig-p069-1.jpg)

*Descripción de la figura:* columna armada de 800 cm de altura («800» en el original) con cuatro ángulos L 3 1/2"×3/8" (88,9 mm × 9,5 mm) en las esquinas de un cuadrado de 400 mm × 400 mm, unidos en los cuatro planos por presillas de 210 mm de alto separadas 708 mm entre ejes. Vínculos globales: $k_x$ = 1,0 y $k_y$ = 1,0 (biarticulada en los dos planos).

**Figura Ej.12-1**

Los datos del Perfil ángulo 89x89x9,5 (L 3 1/2”x3/8”) (Según IRAM-IAS U 500-558) son:  
A_{g1} = 16,14 cm2 Area del perfil  
I_x = I_y= 117,2 cm^4 Momento de inercia alrededor de x’-x’ e y’-y’  
r_x = r_y = 2,69 cm radio de giro alrededor de x’-x’ e y'-y'.  
e_x = 2,53 cm distancia del centro de gravedad del perfil al borde externo del ala  
I_z = 46,37 cm^4 Momento de inercia alrededor del eje de menor inercia  
r_z = 1,70 cm radio de giro alrededor del eje de menor inercia

**(1) Verificación de los cordones**

Se aplica Sección E.6.3.1(b)(1).  
El momento de inercia alrededor del eje libre y-y (igual a x-x) resulta de acuerdo al teorema de Steiner:  
I_y = [ 117,2 + 16,14 x (20 – 2,53)^2] x 4 = 20.172 cm^4

y el radio de giro r_y= 17,68 cm

1.a.- Verificación a pandeo alrededor del eje y-y (eje libre)

Los cordones estarán solicitados a flexocompresión. Se obtienen primero las Resistencias Requeridas y luego se determinan las Resistencias de Diseño a compresión axil y a flexión para la verificación a la combinación de ambas solicitaciones.

De acuerdo a la Sección E.6.3.1(b)(1) la esbeltez modificada de la columna armada es igual a:

$$ \lambda_{m} = \left(\dfrac{k \cdot L}{r}\right)_{m} = \sqrt{\left(\dfrac{k \cdot L}{r}\right)_{o}^{2} + \dfrac{\lambda_{1}^{2}}{\theta}} $$

El término λ_1 es la relación entre la separación de las presillas y el radio de giro mínimo de la barra

$$ \lambda_{1} = \dfrac{a}{r_{i}} $$

Siendo r_i = radio de giro mínimo del perfil ángulo = 1,70 cm  
a = 70,8 cm  
θ = valor que tiene en cuenta la rigidez de la presilla

$$ \text{Si } \dfrac{n_{p} \cdot I_{p}}{h} \ge \dfrac{10 \cdot I_{1}}{a} \text{ se tomará } \theta = 1 $$

siendo: n = planos de presillas = 2  
I_p = momento de inercia de una presilla en su plano  
I_1 = momento de inercia del cordón con respecto al eje paralelo al eje libre analizado = 117,2 x 2 = 234,4 cm^4  
h = distancia entre centros de gravedad = 40 - 2 x 2,53 = 34,94 cm

Se adopta θ =1 y se dimensionarán las presillas con esa condición.

Entonces la esbeltez λ_m resulta

$$ \lambda_{m} = \left(\dfrac{k \cdot L}{r}\right)_{m} = \sqrt{\left(\dfrac{1 \times 800}{17{,}68}\right)^{2} + \dfrac{(70{,}8/1{,}70)^{2}}{1{,}0}} = 61{,}5 $$

- Para determinar las Resistencias Requeridas se aplica la metodología de la Sección E.6.3.1(b)(1). Cada barra de la columna armada tendrá las solicitaciones requeridas siguientes

$$ P_{u1} = \dfrac{P_{u}}{n} + \dfrac{M_{s}}{n_{1} \cdot h} \cdot (10^{2}) \qquad \text{Ec. (E.6-12)} $$

$$ M_{u1} = \dfrac{V_{eu} \cdot a}{4n_{1}} \cdot (10^{-2}) \qquad \text{Ec. (E.6-13)} $$

$$ V_{u1} = \dfrac{V_{eu}}{2n_{1}} \qquad \text{Ec. (E.6-14)} $$

siendo: P_u = carga axil requerida = 800 KN.  
h = distancias entre centros de gravedad = 34,94 cm.  
n = número de barras de la columna armada = 4.  
n1 = número de barras del cordón = 2.

$$ M_{s} = \dfrac{P_{u} \cdot e_{o}}{1 - \dfrac{P_{u}}{P_{c.m}}} \cdot (10^{-2}) \qquad \text{Ec. (E.6-15)} $$

$$ e_{o} = \dfrac{k \cdot L}{500} = \dfrac{1 \times 800}{500} = 1{,}6 \text{ cm (deformación inicial)} $$

$$ P_{c.m} = \dfrac{\pi^{2} \cdot E \cdot A_{g}}{\left(\dfrac{k \cdot L}{r}\right)_{m}^{2}} \cdot (10^{-1}) \qquad \text{Ec. (E.6-16)} $$

$$ P_{cm} = \dfrac{\pi^{2} \times 200.000 \times 16{,}14 \times 4}{(61{,}5)^{2}} \cdot (10^{-1}) = 3.369\text{ kN} $$

$$ M_{s} = \dfrac{800 \times 1{,}6}{1 - \dfrac{800}{3.369}} \times (10^{-2}) = 16{,}79\text{ kNm} $$

$$ V_{eu} = \beta_{1} \cdot P_{u} \qquad \text{Ec. (E.6-17)} $$

$$ \beta_{1} = \dfrac{\pi}{500}\left[\dfrac{1}{1 - \dfrac{P_{u}}{P_{c.m}}}\right] = \dfrac{\pi}{500}\left[\dfrac{1}{1 - \dfrac{800}{3.369}}\right] = 0{,}0082 $$

V_{eu} = 0,0082 x 800 = 6,59 kN

Entonces las Resistencias Requeridas resultan para cada ángulo

$$ P_{u1} = \dfrac{800}{4} + \dfrac{16{,}79}{2 \times 34{,}94} \times (10^{2}) = 224\text{ kN} $$

$$ M_{u1} = \dfrac{6{,}59 \times 70{,}8}{4 \times 2} \times (10^{-2}) = 0{,}58\text{ kNm} $$

$$ V_{u1} = \dfrac{6{,}59}{2 \times 2} = 1{,}65\text{ kN} $$

- La Resistencia de Diseño a compresión axil de la barra es igual a: P_{d1} = φ_c. F_{cr} A_{g1}. (10^{-1})

siendo φ_c = 0,85 y F_{cr} se obtiene de acuerdo a las Secciones E.5 (carga centrada) y E.3. con el factor de esbeltez λ_{c1} obtenido por:

$$ \lambda_{c1} = \dfrac{1}{\pi} \cdot \lambda_{1} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{70{,}8}{1{,}70} \cdot \sqrt{\dfrac{235}{200.000}} = 0{,}455 $$

$$ F_{cr} = (0{,}658^{0{,}455^{2}}) \times 235 = 215{,}6\text{ MPa} $$

La Resistencia de Diseño a compresión axil de cada barra resulta:

P_{d1} = 0,85 x 215,6 x 16,14 x 0,1 = 295,7 kN (Ej. 12-1)

- La Resistencia de Diseño a flexión del ángulo se determina de acuerdo a la Sección F.10. La flexión por efecto de la presilla está aplicada alrededor del eje geométrico (Figura Ej.12-2). Entre presillas no existe restricción al pandeo lateral.

![](figuras/fig-p072-1.jpg)

*Descripción de la figura:* sección de la columna con los cuatro ángulos en las esquinas y las presillas en línea de trazos; ejes geométricos x-x, y-y de la sección armada e y'-y' de un ángulo.

**Figura Ej.12-2**

(a) Estado Límite de Pandeo Local del ala (Sección F.10.3).  
Se calcula la relación ancho-espesor del ala del ángulo

$$ \lambda_{a} = \dfrac{b}{t} = \dfrac{88{,}9}{9{,}5} = 9{,}36 $$

$$ \text{Siendo } \dfrac{b}{t} = 9{,}36 < 15{,}66 = 240 \cdot \sqrt{\dfrac{1}{F_{y}}} = 240\sqrt{\dfrac{1}{235}} \quad \text{resulta} $$

M_n = 1,5 F_y.S_c x(10)^{-3} Ec. (F.10-7)\*

dónde: M_n = momento nominal a flexión.(kNm)  
b = ancho total del ala del ángulo con la punta comprimida.(cm)  
S_c = módulo resistente elástico de la sección relativo al eje de flexión y correspondiente a la punta del ala comprimida. Para ángulo de alas iguales flexando alrededor de un eje geométrico sin arriostramiento a pandeo lateral torsional S_c se tomará como 0,80 del Módulo resistente elástico respecto del eje geométrico .(Sección F.10.3)  
S_x = I_x/(b-e_x) = 117,2 / (8,89-2,53) = 18,43 cm^3  
S_c = 0,8.S_x = 0,8x18,43 = 14,74 cm^3

M_n = 1,50 x 235 x 14,74 x 0,001 = 5,20 kNm (Ej. 12-2)

(b) Estado límite de plastificación cuando la punta del ala está traccionada: (Sección F.10.1)

M_n = 1,50. M_y Ec. (F.10-1)

dónde: M_y= momento elástico relativo al eje de flexión = F_y. S_t. 10^{-3} (kN.m.)  
S_t = momento resistente elástico de tracción = 117,2 / ( 8,89 - 2,53 ) = 18,43 cm^3

M_n = 1,50 x 235 x 18,43 x 0,001 = 6,50 kNm (Ej.12-3)

(c) Estado límite de pandeo lateral-torsional. (Sección F.10.2)

La Resistencia Nominal a flexión depende, del momento M_{ob} (momento elástico de pandeo lateral-torsional) y del momento M_y (momento elástico de la sección relativo al eje de flexión)

Según Sección F.10.2(3.a) para flexión alrededor de un eje geométrico de un ángulo de alas iguales sin arriostramiento lateral

$$ M_{ob} = \dfrac{132\,b^{4} \cdot t \cdot C_{b}}{L_{b}^{2}}\left[\sqrt{1 + 0{,}78\left(L_{b} \cdot t/b^{2}\right)^{2}} - 1\right] \qquad \text{Ec. (F.10.6a)*} $$

siendo: L_b = longitud sin arriostramiento lateral  
C_b = factor de modificación para diagramas de momento flector no uniforme.

$$ C_{b} = \dfrac{12{,}5M_{máx}}{2{,}5M_{máx} + 3M_{A} + 4M_{B} + 3M_{C}} $$

![](figuras/fig-p073-3.jpg)

*Descripción de la figura:* diagrama de momentos M lineal entre presillas, antisimétrico: 1,0 en cada extremo, con signo opuesto, 0,5 en los cuartos y 0 en el centro.

$$ C_{b} = \dfrac{12{,}5 \times 1{,}0}{2{,}5 \times 1{,}0 + 3 \times 0{,}5 + 4 \times 0 + 3 \times 0{,}5} = 2{,}27 $$

Debe ser C_b ≤ 1,5. Se adopta C_b = 1,5.

$$ M_{ob} = \dfrac{132 \times 8{,}89^{4} \times 0{,}95 \times 1{,}5}{70{,}8^{2}}\left[\sqrt{1 + 0{,}78\left(70{,}8 \times 0{,}95/8{,}89^{2}\right)^{2}} - 1\right] = 58{,}82 \text{ kNm} $$

Según Sección F.10.3.2(a) para flexión alrededor de eje geométrico cuando no hay en el tramo restricción al pandeo lateral se tomará M_y como el 80% del Momento elástico de la sección calculado con el Módulo resistente elástico de la sección respecto del eje geométrico:

M_y = 0,8. (F_y. S_{xc}). 10^{-3} = 0,8x(235 x18,43 )x 0,001 = 3,46 kNm.

Según Sección F.10.2(b) si M_{ob} = 58,82 kNm > 3,46 kNm = M_y resulta

$$ M_{n} = \left[1{,}92 - 1{,}17\sqrt{M_{y}/M_{ob}}\right] \cdot M_{y} \le 1{,}50\,M_{y} \qquad \text{Ec. (F.10-3)} $$

$$ M_{n} = \left[1{,}92 - 1{,}17\sqrt{3{,}46/58{,}82}\right] \times 3{,}46 = 5{,}66 \text{ kNm} < 5{,}20 \text{ kNm} = 1{,}50\,M_{y} \quad \text{[sic]} $$

*Nota de transcripción:* 5,66 es mayor que 5,20; el original escribe «<». El límite $1{,}50\,M_y$ = 5,20 kNm es el que se adopta a continuación.

Luego M_n = 1,5. M_y = 5,20 kNm (Ej.12-4)

La Sección F.10 establece que la Resistencia Nominal a flexión del ángulo será el menor valor de los correspondientes a los Estados Límites de Pandeo local del ala, Plastificación y Pandeo lateral-torsional.  
De (Ej.12-2), (Ej.12-3) y (Ej.12-4) M_n = 5,20 kNm

La Resistencia de Diseño a flexión M_d es M_d = φ_b. M_n con φ = 0,9

Luego M_d = 0,9x5,20 = 4,68 kNm (Ej.12-5)

- Verificación a flexocompresión. Se aplica Sección H.1. pues la carga axil es centrada y está obligado a flexar alrededor de un eje geométrico

Para:

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{224}{295{,}7} = 0{,}758 > 0{,}2 $$

Entonces debe cumplirse

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} + \dfrac{8}{9}\left[\dfrac{M_{u}}{\phi \cdot M_{n}}\right] \le 1 \qquad \text{Ec. (H.1.1a)} $$

$$ \dfrac{224}{295{,}7} + \dfrac{8}{9}\left[\dfrac{0{,}58}{4{,}68}\right] \cong 0{,}868 < 1 \qquad \text{VERIFICA} $$

Para completar la verificación faltaría verificar el corte para el esfuerzo V_{u1}.

**(2) Dimensionamiento de la presilla**

De acuerdo a Sección E.6.3.1(b)(2), se verifican las presillas con una fuerza V_{up1} resultante del la fuerza de corte V_{eu1} igual a:

V_{eu1} = β_2. P_u Ec.(E.6-18)

con:

$$ \beta_{2} = \dfrac{\pi}{400} \cdot \left[\dfrac{1}{1 - \dfrac{P_{u}}{P_{cm}}}\right] = \dfrac{\pi}{400} \times \left[\dfrac{1}{1 - \dfrac{800}{3.369}}\right] = 0{,}0103 $$

Por lo tanto: V_{eu1} = 0,0103 x 800 = 8,24 kN

Se predimensiona la presilla por rigidez a través de la Fórmula (E.6-7) y se la verifica a resistencia

$$ \dfrac{n \cdot I_{p}}{h} \ge \dfrac{10 \cdot I_{1}}{a} \qquad \text{(A-E.4-12)} $$

siendo:  
n = 2  
I_p = momento de inercia de una presilla en su plano  
I_1 = 117,2x2 =234,4 cm^4  
a = 70,8 cm  
h = 34,94 cm

Despejando el término I_p se obtiene:

$$ I_{p} = \dfrac{10 \cdot I_{1} \cdot h}{n \cdot a} = \dfrac{10 \times 234{,}4 \times 34{,}94}{2 \times 70{,}8} = 578{,}4\text{ cm}^{4} $$

Fijando un espesor de la presilla t = 0,795 cm, resulta:

$$ h = \sqrt[3]{\dfrac{I_{p} \cdot 12}{t}} = \sqrt[3]{\dfrac{12 \times 578{,}4}{0{,}795}} = 20{,}6\text{ cm} $$

Se adopta presillas de # (210mm x 7,95 mm)

De acuerdo a Figura E.6-8, las solicitaciones totales en las presillas son:

$$ M_{up} = \dfrac{V_{eu1} \cdot a}{2}(10)^{-2} $$

$$ V_{up1} = \dfrac{2 \cdot M_{up}}{h}(10)^{2} $$

siendo: M_{up} = momento total en presilla. (kNm)  
V_{up1} = corte total en presillas. (kN)  
V_{eu1} = 8,24 kN  
h = 34,94 cm  
a = 70,8 cm

$$ M_{up} = \dfrac{8{,}24 \times 70{,}8}{2}(10)^{-2} = 2{,}92\text{ kNm} $$

$$ V_{up1} = \dfrac{2 \times 2{,}92}{34{,}94}(10)^{2} = 16{,}71\text{ kN} $$

La verificación de cada presilla se realiza con las siguientes solicitaciones requeridas.

M_{up} = 0,5 x 2,92 = 1,46 kNm V_{up1} = 0,50. 16,71 = 8,355 kN

- Verificación a flexión (Sección F.11) y ANEXO 1

- Para pandeo lateral (Sección F.11.2) para sección rectangular

Se adopta L_b = 35cm

$$ \dfrac{0{,}08E}{F_{y}} = \dfrac{16000}{235} = 68{,}08 < \dfrac{L_{b}d}{t^{2}} = \dfrac{35 \times 21}{0{,}795^{2}} = 1163 < 1617 = \dfrac{380000}{235} = \dfrac{1{,}9E}{F_{y}} $$

$$ M_{n} = C_{b}\left[1{,}52 - 0{,}274 \cdot \left(\dfrac{L_{b}d}{t^{2}}\right)\dfrac{F_{y}}{E}\right]M_{y} \le M_{p} \le 1{,}5\,M_{y} \qquad \text{(F.11-2)*} $$

S_x = (t_p.h_p^2)/6 = (0,795x21^2)/6 = 58,43 cm^3  
M_y = S_x.F_y .(10)^{-3} = 58,43x235x0,001 = 13,73 kNm  
Z_x = (t_p.h_p^2)/4 = (0,795x21^2)/4 = 87,65 cm^3  
M_p= Z_x. F_y .10^{-3} = 87,65 x 235 x 10^{-3} = 20,60 kN.m

Se adopta C_b =1,0

$$ M_{n} = 1 \times \left[1{,}52 - 0{,}274\left(\dfrac{35 \times 21}{0{,}795^{2}}\right)\dfrac{F_{y}}{E}\right] \times 13{,}73 = 15{,}73 \text{ kNm} < M_{p} \le 20{,}6 \text{ kNm} = 1{,}5\,M_{y} $$

Luego M_n = 15,73 kNm para una presilla.

M_d = φ. M_n = 0,9 x 15,73 = 14,16 kN.m > M_{up}= 1,46 kNm (VERIFICA)

- Verificación a corte

Se aplica para secciones rectangulares Sección H.3.3.

La máxima tensión de corte es para cada presilla

$$ f_{uv} = 1{,}5 \cdot \dfrac{V_{up1} \cdot 10}{h_{p} \cdot t_{p}} = 1{,}5 \times \dfrac{8{,}355 \times 10}{21 \times 0{,}795} = 7{,}51\text{ MPa} $$

Debe ser f_{uv} ≤ 0,6. φ. F_y Ec. (H.2-5)

f_d = 0,6. φ. F_y= 0,6 .x 0,9 x 235 =126,9 MPa > 7,51 MPa = f_u (VERIFICA)

Para completar la verificación quedaría por dimensionar la unión soldada de las presillas a los cordones.
