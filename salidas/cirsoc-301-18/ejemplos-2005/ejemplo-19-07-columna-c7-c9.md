# Ejemplo 19 (nave con entrepiso), parte 7: columna C7–C9

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 45–56.*

**DIMENSIONAMIENTO DE COLUMNA C_7 – C_9 (PÓRTICO P_2)**

Se utilizará para la columna un perfil laminado W (Perfil Doble Te con alas anchas serie americana) con F_y= 36 ksi = 248 MPa.

**I- Determinación del factor de longitud efectiva k para C_7 (C_9)**

Se determinará para las combinaciones 2 y 4b (más desfavorables). Se utilizará el nomograma de la Figura C-C.2-2 para la determinación de k. Además se realizarán las correcciones necesarias de acuerdo a las diferencias que tenga la columna con las condiciones ideales de aplicación del nomograma.

Estando las columnas sujetas a momentos flexores importantes su dimensión estará en general muy influenciada por ellos por lo que la tensión media debida a la fuerza normal de compresión (P_u/A_g) será baja. Por ello no se analiza la corrección por elasticidad pues seguramente resultará β =1 en todos los casos.

**(a) Combinación 2**

N_7 = -111,44 kN (compresión)  
N_9 = -111,44 kN (compresión)  
N_8 = -211 kN (compresión)

- Corrección por giros extremos de la viga.

Se utiliza la metodología de la sección C.2 de los Comentarios.  
Si aplicamos una carga unitaria horizontal al pórtico desplazable se obtienen los momentos en los nudos (ver Figura Ej.19-25).

![](figuras/fig-p224-1.jpg)

*Descripción de la figura:* a la izquierda, carga unitaria: 10 kN horizontales en la cabeza de C7. A la derecha, diagrama de momentos (kN.m): C7, 17,26 y 8,08 en el nivel de entrepiso (tramo superior e inferior) y 14,51 en la base; C9, 17,74 y 7,95 en el entrepiso y 14,45 en la base; viga, 25,34 en C7, 0,05 en C8 y 25,69 en C9.

CARGA UNITARIA – DIAGRAMA DE MOMENTOS

(los diagramas de columnas se representan en sentido contrario para facilitar la visualización)

**Figura Ej.19-25**

Se corrige el corrimiento de los nudos a través de una longitud ficticia de la viga:

L’_g = L_g .[ 2 – M_F / M_N]

Siendo:  
L’_g = longitud ficticia de la viga  
L_g = longitud real de la viga = 8,40 m  
M_N = Momento extremo más cercano a la columna  
M_F = Momento extremo más alejado a la columna

M_N = 25,34 kN.m  
M_F = -0,05 kN.m

$$ \dfrac{M_{F}}{M_{N}} = 0{,}002 $$

L’_g = 8,40. (2 – 0,002) ≅ 16,78 m

- Cálculo de k con nomograma C-C.2-2

Como el apoyo inferior está empotrado G_A = 1.  
El nudo superior tiene un coeficiente G_B que depende de las rigideces relativas de la viga y la columna.  
Los momento de inercia son:  
I_{c1} = 1 I (tramo superior e inferior)  
I_{v1} = 5 I (viga )  
y las longitudes  
L_{c1} = 4,5 m (inferior)  
L_{c2} = 3,5 m (superior)  
L_{v1} = L’_g = 16,78 m.

![](figuras/fig-p225-2.jpg)

*Descripción de la figura:* nudo B de la columna C7 con el entrepiso: tramo inferior A-B de 450 cm e inercia I, empotrado en A; tramo superior de 350 cm e inercia I; viga de inercia 5 I hasta la columna C8.

Entonces G_B es igual a:

$$ G_{B} = \dfrac{\sum \left(\dfrac{I_{c}}{L_{c}}\right)}{\sum \left(\dfrac{I_{g}}{L_{g}}\right)} = \dfrac{\left(\dfrac{I}{4{,}50} + \dfrac{I}{3{,}50}\right)}{\left(\dfrac{5 \cdot I}{16{,}78}\right)} = 1{,}705 $$

