# Ejemplo 17. Viga carril de puente grúa. Sección doble te de simple simetría

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 119–131.*

EJEMPLO N° 17

Viga carril de puente grúa. Sección Doble Te de simple simetría.  
Aplicación Capítulos A, F, K y Apéndices B, F y K.

**Enunciado:**

Dimensionar una viga carril para puente grúa con sección armada doble Te de simple simetría. La carga móvil resultante del peso del carro de carga, la carga nominal, peso del puente grúa y carro frontal es de 360 kN. Se consideraran los efectos del Impacto y las fuerzas de Frenado.

El Acero tiene F_y = 235 MPa.  
La sección transversal será Doble Te de simple simetría con ala superior de mayor área. Los esfuerzos laterales de Frenado (F_t) serán soportados íntegramente por el ala superior ( para evitar considerar efectos de Torsión).

La viga carril tiene una luz entra apoyos de 700 cm. Las ruedas del carro frontal se encuentran separadas 300 cm y transmiten igual carga.

La reacción máxima nominal total sobre la viga carril (carro de carga lo más próximo a la viga ) es de 360 kN.

**1) Solicitaciones Requeridas**

El máximo momento flexor se obtiene ubicando una rueda a una distancia del centro igual a ¼ de la distancia entre ruedas y la otra a ¾ de esa distancia.

El máximo corte se obtiene ubicando una rueda inmediatamente próxima al apoyo.

- Solicitaciones de Servicio

- Permanentes D = 1,9 kN/m
- Sobrecarga L = 360 kN ( 180 kN c/rueda)

Efecto de impacto según sección A.4.1 (d) .Se multiplica la sobrecarga L por el coeficiente ϕ = 1,25.

Los momentos máximos de servicio son:

M_{DS} = 11,6 kN m M_{LS} = 388,93 kN m (sin impacto)

El máximo corte de servicio es:

V_{DS} = 6,65 kN V_{LS} = 282,8 kN ( sin impacto)

La combinación crítica ( Sección A.4.2) es la (A.4-2) ⇒ 1,2 D + 1,6 L

- Solicitaciones requeridas por cargas verticales

M_{ux} = 1,2. 11,6 + 1,6. 1,25. 388,93 = 791,8 kN m  
V_{ux} = 1,2. 6,65 + 1,6. 1,25. 282,8 = 573,58 kN

![](figuras/fig-p120-1.jpg)

*Descripción de la figura:* viga carril simplemente apoyada de 7 m con carga permanente de 1,9 kN/m y dos ruedas de 180 kN separadas 3 m, una a 0,75 m a la izquierda del centro y la otra a 2,25 m a la derecha. Diagrama de momento M, con $M_{máx}$ bajo la rueda más próxima al centro, y diagrama de corte V, con $V_{máx}$ en el apoyo derecho. Sección con riel: 180 kN vertical y 18 kN horizontal en la cabeza del riel.

**Figura Ej.17-1**

- Fuerzas horizontales (Sección A.4.1.(e))

Se considera el frenado transversal. La fuerza lateral total es 20 % del peso del carro de carga y la carga nominal sin el peso propio de la grúa. Por simplificación se toma 20 % de la carga total de las ruedas.  
Considerando igual rigidez lateral de la viga carril y la estructura de soporte se distribuye por igual entre las 2 vigas carril.

F_t = 10% L= 18 kN c/rueda

- Solicitaciones requeridas por cargas horizontales

M_{uy} = 0,1. 1,6. 388,93 = 62,3 kN m

Se verificará a flexión disimétrica con la Sección H.1.2. Ecuación H.1-1b para P_u = 0.  
La flexión alrededor de “y“ se considerará resistida sólo por el ala superior del perfil.

$$ \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}} \le 1 $$

**2) Predimensionamiento y características mecánicas de la sección**

El ala superior deberá soportar el momento requerido producido por las fuerzas horizontales. Se adopta:

b_{f1} = 40cm t_{f1} = 3,175 cm (1 1/4″)

Para el alma se adopta una relación altura-luz viga de 1/10:

