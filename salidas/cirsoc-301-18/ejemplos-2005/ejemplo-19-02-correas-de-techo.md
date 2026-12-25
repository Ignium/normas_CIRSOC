# Ejemplo 19 (nave con entrepiso), parte 2: correas de techo

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 9–20.*

- Para viento S-N

P_1 = (4+1,5). 5. 0,75. 0,65 = 13,41 kN (↓) succión  
M_c = 134,04 kN.m  
VT_4 = 20,11 kN  
CoT_3 = -31,92 kN  
CoT_1 =+23,95 kN  
R_A = 20,11 kN

**DIMENSIONAMIENTO DE CORREAS DE TECHO**

Se plantea para las correas de techo dos tipos de secciones transversales: las correas que pertenecen a las vigas de contraviento CV_1 y CV_2 (CoT_1 y CoT_3) serán de sección tubo rectangular y se dimensionarán a continuación. Las otras correas (CoT_2) serán de perfiles C de chapa plegada en frío y su dimensionamiento escapa a la aplicación del presente reglamento debiendo ser realizado por el Reglamento CIRSOC 303.  
La correa, se plantea como viga tipo Gerber con la disposición de la Figura 19-10(a)

![](figuras/fig-p188-1.jpg)

*Descripción de la figura:* (a) media correa Gerber: voladizo de 100 cm y cuatro tramos de 500 cm; correa de 12 m, tramo intermedio de 300 cm entre dos articulaciones y otra correa de 12 m. (b) Planta del módulo de 500 cm entre VT3 y VT4, con las tillas a los tercios de la luz (167 cm) y su anclaje a la cumbrera.

**Figura Ej.19-10(a)**

**Figura Ej.19-10(b)**

Se plantean apoyos con tillas a los tercios de la luz para disminuir la luz de flexión y de pandeo según y (ver Figura Ej. 19-10(b)).

De acuerdo al análisis de carga (ver pág. Ej.19-5), las acciones nominales sobre las correas son:

q_D= (0,29 + 0,035). 1,4 = 0,455 kN/m

![](figuras/fig-p189-1.jpg)

*Descripción de la figura:* correa sobre el faldón inclinado un ángulo α, con la carga vertical q y sus componentes $q_x$ y $q_y$.

q_{Lr}= (0,30. 1,4) = 0,42 kN/m

q_{WN-S}= [0,65. 0,65. (1,4. (1/cosα))] = 0,594 kN/m

q_{WE-O}= [0,65. 0,90. (1,4. (1/cosα))] = 0,823 kN/m

$$ \alpha = \text{arctg}\left(\dfrac{0{,}8}{8{,}4}\right) $$

α = 5,44°  
Las correas perimetrales (CoT_1) reciben la mitad de carga.  
Además las correas que pertenecen a la viga de contraviento están solicitadas a esfuerzos axiles.

**Dimensionamiento de correa CoT_3**

Por las acciones gravitatorias (D y L_r) está sometida a flexión alrededor de ambos ejes de simetría (flexión disimétrica).  
Por acción del viento está sometida a flexión alrededor del eje x-x y esfuerzos axiles.  
Las acciones nominales son:

D q_{Dx}= 0,455. cos α = 0,453 kN/m  
q_{Dy}= 0,455. sen α = 0,043 kN/m

L_r q_{Lrx}= 0,42. cos α = 0,418 kN/m  
q_{Lrx}= 0,42. sen α = 0,040 kN/m

W_{N-S} q_{wx}= 0,594 kN/m  
N_c = -31,92 kN de CV_2

W_{E-O} q_{wx}= 0,823 kN/m  
N_c = 34,05 kN (-) de CV_2  
N_T = 35,11 kN (+) de CV_2

De acuerdo al Capítulo A, Sección A.4.2., la resistencia requerida surge de la combinación crítica de las siguientes combinaciones de acciones.

**1,4 D (A.4-1)**  
**1,2 D + 1,6 L_r (A.4-3)**

0,9 D ± 1,3 W (A.4-6)

