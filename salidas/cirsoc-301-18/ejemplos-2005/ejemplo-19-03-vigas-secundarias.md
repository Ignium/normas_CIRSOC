# Ejemplo 19 (nave con entrepiso), parte 3: vigas secundarias de entrepiso

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 21–24.*

**DIMENSIONAMIENTO DE VIGAS SECUNDARIAS DE ENTREPISO**

Se plantea para las vigas secundarias el uso de perfiles normales doble te (PNI) separados cada 1,40 m, simplemente apoyados en las vigas principales VE_1, VE_3, VE_5.  
La VE_2 es la viga perimetral y tiene la mitad de área de influencia (0,70 m).

Las VE_4 prácticamente están solicitadas sólo por las acciones gravitatorias (D y L) siendo despreciable el efecto de las acciones del viento sobre ellas como parte del plano rígido del entrepiso.

**Dimensionamiento de viga VE_4**

De acuerdo al análisis de acciones, las acciones nominales sobre las vigas secundarias son:

Entablonado 0,5 kN/m^2  
Peso propio de la viga 0,22 kN/ml  
Sobrecarga útil 5,0 kN/m^2

q_D = 0,5. 1,4 + 0,22 = 0,92 kN/m  
q_L = 5. 1,4 = 7 kN/m

De acuerdo al Capítulo A (Sección A.4.2.) la resistencia requerida surge de la combinación crítica de las siguientes combinaciones de acciones.

**1,4 D (A.4-1)**  
**1,2 D + 1,6 L (A.4-2)**

De acuerdo a la Sección C.1. se aplica el análisis global elástico y se resuelve la viga isostática para las acciones nominales.  
Se obtienen los siguientes diagramas para las acciones nominales:

![](figuras/fig-p200-1.jpg)

*Descripción de la figura:* viga simplemente apoyada de 500 cm con carga uniforme q. Con D: corte de 2,3 kN en los apoyos y momento máximo de 2,88 kN.m. Con L: corte de 17,5 kN y momento máximo de 21,88 kN.m.

**Figura Ej.19-3**

De acuerdo a las combinaciones de acciones obtenemos los valores máximos:

1- 1,4 D  
V_{u1} = 1,4. 2,3 = 3,22 kN  
M_{u1} = 1,4. 2,88 = 4,04 kN.m

2- 1,2 D + 1,6 L_r  
V_{u2} = 1,2. 2,3 + 1,6. 17,5 = 30,76 kN  
M_{u2} = 1,2. 2,88 + 1,6. 21,88 = 38,50 kN.m

La combinación más desfavorable es la 2

Las resistencias requeridas son:

**M_u = 38,50 kNm**  
**V_u = 30,76 kN**

**I- Dimensionamiento a Flexión**

Se dimensionará por flexión y se verificará por corte. Aplicamos Capítulo F. El entrepiso es rígido en su plano y provoca arriostramiento lateral continuo; por lo tanto el estado límite de pandeo lateral torsional no es aplicable.

**Ia - Estado Límite de Plastificación**

M_n= M_p = F_y. Z_x. (10^{-3}) (F.1-1)

Se dimensionará con la hipótesis de sección compacta, igualando la resistencia de diseño φ.M_n a la resistencia requerida M_u

φ.M_n= φ_b. Z_x. F_y. (10^{-3}) = M_u = M_{u2} de dónde

$$ Z_{xnec} = \dfrac{M_{u}}{\phi_{b} \cdot F_{y} \cdot (10^{-3})} $$

Para aceros con F_y = 235 MPa

$$ Z_{xnec} = \dfrac{38{,}50}{0{,}9 \cdot 235 \cdot (10^{-3})} = 182{,}1\text{ cm}^{3} $$

![](figuras/fig-p201-3.jpg)

*Descripción de la figura:* sección del PNI 180: altura 180, ancho de ala 82, espesor de alma 6,9 y espesor de ala 10,4 (medido a mitad de distancia entre el borde libre y la cara del alma). Dimensiones en mm.

Se adopta un PNI 180  
De tabla  
d =180 mm I_x = 1 450 cm^4 r_x = 7,20 cm  
b = 82 mm S_x = 161 cm^3  
t_w = 6,9 mm Z_x = 186,8 cm^4 > Z_{xnec} ⇒ VERIFICA  
t_f =10,4 mm

**Ib - Verificación de la hipótesis de sección compacta**

- Pandeo local del ala

Aplicando Tabla B.5-1(\*) - caso 1