$$ \dfrac{h_{w}}{L} = \dfrac{1}{10} \;\Rightarrow\; h_{w} = \dfrac{700}{10} = 70\text{ cm} $$

h_w = 70 cm t_w = 1,27 cm (1/2″)

Para el ala inferior adoptamos una dimensión menor pues sus solicitaciones serán de tracción y debidas a la flexión alrededor de “x”.

b_{f2} = 20 cm t_{f2} = 1,27 cm (1/2″)

La sección adoptada es la siguiente:

![](figuras/fig-p121-2.jpg)

*Descripción de la figura:* sección doble te de simple simetría: ala superior $b_{f1}$ = 40 y $t_{f1}$ = 3,175; alma $h_w$ = 70 y $t_w$ = 1,27; ala inferior $b_{f2}$ = 20 y $t_{f2}$ = 1,27; altura total h = 74,445. $y_G$ se mide desde el borde superior hasta el eje x-x; $y_{cc}$, hasta el centro de corte. Dimensiones en cm.

**Figura Ej.17-2**

**Parámetros de la sección adoptada**

$$ A_{w} = 88{,}9 \text{ cm}^{2} \qquad h_{s} = h_{w} + (t_{f1} + t_{f2}) \cdot 0{,}5 = 70 + \left(\dfrac{3{,}175 + 1{,}27}{2}\right) = 72{,}2225 \text{ cm} $$

A_{f1} = 127 cm^2  
A_{f2} = 25,40 cm^2  
A_{tot} = 241,3 cm^2

y_G = Distancia del centro de gravedad de la sección al extremos superior del perfil:

$$ y_{G} = \dfrac{A_{f1} \cdot \dfrac{t_{f1}}{2} + A_{w} \cdot \left(t_{f1} + \dfrac{h_{w}}{2}\right) + A_{f2} \cdot \left(t_{f1} + h_{w} + \dfrac{t_{fi}}{2}\right)}{A_{tot}} = 22{,}67 \text{ cm} $$

$$ y_{cc} = \dfrac{A_{f2} \cdot h_{s}}{A_{f1} + A_{f2}} + \dfrac{t_{f1}}{2} = \dfrac{25{,}40 \times 72{,}2225}{25{,}40 + 127} + \dfrac{3{,}175}{2} = 13{,}625 \text{ cm} $$

$$ I_{x} = \dfrac{b_{f1} \cdot t_{f1}^{3}}{12} + A_{f1} \cdot \left(y_{G} - \dfrac{t_{f1}}{2}\right)^{2} + \dfrac{t_{w} \cdot h_{w}^{3}}{12} + A_{w} \cdot \left(\dfrac{h_{w}}{2} + t_{f1} - y_{G}\right)^{2} + \dfrac{b_{f2} \cdot t_{f2}^{3}}{12} + A_{f2} \cdot \left(t_{f1} + h_{w} + \dfrac{t_{f2}}{2} - y_{G}\right)^{2} $$

I_x = 180 659,5 cm^4

$$ I_{y} = \dfrac{b_{f1}^{3} \cdot t_{f1}}{12} + \dfrac{t_{w}^{3} \cdot h_{w}}{12} + \dfrac{b_{f2}^{3} \cdot t_{f2}}{12} = 17\,791{,}95 \text{ cm}^{4} $$

$$ S_{xc} = \dfrac{I_{x}}{y_{G}} = 7\,969{,}1 \text{ cm}^{3} \qquad S_{xt} = \dfrac{I_{x}}{t_{f1} + h_{w} + t_{f2} - y_{G}} = 3\,489{,}32\text{ cm}^{3} $$

$$ J = \dfrac{1}{3} \cdot (A_{f1} \cdot t_{f1}^{2} + A_{w} \cdot t_{w}^{2} + A_{f2} \cdot t_{f2}^{2}) = 488{,}20\text{ cm}^{4} \qquad C_{W} = 4208900 \text{ cm}^{6} $$