En la combinación A.4-3 no se considera 0,8 W por producir solicitaciones de flexión de sentido contrario a D y L_r. De acuerdo con la Sección C.1. se aplicará análisis global elástico. Por ello se resuelve la viga Gerber para las acciones nominales y obtenidas las solicitaciones nominales se determinarán las resistencias requeridas con los factores de carga correspondientes a las combinaciones arriba indicadas.

Se obtienen los siguientes diagramas de M y V nominales (Figura Ej.19-11).

![](figuras/fig-p190-1.jpg)

*Descripción de la figura:* correa de 8 tramos de 500 cm con voladizos de 100 cm en los extremos (nudos 1 a 15). Apoyos en los nudos 2, 3, 4, 7, 8, 9, 12, 13 y 14; articulaciones en 5, 6, 10 y 11, a 100 cm de los apoyos vecinos. Valores nominales de los diagramas, en kN.m y kN:

| Momento $M_x$ | 2 | 2–3 | 3 | 3–4 | 4 | 4–7 | 7 | 7–8 | 8 | 8–9 | 9 | 9–12 | 12 | 12–13 | 13 | 13–14 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D | 0,23 | 0,74 | 1,14 | 0,39 | 0,91 | 0,51 | 0,91 | 0,48 | 1,01 | 0,48 | 0,91 | 0,51 | 0,91 | 0,39 | 1,14 | 0,74 | 0,23 |
| Lr | 0,21 | 0,68 | 1,05 | 0,37 | 0,84 | 0,47 | 0,84 | 0,44 | 0,89 | 0,44 | 0,84 | 0,47 | 0,84 | 0,37 | 1,19 | 0,68 | 0,21 |
| W N-S | 0,30 | 0,97 | 1,49 | 0,52 | 1,19 | 0,67 | 1,19 | 0,63 | 1,26 | 0,63 | 1,19 | 0,67 | 1,19 | 0,52 | 1,49 | 0,97 | 0,30 |
| W E-O | 0,41 | 1,34 | 2,06 | 0,72 | 1,65 | 0,93 | 1,65 | 0,87 | 1,75 | 0,87 | 1,65 | 0,93 | 1,65 | 0,72 | 2,06 | 1,34 | 0,41 |

En D y Lr los apoyos traccionan la cara superior y los tramos la inferior; con viento es al revés.

| Corte $V_x$ (sobre el eje / bajo el eje) | 2 | 3 | 4 | 7 | 8 | 9 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| D | 1,00 / 0,47 | 1,23 / 1,37 | 1,18 / 1,14 | 1,17 / 1,19 | 1,20 / 1,20 | 1,17 / 1,19 | 1,18 / 1,14 | 1,23 / 1,37 | 1,00 / 0,47 |
| Lr | 0,88 / 0,42 | 1,09 / 1,21 | 1,04 / 1,00 | 1,03 / 1,05 | 1,06 / 1,06 | 1,03 / 1,05 | 1,04 / 1,00 | 1,09 / 1,21 | 0,88 / 0,42 |
| W N-S | 0,59 / 1,25 | 1,72 / 1,54 | 1,43 / 1,48 | 1,49 / 1,47 | 1,50 / 1,50 | 1,49 / 1,47 | 1,43 / 1,48 | 1,72 / 1,54 | 0,59 / 1,25 |
| W E-O | 0,82 / 1,73 | 2,39 / 2,14 | 1,98 / 2,06 | 2,06 / 2,04 | 2,08 / 2,08 | 2,06 / 2,04 | 1,98 / 2,06 | 2,39 / 2,14 | 0,82 / 1,73 |

*Nota de transcripción:* el momento de Lr en el apoyo 13 figura como 1,19; por simetría con el apoyo 3 sería 1,05, que es el valor usado en las combinaciones.

**Figura Ej.19-11**

Para la flexión alrededor del eje y-y (las tillas se ubican a 1/3 L)

![](figuras/fig-p191-1.jpg)

