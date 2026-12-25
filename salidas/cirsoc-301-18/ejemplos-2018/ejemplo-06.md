# Ejemplo 6. Viga laminada flexada con platabanda de refuerzo soldada

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 27–32.*

**EJEMPLO N°6**

Viga laminada flexada con platabanda de refuerzo soldada.  
Aplicación Capítulos B, F, G y J.

**Enunciado:**

Dimensionar las platabandas a agregar a un perfil laminado para la viga de la Figura Ej. 6-1 y sus uniones soldadas.  
Perfil PNI 300. Acero del perfil y platabanda con F_y= 235 MPa, F_u= 370 MPa.  
Electrodo con F_{EXX} = 480 MPa.  
El ala comprimida del perfil está lateralmente arriostrada en toda su longitud (entrepiso rígido).

**IPN 300**

I_x= 9800 cm^4  
S_x= 653 cm^3  
Z_x= 762 cm^3  
b_f= 12,5 cm (ancho ala)  
t_f= 1,62 cm (espesor en mitad del ala)  
h_w= 24,1 cm (altura alma)  
t_w= 1,08 cm (espesor alma).

![](figuras/fig-p027-1.jpg)

*Descripción de la figura:* viga AB de 1000 cm con carga uniforme $q_u$ = 22 kN/m. Diagrama de momentos: máximo $M_u$ = 275 kNm en el centro y $M_{u1}$ = 161 kNm a $x_0$ = 178 cm de cada apoyo, donde empieza la platabanda; a la distancia $x_1$ el diagrama indica 257,7 kNm. Diagrama de corte $V_u$.

**M_u= 275 kNm**  
**V_u= 110 kN**  
**Figura Ej. 6-1**

Para definir la Sección del Capítulo F a aplicar para obtener la Resistencia Nominal (F.2, F.3, F.4, o F.5), se debe clasificar a la sección de acero sometida a flexión alrededor del eje fuerte como compacta, no compacta o esbelta (Sección B.4.1)

- Clasificación de la sección del perfil (Sección B.4.1)

$$ \text{Ala} \to \text{de Tabla B.4-1b (*) Caso 11} \qquad \lambda_{p} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} = 11{,}08 $$

$$ \text{Relación ancho espesor del ala} \qquad \lambda = \dfrac{b_{f}/2}{t_{f}} = \dfrac{12{,}5/2}{1{,}62} = 3{,}85 < \lambda_{p} $$

$$ \text{Alma} \to \text{de la Tabla B.4-1b (*) Caso 16} \qquad \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}} = \dfrac{1680}{\sqrt{235}} = 109{,}6 $$

$$ \text{Relación ancho espesor del alma} \qquad \lambda = \dfrac{h_{w}}{t_{w}} = \dfrac{24{,}1}{1{,}08} = 22{,}32 < \lambda_{p} $$

Luego es SECCION COMPACTA → Corresponde aplicar Sección F.2.

**1) Resistencia de Diseño a flexión del perfil (Sección F.1)**

- Resistencia Nominal a flexión (Sección F.2)

Por ser una viga compacta lateralmente arriostrada en toda su longitud → único estado límite aplicable es plastificación. (Sección F.2.1) M_n = M_p

M_{dP} = φ.M_n = φ.M_p = φ. Z_x. F_y. (10^{-3}) ≤ φ.(1,5.M_y) Ec. (F.2.1)

M_{dP} = 0,9x762 x 235 x10^{-3} = 161,16 kNm < 207,2 kNm=0,9x1,5x653x235x10^{-3}

Siendo M_{dP} = 161,16 kNm < M_u = 275 kNm. Es necesario agregar platabanda.

**2) Determinación de las dimensiones de las platabandas**

Con viga lateralmente arriostrada en todo su longitud y sección compacta (se deberá verificar platabanda) el Momento Nominal M_n será M_p.

Momento Nominal necesario = M_{nn}= M_u/φ = 275/0,9 = 305,6 kNm  
M_{nn} = M_p = Z_{xn}. F_y .(10^{-3}) Ec. (F.1-1)

$$ Z_{xn} = \dfrac{M_{nn}}{F_{y}} \cdot 10^{3} = \dfrac{305{,}6}{235} \times 10^{3} = 1300{,}50\text{ cm}^{3} $$