$$ I_{yc} = I_{f1} = \dfrac{b_{f1}^{3} \cdot t_{f1}}{12} = 16\,933{,}33 \text{ cm}^{4} \qquad I_{yt} = I_{f2} = \dfrac{b_{f2}^{3} \cdot t_{f2}}{12} = 846{,}67 \text{ cm}^{4} $$

$$ r_{y} = \sqrt{\dfrac{I_{y}}{A_{tot}}} = 8{,}59\text{ cm} $$

Determinamos la posición del eje neutro plástico:  
Si A_{f1} < A_w + A_{f2} ⇒ el eje neutro se encuentra en el alma  
Si A_{f1} > A_w + A_{f2} ⇒ el eje neutro se encuentra en el ala superior

En este caso: A_{f1} =127 > A_w + A_{f2} = 114,3 ⇒ el eje neutro se encuentra en el ala superior.

Por equilibrio de fuerzas la distancia del eje neutro plástico al extremo superior del perfil (y_p) queda definida por:

$$ y_{p} = \dfrac{A_{tot}}{2b_{f1}} = \dfrac{241{,}3}{2 \cdot 40} = 3{,}01625\text{ cm} $$

Con lo cual el Módulo Plástico con respecto al eje “x” resulta:

$$ Z_{x} = b_{f1}\dfrac{y_{p}^{2}}{2} + b_{f1}\dfrac{(t_{f1} - y_{p})^{2}}{2} + A_{w}\left(\dfrac{h_{w}}{2} - y_{p} + t_{f1}\right) + A_{f2}\left(h_{w} - y_{p} + t_{f1} + \dfrac{t_{f2}}{2}\right) = 5\,106{,}23\text{ cm}^{3} $$

El módulo plástico del ala superior con respecto al eje “y” es:

$$ Z_{y} = \dfrac{b_{f1}^{2} \cdot t_{f1}}{4} = 1270\text{ cm}^{3} $$

![](figuras/fig-p122-10.jpg)

*Descripción de la figura:* posición del eje neutro plástico, dentro del ala superior, a la distancia $y_p$ del borde superior.

**Figura Ej.17-3**

**3) Resistencias de diseño a Flexión**

- A Flexión según “x”

Aplicamos sección A-F.1 y Tabla A-F.1-1

Pandeo local de Ala

$$ \lambda_{f} = \dfrac{b_{f1}}{2 \cdot t_{f1}} = \dfrac{40}{2 \cdot 3{,}175} = 6{,}30 $$

$$ \lambda_{p} = \dfrac{170}{\sqrt{F_{yf}}} = \dfrac{170}{\sqrt{235}} = 11{,}08 \qquad \text{Tabla (B.5-1)(*) – Caso 2} $$

λ_{f1} < λ_p ⇒ M_{nx} = M_{px} (Ej.17-1) (A.F.1-1)

Pandeo local de Alma

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{70}{1{,}27} = 55{,}12 $$

$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{yf}}} = \dfrac{1680}{\sqrt{235}} = 109{,}6 \qquad \text{Tabla (B.5-1)(*) – Caso 9} $$

λ_w < λ_p ⇒ M_{nx} = M_{px} (Ej.17-2) (A.F.1-1)

Pandeo lateral torsional

Según Sección F.1.2 cuando la carga se aplica por encima del ala superior se debe realizar el análisis del caso.  
Se hará el análisis comparativo del caso de carga aplicada en el centro de corte (dado por Reglamento) y carga a una distancia del centro de corte según Eurocode 3 – Anexo F.

I).- Según Reglamento carga en centro de corte (c.c.)

![](figuras/fig-p123-5.jpg)

*Descripción de la figura:* sección con el riel, de 7,5 cm de altura, sobre el ala superior; $y_g$ es la distancia desde la cabeza del riel hasta el centro de corte (c.c.).

$$ L_{b} = 700 \text{ cm} \qquad \lambda_{b} = \dfrac{L_{b}}{r_{y}} = \dfrac{700}{8{,}59} = 81{,}50 $$

