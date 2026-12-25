# Ejemplo 15. Viga sometida a flexión y corte con rigidizadores y acción del campo a tracción

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 103–114.*

EJEMPLO N° 15

Proyecto de Viga sometida a flexión y corte utilizando rigidizadores con acción del campo a tracción. Aplicación Capítulos B, F, G, J y Anexo 1.

**Enunciado:**

Proyectar una sección armada Doble Te, para las solicitaciones indicadas. La viga posee soporte lateral en los extremos y en las secciones donde se aplican las cargas concentradas.

Acero F_y = 235 MPa

Acciones nominales: P_D = 210 kN g_D = 30 kN/m

**P_L = 85 kN g_L = 15 kN/m**

Aplicando Sección B.2.2. La Combinación crítica es (B.2-2): (1,2. D + 1,6. L)

P_u = 1,2 x 210 + 1,6 x 85 = 388 kN  
q_u = 1,2 x 30 + 1,6 x 15 = 60 kN/m

Las solicitaciones requeridas de Momento y Corte son:

Momento Requerido **M_u = 3410 kNm**  
Corte Requerido **V_u = 808 kN**

![](figuras/fig-p103-2.jpg)

*Descripción de la figura:* viga simplemente apoyada de 1400 cm con carga uniforme $q_u$ y dos cargas concentradas $P_u$ a 500 cm de cada apoyo (400 cm entre sí). Momentos: 3290 kNm bajo las cargas y 3410 kNm en el centro. Corte: 808 kN en el apoyo, 508 kN a la izquierda de la carga y 120 kN a la derecha. Dimensiones en cm.

**Figura Ej.15-1**

**(A).- PREDIMENSIONADO**

Se propone la sección indicada en la Figura Ej.15-2 y se verifica si es adecuada para resistir las solicitaciones requeridas:

A_w = 142,92 cm^2  
A_f = 76,2 cm^2  
A_g = 295,32 cm^2  
I_x = 1.646.637 cm^4  
S_x = 17.917 cm^3

![](figuras/fig-p104-1.jpg)

*Descripción de la figura:* sección doble Te armada: alas de $b_f$ = 40 y $t_f$ = 1,905, alma de $h_w$ = 180 y $t_w$ = 0,794. Dimensiones en cm.

**Figura Ej.15-2**

**(B).- RESISTENCIA A FLEXIÓN**

Se aplican Capítulo B, Capítulo F y Anexo 1.

Se verifica la compacidad del ala. Se aplica Tabla B.4.1b (\*) - caso 12

$$ \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} = \dfrac{40/2}{1{,}905} = 10{,}5 < 11{,}09 = \lambda_{p} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} \;\Rightarrow\; \text{ala compacta} $$

Se verifica la compacidad del alma Se aplica Tabla B.4.1b (\*) - caso 16

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 > 166{,}34 = \lambda_{r} = \dfrac{2550}{\sqrt{F_{y}}} = \dfrac{2550}{\sqrt{235}} \;\Rightarrow\; \text{alma esbelta} $$

**Corresponde aplicar Sección F.5.**

Limitaciones (Sección F.13.2). Ecuaciones (F.13-3)\* y (F.13-4)\*.

$$ \text{Para } a/h \le 1{,}5 \qquad \dfrac{h}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 < 342{,}5 = 5250 \times \sqrt{\dfrac{1}{235}} = 5.250 \cdot \sqrt{\dfrac{1}{F_{yf}}} \qquad \text{VERIFICA} $$

$$ \text{Para } a/h > 1{,}5 \qquad \dfrac{h}{t_{w}} = 226{,}7 < 335 = \dfrac{96.000}{\sqrt{235(235 + 114)}} = \dfrac{96.000}{\sqrt{F_{yf}(F_{yf} + 114)}} \qquad \text{VERIFICA} $$

Como se emplearán rigidizadores transversales no corresponde $h/t_{w} \le 260$.

Estados Límites (Sección F.5)

Siendo sección simétrica no se analiza el Estado Límite de Fluencia del Ala traccionada.

B- 1) Estado Límite de Pandeo del ala comprimida (Sección F.5.3)