*Descripción de la figura:* correa para la flexión alrededor de y-y: apoyos cada 167 cm (tillas a los tercios de los tramos de 500 cm), voladizo de 100 cm y articulaciones. Puntos A (primer apoyo), B (primera tilla) y C (apoyo a 1000 cm de A); la sección marcada está a 500 cm de A.

**Figura Ej.19-12**

Para D q_y = 0,043 kN/m

M_{yA}=0,0215 kNm  
M_{yB}=0,012 kNm (sección de M_{xmax})  
M_{yC}=0,034 kNm  
V_{max} ≅ 0,038 kN

Para L_r M_{yA}=0,02 kNm  
M_{yB}=0,011 kNm (sección de M_{xmax})  
M_{yC}=0,032 kNm  
V_{max} = 0,035 kN

Con las combinaciones de acciones obtenemos las resistencias requeridas

1- 1,4 D  
V_{1xmax} = 1,4. 1,37 = 1,92 kN  
M_{1xmax} = 1,4. 1,14 = 1,60 kN.m  
V_{1ymax} = 1,4. 0,038 = 0,053 kN  
M_{1ymax} = 1,4. 0,012 = 0,017 kN.m

2- 1,2 D + 1,6 L_r  
V_{2x} = 1,2. 1,37 + 1,6. 1,21 = 3,58 kN  
M_{2x} = 1,2. 1,14 + 1,6. 1,05 = 3,05 kN.m  
V_{2y} = 1,2. 0,038 + 1,6. 0,035 = 0,102 kN  
M_{2y} = 1,2. 0,012 + 1,6. 0,011 = 0,032 kN.m

3- 0,9 D - 1,3 W_{N-S} (en correas comprimidas por pertenecer a viga de contraviento) V_{3x} = 0,9. 1,20 - 1,3. 1,50 = 0,87 kN  
M_{3x} = 0,9. 1,01 - 1,3. 1,26 = -0,73 kN.m  
V_{3y} = 0,9. 0,038 = 0,035 kN  
M_{3y} = 0,9. 0,012 = 0,011 kN.m  
N_3 = -31,92. 1,3 = -41,50 kN (compresión)

4- 0,9 D - 1,3 W_{E-O} (en correas comprimidas y traccionadas por pertenecer a viga de contraviento)  
V_{4x} = 0,9. 1,20 - 1,3. 2,08 = -1,624 kN  
M_{4x} = 0,9. 1,01 - 1,3. 1,75 = -1,366 kN.m  
V_{4y} = 0,035 kN

M_{4y}= 0,011 kN.m  
N_4 = 34,04 (-). 1,3 = 44,25 kN (-) (a) = 35,11 (+). 1,3 = 45,65 kN (+) (b)

Las mayores solicitaciones requeridas resultan de las combinaciones  
Comb. 2  
Comb. 4(a) (mayor compresión)  
Comb. 4(b) (mayor tracción)

**Sección propuesta**

Se propone una sección tubo 40x120x2. El acero tiene F_y=235 MPa, las propiedades de las sección son:  
A = 6,206 cm^2  
Z_x = 23,364 cm^3 S_x = 17,76 cm^3  
Z_y = 10,564 cm^3 S_y = 9,39 cm^3  
I_x = 106,534 cm^4 r_x = 4,143 cm  
I_y = 18,775 cm^4 r_y = 1,74 cm

$$ J = \dfrac{2 \cdot (b \cdot h)^{2}}{(b/t_{1}) + (h/t_{2})} = \dfrac{2 \cdot (11{,}8 \cdot 3{,}8)^{2}}{\left(\dfrac{11{,}8}{0{,}2}\right) + \left(\dfrac{3{,}8}{0{,}2}\right)} = 51{,}56\text{ cm}^{4} $$

**A- Verificación de la Combinación 2**

Se verificaran los estados límites últimos para flexión según ambos ejes de simetría (Capítulo H) con  
M_{ux}= 3,05 kN.m  
M_{uy}= 0,032 kN.m  
V_{ux} = 3,58 kN  
V_{uy} = 0,102 kN