Debe ser Z_{xn} = Z_x(perfil) + Z_p(platabanda)

Z_p = Z_{xn} – Z_x = 1300,50 – 762 = 538,5 cm^3

![](figuras/fig-p028-4.jpg)

*Descripción de la figura:* perfil laminado de altura $d$ con platabandas de ancho $b_p$ y espesor $t_p$ soldadas en las dos alas; $(d + t_p)/2$ es la distancia del eje de la sección al centro de la platabanda.

**Figura Ej. 6-2**

De Figura Ej. 6-2

$$ Z_{p} = 2 \cdot b_{p} \cdot t_{p} \cdot \left(\dfrac{d + t_{p}}{2}\right) = 538{,}5\text{ cm}^{3} \tag{Ej. 6-1} $$

se fija t_p=1,905 (3/4”)  
de (Ej. 6-1) resulta b_p= 8,86 cm ≅ 9 cm

Se verifica relación ancho – espesor de platabanda. Tabla B.4-1b (\*), Caso 22.

$$ \lambda_{p} = \dfrac{500}{\sqrt{F_{y}}} = \dfrac{500}{\sqrt{235}} = 32{,}6 $$

$$ \lambda = \dfrac{9}{1{,}905} = 4{,}72 < \lambda_{p} \to \qquad \text{VERIFICA Sección compacta.} $$

**3) Verificación Resistencia de Diseño sección perfil mas platabanda**

Z = Z_x+Z_p= 762 + 2 x 9 x1,905x(30+1,905)/2 = 1309,01 cm^3

M_d = φ. M_n = φ. Z. F_y. (10^{-3})

M_d = 0,9 x1309,01x 235 x10^{-3} = 276,86 kNm > M_u = 275 kNm (VERIFICA)

**4) Longitud necesaria de platabanda**

Se determina x_0 para el cual el Momento Requerido (M_{u1}) es igual al Momento de Diseño del perfil (M_{dP}), siendo M_{dP} = 161,16 kNm. Resulta x_0= 1,78 m

![](figuras/fig-p029-3.jpg)

*Descripción de la figura:* extremo de la platabanda ($b_p$ = 9 cm) en la sección $x_0$, donde empieza la longitud teórica; la longitud adicional es $a'$ = 13,5 cm, con cordón frontal y cordones longitudinales de lado $d_w$. A la izquierda, sección con el espesor $t_p$.

**Figura Ej. 6-3**

- Longitud teórica de platabanda L_p

L_p= 10 – 1,78. 2 = 6,44 m

- Longitud adicional extremo a’ (Sección F.13.3) (Figura F.13-1)

Se adopta z = d_w< ¾ t_p (Figura Ej. 6-3) y cordones frontal y longitudinales

a’ =1,5 b_p = 1,5x9 = 13,5 cm.

Longitud total platabanda

L_p= 644+13,5x2 = 671cm

5) Verificación a corte (Sección G.1; Sección G.2.1)

La Resistencia de Diseño a corte V_d = φ_v. V_n φ_v= 0,9 Ec. (G.1-1)

La Resistencia Nominal al corte V_n = 0,6.F_{yw}.A_w.C_v.(10)^{-1} Ec. (G.2-1)

Se verifica esbeltez del alma

$$ (h_{w}/t_{w}) = 24{,}1/1{,}08 = 22{,}31 < 71{,}8 = 492\sqrt{k_{v}/F_{yw}} \;\to\; C_{v} = 1{,}0 \qquad \text{Ec. (G.2-3)*} $$

A_w = d.t_w = 30x1,08 = 32,4 cm^2  
V_d = φ V_n = 0,9x0,6x235x32,4x1,0x(10)^{-1} = 411 kN > 110 kN = V_u VERIFICA

**5) Unión soldada**

- La unión soldada extrema debe asegurar que se desarrolle la parte correspondiente a la platabanda de la Resistencia de Diseño de la viga (Sección F.13.3).

Siendo la Resistencia de Diseño a flexión provista por la platabanda M_{dp}=φ.M_{pd} la fuerza a trasmitir (Resistencia requerida de la unión soldada) es:

T_u = φ. b_p. t_p. F_y. (10^{-1}) = 0,9x1,905x9x23x(10^{-1})= 362,7 kN

*Nota de transcripción:* el original escribe 23; el resultado corresponde a $F_y$ = 235 MPa.