Siendo el ala compacta (λ_f ≤ λ_{pf}) no es aplicable el Estado Límite

B- 2) Estado Límite de Pandeo lateral Torsional (Sección F.5.2)

(a) Tramo extremo. L_b = 500 cm

M_n = R_e R_{pg}F_{cr}S_{xc} (10)^{-3} Ec. (F.5-2)

**R_e = 1,0**

$$ R_{pg} = 1 - \dfrac{a_{w}}{1200 + 300a_{w}}\left(\dfrac{h_{c}}{t_{w}} - 2.550\sqrt{\dfrac{1}{F_{crf}}}\right) \le 1{,}0 \qquad \text{Ec. (F.5-6)*} $$

h_c = 180 cm (sección doble simetría)  
h_o = 180+1,905 = 181,905 cm  
d = 180+2x1,905 = 183,81 cm

$$ a_{w} = \dfrac{h_{c}t_{w}}{b_{fc}t_{fc}} = \dfrac{180 \times 0{,}794}{40 \times 1{,}905} = 1{,}876 < 10 $$

$$ r_{t} = \dfrac{b_{fc}}{\sqrt{12\left(\dfrac{h_{o}}{d} + \dfrac{a_{w}}{6}\dfrac{h^{2}}{h_{o}d}\right)}} = \dfrac{40}{\sqrt{12\left(\dfrac{181{,}905}{183{,}81} + \dfrac{1{,}876}{6} \times \dfrac{180^{2}}{181{,}905 \times 183{,}81}\right)}} = 10{,}154 \text{ cm} \qquad \text{Ec. (F.4-10)} $$

$$ L_{p} = 492\,r_{t} \cdot \sqrt{\dfrac{1}{F_{yf}}} = 492 \times 10{,}154 \times \sqrt{\dfrac{1}{235}} = 325{,}9 \text{ cm} \qquad \text{Ec. (F.5-5a)} $$

$$ L_{r} = 1.405\,r_{t} \cdot \sqrt{\dfrac{1}{F_{yf} - F_{r}}} = 1.405 \times 10{,}154 \times \sqrt{\dfrac{1}{235 - 114}} = 1.297{,}1 \text{ cm} \qquad \text{Ec. (F.5-5a)*} $$

Resulta L_p = 325,9 cm < L_b = 500 cm < L_r = 1297,1 cm

Se determina C_b

$$ C_{b} = \dfrac{12{,}5M_{max}}{2{,}5M_{max} + 3M_{A} + 4M_{b} + 3M_{C}} $$

![](figuras/fig-p105-7.jpg)

*Descripción de la figura:* diagrama de momentos del tramo extremo: 963,1, 1832,5 y 2608,1 en los cuartos y 3290 en el extremo (kNm).

$$ C_{b} = \dfrac{12{,}5 \times 3290}{2{,}5 \times 3290 + 3 \times 963{,}1 + 4 \times 1832{,}5 + 3 \times 2608{,}1} = 1{,}57 $$