$$ \lambda_{p} = \dfrac{788}{\sqrt{F_{yf}}} = \dfrac{788}{\sqrt{235}} = 51{,}4 \qquad L_{p} = r_{y} \cdot \lambda_{p} = 8{,}59 \cdot 51{,}4 = 441{,}6 \text{ cm} $$

Para determinar $\lambda_{r} = \dfrac{L_{r}}{r_{y}}$ hay que determinar la Longitud L_r que es la longitud para la cual el

Momento Crítico M_{cr} es igual al Momento Límite M_r.

Siendo:  
F_L = F_y –F_r = 235 – 114 = 121 MPa

M_r = F_L. S_{xc}. (10^{-3}) = 121. 7969,10. (10^{-3}) = 964,26 kN m

Aplicando Tabla A-F.1-1

$$ M_{cr} = \dfrac{400 \cdot C_{b}}{L_{b}} \cdot \sqrt{I_{y} \cdot J} \cdot \left[B_{1} + \sqrt{1 + B_{2} + B_{1}^{2}}\right] $$

$$ \dfrac{I_{yc}}{I_{y}} = \dfrac{16933{,}33}{17791{,}95} = 0{,}95 \qquad \text{según observación e) Tabla A-F.1-1} \;\Rightarrow\; C_{b} = 1 $$

Para que M_r = M_{cr} hacemos la longitud L_b = L_r y reemplazamos en la fórmula de M_{cr}.

Definimos la siguientes expresiones:

$$ T_{1} = 400 \cdot \sqrt{I_{y} \cdot J} = 400 \cdot \sqrt{17\,791{,}95 \cdot 488{,}2} = 1178882{,}9 $$

$$ T_{2} = B_{1} \cdot L_{r} = 2{,}25 \cdot h \cdot \left(2\dfrac{I_{yc}}{I_{y}} - 1\right)\sqrt{\dfrac{I_{y}}{J}} = 2{,}25 \cdot 70 \cdot \left(2 \cdot \dfrac{16933{,}33}{17991{,}95} - 1\right)\sqrt{\dfrac{17991{,}95}{488{,}20}} = 843{,}62\text{ cm} $$

$$ T_{3} = B_{2} \cdot L_{r}^{2} = 25 \cdot h^{2} \cdot \left(1 - \dfrac{I_{yc}}{I_{y}}\right)\left(\dfrac{I_{yc}}{J}\right) = 25 \cdot 70^{2} \cdot \left(1 - \dfrac{16933{,}33}{17991{,}95}\right)\left(\dfrac{16933{,}33}{488{,}20}\right) = 250\,001{,}5\text{ cm}^{2} $$

*Nota de transcripción:* en $T_2$ y $T_3$ el original escribe 17 991,95 [sic]; el valor calculado antes es $I_y$ = 17 791,95 cm⁴.

Igualando M_r con M_{cr} y despejando L_r ( ver “Estructuras de Acero con LRFD” de T. Galambos, F. J. Lin y Johnston, pag. 81).

$$ L_{r} = \sqrt{\dfrac{\left(2 \cdot M_{r} \cdot T_{2}/T_{1}\right) + 1 + \sqrt{\left(2 \cdot M_{r} \cdot T_{2}/T_{1} + 1\right)^{2} + 4\left(M_{r}^{2} \cdot T_{3}/T_{1}^{2}\right)}}{2 \cdot M_{r}^{2}/T_{1}^{2}}} $$

**L_r = 1889,6 cm**

II).- Según Eurocode 3 – Apéndice F.  
El momento crítico elástico para una sección de simple simetría cuando no hay restricción al giro y al alabeo en los apoyos a desplazamiento lateral (k = 1, k_w = 1) es:

$$ M_{cr} = \dfrac{c_{1} \cdot \pi^{2} \cdot E \cdot I_{y}}{(L_{b})^{2}} \cdot \left\{\left[\dfrac{C_{W}}{I_{y}} + \dfrac{L_{b}^{2} \cdot G \cdot J}{\pi^{2} \cdot E \cdot I_{y}} + (c_{2} \cdot y_{g} - c_{3} \cdot y_{j})^{2}\right]^{\frac{1}{2}} - (c_{2} \cdot y_{g} - c_{3} \cdot y_{j})\right\} $$