Para la flexión disimétrica se verificará con la ecuación de interacción H-1-1b, para P_u = 0. Se deben determinar:

I- Resistencia nominal a flexión alrededor de “x-x” (M_{nx}) (Según Capítulo F y Apéndice F)

**a - Pandeo local de ala**

Tabla B.5-1(\*). Caso 10

$$ \lambda = \dfrac{b}{t} = \dfrac{4 - 3 \cdot 0{,}2}{0{,}2} = 17 \qquad \text{(según Sección B.5.1.-Elementos rigidizados- subsección (d))} $$

$$ \lambda_{r} = \dfrac{625}{\sqrt{F_{y}}} = \dfrac{625}{\sqrt{235}} = 40{,}8 $$

$$ \lambda_{P} = \dfrac{500}{\sqrt{235}} = \dfrac{500}{\sqrt{235}} = 32{,}6 \qquad \lambda < \lambda_{p} \;\Rightarrow\; \textbf{Sección Compacta} $$

**b - Pandeo local de alma**

Aplicamos Tabla B.5-1 (\*) - caso 9.

$$ \lambda = \dfrac{12 - 3 \cdot 0{,}2}{0{,}2} = 57 $$

$$ \lambda_{p} = \dfrac{1680}{\sqrt{235}} = 109 \qquad \lambda < \lambda_{p} \;\to\; \text{Sección Compacta} $$

Por lo tanto de I(a) y I(b) puede desarrollarse el momento plástico (Sección F.1.1.)

M_{nx} = M_{px} = Z_x. F_y. 10^{-3} = 23,364. 235. 0,001 = 5,49 kN.m (F.1-1)

M_{px}<1,5 M_y = 1,5. 235. 17,76. 10^{-3} = 6,26 kN.m

**c - Pandeo lateral**

(cargas aplicadas en el alma)

L_b = 500 cm / 3 = 167 m [sic: cm]

$$ \lambda_{p} = \dfrac{L_{p}}{r_{y}} \;\Rightarrow\; L_{p} = \lambda_{p} \cdot r_{y} $$

$$ L_{p} = \dfrac{26 \cdot r_{y}}{M_{p}} \cdot \sqrt{J \cdot A} = \dfrac{26 \cdot 1{,}74}{5{,}49} \cdot \sqrt{51{,}56 \cdot 6{,}206} = 148\text{ cm} \qquad \text{(F.1-5)*} $$

$$ L_{r} = \lambda_{r} \cdot r_{y} \qquad \lambda_{r} \text{ de Tabla A-F.1-1} $$

$$ L_{r} = \dfrac{400 \cdot r_{y}}{M_{r}} \cdot \sqrt{J \cdot A} \qquad \text{(F.1-10) *} $$

M_r = F_{yf}. S_x. (10^{-3}) (F.1-11)

F_{yf} = F_y = 235 MPa

M_r = 235. 17,76. 0,001 = 4,17 kN.m

Luego

$$ L_{r} = \dfrac{400 \cdot 1{,}74}{4{,}17} \cdot \sqrt{51{,}56 \cdot 6{,}206} \cong 2986\text{ cm} $$

148 = L_p < L_b ( 167) < L_r = 2986

De acuerdo a sección F.1.2.(a), la resistencia nominal a flexión es:

$$ M_{x} = C_{b} \cdot \left[M_{p} - (M_{p} - M_{r})\left(\dfrac{L_{b} - L_{p}}{L_{r} - L_{p}}\right)\right] \le M_{p} \tag{F.1-2} $$

Dada la pequeña variación de momento en el tramo central no arriostrado de longitud L_b=1,67 cm [sic: m] se puede tomar conservadoramente C_b=1

$$ M_{n} = 1 \cdot \left[5{,}49 - (5{,}49 - 4{,}17)\left(\dfrac{167 - 148}{2986 - 148}\right)\right] = 5{,}48\text{ kNm} < M_{p} $$

M_n = 5,48 kN.m