$$ F_{cr} = C_{b}\left[F_{yf} - (F_{yf} - F_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \le F_{yf} \qquad \text{Ec. (F.5-3)} $$

$$ F_{cr} = 1{,}57 \times \left[235 - (235 - 114)\left(\dfrac{500 - 325{,}9}{1297{,}1 - 325{,}9}\right)\right] = 334{,}9\text{ MPa } > 235\text{ MPa} $$

Luego resulta la tensión crítica del ala para Pandeo Lateral-torsional $F_{crf}$ = 235 MPa = $F_{yf}$

$$ R_{pg} = 1 - \dfrac{1{,}876}{1200 + 300 \times 1{,}876}\left(\dfrac{180}{0{,}794} - 2.550\sqrt{\dfrac{1}{235}}\right) = 0{,}936 < 1{,}0 \;\Rightarrow\; R_{pg} = 0{,}936 \qquad \text{Ec. (F.5-6)*} $$

La Resistencia Nominal para el Estado Límite analizado resulta

M_n = R_e R_{pg}F_{cr}S_{xc} (10)^{-3} = 1x0,936x235x17.917x0,001 = 3941 kNm Ec. (F.5-2)

- Resistencia de Diseño

M_d = φ. M_n = 0,9 x3941 MPa = 3546,9 kN m > M_u = 3290 kN m ⇒ VERIFICA

**(b) Tramo central. L_b = 400 cm**

Respecto del tramo extremo varían C_b y L_b con lo que cambia la tensión crítica

Se adopta C_b = 1,0 por ser el diagrama M en el tramo central prácticamente uniforme

$$ F_{cr} = C_{b}\left[F_{yf} - (F_{yf} - F_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \le F_{yf} \qquad \text{Ec. (F.5-3)} $$

$$ F_{cr} = 1 \times \left[235 - (235 - 114)\left(\dfrac{400 - 325{,}9}{1297{,}1 - 325{,}9}\right)\right] = 225{,}8\text{ MPa } < 235\text{ MPa} $$

Luego resulta la tensión crítica del ala para Pandeo Lateral-torsional $F_{crf}$ = 225,8 MPa < $F_{yf}$

$$ R_{pg} = 1 - \dfrac{1{,}876}{1200 + 300 \times 1{,}876}\left(\dfrac{180}{0{,}794} - 2.550\sqrt{\dfrac{1}{225{,}8}}\right) = 0{,}94 < 1{,}0 \;\Rightarrow\; R_{pg} = 0{,}94 \qquad \text{Ec. (F.5-6)*} $$

La Resistencia Nominal para el Estado Límite analizado resulta

M_n = R_e R_{pg}F_{cr}S_{xc} (10)^{-3} = 1x0,94x225,8x17.917x0,001 = 3803 kNm Ec. (F.5-2)

- Resistencia de Diseño

M_d = φ. M_n = 0,9 x 3803 MPa = 3422,7 kN m > M_u = 3410 kN m ⇒ VERIFICA

B- 3) Estado Límite de Fluencia del ala comprimida (Sección F.5.1)

M_n = R_e R_{pg}F_{yf} S_{xc} (10)^{-3} Ec. (F.5-1)

Siendo el ala compacta se alcanza la tensión de Fluencia F_{yf} por lo que el Mometo Nominal resulta mayor que para el Estado Límite de Pandeo Lateral-torsional. VERIFICA

**(C) RESISTENCIA A CORTE**

Se colocarán rigidizadores utilizando la acción del campo a tracción. Aplicamos Capítulo G (Sección G.3)

- Panel extremo

No está permitida la utilización del campo a tracción en los paneles extremos de una viga armada (Sección G.3.1).

Se propone a = 100 cm

El corte determinante en este panel es V_u = 808 kN

$$ \text{Se verifica} \quad (a/h_{w}) = 0{,}56 < 3 \quad \text{o} \quad \dfrac{a}{h_{w}} = \dfrac{100}{180} = 0{,}56 < \left[\dfrac{260}{(h_{w}/t_{w})}\right]^{2} = \left[\dfrac{260}{(180/0{,}794)}\right]^{2} = 1{,}31 $$

La Resistencia Nominal a corte está dada por (Sección G.2.1):

V_n = 0,6 F_{yw} A_w C_v (10)^{-1} Ec. (G.2-1)

$$ \text{Se calcula} \quad k_{v} = 5 + \dfrac{5}{(a/h_{w})^{2}} = 5 + \dfrac{5}{(100/180)^{2}} = 21{,}2 \qquad \text{Ec. (G.2-6)} $$

$$ \dfrac{h_{w}}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 > 184{,}12 = 613\sqrt{k_{v}/F_{yw}} = 613\sqrt{21{,}2/235} $$

$$ \text{resulta} \quad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} = \dfrac{302.000 \times 21{,}2}{(180/0{,}794)^{2} \times 235} = 0{,}53 \qquad \text{Ec. (G.2-5)*} $$

La Resistencia Nominal es:

V_n = 0,6x235x(180x0,794)x0,53x0,1 = 1068,1 kN

La Resistencia de Diseño es:

V_d = φ. V_n = 0,9 x1068,1 = 961,2 kN > V_u = 808 kN ⇒ VERIFICA ⇒ a = 100 CORRECTO

- Panel siguiente

Se propone a = 200 cm

El corte determinante en este panel es V_{u1} = 808 – 60 x 1 = 748 kN

$$ \text{Se verifica} \quad (a/h_{w}) = 1{,}11 < 3 \quad \text{o} \quad \dfrac{a}{h_{w}} = \dfrac{200}{180} = 1{,}111 < \left[\dfrac{260}{(h_{w}/t_{w})}\right]^{2} = \left[\dfrac{260}{(180/0{,}794)}\right]^{2} = 1{,}31 $$

Puede utilizarse la acción del campo a tracción (SecciónG.3.2)

$$ \text{Se calcula} \quad k_{v} = 5 + \dfrac{5}{(a/h_{w})^{2}} = 5 + \dfrac{5}{(200/180)^{2}} = 9{,}05 \qquad \text{Ec. (G.2-6)} $$

Se determinan los valores límites de la relación (h_w/t_w) para calcular el Coeficiente C_v:

$$ \dfrac{h_{w}}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 > 120{,}3 = 613\sqrt{k_{v}/F_{yw}} = 613\sqrt{9{,}05/235} $$

$$ \text{resulta} \quad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} = \dfrac{302.000 \times 9{,}05}{(180/0{,}794)^{2} \times 235} = 0{,}226 \qquad \text{Ec. (G.2-5)*} $$

Aplicando Sección G.3.2 – caso (b).

$$ \text{Para } \dfrac{h}{t_{w}} > 492\sqrt{\dfrac{k_{v}}{F_{yw}}} \qquad \dfrac{180}{0{,}794} = 226{,}7 > 96{,}55 = 492\sqrt{\dfrac{k_{v}}{F_{yw}}} = 492\sqrt{\dfrac{9{,}05}{235}} $$

La Resistencia Nominal con acción de campo a tracción es:

$$ V_{n} = 0{,}6 \cdot A_{w} \cdot F_{yw} \cdot \left(C_{v} + \dfrac{1 - C_{v}}{1{,}15\sqrt{1 + (a/h)^{2}}}\right) \cdot (10^{-1}) \qquad \text{Ec. (G.3-2)*} $$

$$ V_{n} = 0{,}6 \times 180 \times 0{,}794 \times 235 \cdot \left(0{,}226 + \dfrac{1 - 0{,}226}{1{,}15\sqrt{1 + (200/180)^{2}}}\right) \cdot (10^{-1}) = 1362{,}7\text{ kN} $$

La Resistencia de Diseño es:

V_d = φ. V_n = 0,9 x 1362,7 = 1226,4 kN > V_u = 748 kN ⇒ VERIFICA ⇒ a = 200 CORRECTO

- Se prueba con una separación mayor para ver si también verifica:

Se propone a = 400 cm

$$ \text{Se verifica} \quad (a/h_{w}) = 2{,}222 < 3 \quad \text{o} \quad \dfrac{a}{h_{w}} = \dfrac{400}{180} = 2{,}222 > \left[\dfrac{260}{(h_{w}/t_{w})}\right]^{2} = \left[\dfrac{260}{(180/0{,}794)}\right]^{2} = 1{,}31 $$

Al no satisfacerse la segunda condición NO puede utilizarse la resistencia del campo a tracción (Sección G.3.1). (Se aplica Sección G.2.1)

Resulta k_v = 5

Se determinan los valores límites de la relación $h/t_{w}$ para calcular el Coeficiente $C_{v}$:

$$ \dfrac{h_{w}}{t_{w}} = \dfrac{180}{0{,}794} = 226{,}7 > 89{,}4 = 613\sqrt{k_{v}/F_{yw}} = 613\sqrt{5/235} $$

$$ \text{resulta} \quad C_{v} = \dfrac{302.000\,k_{v}}{(h/t_{w})^{2}F_{yw}} = \dfrac{302.000 \times 5}{(180/0{,}794)^{2} \times 235} = 0{,}125 \qquad \text{Ec. (G.2-5)*} $$

La Resistencia Nominal es:

$$ V_{n} = 0{,}6 \cdot A_{w} \cdot F_{yw} \cdot C_{v} \cdot (10^{-1}) \qquad \text{Ec. (G.2-1)} $$

V_n = 0,6x235x(180x0,794)x0,125x0,1 = 251,9 kN

La Resistencia de Diseño es:

V_d = φ. V_n = 0,9 x251,9 = 226,71 kN < V_{u1} = 748 kN ⇒ NO VERIFICA ⇒  
⇒ a = 400 NO es CORRECTO

- Luego se adopta a = 200 cm para los rigidizadores interiores

En la Figura Ej.15-3 está indicada la distribución de los rigidizadores:

![](figuras/fig-p109-3.jpg)

*Descripción de la figura:* distribución de rigidizadores entre el apoyo y la carga $P_u$ (500 cm): rigidizador de apoyo R1 y rigidizadores interiores R2 a 100 cm, 300 cm y 500 cm del apoyo; panel 1 de 100 cm y paneles 2 y 3 de 200 cm. Dimensiones en cm.

**Figura Ej.15-3**

- Verificación de la interacción entre flexión y corte

Aplicación Sección G.7. Se verifica en paneles que desarrollan la acción del Campo a tracción.

Corresponde verificar interacción si:

0,6 φ.V_n ≤ V_u ≤ φ.V_n (φ = 0,90)

**y**

0,75 φ.M_n ≤ M_u ≤ φ.M_n (φ = 0,90)

- Se verifica la Ecuación de interacción en el panel 3 con los máximos M_u y V_u correspondientes al panel:

V_u = 808 – ( 1 + 2 ) x 60 = 628 kN M_u = 3290 kNm

Resulta 0,6x1226,4 = 735,8 kN > V_u = 628 kN

**y**

0,75x3546,9 = 2660 kNm < M_u= 3290 kNm

No se cumplen las dos condiciones simultáneamente

**NO corresponde verificar interacción flexión y corte en el Panel 3**

- Se verifica la Ecuación de interacción en el panel 2 con los máximos M_u y V_u correspondientes al panel:

V_u = 808 – 1 x 60 = 748 kN M_u = 2154 kNm

Resulta 0,6x1226,4 = 735,8 kN < V_u = 748 kN

**y**

0,75x3546,9 = 2660 kNm > M_u= 2154 kNm

No se cumplen las dos condiciones simultáneamente

**NO corresponde verificar interacción flexión y corte en el Panel 2**

**(D).- Proyecto de los rigidizadores**

- R_1 = Rigidizador de Apoyo

Se aplica la Sección J.10.8. Se propone la sección indicada en la Figura Ej.15-4

![](figuras/fig-p110-1.jpg)

*Descripción de la figura:* rigidizadores de apoyo a ambos lados del alma, de 15,24 cm de ancho y 1,59 cm de espesor; el ancho colaborante de alma es 12 $t_w$ = 9,528 cm.

**Figura Ej.15-4**

Condiciones de Sección J.10.8.

- Ancho del rigidizador:

$$ h_{st} + t_{w}/2 = 15{,}24 + 0{,}794/2 = 15{,}64 \text{ cm} > (b_{f}/3) = (40/3) = 13{,}33 $$

$$ \dfrac{15{,}24}{1{,}59} = 9{,}6 < 0{,}56\sqrt{\dfrac{E}{F_{y}}} = \dfrac{250}{\sqrt{235}} = 16{,}3 $$

- t_{st}= 1,59 >(t_f/2) = (1,905/2) = 0,953

Se verifica como columna en la sección extrema (Apoyo) que es la más crítica.

A_{st} = 2x15,24x1,59 + 12x0,794x0,794 = 56,03 cm^2

$$ I_{stx} = \dfrac{1{,}59 \times (15{,}24 \times 2 + 0{,}794)^{3}}{12} = 4052{,}9\text{ cm}^{4} $$

$$ r_{st} = \sqrt{\dfrac{I_{stx}}{A_{st}}} = \sqrt{\dfrac{4052{,}9}{56{,}03}} = 8{,}50\text{ cm} $$

Aplicamos Capítulo E. Secciones E.1 y E.3.

$$ \lambda_{c} = \dfrac{1}{\pi}\sqrt{\dfrac{F_{y}}{E}}\left(\dfrac{k \cdot h}{r}\right) = \dfrac{1}{\pi}\sqrt{\dfrac{235}{200000}}\left(\dfrac{0{,}75 \times 180}{8{,}50}\right) = 0{,}173 < 1{,}5 $$

$$ F_{cr} = (0{,}658^{\lambda_{c}^{2}}) \cdot F_{y} = (0{,}658)^{0{,}173^{2}} \times 235 = 232{,}1\text{ MPa} $$

P_n = F_{cr}. A_g. (10^{-1}) = 232,1 x 56,03x (10^{-1}) = 1300 kN

Resistencia de Diseño:

P_d = φ_c.P_n = 0,85x1300 kN = 1105 kN > V_u = 808 kN ⇒ VERIFICA

**Se adoptan rigidizadores de apoyo a ambos lados del alma de 1,59 cm x 15,24 cm**

(5/8”x6”)

- R_2 = Rigidizador Interior

Aplicamos Capítulo G: Sección G.2.2 y Sección G.3.3

**Figura Ej.15-5**

![](figuras/fig-p111-4.jpg)

*Descripción de la figura:* rigidizador interior de 12,7 cm de ancho y 1,27 cm de espesor, de un solo lado del alma.

Por Sección G.2.2.

$$ I_{st} \ge a \cdot t_{w}^{3} \cdot j \qquad \text{Ec. (G.2-7)} $$

$$ j = \dfrac{2{,}5}{\left(a/h\right)^{2}} - 2 = \dfrac{2{,}5}{\left(100/180\right)^{2}} - 2 = 6{,}1 > 0{,}5 \;\Rightarrow\; j = 6{,}1 \qquad \text{Ec. (G.2-8)} $$

$$ I_{st} \ge 100 \times (0{,}794)^{3} \times 6{,}1 = 305{,}35\text{ cm}^{4} \qquad I_{st} = (h_{st}^{3} \cdot t_{st})/3 $$

$$ \text{fijando } t_{st} = 1{,}27 \text{ cm} \;\Rightarrow\; h_{st} = \sqrt[3]{\dfrac{3 \cdot I_{st}}{t_{st}}} = \sqrt[3]{\dfrac{3 \times 305{,}35}{1{,}27}} = 9 \text{ cm} $$

Se adoptan Rigidizadores de un lado del alma con:

**h_{st} = 12,7 (5”) t_{st} = 1,27 cm(1/2”) con separación mostrada en Figura Ej. 15-3**

Por Sección G.3.3 deberán cumplir por acción del campo a tracción:

$$ \dfrac{h_{st}}{t_{st}} = \dfrac{12{,}7}{1{,}27} = 10 < \dfrac{250}{\sqrt{235}} = 16{,}30 \qquad \text{Ec. (G.3-3)*} $$

$$ I_{st} \ge I_{st1} + (I_{st2} - I_{st1})\left[\dfrac{V_{u} - V_{d1}}{V_{d2} - V_{d1}}\right] \qquad \text{Ec. (G.3-4)} $$

**I_{st1} = 305,35 cm^4**

$$ I_{st2} = \dfrac{h^{4}\rho_{st}^{1{,}3}}{40}\left(\dfrac{F_{yw}}{E}\right)^{1{,}5} = \dfrac{180^{4} \times 1^{1{,}3}}{40}\left(\dfrac{235}{200000}\right)^{1{,}5} = 1057{,}03 \text{ cm}^{4} \qquad \text{Ec. (G.3-5)} $$

V_u = 808 kN

V_{d1} = 0,9x0,6x180x0,794x235x0,226x0,1 = 409,9 kN

V_{d2} = 1226,4 kN

$$ I_{st} \ge 305{,}35 + (1057{,}03 - 305{,}35)\left[\dfrac{808 - 409{,}9}{1226{,}4 - 409{,}9}\right] = 671{,}85\text{ cm}^{4} $$

I_{st} = (h_{st}^3.t_{st})/3 = (12,7^3x1,27)/3 = 867,1 cm^4 > 671,85 cm^4 VERIFICA

(E).- Verificación a Carga concentrada ( P_u = 388 kN). (Sección J.10)

Se aplica sobre el ala superior de la viga. Se deben verificar los siguientes Estados Límites

- Fluencia local del Alma (Sección J.10.2)

Suponemos que la longitud de aplicación de la carga N = 12 cm

k = 1,905 cm + 0,5 cm = 2,405 cm

R_n = (5 k + N).F_{yw}. t_w. (10)^{-1} = (5x2,405+12)x235x0,794x0,1 = 448,3 kN Ec. (J.10-2)

La Resistencia de Diseño es:

R_d = φ. R_n = 1 .x 448,3 kN = 448,3 kN >P_u = 388 kN VERIFICA

- Pandeo localizado del Alma (Sección J.10.3, caso (a))

$$ R_{n} = 35{,}8\,t_{w}^{2} \cdot \left[1 + 3 \cdot \left(\dfrac{N}{d}\right) \cdot \left(\dfrac{t_{w}}{t_{f}}\right)^{1{,}5}\right] \cdot \sqrt{\dfrac{F_{yw} \cdot t_{f}}{t_{w}}} \qquad \text{Ec. (J.10-4)*} $$

$$ R_{n} = 35{,}8 \times 0{,}794^{2} \times \left[1 + 3 \times \left(\dfrac{12}{183{,}81}\right) \times \left(\dfrac{0{,}794}{1{,}905}\right)^{1{,}5}\right] \times \sqrt{\dfrac{235 \times 1{,}905}{0{,}794}} = 564{,}2\text{ kN} $$

La Resistencia de Diseño es: R_d = φ. R_n = 0,75x564,2 = 423,1 kN >P_u = 388 kN VERIFICA

- Pandeo lateral del Alma. (Sección J.10.4(b))

(h/t_w)/(L/b_f) =(180/0,794)/(1400/40) = 6,48 no es aplicable el estado límite.

- En base a las verificaciones anteriores NO sería necesario colocar rigidizador por la acción de la carga concentrada pero se colocan para desarrollar el efecto de campo a tracción en el panel 2 (Figura Ej.15-3).

**(F).– Unión soldada ala-alma**

Aplicación Capítulo J, Sección J.2.

Se dimensiona la soldadura solamente con el flujo de corte.

- Flujo de cortante a través de la soldadura:

V_u = 808 kN

$$ F = \dfrac{V_{u}}{I_{x}} \cdot A_{f} \cdot \left(\dfrac{h}{2} + \dfrac{t_{f}}{2}\right) = \dfrac{808}{1.646.637} \times (40 \times 1{,}905) \times \left(90 + \dfrac{1{,}905}{2}\right) = 3{,}40 \text{ kN/cm} $$

(flujo de corte por unidad de longitud)

- Dimensiones de la soldadura

.  
Según Sección J.2.2 (b) no es necesario aplicar Tabla J.2-4 para tamaño mínimo de soldadura.

lado mínimo (Tabla J.2-4) d = 6mm

$$ \text{Espesor de la garganta} \quad e_{g} = \dfrac{d}{\sqrt{2}} \qquad d = \text{lado de la soldadura} \qquad e_{g} = \text{espesor de garganta} $$

- Esfuerzo en la soldadura

$$ f_{s} = \dfrac{F}{e_{g}} \cdot 10 = \dfrac{3{,}40}{d/\sqrt{2}} \times 10 = \dfrac{48{,}1}{d} \text{ MPa/cm} $$

- Capacidad de la soldadura (Tabla J.2-5)

$$ F_{s} = \phi \cdot 0{,}6 \cdot F_{EXX} = 0{,}60 \times 0{,}6 \times 480 = 172{,}8 \text{ MPa por cada filete} $$

Para 2 filetes = 2 F_s

Igualando:

$$ f_{s} = 2 \cdot F_{s} \;\Rightarrow\; \dfrac{48{,}1}{d} \text{ MPa/cm} = 2 \times 172{,}8 \text{ MPa} $$

$$ d = 0{,}14 \text{ cm} = 1{,}4 \text{ mm} \;\Rightarrow\; \text{Se adopta } d = 4 \text{ mm} $$