dónde:

y_g = distancia entre el punto de aplicación de la carga y centro de corte (cm.)  
positiva para cargas gravitatorias aplicadas por encima del centro de corte.  
y_j = positiva cuando el ala mayor está comprimida (cm) = 0,8 .( 2.β_f –1).h_s/2 si β_f > 0,50 = 1,0 .( 2.β_f –1).h_s/2 si β_f < 0,50

$$ \beta_{f} = \dfrac{I_{yc}}{I_{yc} + I_{yt}} $$

c_1, c_2, c_3: coeficientes que dependen de las condiciones de carga y apoyo.  
Por ejemplo, para k=1 y k_w=1.

| Diagrama de carga y apoyo (viga simplemente apoyada) | $C_1$ | $C_2$ | $C_3$ |
|---|---|---|---|
| Una carga concentrada en el centro | 1,365 | 0,553 | 1,73 |
| Dos cargas concentradas en los cuartos de la luz | 1,046 | 0,430 | 1,12 |
| Carga uniforme en toda la luz | 1,132 | 0,459 | 0,525 |

y_g = y_{cc} + altura riel = 13,625 + 7,5 = 21,125 cm

$$ \beta_{f} = \dfrac{16\,933{,}33}{16\,933{,}33 + 846{,}67} = 0{,}9524 > 0{,}50 $$

y_j = 0,8. (2x0,9524 – 1). 72,2225. 0,50 = 26,14 cm

Se adoptan por mayor similitud del diagrama real: c_1=1,046; c_2=0,43; c_3=1,12

$$ M_{cr} = \dfrac{1{,}046 \cdot \pi^{2} \cdot 2\,000\,000 \cdot 17791{,}95}{700^{2}} \cdot \left\{\left(\dfrac{4\,208\,900}{17\,791{,}95} + \dfrac{700^{2} \cdot 772\,000 \cdot 488{,}20}{\pi^{2} \cdot 2\,000\,000 \cdot 17\,791{,}95} + (0{,}43 \cdot 21{,}125 - 1{,}12 \cdot 26{,}14)^{2}\right)^{0{,}50} - (0{,}43 \cdot 21{,}125 - 1{,}12 \cdot 26{,}14)\right\} = 40\,784\,375 \text{ Kg.cm} $$

M_{cr} = 4 078,4 kN.m

Se hace M_{cr} = M_r y se obtiene el valor de L_b = L_r

$$ 964{,}26\text{ kN.m} = (10)^{-4}\,\dfrac{c_{1} \cdot \pi^{2} \cdot E \cdot I_{y}}{(L_{r})^{2}} \cdot \left\{\left[\dfrac{C_{W}}{I_{y}} + \dfrac{L_{r}^{2} \cdot G \cdot J}{\pi^{2} \cdot E \cdot I_{y}} + (c_{2} \cdot y_{g} - c_{3} \cdot y_{j})^{2}\right]^{\frac{1}{2}} - (c_{2} \cdot y_{g} - c_{3} \cdot y_{j})\right\} $$

Resulta L_r = 1 789 cm.

III).-

![](figuras/fig-p125-7.jpg)

*Descripción de la figura:* curvas de momento nominal en función de la longitud sin arriostrar, para la carga en el centro de corte (c.c. corte) y en el ala superior (c. sup.). Las dos parten de $M_p$; la segunda llega a $M_p$ y a $M_r$ con longitudes menores: $L_{p2}$ < $L_{p1}$ y $L_{r2}$ < $L_{r1}$.

Se corre la curva en la misma proporción en que resultan los L_r determinados por el Reglamento para cargas en el centro de corte y por Eurocode para carga sobre el ala superior.

L_{r1} = 1 889,6 cm L_{r2} = 1 789 cm (L_{r2} / L_{r1}) = 1789 / 1889,6 = 0,946

L_{p1} = 441,6 cm L_{p2} = 441,6 x 0,946 = 417,75 cm