De I-a, I-b y I-c, M_{nx} = 5,48 kN.m

**II- Resistencia nominal a flexión alrededor de “y-y”**

**a - Pandeo local de ala**

Tabla B.5-1(\*) - Caso 10

$$ \lambda = \dfrac{b}{t} = \dfrac{12 - 3 \cdot 0{,}2}{0{,}2} = 57 $$

$$ \lambda_{r} = \dfrac{625}{\sqrt{F_{y}}} = \dfrac{625}{\sqrt{235}} = 40{,}8 $$

λ > λ_r ⇒ Ala esbelta ⇒Sección A-F.1 de Tabla A-F.1.1

$$ F_{cr} = \dfrac{S_{eff}}{S_{x}} \cdot F_{y} $$

Se debe determinar S_{eff}. Aplicamos Apéndice B- Sección A-B.5.3.b (a).

$$ b_{e} = \dfrac{855 \cdot t_{f}}{\sqrt{f}} \cdot \left[1 - \dfrac{170}{(b/t) \cdot \sqrt{f}}\right] \quad \text{para } \left(\dfrac{b}{t}\right) \ge \dfrac{625}{\sqrt{f}} \qquad \text{(A-B.5-11)*} $$

la máxima tensión f = F_y = 235 MPa

$$ \text{entonces } \dfrac{b}{t} = 57 > \dfrac{625}{\sqrt{235}} = 40{,}77 \text{; el ancho efectivo para esa tensión es:} $$

$$ b_{e} = \dfrac{855 \cdot 0{,}2}{\sqrt{235}} \cdot \left[1 - \dfrac{170}{(11{,}4/0{,}2) \cdot \sqrt{235}}\right] = 8{,}98 \text{ cm} < b = 11{,}4 \text{ cm.} $$

Se debe calcular el S_{eff} y la nueva posición del eje neutro

A_{eff} = A – (b – b_e). t_f = 6,206 – (11,4 - 8,98). 0,2 = 5,722 cm^2

$$ x_{G} = \dfrac{6{,}206 \cdot 2 - (11{,}4 - 8{,}98) \cdot 0{,}2 \cdot (4 - 0{,}2/2)}{5{,}722} = 1{,}839 $$

$$ I_{eff} = 18{,}775 + 6{,}206 \cdot (4/2 - 1{,}839)^{2} - [0{,}2 \cdot (11{,}4 - 8{,}98)] \cdot (4 - 1{,}839 - 0{,}1)^{2} = 16{,}88\text{ cm}^{4} $$

$$ S_{eff} = \dfrac{16{,}88}{4 - 1{,}839} = 7{,}811 \text{ cm}^{3} $$

$$ F_{cr} = \dfrac{S_{eff}}{S_{y}} \cdot F_{y} = \dfrac{7{,}811}{9{,}39} \cdot 235 = 195{,}49 \text{ MPa} $$

M_n = S_y. F_{cr}. (10^{-3})= 9,39. 195,49. 10^{-3} = 1,836 kN.m ( A-F.1-4)

**b - Pandeo local de alma**

$$ \dfrac{b}{t} = \dfrac{4 - 3 \cdot 0{,}2}{0{,}2} = 17 < \lambda_{p} = \dfrac{1680}{\sqrt{235}} = 109 \qquad \text{de Tabla B.5-1(*) – Caso 9} $$

La sección es compacta: M_n = M_p

De tabla A-F.1.1

M_n = M_p = Z_y. F_{yf}. 10^{-3} = 10,564. 235. 10^{-3} = 2,48 kN.m

**c - Pandeo lateral Torsional**

No se verifica este estado Límite para la flexión respecto al eje de menor inercia.

De II –a, II –b y II –c M_{ny} = 1,836 kN.m

III- Verificación de la ecuación de interacción (Ecuación H.1-1b con P_u=0)

$$ \left[\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}}\right] \le 1 $$