El coeficiente k obtenido del nomograma (para desplazamiento lateral permitido, nomograma (b)) para G_A=1 y G_B=1,705 es k=1,42.

- Corrección por diferencia de rigidez y pandeo no simultáneo de las columnas

Las columnas que aportan rigidez lateral (C_7 y C_9) tienen la misma rigidez lateral. Por ello solo debe considerarse el pandeo no simultaneo y la existencia de la columna sin rigidez lateral (C_8).

Se determina el factor de longitud efectiva corregida por estabilidad k’, utilizando el método del pandeo de piso:

$$ k' = \sqrt{\dfrac{P_{e}}{P_{u}} \cdot \dfrac{(\sum P_{u})}{(\sum P_{e2})}} \tag{C-C.2-6} $$

$$ \text{Siendo } P_{e} = \dfrac{\pi^{2} \cdot E \cdot I}{L^{2}}, \text{ para la columna que aporta rigidez lateral analizada} $$

I = momento de inercia de columna rígida  
L = altura de piso  
P_u = resistencia requerida a compresión axil para la columna rígida i  
P_u = N_{C7} = -111,44 kN (para C_7); P_u = N_{C9} = -111,44 kN (para C_9)  
∑P_u = resistencia a compresión axil para todas las columnas del piso  
∑P_u = -111,44 - 211 - 111,44 = - 433,88 kN.

Σ P_{e2} = Σ ( A_g. F_y. (10^{-1}) / λ_c^2) = Σ {π^2. E. I. 10^{-1}/ (k.L)^2}, dónde λ_c es el factor de esbeltez adimensional, calculado usando el factor de longitud efectiva k en el plano de flexión. k se determinará para el pórtico no arriostrado según lo especificado en la Sección C.2.2.

$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \cdot \dfrac{1{,}42 \cdot 450}{11{,}05} \cdot \sqrt{\dfrac{248}{200\,000}} \cong 0{,}65 $$

$$ \sum P_{e2} = \left[\dfrac{\pi^{2} \cdot 200\,000 \cdot I}{(1{,}42 \cdot 450)^{2}}\right] \cdot 2 \cdot 10^{-1} = 0{,}9668\, I $$

$$ P_{e} = \dfrac{\pi^{2} \cdot 200\,000 \cdot I}{450^{2}} \cdot (10^{-1}) = 0{,}9748 \cdot I $$

$$ k'_{C7} = \sqrt{\dfrac{0{,}9748 \cdot I}{111{,}44} \cdot \left[\dfrac{433{,}88}{0{,}9668 \cdot I}\right]} \cong 1{,}98 $$

**(b) Combinación 4B**

N_7 = -96,37 kN (compresión)  
N_9 = -16,67 kN (compresión)  
N_8 = -141,76 kN (compresión)

- Corrección por pandeo no simultáneo de las columnas

∑P_u = -96,37 – 141,76 – 16,67 = - 254,8 kN.  
P_u = N_{C7} = -96,37 kN (para C_7); P_u = N_{C9} = -16,67 kN (para C_9).

$$ k'_{C7} = \sqrt{\dfrac{0{,}9748 \cdot I}{96{,}37} \cdot \left[\dfrac{254{,}8}{0{,}9668 \cdot I}\right]} \cong 1{,}63 $$

$$ k'_{C9} = \sqrt{\dfrac{0{,}9748 \cdot I}{16{,}67} \cdot \left[\dfrac{254{,}8}{0{,}9668 \cdot I}\right]} \cong 3{,}93 $$

**II- Determinación de las Solicitaciones Requeridas**