Se adoptan L_r = L_{r2} = 1 789 cm; L_p = L_{p2} = 417,75 cm.

Se obtienen:

$$ \lambda_{r} = \dfrac{L_{r}}{r_{y}} = \dfrac{1\,789}{8{,}59} = 208{,}2 $$

$$ \lambda_{p} = \dfrac{L_{p}}{r_{y}} = \dfrac{417{,}75}{8{,}59} = 48{,}63 $$

λ_p =48,53 [sic: 48,63] < λ_b = 81,50 < λ_r = 220 [sic: 208,2]

$$ M_{nx} = M_{p} - (M_{p} - M_{r})\left(\dfrac{\lambda_{b} - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right) \tag{A-F.1-1} $$

Siendo:

$$ M_{p} = Z_{x} \cdot F_{y} \cdot (10^{-3}) = 5106{,}23 \cdot 235 \cdot (10^{-3}) = 1200\text{ kNm} $$

Reemplazando en A-F.1-1

$$ M_{nx} = 1200 - (1200 - 964{,}26)\left(\dfrac{81{,}50 - 48{,}63}{208{,}2 - 48{,}63}\right) = 1153{,}3 \text{ kN m} < M_{p} \tag{Ej.17-3} $$

*Nota de transcripción:* la cuenta da 1151,4 kN m; en la verificación a flexión disimétrica el original usa 1151,3.

De (Ej.17-1) ,(Ej.17-2) y (Ej.17-3) la menor resistencia nominal es la que corresponde a Pandeo lateral Torsional (Ej.17-3).

La Resistencia Nominal a flexión según eje “x” es:

**M_{nx} = 1153,3 kN m**

- **A Flexión según “y”**

Aplicando la Tabla A-F.1-1 ⇒ Estado límite: Pandeo Local de Ala

λ_{f1} = 6,30 < λ_p = 11,09 ⇒ M_{ny} = M_{py}

$$ M_{py} = Z_{y} \cdot F_{y} \cdot (10^{-3}) = 1270 \cdot 235 \cdot (10^{-3}) = 298{,}45\text{ kNm} $$

**M_{ny} = 298,45 kN m**

**4) Verificación a Flexión disimétrica**

La ecuación de interacción es ( Ecuación H.1-1b con P_u = 0)

$$ \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}} = \dfrac{791{,}8}{0{,}9 \cdot 1151{,}3} + \dfrac{62{,}3}{0{,}9 \cdot 298{,}45} = 0{,}996 < 1 $$

**VERIFICA flexión disimétrica**

**5) Verificación a Corte**

Aplicamos Capítulo F. Sección F.2-2.

$$ \dfrac{h}{t_{w}} = \dfrac{70}{1{,}27} = 55{,}12 < \dfrac{1100}{\sqrt{F_{yf}}} = \dfrac{1100}{\sqrt{235}} = 71{,}76 $$

Con lo cual, la Resistencia nominal a Corte resulta:

$$ V_{n} = 0{,}6 \cdot F_{yw} \cdot A_{w} \cdot (10^{-1}) = 0{,}6 \cdot 235 \cdot 70 \cdot 1{,}27 \cdot (10^{-1}) = 1253{,}5 \text{ kN} \qquad \text{(F.2-1)*} $$

- Resistencia de Diseño

V_d = φ_v. V_n = 0,9.1253,5 kN = 1128,5 kN > V_u = 573,58 kN ⇒ VERIFICA CORTE

**6) Verificación a Fatiga**

Aplicamos Capítulo K. Sección K-3 y Apéndice K. Sección A-K.3.

Debe verificarse a fatiga pues el desplazamiento del carro frontal y el carro de carga producen variaciones de tensiones. Las tensiones son siempre del mismo signo.

El tipo de tensión a considerar es la tracción.

La situación es el material base del ala inferior y la soldadura de unión de ala inferior y alma.

Para la determinación del rango de tensión se considera la acción de sobrecarga útil que es lo que produce variaciones. Se verifica fatiga para acciones de servicio.

- Posición de la carga para máxima solicitación