$$ \left[\dfrac{3{,}05}{0{,}9 \cdot 5{,}48} + \dfrac{0{,}032}{0{,}9 \cdot 1{,}836}\right] = 0{,}62 + 0{,}02 = 0{,}64 < 1 \;\Rightarrow\; \textbf{VERIFICA} $$

La verificación a corte se realizará al final.

**B- Verificación de la Combinación 4**

**I- Resistencia nominal a flexión alrededor de “x”**

Se verificarán para flexión disimétrica y fuerza axil (Capítulo H) con

(a) M_{ux} = 1,366 kN.m (b) M_{ux} = 1,366 kN.m  
M_{uy} = 0.011 kN.m M_{uy} = 0,011 kN.m  
N_u = 44,25 kN T_u(+)= 45,65 kN  
V_{ux} =1,624 kN V_{ux} = 1,624 kN  
V_{uy} =0,035 kN V_{uy} = 0,035 kN

**a - Pandeo local de ala**

Tabla B.5-1(\*) - Caso 10

$$ \lambda = \dfrac{b}{t} = \dfrac{4 - 3 \cdot 0{,}2}{0{,}2} = 17 $$

$$ \lambda_{p} = \dfrac{500}{\sqrt{235}} = \dfrac{500}{\sqrt{235}} = 32{,}6 \qquad \lambda < \lambda_{p} \;\Rightarrow\; \textbf{Sección Compacta} $$

M_n = M_p = 5,49 kN.m

**b - Pandeo local de alma**

Aplicamos Tabla B.5-1 (\*) - caso 13. Se debe verificar la observación (h) de la tabla.

$$ \dfrac{\Delta_{f}}{\Delta_{w}} = \dfrac{(4 - 0{,}2) \cdot 2}{(12 - 0{,}2) \cdot 2} = 0{,}33 < 2 \qquad \textbf{VERIFICA} $$

$$ \dfrac{P_{U}}{\phi \cdot P_{y}} = \dfrac{44{,}25}{0{,}9 \cdot 235 \cdot 6{,}206 \cdot 10^{-1}} = 0{,}34 \qquad \text{(para compresión máxima)} $$

Caso > 0,33

$$ \lambda_{p} = \dfrac{665}{\sqrt{F_{y}}} = 43{,}4 $$

$$ \lambda_{r} = \dfrac{2550}{\sqrt{F_{y}}}\left(1 - 0{,}74\dfrac{P_{U}}{\phi \cdot P_{y}}\right) = \dfrac{2550}{\sqrt{235}}(1 - 0{,}74 \cdot 0{,}34) \cong 124{,}5 $$

λ_r ≅ 124,5

Para flexotracción (según Comentarios B.5., último párrafo) se aplica conservadoramente caso 9 en Tabla B.5.1(\*)

$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}} = 109 $$

$$ \lambda = \dfrac{h}{t_{w}} = \dfrac{12 - 3 \cdot 0{,}2}{0{,}2} = 57 $$

Por lo tanto para flexocompresión λ_p < λ < λ_r, entonces de acuerdo a la Sección A.F.1 (b)