Para considerar los efectos de Segundo Orden (Sección C.1.4.) se utiliza el método aproximado de amplificación de momentos de primer orden.  
Las resistencias requeridas a flexión se discriminan en  
M_{nt}= resistencia a flexión requerida obtenida por análisis de primer orden considerando el pórtico indesplazable.  
M_{lt}= resistencia a flexión requerida resultante del desplazamiento lateral del pórtico.

- Del análisis estructural resultan los siguientes diagramas de momentos flexores de servicio para la columna C_7 (C_9) (más desfavorables) y para las acciones indicadas.

![](figuras/fig-p227-1.jpg)

*Descripción de la figura:* momentos de servicio en el tramo inferior de la columna C7 (C9), en kN.m, como suma de dos diagramas. Por el orden del texto, el primero corresponde a $M_{nt}$ y el segundo a $M_{lt}$ (la figura no los rotula). «der.» e «izq.» indican el lado del eje en que está dibujado.

| Acción | Primer diagrama, arriba | Primer diagrama, abajo | Segundo diagrama, arriba | Segundo diagrama, abajo | Total, arriba | Total, abajo |
|---|---|---|---|---|---|---|
| D | 2,48 der. | 0,80 izq. | 0,35 der. | 0,62 izq. | 2,83 der. | 1,42 izq. |
| L | 18,33 der. | 9,20 izq. | 0,06 izq. | 0,09 der. | 18,27 der. | 9,11 izq. |
| Lr | 0,68 izq. | 0,69 der. | 0,28 der. | 0,50 izq. | 0,40 izq. | 0,19 der. |
| W N-S | 2,73 izq. | 5,47 izq. | 0,33 izq. | 0,60 der. | 3,06 izq. | 4,87 izq. |
| W E-O | 16,94 der. | 26,20 izq. | 60,80 der. | 110,9 izq. | 77,74 der. | 136,9 izq. |

En W N-S el primer diagrama tiene además 2,07 (der.) en el tramo.

**Figura Ej.19-26**

Las combinaciones más desfavorables de axil y momento para la columna C_7 (idem C_9) son la (2) y la (4b).

Resultan los siguientes diagramas de momentos requeridos.

![](figuras/fig-p228-1.jpg)

*Descripción de la figura:* momentos requeridos en la columna para las dos combinaciones (kN.m), como suma de dos diagramas, el primero y el segundo de la Figura Ej.19-26 mayorados. En los tres, el extremo superior está dibujado a la derecha del eje y el inferior a la izquierda.

| Combinación | Primer diagrama, arriba | Primer diagrama, abajo | Segundo diagrama, arriba | Segundo diagrama, abajo | Total, arriba | Total, abajo |
|---|---|---|---|---|---|---|
| (2) | 31,96 | 15,35 | 0,47 | 0,84 | 32,43 | 16,19 |
| (4b) | 42,98 | 43,88 | 79,54 | 144,81 | 122,52 | 188,69 |

**Figura Ej.19- 27**

Las fuerzas axiles y esfuerzos de corte para las dos combinaciones son

Combinación (2): N_u = 111,44 kN (Compresión)  
V_u = 10,80 kN  
Combinación (4): N_u = 96,37 kN (Compresión)  
V_u = 76,71 kN

Las condiciones de vínculo de la columna se indican en la Figura Ej.19-27

k_x= 1,98 (comb.2)  
1,63 (comb. 4b)  
k_y= 1 (biarticulado)

![](figuras/fig-p228-2.jpg)

*Descripción de la figura:* orientación de los ejes X e Y del perfil y vínculos de la columna: empotrada en la base en el plano del pórtico y arriostrada en cruz en el plano perpendicular.

**Figura Ej.19-28**

**III- Seleción del perfil laminado**

Las características del perfil laminado W10x49 (serie americana) adoptado anteriormente son:

Características de la sección:  
A = 92,90 cm^2 Z_x = 989,8 cm^3  
I_x = 11 321 cm^4 r_x = 11,05 cm  
I_y = 3 887 cm^4 r_y = 6,45 cm  
S_x = 894,7 cm^3 X_1 = 22 616 MPa