$$ \lambda_{f} = \dfrac{b_{f}/2}{t_{f}} = \dfrac{8{,}2/2}{1{,}04} = 3{,}94 $$

Espesor del ala correspondiente a mitad de distancia entre borde libre y cara de alma.

$$ \lambda_{p} = \dfrac{170}{\sqrt{F_{y}}} = \dfrac{170}{\sqrt{235}} = 11{,}09 \qquad \text{(B.5.1. último párrafo)} $$

λ_f < λ_p ⇒ Sección compacta

- Pandeo local del alma

Aplicando Tabla B.5-1(\*) - caso 9

$$ \lambda_{W} = \dfrac{h_{w}}{t_{w}} = \dfrac{14{,}2}{0{,}69} = 20{,}6 $$

$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}} = \dfrac{1680}{\sqrt{235}} = 109{,}6 $$

λ_w < λ_p ⇒ Sección compacta

Luego el único estado límite aplicable es el de plastificación

**Se adopta PNI 180**

**II- Verificación a corte (Sección F.2.2)**

La resistencia nominal a corte para:

$$ \dfrac{h}{t_{w}} = \dfrac{14{,}2}{0{,}69} = 20{,}6 < \dfrac{1100}{\sqrt{F_{yw}}} = \dfrac{1100}{\sqrt{235}} = 71{,}8 $$

es V_n = 0,6. F_{yw}. A_w (10^{-1}) (F.2-1)\*

Siendo A_w = Area de alma (Sección F.2.1) = d. t_w

Luego ⇒ V_n = 0,6. 235. 18. 0,69. (10^{-1}) =175,1 kN

La resistencia de diseño ⇒ V_d= φ_v V_n = 0,9 .175,1 kN =157,6 kN > V_u = 30,76 kN ⇒ VERIFICA

**III- Cargas concentradas**

(Sección K-1)  
No se verifica a cargas concentradas debido a la forma de apoyo de la viga secundaria sobre la principal VE_5 del pórtico P_2.

![](figuras/fig-p202-6.jpg)

*Descripción de la figura:* viga secundaria PNI 180 unida al alma de la viga principal (VE1, VE3 o VE5) mediante un ángulo, con las alas superiores enrasadas.

**Figura Ej.19-14**

**IV- Verificación de deformaciones**

Aplicamos Capítulo L y Apéndice L. La combinación aplicable es la (A.L.1-1)  
D + ΣL_i  
La carga uniformemente repartida es:  
q_s = q_d + q_L = 0,92 + 7 = 7,92 kN/m

La deformación vertical máxima en servicio

$$ f_{max} = \dfrac{5}{384} \cdot \dfrac{q_{s} \cdot L^{4}}{E \cdot I} $$

$$ f_{max} = \dfrac{5}{384} \cdot \dfrac{7{,}92 \cdot 10^{-2} \cdot 500^{4}}{200\,000 \cdot 10^{-1} \cdot 1450} = 2{,}22 \text{ cm} $$

$$ \text{Según Tabla A-L.4-1 la flecha total admisible } f_{adm} = \dfrac{L}{250} = \dfrac{500}{250} = 2\text{ cm.} $$

Resulta f_{max} > f_{adm} → NO VERIFICA

Se adopta PNI 200 con I_x = 2 140 cm^4

Para carga total de servicio q_s = 7,92 kN/m

$$ f_{max} = \dfrac{5}{384} \cdot \dfrac{7{,}92 \cdot 10^{-2} \cdot 500^{4}}{200\,000 \cdot 10^{-1} \cdot 2140} = 1{,}51 \text{ cm} $$

$$ \text{Resulta } f_{max} < f_{adm} = \dfrac{L}{250} = \dfrac{500}{250} = 2\text{ cm} \;\to\; \textbf{VERIFICA} $$

Para sobrecarga útil q_L = 7 kN/m

$$ f_{max} = \dfrac{5}{384} \cdot \dfrac{7 \cdot 10^{-2} \cdot 500^{4}}{200\,000 \cdot 10^{-1} \cdot 2140} = 1{,}33 \text{ cm} $$

$$ \text{Resulta } f_{max} = 1{,}33 \text{ cm} < f_{adm} = \dfrac{L}{300} = \dfrac{500}{300} = 1{,}66\text{ cm de Tabla A-L.4-1} \;\to\; \textbf{VERIFICA} $$

Se observa que el dimensionamiento de la viga secundaria de entrepiso queda determinada por un estado límite de servicio (deformación vertical).
