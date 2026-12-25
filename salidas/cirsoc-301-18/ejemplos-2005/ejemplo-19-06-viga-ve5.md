# Ejemplo 19 (nave con entrepiso), parte 6: viga de entrepiso VE5

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 39–44.*

**DIMENSIONAMIENTO DE VIGA DE ENTREPISO VE5 ( PÓRTICO P_2)**

De acuerdo a las combinaciones de acciones (ver pág. Ej.19-31y Ej.19-32) la más desfavorable es la combinación 4b:

![](figuras/fig-p218-1.jpg)

*Descripción de la figura:* viga VE5 de dos tramos de 840 cm entre columnas, con las cargas de las vigas secundarias cada 140 cm.

N_u = -4,143 kN  
M_u = -302,55 kN.m  
V_u = 77,784 kN

**Predimensionado**

**a- Alma**

Se puede utilizar para predimensionar la fórmula que recomienda Salmon y Johnson “Steel Structures “ Pág. 714.

Adoptamos λ_w = 145

$$ h = \sqrt[3]{\dfrac{3 \cdot M_{u} \cdot \lambda_{w}}{2 \cdot F_{y}}} = \sqrt[3]{\dfrac{3 \cdot 302{,}55 \cdot (10^{3}) \cdot 145}{2 \cdot 235}} \cong 66\text{ cm} $$

$$ \text{Adoptamos } h_{w} = 66 \text{ cm} \;\Rightarrow\; t_{w} = \dfrac{h_{w}}{\lambda_{w}} = \dfrac{66\text{ cm}}{145} = 0{,}460 \text{ cm} \qquad \mathbf{t_{w} = 0{,}476 \text{ cm } (3/16\,″)} $$

**Placa de alma (66 cm x 0,476 cm )**

**b- Ala**

Se puede tomar b_f ≅ 0,3.h_w = 19,8 cm ⇒ Se adopta b_f = 19 cm.

Se adopta un ala compacta.

Aplicando Tabla B-5.1(\*) - caso 2

$$ \lambda_{p} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} = 11{,}08 $$

$$ k_{c} = \dfrac{4}{\sqrt{\dfrac{h}{t_{w}}}} = \dfrac{4}{\sqrt{\dfrac{66}{0{,}476}}} = 0{,}34 \qquad \text{se adopta } \mathbf{0{,}35} $$

$$ \lambda_{r} = \dfrac{425}{\sqrt{\dfrac{F_{L}}{k_{c}}}} = \dfrac{425}{\sqrt{\dfrac{235 - 114}{0{,}35}}} = 22{,}9 $$

$$ \text{Se adopta } \lambda_{f} = 11 \;\Rightarrow\; \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} \;\Rightarrow\; t_{f} = \dfrac{19/2}{11} = 0{,}87 \text{ cm} \;\Rightarrow\; \text{Se adopta } t_{f} = 0{,}952 \text{ mm } (3/8″) $$

*Nota de transcripción:* «0,952 mm» es del original [sic]; son 0,952 cm.

**Placa de ala (19 cm x 0,952 cm )**

$$ \text{La esbeltez del ala resulta entonces } \lambda_{f} = \dfrac{19/2}{0{,}952} \cong 10 \text{ (Esbeltez del ala)} $$

La sección adoptada es (Figura Ej.19 -22):

![](figuras/fig-p219-6.jpg)

*Descripción de la figura:* sección armada doble te soldada: alma $h_w$ = 66 y $t_w$ = 0,476; alas $b_f$ = 19 y $t_f$ = 0,952. Dimensiones en cm.

**Figura Ej. 19-22**

A = 19. 0,952. 2 + 66. 0,476 = 67,60 cm^2  
I_x = 66^3. 0,476/12 + 2. (19. 0,95^3/12 + 19. 0,952. 33,476^2)= 51 947 cm^4  
S_x = 1 530 cm^3 Z_x = 1 729 cm^3 r_x= 27,72 cm  
I_y = 1 089 cm^4 r_y = 4,02 cm

**I- Resistencia nominal a Flexión**

Se determina la resistencia nominal para cada uno de los Estados Límites:

**a- Pandeo Local de alma (WLB)**

Aplicando Tabla B.5-1(\*) - caso 13

$$ \dfrac{P_{u}}{\phi_{b} \cdot P_{y}} = \dfrac{4{,}143\text{ kN}}{0{,}9 \cdot 0{,}1 \cdot 235 \cdot 67{,}60} \cong 0{,}003 \le 0{,}125 $$

$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}}\left(1 - 2{,}75 \cdot \dfrac{P_{u}}{\phi_{b} \cdot P_{y}}\right) = \dfrac{1680}{\sqrt{235}}(1 - 2{,}75 \cdot 0{,}003) = 108{,}7 $$

$$ \lambda_{r} = \dfrac{2550}{\sqrt{F_{y}}}\left(1 - 0{,}74 \cdot \dfrac{P_{u}}{\phi_{b} \cdot P_{y}}\right) = \dfrac{2550}{\sqrt{235}}(1 - 0{,}74 \cdot 0{,}003) = 165{,}97 $$