$$ S_{y} = 306{,}4 \text{ cm}^{3} \qquad X_{2} = 22{,}96 \cdot (10^{-6})\left(\dfrac{1}{\text{MPa}}\right)^{2} $$

![](figuras/fig-p228-3.jpg)

*Descripción de la figura:* sección W10x49: altura 253,5, altura libre del alma 193,6, espesor de alma 8,6, espesor de ala 14,3 y ancho de ala 254. Dimensiones en mm.

**Figura Ej.19 - 29**

**Se deberá verificar la ecuación de interacción (H.1-1a) o (H.1-1b) para flexocompresión (Sección H.1.2).**

Se determinarán las resistencias nominales a compresión axil (Capítulo E) y a flexión alrededor del eje “x”(Capítulo F).

**IV- Resistencia nominal a flexión**

(a) Pandeo lateral  
Cargas aplicadas en el alma. Aplicamos Tabla A-F.1-1

L_b = 450 cm

$$ \lambda_{b} = \dfrac{L_{b}}{r_{y}} = \dfrac{450}{6{,}45} = 69{,}8 $$

$$ \lambda_{p} = \dfrac{788}{\sqrt{F_{yf}}} = \dfrac{788}{\sqrt{248}} = 50{,}04 \qquad \text{(F.1-4)*} $$

$$ \lambda_{r} = \dfrac{X_{1}}{F_{L}} \cdot \sqrt{1 + \sqrt{1 + X_{2} \cdot F_{L}^{2}}} $$

F_L = F_y –F_r = 248 – 69 = 179 MPa

$$ X_{1} = 22\,616 \text{ MPa} \qquad \text{(de tabla de perfiles)} $$

$$ X_{2} = 22{,}96 \cdot 10^{-6} \text{ (MPa}^{-2}\text{)} \qquad \text{(de tabla de perfiles)} $$

$$ \lambda_{r} = \dfrac{22\,616}{179} \cdot \sqrt{1 + \sqrt{1 + 22{,}96 \cdot 10^{-6} \cdot 179^{2}}} = 192{,}34 $$

$$ \lambda_{p} < \lambda_{b} < \lambda_{r} \;\Rightarrow\; M_{n} = C_{b} \cdot \left[M_{p} - (M_{p} - M_{r})\left(\dfrac{\lambda - \lambda_{p}}{\lambda_{r} - \lambda_{p}}\right)\right] \tag{A.F.1-2} $$

Conservadoramente C_b = 1

M_r = F_L. S_x. (10^{-3}) = 179. 894,7. (10^{-3}) = 160,15 kN.m

M_p = F_y. Z_x. (10^{-3}) = 248. 989,8. (10^{-3}) = 245,47 kN.m

$$ M_{n} = 1 \cdot \left[245{,}47 - (245{,}47 - 160{,}15)\left(\dfrac{69{,}8 - 50{,}04}{192{,}34 - 50{,}04}\right)\right] = \mathbf{233{,}62 \text{ kN.m} < M_{p}} $$

(b) Pandeo local de Ala  
Tabla B.5-1(\*) - Caso 1

$$ \lambda_{f} = \dfrac{b_{f}}{2 \cdot t_{f}} = \dfrac{254}{2 \cdot 14{,}3} = 8{,}9 $$

$$ \lambda_{p} = \dfrac{170}{\sqrt{F_{yf}}} = \dfrac{170}{\sqrt{248}} = 10{,}80 $$

λ_f < λ_p ⇒ M_{nx} = M_p (Plastificación)

(c) Pandeo local de Alma  
Aplicamos Tabla B.5-1(\*) - Caso 13.

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{193{,}6}{8{,}6} = 22{,}6 $$

- Para combinación 2

$$ \dfrac{P_{u}}{\phi_{b} \cdot P_{y}} = \dfrac{111{,}44}{0{,}9 \cdot 248 \cdot 92{,}90 \cdot 10^{-1}} \cong 0{,}054 < 0{,}125 $$