$$ M_{n} = M_{p} - (M_{p} - M_{r}) \cdot \left(\dfrac{\lambda - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right) $$

**M_p=5,49 kN.m**

De acuerdo a Tabla A-F.1.1.

M_r = R_e. F_{yf}. S_x. (10^{-3}) = 1. 235. 17,76. 10^{-3} = 4,17 kN m

M_r = 4,17 kN m

Entonces

$$ M_{n} = 5{,}49 - (5{,}49 - 4{,}17) \cdot \left(\dfrac{57 - 43{,}18}{124 - 43{,}18}\right) = 5{,}264\text{ kN.m} $$

**M_n = 5,264 kN.m (para flexocompresión)**

Para flexotracción (57) λ < λ_p (109) → M_n = M_p c - Pandeo lateral (Igual al determinado para combinación 2)

**M_n = 5,48 kN.m**

De I-a, I-b y I-c, M_{nx} = 5,264 kN.m para flexocompresión

**M_{nx} = 5,48 kN.m para flexotracción**

**II- Resistencia nominal a flexión alrededor de y-y**

a - Pandeo local de ala (Igual que para combinación 2)

M_n = S_y. F_{cr}. 10^{-3} = 9,39. 195,49. 10^{-3} = 1,836 kN.m

**b - Pandeo local de alma**

λ = 17 λ_p = 43, 18 (igual a I_b de combinación 4)  
λ< λ_p M_n = M_p = 2,48 kN.m

**c - Pandeo lateral Torsional**

No se aplica por ser flexión respecto a la eje de menor inercia.

De II-a, II-b y II-c M_{ny} = 1,836 kN.m

**III- Resistencia a compresión axil**

Aplicación Capítulo E, Apéndice B- Sección A-B.5.3.b.  
De acuerdo a Tabla B.5-1(\*) - Caso 12, para determinar el factor Q de la sección

**Ala**

$$ \lambda = \dfrac{3{,}4}{0{,}2} = 17 \qquad \lambda_{r} = \dfrac{625}{\sqrt{235}} = 40{,}8 $$

**Alma**

$$ \lambda = \dfrac{11{,}4}{0{,}2} = 57 \qquad \lambda_{r} = \dfrac{625}{\sqrt{F_{y}}} = \dfrac{625}{\sqrt{235}} = 40{,}8 \qquad \lambda > \lambda_{r} \;\Rightarrow\; \text{Alma esbelta} $$

Para determinar Q_a se procede por tanteos. Se propone Q_a = 0,99

Determinamos la esbeltez reducida λ_c en ambas direcciones.

$$ \lambda_{cx} = \dfrac{k \cdot L}{\pi \cdot r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1 \cdot 500}{\pi \cdot 4{,}143} \cdot \sqrt{\dfrac{235}{200\,000}} \cong 1{,}32 \tag{E.2-4} $$

$$ \lambda_{cy} = \dfrac{k \cdot L}{\pi \cdot r_{y}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1 \cdot 167}{\pi \cdot 1{,}74} \cdot \sqrt{\dfrac{235}{200\,000}} = 1{,}05 $$

Al ser λ_{cy} < λ_{cx} La barra pandeará alrededor de “x”. Se calcula la tensión crítica con el mayor valor de λ_c

$$ \lambda_{c} \cdot \sqrt{Q} = 1{,}32 \cdot \sqrt{0{,}99} = 1{,}313 < 1{,}5 \text{, entonces } F_{cr} \text{ resulta} $$

$$ F_{cr} = Q \cdot 0{,}658^{Q \cdot \lambda_{c}^{2}} \cdot F_{y} = 0{,}99 \cdot 0{,}658^{0{,}99 \cdot 1{,}32^{2}} \cdot 235 = 113{,}02 \text{ MPa} \tag{A-B.5-15} $$

La máxima tensión será φ.F_{cr} = 0,85 .113,02 = 96,07 MPa, luego se determina b_e para el alma con la ecuación (A-B.5-11)\*  
$$ b_{e} = \dfrac{855 \cdot 0{,}2}{\sqrt{96{,}07}} \cdot \left[1 - \dfrac{170}{(11{,}4/0{,}2) \cdot \sqrt{96{,}07}}\right] = 12{,}13 > b = 11{,}4 \text{ cm} \;\Rightarrow\; b_{e} = b = 11{,}4 \text{ cm} $$

Resulta Q_a> 0,99 (supuesto) ⇒ Por lo tanto Q_a=1.

$$ \lambda_{c} \cdot \sqrt{Q} = 1{,}32 \cdot \sqrt{1} = 1{,}32 < 1{,}5 \text{, entonces } F_{cr} \text{ resulta} $$

$$ F_{cr} = 0{,}658^{Q \cdot \lambda_{c}^{2}} \cdot F_{y} = 0{,}658^{1{,}32^{2}} \cdot 235 = 113{,}33 \text{ MPa} $$

Resistencia Nominal a Compresión.(Sección E.2)

$$ P_{n} = F_{cr} \cdot A_{g} \cdot (10^{-1}) = 113{,}33 \cdot 6{,}206 \cdot (10^{-1}) = 70{,}33 \text{ kN} $$

**IV- Resistencia a tracción axil (Sección D-1)**

La unión va a ser soldada A_g = A_n = 6,206 cm^2

R_n = A_g. F_y. (10^{-1})= 6,206. 235. 0,1 = 146,8 kN (D.1-1)

**V- Verificación de la ecuación de interacción**

**a- Verificación en flexocompresión**

Aplicando Capítulo H, Sección H.1-2

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{44{,}25}{0{,}85 \cdot 70{,}33} = 0{,}74 > 0{,}2 $$

Se aplica la Ecuación H.1-1a para Flexo Compresión

$$ \dfrac{P_{u}}{\phi_{c} \cdot P_{n}} + \dfrac{8}{9} \cdot \left[\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}}\right] \le 1 \tag{H.1-1-a} $$