Corresponde a la situación adoptada para determinar la resistencia requerida a flexión.

M_{x máx.} = 388,93 kN m

![](figuras/fig-p128-1.jpg)

*Descripción de la figura:* la viga de 7 m con las dos ruedas de 180 kN a 0,75 m y 2,25 m del centro, y el diagrama de momento M con $M_{máx}$ bajo la rueda más próxima al centro.

**Figura Ej.17-4**

- Posición de carga para mínima solicitación

Corresponde al carro frontal en otro tramo de la viga carril.

M_{x mín.} = 0 kN m

- Rango de variación de Momentos

$$ \Delta M = M_{máx} - M_{min} $$

∆M = 388,93 kN m

- Rango de Tensión bajo cargas de servicio

$$ \Delta F_{ala} = \dfrac{\Delta M}{S_{xt}} = \dfrac{388{,}93}{3489{,}32} \cdot (10^{3}) = 111{,}5 \text{ MPa} $$

$$ \Delta F_{sol} = \dfrac{\Delta M}{I_{x}} \cdot y_{sol} = \dfrac{388{,}93}{180.659{,}5} \cdot 50{,}505 \cdot (10^{3}) = 108{,}8 \text{ MPa} $$

![](figuras/fig-p128-5.jpg)

*Descripción de la figura:* sección de la viga y diagrama lineal de tensiones: 22,67 cm desde el borde superior hasta el eje neutro y 51,775 cm hasta el borde inferior, donde la tensión es $F_{f\,máx}$; la soldadura inferior ala-alma está a 50,505 cm del eje neutro, con tensión $F_{sol}$.

**Figura Ej.17-5**

- Rango de Tensión de Diseño

Adoptamos que se producirán 10 aplicaciones diarias durante 25 años con lo cual el Número de ciclos resulta N =91250.

De acuerdo a los diferentes gráficos y secciones de la Tabla A-K3.1, se adopta para este caso la Sección 3.1, con los siguientes detalles. (

Condición general: Componentes de Uniones Soldadas de Barras armadas.

Situación: “Metal base y metal de aporte en barras sin piezas accesorias unidas, armadas con chapas o perfiles unidos por soldadura contínua a tope de penetración completa o parcial o por soldadura de filetes contínuas, paralelas a la dirección de la tensión aplicada”

Categoría de tensión:: B

Constante: C_f =12000000000 = 120. 10^8

Umbral: F_{TH} =110 MPa.

El Rango de Tensión bajo cargas de Servicio será menor o igual que el Rango de Tensión de Diseño (F_{SR}) calculado según lo siguiente:

$$ F_{SR} = \left\{\dfrac{327 \cdot C_{f}}{N}\right\}^{0{,}333} \ge F_{TH} \tag{A-K.3-1} $$

$$ F_{SR} = \left\{\dfrac{327 \cdot 12000000000}{91250}\right\}^{0{,}333} = 348 \text{ MPa} \ge F_{TH} = 110 \text{ MPa} $$

Rango de tensión ala ∆F_{ala} = 111,5 MPa < 348 MPa ⇒ VERIFICA FATIGA

Rango de tensión soldadura ∆F_{sol} = 108,8 MPa < 348 MPa ⇒ VERIFICA FATIGA



**7) Verificación a cargas concentradas**

Se verifica solamente el efecto de las cargas concetradas de las ruedas del puente grúa. Si fuera necesario deberá verificarse el apoyo de la viga según la forma de apoyo de la misma.

- Fluencia local del alma

Aplicación Capítulo K. Sección K.1.3

La acción de la rueda del puente grúa se distribuye en el alma según el siguiente esquema:

![](figuras/fig-p130-1.jpg)

*Descripción de la figura:* rueda del puente grúa sobre el riel de altura h; la carga $P_u$ = 360 kN, aplicada en una longitud $N_1$, se reparte en N en la cara superior del ala y en N + 2,5 k a la profundidad k, en el alma. La altura de la viga es d.

**Figura Ej.17-6**

P_u = 180. 1,25. 1,6 = 360 kN