$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}}\left(1 - 2{,}75\dfrac{P_{u}}{\phi \cdot P_{y}}\right) = \dfrac{1680}{\sqrt{248}}(1 - 2{,}75 \cdot 0{,}054) = 90{,}9 $$

λ_w < λ_p ⇒ M_{nx} = M_p

- Para combinación 4b

$$ \dfrac{P_{u}}{\phi_{b} \cdot P_{y}} = \dfrac{96{,}37}{0{,}9 \cdot 248 \cdot 92{,}90 \cdot 10^{-1}} \cong 0{,}047 $$

$$ \lambda_{p} = \dfrac{1680}{\sqrt{F_{y}}}\left(1 - 2{,}75\dfrac{P_{u}}{\phi \cdot P_{y}}\right) = \dfrac{1680}{\sqrt{248}}(1 - 2{,}75 \cdot 0{,}047) = 92{,}90 $$

λ_w < λ_p ⇒ M_{nx} = M_p

De IV (a), (b) y (c) la resistencia nominal esta determinada por el estado límite de pandeo lateral

**M_n = 233,62 kN.m**

**V- Resistencia nominal a Compresión**

Aplicación Capítulo E – Sección E.2.

Se verifica compacidad de ala y alma aplicando Tabla B.5-1. (a) Ala  
Tabla B.5-1(\*) - caso 4.

$$ \lambda_{f} = \dfrac{b_{f}}{2 \cdot t_{f}} = 8{,}9 $$

$$ \lambda_{r} = \dfrac{250}{\sqrt{F_{yf}}} = \dfrac{250}{\sqrt{248}} = 15{,}9 $$

λ_{f1} < λ_r ⇒ ala no esbelta

(b) Alma  
Aplicamos Tabla B.5-1(\*) - Caso 12.

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = 22{,}6 $$

$$ \lambda_{r} = \dfrac{665}{\sqrt{F_{yf}}} = \dfrac{665}{\sqrt{248}} = 42{,}23 $$

λ_w < λ_r ⇒ alma no esbelta

De V (a), (b) SECCIÓN NO ESBELTA ⇒ Q = 1

(c) Cálculo de la resistencia nominal a compresión axil

El factor “k_x” fue calculado con las correcciones correspondientes en (I) y es igual a k_x = 1,98 (comb. 2)  
k_x = 1,63 (comb. 4b)

En la dirección “y” según los vínculos indicados, resulta el factor de longitud efectiva k_y=1.

Las longitudes entre puntos fijos de la columna son:  
L_x = 450 cm  
L_y = 450 cm

Esbelteces:

$$ \lambda_{x} = \dfrac{k_{x}L_{x}}{r_{x}} = \dfrac{1{,}98 \cdot 450}{11{,}05} = 80{,}7 \qquad \text{(comb. 2)} $$

$$ \lambda_{x} = \dfrac{1{,}63 \cdot 450}{11{,}05} = 66{,}38 \qquad \text{(comb. 4b)} $$

$$ \lambda_{y} = \dfrac{1 \cdot 450}{6{,}45} = 69{,}8 $$

λ_x > λ_y ⇒ Manda pandeo alrededor de “x” (comb.2) y alrededor de “y” (comb.4b) : Q=1

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L}{r} \cdot \sqrt{\dfrac{F_{y}}{E}} \tag{E.2-4} $$

Para combinación 2

$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot 80{,}7 \cdot \sqrt{\dfrac{248}{200\,000}} = 0{,}905 < 1{,}5 $$

Para combinación 4b

$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot 69{,}8 \cdot \sqrt{\dfrac{248}{200\,000}} = 0{,}782 < 1{,}5 $$

la tensión crítica es

$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \tag{E.2-2} $$

Para combinación 2

$$ F_{cr} = \left(0{,}658^{0{,}905^{2}}\right) \cdot 248 = 176{,}03 \text{ MPa} $$