$$ \dfrac{44{,}25}{0{,}85 \cdot 70{,}33} + \dfrac{8}{9} \cdot \left[\dfrac{1{,}366}{0{,}9 \cdot 5{,}264} + \dfrac{0{,}0110}{0{,}9 \cdot 1{,}836}\right] $$

$$ 0{,}74 + \dfrac{8}{9} \cdot [0{,}288 + 0{,}007] \cong 1 \;\Rightarrow\; \textbf{VERIFICA} $$

**b - Verificación a flexotracción**

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{45{,}65}{0{,}90 \cdot 146{,}8} = 0{,}35 > 0{,}2 \qquad \text{Se aplica Ecuación H.1-1a para flexotracción} $$

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} + \dfrac{8}{9} \cdot \left[\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{nx}}\right] \le 1 $$

*Nota de transcripción:* el último denominador figura como $M_{nx}$ [sic]; en la cuenta se usa $M_{ny}$ = 1,836.

$$ \dfrac{45{,}65}{0{,}9 \cdot 146{,}8} + \dfrac{8}{9} \cdot \left[\dfrac{1{,}366}{0{,}9 \cdot 5{,}48} + \dfrac{0{,}0110}{0{,}9 \cdot 1{,}836}\right] $$

$$ 0{,}35 + \dfrac{8}{9} \cdot [0{,}277 + 0{,}007] = 0{,}602 < 1 \qquad \textbf{VERIFICA} $$

**C - Verificación a corte**

Se verifica con las mayores solicitaciones requeridas que correspondan a la combinación 2. V_{ux} = 3,58 kN  
V_{uy} = 0,102 kN

**I- Corte según x-x**

Según Sección F.2.2 la resistencia nominal a corte es

$$ \text{para } \dfrac{h}{t_{w}} = \dfrac{12 - 3 \cdot 0{,}2}{0{,}2} = 5 < \dfrac{1100}{\sqrt{F_{yw}}} = 71{,}7 $$

*Nota de transcripción:* el original dice 5 [sic]; la cuenta da 57, que también verifica.

V_n = 0,6. F_{yw}. A_w. (10^{-1}) (F.2-1)\*

V_n = 0,6. 235. 2. (12 - 3. 0,2). 0,2. (10^{-1}) = 64,3 kN

La resistencia de diseño V_d = φ. V_n = 0,9. 64,30 = 57,86 kN > V_{ux} = 3,58 kN VERIFICA

**II- Corte según y-y**

$$ \dfrac{h}{t_{w}} = \dfrac{4 - 3 \cdot 0{,}2}{0{,}2} = 17 < \dfrac{1100}{\sqrt{F_{yw}}} = 71{,}7 $$

V_n = 0,6. F_{yw}. A_w. (10^{-1}) (F.2-1)\*

V_n = 0,6. 235. 2. (4 - 3. 0,2). 0,2. (10^{-1}) = 19,18 kN

La resistencia de diseño: V_d = φ. V_n = 0,9. 19,18 = 17,26 kN > 0,102 kN VERIFICA