siendo:  
h = altura del riel = 7,5 cm  
N_1 = longitud de aplicación de la carga de la rueda sobre el riel = 5 cm.  
N = 7,5 + 2. 5 = 17,5 cm

Resistencia nominal para carga cercana al apoyo

$$ R_{n} = (N + 2{,}5 \cdot k) \cdot t_{w} \cdot F_{yw} \cdot (10^{-1}) = (17{,}5 + 2{,}5 \cdot 3{,}175) \cdot 1{,}27 \cdot 235 \cdot (10^{-1}) = 759{,}1 \text{ kN} \tag{K.1-2} $$

Resistencia de Diseño:

R_d = φ. R_n = 1. 759,1 kN = 759,1 kN > P_u = 360 kN VERIFICA

- Pandeo localizado del Alma

Aplicación Sección K.1-4. Caso b) y Anexo 1.

$$ P_{u} = 360 \text{ kN} \qquad N/d = 17{,}5/74{,}445 = 0{,}235 $$

Resistencia nominal

$$ R_{n} = 17{,}9 \cdot t_{w}^{2} \cdot \left[1 + 4 \cdot \left(\dfrac{N}{d} - 0{,}2\right) \cdot \left(\dfrac{t_{w}}{t_{f}}\right)^{1{,}5}\right] \cdot \sqrt{\dfrac{F_{yw} \cdot t_{f}}{t_{w}}} \qquad \text{(K.1-5b)*} $$

$$ R_{n} = 17{,}9 \cdot (1{,}27)^{2} \cdot \left[1 + 4 \cdot \left(\dfrac{17{,}5}{74{,}445} - 0{,}2\right) \cdot \left(\dfrac{1{,}27}{3{,}175}\right)^{1{,}5}\right] \cdot \sqrt{\dfrac{235 \cdot 3{,}175}{1{,}27}} = 830{,}84\text{ kN} $$

*Nota de transcripción:* la cuenta da 724,6 kN, que también verifica (0,75 · 724,6 = 543 kN > 360 kN).

Resistencia de diseño:

R_d = φ. R_n = 0,75. 830,84 kN = 623,13 kN > P_u = 360 kN VERIFICA

- Pandeo lateral del alma

Aplicación de Sección K.1.5

Caso b) el ala comprimida no tiene restricción de giro.

Se toma peor condición b_f = b_{f2} t_f = t_{f2} (ala traccionada)

$$ \left(\dfrac{h}{t_{w}}\right) \Big/ \left(\dfrac{L}{b_{f}}\right) = \left(\dfrac{70}{1{,}27}\right) \Big/ \left(\dfrac{700}{20}\right) = 1{,}575 < 1{,}7 $$

$$ R_{n} = \dfrac{C_{r} \cdot t_{w}^{3} \cdot t_{f}}{h^{2}} \cdot \left[0{,}4 \cdot \left(\dfrac{h/t_{w}}{L/b_{f}}\right)^{3}\right] \cdot (10^{-1}) \tag{K.1-7} $$

$$ M_{y_{x}} = S_{xt} \cdot F_{y}\,(10^{-3}) = 3489{,}32 \cdot 235 \cdot (10^{-3}) = 820\text{ kN} > M_{u_{x}} = 791{,}8 \text{ kNm} $$

⇒ C_r = 6,62. 10^6 MPa

$$ R_{n} = \dfrac{6{,}62 \cdot 10^{6} \cdot 1{,}27^{3} \cdot 1{,}27}{70^{2}} \cdot \left[0{,}4 \cdot \left(\dfrac{70/1{,}27}{700/20}\right)^{3}\right] \cdot (10^{-1}) = 549 \text{ kN} $$

La resistencia de diseño:

R_d = φ. R_n = 0,85. 549 kN = 466,7 kN > 360 kN VERIFICA

Falta verificar deformación vertical máxima en servicio. La deformación admisible es mayor a  
L/800 según tipo de grúa.(Tabla A-L.4-1).

También deberá verificarse el desplazamiento lateral por la fuerza lateral de frenado en servicio.