Para combinación 4b

$$ F_{cr} = \left(0{,}658^{0{,}782^{2}}\right) \cdot 248 = 192 \text{ MPa} $$

La resistencia nominal a compresión:

$$ P_{n} = F_{cr} \cdot A_{g} \cdot (10^{-1}) \tag{E.2-1} $$

para combinación 2

$$ P_{n} = 176{,}03 \cdot 92{,}90 \cdot (10^{-1}) \cong \mathbf{1635 \text{ kN}} $$

para combinación 4b

$$ P_{n} = 192 \cdot 92{,}90 \cdot (10^{-1}) \cong \mathbf{1784 \text{ kN}} $$

**VI- Cálculo de los factores de amplificación de Momentos de Primer orden (Sección C.1.4)**

**(a) Cálculo de B1**

$$ B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \tag{C.1-2} $$

La columna se halla sometida a momentos en los extremos producidos por los empotramientos y también a una carga uniformemente distribuida entre extremos (solo en la combinación 4b) (Presión del viento).

- Combinación 2 (1,2. D + 1,6. L + 0,5. L_r) Debido a los momentos extremos:

$$ C_{m} = 0{,}6 - 0{,}4 \cdot \left(\dfrac{M_{1}}{M_{2}}\right) = 0{,}6 - 0{,}4 \cdot \left(\dfrac{16{,}19}{32{,}43}\right) = 0{,}40 $$

P_{e1} debe ser determinada para el plano de flexión y con el factor de longitud efectiva para pórtico indesplazable. Se toma conservadoramente k_x=1

$$ \lambda_{x} = \dfrac{1 \cdot 450}{11{,}05} = 40{,}72 \;\longrightarrow\; \lambda_{c} = 0{,}454 $$

$$ P_{e1} = \dfrac{A_{g} \cdot F_{y} \cdot 10^{-1}}{\lambda_{c}^{2}} = \dfrac{92{,}9 \cdot 248 \cdot 10^{-1}}{0{,}454^{2}} = 11177\text{ kN} $$

$$ B_{1} = \dfrac{0{,}40}{\left[1 - \dfrac{111{,}44}{11177}\right]} = 0{,}405 < 1 \;\to\; \mathbf{B_{1} = 1} $$

- Combinación 4b (1,2. D + 1,3. W + L + 0,5. L_r) Debido a los momentos extremos:

$$ C_{m} = 0{,}6 - 0{,}4 \cdot \left(\dfrac{M_{nt1}}{M_{nt2}}\right) = 0{,}6 - 0{,}4 \cdot \left(\dfrac{122{,}52}{188{,}43}\right) = 0{,}34 $$

$$ B_{1} = \dfrac{0{,}34}{\left[1 - \dfrac{111{,}44}{11177}\right]} = 0{,}35 $$

Debido a la carga distribuida, aplicando Tabla C-C.1-1 de los comentarios para apoyo (caso 2)

**C_m=1**

$$ B_{1} = \dfrac{1}{\left[1 - \dfrac{96{,}37}{11177}\right]} = 1{,}009 $$

Por ambos efectos B = 1,009. 0,35 = 0,36 <1 → B_1 = 1

**(b) Cálculo de B_2**

$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{ei}}} \ge 1 $$

- Para la combinación 2(1,2. D + 1,6. L + 0,5. Lr) 

∑P_u = 111,44 ⋅ 2 + 211 = 433,88 kN

$$ \sum P_{ei} = 2 \cdot P_{e2} $$

Se deberá calcular P_{e2} con los coeficientes k correspondientes al plano de flexión para el pórtico desplazable pero sin la corrección por diferencia de rigidez y pandeo no simultáneo pues este efecto esta incluido en la ecuación (C.1-5).

k_1 = 1,42