$$ \lambda_{w} = \dfrac{66}{0{,}475} \cong 138{,}7 $$

$$ \lambda_{p} < \lambda_{w} < \lambda_{r} \;\Rightarrow\; M_{n} = M_{p} - (M_{p} - M_{r})\left(\dfrac{\lambda_{w} - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right) \tag{A-F.1-3} $$

El momento plástico resulta

$$ M_{p} = Z_{x} \cdot F_{y} \cdot (10^{-3}) = 1\,729 \cdot 235 \cdot (10^{-3}) = 406{,}3\text{ kNm} $$

El momento M_r

$$ M_{r} = R_{e} \cdot F_{yf} \cdot S_{x} \cdot (10^{-3}) = 1 \cdot 235 \cdot 1530 \cdot (10^{-3}) = 359{,}5\text{ kNm} $$

$$ M_{n} = 406{,}3 - (406{,}3 - 359{,}5)\left(\dfrac{138{,}7 - 108{,}7}{165{,}97 - 108{,}7}\right) \cong 381{,}8 \text{ kNm} $$

**b- Pandeo Local de ala (FLB)**

λ_f = 10

λ_f < λ_p ⇒ M_n = M_p = 406,3 kN.m

**c- Pandeo Lateral Torsional (LTB)**

Siendo el entrepiso rígido en su plano el ala superior está lateralmente arriostrada en todo su longitud.  
En la combinación crítica es el ala inferior la que está comprimida. Para limitar la longitud no arriostrada se colocan riostras según la Figura Ej.19-23 en el centro de la luz, aunque al no poder girar la sección la situación es más favorable que la correspondiente al ala traccionada libre. Conservadoramente se analiza el estado límite de pandeo lateral con L_b = 420 cm, para el caso que las cargas se apliquen en el alma.

![](figuras/fig-p220-7.jpg)

*Descripción de la figura:* viga secundaria unida al alma de la viga VE5, con una riostra inclinada desde la viga secundaria hasta el ala inferior de VE5.

**Figura Ej.19-23**

$$ L_{p} = \dfrac{788 \cdot r_{y}}{\sqrt{F_{y}}} = \dfrac{788 \cdot 4{,}02}{\sqrt{235}} = 207\text{ cm} < L_{b} = 420\text{ cm} \qquad \text{(F.1-4) *} $$

La longitud no arriostrada L_r (de acuerdo a la Tabla A-F.1-1) es

$$ L_{r} = r_{y} \cdot \lambda_{r} = \dfrac{r_{y} \cdot X_{1}}{F_{L}}\sqrt{1 + \sqrt{1 + X_{2} \cdot F_{L}^{2}}} $$

Dónde:

F_L = F_y - F_r = 235 – 114 = 121 MPa

$$ X_{1} = \dfrac{\pi}{S_{x}}\sqrt{\dfrac{E \cdot G \cdot J \cdot A}{2}} $$

E = 200 000 MPa  
G = 78 000 MPa

$$ J = \dfrac{1}{3} \cdot \sum l_{1} \cdot t_{1}^{3} = \dfrac{1}{3} \cdot (2 \cdot 19 \cdot 0{,}952^{3} + 66 \cdot 0{,}476^{3}) = 13{,}29\text{ cm}^{4} $$

A = 67,60 cm^2 S_x = 1530 cm^3

$$ X_{1} = \dfrac{\pi}{1530}\sqrt{\dfrac{200\,000 \cdot 78\,000 \cdot 13{,}29 \cdot 67{,}60}{2}} \cong 5436 \text{ MPa} $$

$$ X_{2} = 4 \cdot \dfrac{C_{w}}{I_{y}} \cdot \left(\dfrac{S_{x}}{G \cdot J}\right)^{2} = $$

$$ C_{w} = \dfrac{I_{y}}{4} \cdot h_{m}^{2} = \dfrac{1\,089 \cdot (66 + 0{,}952)^{2}}{4} = 1\,220\,380\text{ cm}^{6} $$

$$ X_{2} = 4 \cdot \dfrac{1\,220\,380}{1\,089} \cdot \left(\dfrac{1\,530}{78\,000 \cdot 13{,}29}\right)^{2} = 0{,}0098 \text{ (MPa)}^{-2} $$

$$ L_{r} = \dfrac{4{,}02 \cdot 5\,436}{121}\sqrt{1 + \sqrt{1 + 0{,}0098 \cdot 121^{2}}} \cong 652\text{ cm} > L_{b} = 420\text{ cm} $$

Por lo tanto L_p<L_b<L_r

De acuerdo a Sección A-F.1, la resistencia nominal a flexión es

$$ M_{n} = C_{b} \cdot \left[M_{p} - (M_{p} - M_{r})\left(\dfrac{L - L_{p}}{L_{r} - L_{p}}\right)\right] \tag{A-F.1-3} $$

M_r = F_L. S_x. (10)^{-3} = 121. 1530. (10)^{-3} = 185,13 kN.m

$$ M_{p} = Z_{x} \cdot F_{y} \cdot (10^{-3}) = 1729 \cdot 235 \cdot (10^{-3}) = 406{,}3\text{ kNm} $$

El diagrama de momentos (combinación 4) es

![](figuras/fig-p221-10.jpg)

*Descripción de la figura:* diagrama de momentos en la longitud no arriostrada de 420 cm: 302,55 en el extremo izquierdo; 220, 155 y 103 en los cuartos de la longitud, y 67,64 en el extremo derecho (kN.m).

$$ C_{b} = \dfrac{12{,}5 \cdot M_{max}}{2{,}5 \cdot M_{max} + 3 \cdot M_{A} + 4 \cdot M_{B} + 3 \cdot M_{C}} = \dfrac{12{,}5 \cdot 302{,}55}{2{,}5 \cdot 302{,}55 + 3 \cdot 103 + 4 \cdot 155 + 3 \cdot 220} \cong 1{,}61 $$

$$ M_{n} = 1{,}61 \cdot \left[406{,}3 - (406{,}3 - 185{,}13)\left(\dfrac{420 - 207}{652 - 207}\right)\right] \cong 484\text{ Nm} > M_{p} = 406{,}3\text{ MPa} $$

*Nota de transcripción:* las unidades «Nm» y «MPa» son del original [sic], aquí y en los renglones siguientes; corresponde kN.m.

Luego M_n = M_p = 406,3 MPa

De Ia-, Ib-, Ic-, M_n = 381,7 Mpa (estado límite determinante es pandeo local del alma)

La resistencia de diseño de la viga a flexión φ_b.M_n con φ_b=0,9

M_d = 0,9. 381,7 = 343,53 MPa

**d- Verificación al corte**

(Sección F.2.2.) V_d = φ_v V_n

$$ \dfrac{1375}{\sqrt{F_{yw}}} = \dfrac{1375}{\sqrt{235}} = 89{,}70 < \dfrac{h}{t_{w}} = \dfrac{66}{0{,}476} = 138{,}7 < 260 $$

entonces

$$ V_{n} = \dfrac{90\,400 \cdot A_{w}}{\left(\dfrac{h}{t_{w}}\right)^{2}} = \dfrac{90\,400 \cdot (66 \cdot 0{,}476)}{\left(\dfrac{66}{0{,}476}\right)^{2}} \cong 147{,}7\text{ kN} \qquad \text{(F.2-3)*} $$

Resistencia  
de diseño ⇒ V_d = φ_v V_n = 0,9 x 147,7 kN =132,9 kN > V_u = 77,79 kN ⇒ VERIFICA

**II- Resistencia nominal a Compresión**

Aplicación Capítulo E – Sección E.2.

Se verifican las esbelteces locales, aplicando la Tabla B.5-1(\*).

**a- Ala**

Tabla B.5-1(\*) - caso 5.

λ_f = 10 k_c = 0,35

$$ \lambda_{r} = \dfrac{286}{\sqrt{\dfrac{F_{y}}{k_{c}}}} = \dfrac{286}{\sqrt{\dfrac{235}{0{,}35}}} = 11{,}04 $$

λ_f < λ_r ⇒ ala no esbelta

**b- Alma**

La relación de esbeltez del alma λ_w = 138,7 < λ_r = 165,84 determinada para el estado tensional de flexo compresión (caso 13 Tabla B.5-1(\*)). Por ello el alma es compacta.

De II(a) y II(b) resulta Q=1

De Sección E.2:  
Esbeltez global para pandeo alrededor de x-x

$$ \lambda_{x} = \dfrac{k_{x} \cdot L}{r_{x}} = \dfrac{1 \cdot 840}{27{,}72} = 30{,}30 $$

Por la rigidez del plano del entrepiso la viga no puede pandear alrededor de y-y

Se obtiene λ_{cx}

$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot \dfrac{k_{x} \cdot L_{x}}{r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{30{,}30}{\pi} \cdot \sqrt{\dfrac{235}{200\,000}} = 0{,}33 < 1{,}5 \tag{E.2-4} $$

$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \tag{E.2-2} $$

$$ F_{cr} = \left(0{,}658^{0{,}33^{2}}\right) \cdot 235 = 224{,}5 \text{ MPa} $$

la resistencia de diseño es R_d = φ_c .P_n

φ_c = 0,85

P_n = F_{crit}. A_g. (10)^{-1} = 224,5. 67,60. 0,1 = 1517 kN

R_d = φ_c .P_n = 0,85. 1 517 = 1290 kN

**III- Verificación de la ecuación de interacción**

Se aplica Capítulo H

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{4{,}143\text{ kN}}{1290} \cong 0{,}004 \le 0{,}2 $$

Se aplica la Ecuación H.1-1b

$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \left(\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}}\right) \le 1{,}0 $$

$$ \dfrac{4{,}143}{2 \cdot 1290} + \dfrac{302{,}55}{343{,}53} \cong 0{,}88 \le 1{,}0 \qquad \textbf{VERIFICA} $$