La longitud total de filetes evitando su llegada a los extremos de la platabanda

L_w = 2x(13,5-1) + (9-1x2) = 32 cm

La Resistencia de Diseño (Sección J.2-4) R_{dw}= φ.F_{nw}.A_{we}.(10^{-1}) = φ.F_{nw}.L_{we}.0,707.d_w.(10^{-1})

φ y F_{nw} se obtienen de Tabla J.2-5 φ=0,60 F_{nw}=0,6 F_{EXX}

R_{dw}= 0,60x0,6x480x32 x0,707xd_wx(10^{-1}) = T_u =362,7 kN (Ej.6-2)

De (Ej. 6-2)

d_w= 0,93 cm = 9,3 mm < 14,2 mm =1,42 cm = 3/4 t_p = (3/4)x1,905 (VERIFICA)

De Sección J.2.2(b)  
Lado mínimo de Tabla J.2-4 → 8 mm (t_p=19,05 mm > 19 mm)  
Lado máximo → t_p-2 mm = 19,05 – 2= 17,05 mm → 1,705 cm

Se adopta d_w= 10 mm = 1,0 cm

Se pueden acortar los filetes longitudinales.

L_1=[(9,3/10)x32 – 7].1/2=11,4 cm → Se adopta L_1=12 cm

![](figuras/fig-p030-2.jpg)

*Descripción de la figura:* extremo de la platabanda ($b_p$ = 9 cm) con longitud adicional $a'$ = 13,5 cm y filetes longitudinales de $L_1$ = 12 cm a cada lado, más el cordón frontal.

**Figura Ej. 6-4**

- Para asegurar el desarrollo del M_p resulta conveniente que el cordón de unión

platabanda-ala sea continuo hasta que M_{u2}=M_y (Sección B.4-1)

I_{xt} = I_x + I_p

$$ S_{x} = \dfrac{I_{xt}}{\dfrac{h}{2} + t_{p}} = \dfrac{8736{,}2 + 9800}{\dfrac{30}{2} + 1{,}905} = 1096{,}5\text{ cm}^{3} $$

M_y = S_x. F_y.(10^{-3})  
M_y =1096,5 x 235 .x10^{-3} = 257,7 kNm

La sección se ubica a x_1= 3,74 m. (Ver Figura Ej. 6-1)

- Para el resto con M_u<M_y se pueden utilizar filetes de soldadura intermitentes Sección J.2.2(b). La fuerza requerida por cm de longitud para la unión soldada se obtiene a partir de:

F_w/cm = f_v. b= (V_u. Q_p)/I_t

Se adopta V_u al inicio de la platabanda (sección a x_o= 1,78 m)

V_u=70,9 kN Q_p=273,51 cm^3 I_t=18536,2 cm^4

$$ \dfrac{F_{u}}{\text{cm}} = \dfrac{70{,}9 \cdot 273{,}51}{18536{,}2} = 1{,}05 \text{ kN/cm} $$

para d_w=1,0 cm (Sección J.2.4 Tabla J.2-5) en los 2 cordones.

F_{cw}/cm= 0,60 x 0,6 x 480 x 1,0 x 0,707 x 1 x (10^{-1}) x 2 = 24,4 kN/cm

La relación (espacio libre / longitud del filete) para filetes discontinuos necesaria sería

(24,4/1,05) - 1 = 22 (excesiva)

Se adopta una relación 2 con una longitud de cordón L_{w1} = 6 cm

L_{w1} = 6cm > 4 d_w = 4 x 1,0 = 4 cm (Sección J.2.2(b))

La separación entre filetes es: 2 x 6 = 12 cm < 20 x 1,62 = 32,4 cm o 25 cm (Verifica)

Resulta la unión soldada platabanda-ala según Figura Ej.6-5.

![](figuras/fig-p031-3.jpg)

*Descripción de la figura:* mitad de la platabanda, 6710/2 = 3355 mm desde el extremo hasta el eje de la viga. Cordón frontal de 70 mm y lado 10 mm; filetes longitudinales de 120 mm y lado 10 en el tramo extremo de 130 mm; filete discontinuo 60-180 de lado 10 en los 1800 mm siguientes; filete continuo de lado 10 en los 1425 mm hasta el eje. Dimensiones en mm.

**Figura Ej. 6-5**