$$ \lambda_{c} = \dfrac{1}{\pi} \cdot \dfrac{1{,}42 \cdot 450}{11{,}05} \cdot \sqrt{\dfrac{248}{202000}} = 0{,}65 $$

*Nota de transcripción:* «202000» es del original [sic]; en el resto del ejemplo E = 200 000 MPa.

$$ P_{e2} = \dfrac{A_{g} \cdot F_{y} \cdot 10^{-1}}{\lambda_{c}^{2}} = \dfrac{92{,}9 \cdot 248 \cdot 10^{-1}}{0{,}65^{2}} = 5453 \text{ kN} $$

∑P_{ei} = 5453 ⋅ 2 = 10906 kN

$$ B_{2} = \dfrac{1}{1 - \dfrac{433{,}88}{10906}} = 1{,}042 $$

- Para la combinación 4b (1,2. D + 1,3. W + L + 0,5. Lr)

∑P_u = 96,37 + 16,67 + 141,76 = 254,8 kN

∑P_{ei} = 10906 kN

$$ B_{2} = \dfrac{1}{1 - \dfrac{254{,}8}{10906}} = 1{,}024 $$

(c) Momentos requeridos amplificados

Según observación de Comentarios C.1.4. (últimos párrafos) al ser B_1=1 se suman los momentos amplificados de la misma sección.

M_u =B_1. M_{nt} + B_2. M_{1t}

Combinación 2 M_u =1. 31,96 + 1,042. 0,47 = 32,45 kN.m

Combinación 4b M_u =1. 43,88 + 1,024. 144,55 = 191,90 kN.m

**VII- Verificación de la ecuación de interacción**

Aplicación Capítulo H

- Combinación 2

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{111{,}4}{0{,}85 \cdot 1635} = 0{,}08 < 0{,}2 $$

La ecuación de interacción es (Ecuación H.1-1b)

$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} = \dfrac{0{,}08}{2} + \dfrac{32{,}45}{0{,}9 \cdot 233{,}62} = 0{,}20 < 1 \qquad \textbf{VERIFICA} $$

- Combinación 4b

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{96{,}37}{0{,}85 \cdot 1784} = 0{,}064 < 0{,}2 $$

La ecuación de interacción es (Ecuación H.1-1b)

$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} = \dfrac{0{,}064}{2} + \dfrac{191{,}90}{0{,}9 \cdot 233{,}62} \cong 0{,}95 < 1 \qquad \textbf{VERIFICA} $$

**VIII- Verificación al corte**

Se verifica para el máximo corte requerido  
V_u = 76,71 kN

Se aplica Capítulo F, Sección F.2.

$$ \dfrac{h_{w}}{t_{w}} = 22{,}6 < \dfrac{1100}{\sqrt{F_{yw}}} = \dfrac{1100}{\sqrt{248}} = 69{,}85 $$

La resistencia nominal  
V_n = 0,6. F_{yw}. A_w. 10^{-1} = 0,6 .248. (25,35. 0,86). 10^{-1} = 324,40 kN (F.2-1)\*

La resistencia de diseño  
V_d = φ_v. V_n = 0,9. 324,40 = 291,9 kN > V_u = 76,71 kN VERIFICA

**IX- Verificación en Servicio**

(Capítulo L y Apéndice L)

Se verifica el desplazamiento lateral.

El desplazamiento lateral en la cabeza de la columna con respecto a la base resulta máximo para la combinación A-L.1-1.

**D + W_{EO}**

Del análisis estructural δ_{total} = 5,00 cm ≅ δ_w

De acuerdo a la Tabla A-L.4-1

$$ \delta_{admtotal} = \dfrac{H}{150} = \dfrac{800}{150} = 5{,}33\text{ cm} > 5 \text{ cm} \qquad \textbf{VERIFICA} $$

$$ \delta_{admtviento} = \dfrac{H}{160} = \dfrac{800}{160} = 5\text{ cm} \approx 5 \text{ cm} \qquad \textbf{VERIFICA} $$
