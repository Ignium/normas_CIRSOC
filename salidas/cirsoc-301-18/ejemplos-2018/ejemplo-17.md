# Ejemplo 17. Viga columna de sección cajón de doble simetría sometida a carga axil y momento flector en una dirección

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 125–132.*

EJEMPLO N° 17

Viga-columna. Sección Cajón de doble simetría sometida a carga axil y momento flector en una dirección.  
Aplicación Capítulos B, C, E, F, H, Apéndices 7 y 8, y Comentarios Apéndices 7 y 8.

**Enunciado**

Proyectar la columna C_1 del pórtico del Ejemplo N°9 utilizando una sección cajón soldada. La columna está sometida a una fuerza de compresión y a momentos flectores aplicados en sus extremos, además de una carga transversal uniforme de viento. Verificación de condiciones de utilización del MAPO y el MLE para determinar las Resistencias Requeridas. Cálculo de los efectos de Segundo Orden por aplicación del Método Aproximado de Amplificación de Momentos de Primer Orden en el MLE.

El Acero tiene F_y = 235 MPa. Para el pandeo alrededor de y-y las columnas C_1 y C_3 son biarticuladas (k_y = 1,0)

**(A) Dimensionado de columna C_1 con Resistencias Requeridas determinadas por el MAPO. Verificación de condiciones de aplicabilidad.**

Para hacer un predimensionado de la columna se puede partir del Momento de Inercia necesario para satisfacer la relación (Δ/L) planteada como condición de Proyecto. De acuerdo al Análisis de Primer Orden realizado para la Combinación C.2-2 (la de mayor deformación lateral Δ) resulta un Momento de Inercia necesario I = 21500 cm^4

Se plantea la siguiente sección cajón soldada (Figura Ej. 17-1):

**I_x = 21.786 cm^4 S_x = 917,3 cm^3 Z_x= 1.103,8 cm^3**

**I_y = 4.225,5 cm^4 S_y = 422,6 cm^3 Z_y= 512,62 cm^3**

![](figuras/fig-p125-1.jpg)

*Descripción de la figura:* sección cajón soldada: alas de $b_f$ = 20 y $t_f$ = 0,635, almas de $t_w$ = 0,476, altura total $d$ = 47,5, con las alas sobresaliendo 1 a cada lado.

**A_g = 69,41 cm^2 r_x =17,72 cm r_y = 7,81 cm**

**J = 10.702 cm^4**

**Dimensiones en cm**

**Figura Ej. 17-1**

**(1) Verificación de condiciones de aplicabilidad**

- El desplazamiento lateral máximo para la Combinación C.2-2 (en C_3) resulta Δ = 3,95 cm

la relación (Δ/L_c) = 3,95 / 800 = (1/205) < (1/200) VERIFICA

- máximo P_u/P_y = (51,53 kN) / (69,41 cm^2x235 MPax0,1) = 0,032 < 0,5 VERIFICA

- Cálculo de B_2 para la Combinación crítica (Combinación C.2-2)

$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{e2}}} \qquad \text{Ec. (A-8-9)} $$

$$ \sum P_{e2} = \sum \dfrac{\pi^{2}EI_{i}}{(k_{2}L_{i})^{2}}(10)^{-1} \text{ (kN)} \qquad \text{Ec. (A-8-10)} $$

Siendo en la Combinación crítica la columna C_1 la única comprimida no hay influencia de las otras columas sobre su carga de pandeo. Luego

$$ \sum P_{e2} = P_{e2} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1{,}64 \times 600)^{2}}(10)^{-1} = 4.441{,}5\text{ kN } \quad \text{(para } k_{C1} = 1{,}64 \text{ ver Ej. Nº 9, pag. 11)} $$

$$ B_{2} = \dfrac{1}{1 - \dfrac{11{,}08}{4.441{,}5}} = 1{,}003 < 1{,}5 \qquad \text{VERIFICA} $$

- Cálculo de B_1

$$ B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \qquad \text{Ec. (A-8-3)} $$

La columna se halla sometida a momentos en los extremos producidos por los empotramientos y también a una carga uniformemente distribuida (Presión del viento).

Se adopta conservadoramente C_m = 1,0

$$ P_{e1} = \dfrac{\pi^{2}EI_{i}}{(k_{1}L_{i})^{2}}(10)^{-1} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1 \times 600)^{2}}(10)^{-1} = 11.946 \text{ kN} \quad \text{(kN)} \qquad \text{Ec. (A-8-5)} $$

$$ B_{1} = \dfrac{1{,}00}{\left[1 - \dfrac{11{,}08}{11.946}\right]} = 1{,}0 \;\Rightarrow\; \text{No hay efectos } P\text{-}\delta $$

- No habiendo efectos P-δ y cumpliéndose la relación (Δ/L_{C1}) con la que se determinaron las fuerzas horizontales adicionales se verifica la sección adoptada para la Columna C_1 con las solicitaciones determinadas por el Análisis de Primer Orden para la Combinación crítica (Comb.C.2-2, Ejemplo Nº 9, Figura Ej. 9-4(d)). La Resistencia de Diseño a compresión se determinará con k = 1,0.

(2) Resistencia Nominal a flexión alrededor de x-x (Sección F.7)

- Estado Límite de Plastificación (Sección F.7.1)

M_n = M_{px} = F_yZ_x (10)^{-3} = 235x1103,8x0,001 = 259,4 kNm <1,5x235x917,3x0,001= 323,3 kN

Ec. (F.7-1)

- Estado Límite de Pandeo Lateral (Sección F.7.2)

**L_b = 600 cm**

$$ L_{p} = \dfrac{26\,r_{y}}{M_{px}} \cdot \sqrt{J \cdot A_{g}} = \dfrac{26 \times 7{,}81}{259{,}4} \cdot \sqrt{10.702 \times 69{,}41} = 674{,}7 \text{ cm} > 600 \text{ cm} = L_{b} \qquad \text{Ec. (F.7-6)*} $$

**M_n = M_{px} = 259,4 kNm**

- Estado Límite de Pandeo Local del ala (Sección F.7.3)

λ_f = b/t_f = (18-0,476)/0,635 = 27,6

$$ \lambda_{p} = 500\sqrt{\dfrac{1}{F_{y}}} = 500\sqrt{\dfrac{1}{235}} = 32{,}62 > 27{,}6 \text{ ala compacta} \qquad \quad \text{(Tabla B.4-1b*, caso 19)} $$

**M_n = M_{px} = 259,4 kNm**

- Estado Límite de Pandeo Local del alma (Sección F.7.4)

λ_w = h_w / t_w = (47,5-2x0,635)/0,476 = 98,5

*Nota de transcripción:* la cuenta da 97,1.


$$ \lambda_{p} = 1.680\sqrt{\dfrac{1}{F_{y}}} = 1.680\sqrt{\dfrac{1}{235}} = 109{,}6 > 98{,}5 \text{ alma compacta} \qquad \quad \text{(Tabla B.4-1b*, caso 21)} $$

**M_n = M_{px} = 259,4 kNm**

**Luego:** La Resistencia Nominal a flexión alrededor de x-x es: M_n = 259,4 kNm

(3) Resistencia Nominal a Compresión axil (Secciones E.3 y E.7)

**- ala**

$$ \lambda_{f} = b/t_{f} = (18-0{,}476)/0{,}635 = 27{,}6 < \lambda_{r} = 665\sqrt{\dfrac{1}{F_{y}}} = 665\sqrt{\dfrac{1}{235}} = 43{,}4 \quad \text{(Tabla B.4-1a*, caso 8)} $$

ala no esbelta

**- alma**

λ_w = h_w / t_w = (47,5-2x0,635)/0,476 = 98,5 > λ_r = 43,4 alma esbelta

*Nota de transcripción:* la cuenta da 97,1.


$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot \dfrac{k_{x} \cdot L_{x}}{r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{1{,}0 \times 600}{17{,}72} \times \sqrt{\dfrac{235}{200000}} = 0{,}37 < 1{,}5 \qquad \text{Ec. (E.3-4)} $$

$$ \lambda_{cy} = \dfrac{1}{\pi} \cdot \dfrac{k_{y} \cdot L_{y}}{r_{y}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{1{,}0 \times 600}{7{,}81} \times \sqrt{\dfrac{235}{200000}} = 0{,}84 < 1{,}5 \qquad \text{Ec. (E.3-4)} $$

Pandea alrededor del eje y-y

Factor Q_a (Sección E.7.2)

$$ \text{En alma: cuando} \quad \left(\dfrac{b}{t}\right) \ge 665\sqrt{\dfrac{1}{f}} \qquad b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

F_{cr} determinado con Q = 1

$$ F_{cr} = \left(0{,}658^{\lambda_{cy}^{2}}\right)F_{y} = \left(0{,}658^{0{,}84^{2}}\right) \times 235 = 175{,}1\text{ MPa} \qquad \text{Ec. (E.3-2)} $$

$$ b_{e} = 855 \times 0{,}476 \times \sqrt{\dfrac{1}{175{,}1}} \times \left[1 - \dfrac{150}{98{,}5} \times \sqrt{\dfrac{1}{175{,}1}}\right] = 27{,}2\text{ cm } < 46{,}23 = h_{w} $$

A_{ef} =69,41 – (46,23-27,2)x0,476x2 = 51,29 cm^2

Q_a = A_{ef}/A_g = 51,29/69,41 = 0,74 Q = Q_a (todos elementos rigidizados) Ec. (E.7-16)

$$ F_{cr} = Q\left(0{,}658^{Q\lambda_{cy}^{2}}\right)F_{y} = 0{,}74 \times \left(0{,}658^{0{,}74 \times 0{,}84^{2}}\right) \times 235 = 139{,}8\text{ MPa} \qquad \text{Ec. (E.7-2)} $$

$$ P_{n} = F_{cr} \cdot A_{g} \cdot (10^{-1}) = 139{,}8 \times 69{,}41 \times (10^{-1}) = 970{,}3 \text{ kN} \qquad \text{Ec. (E.7-1)} $$

**Luego:** La Resistencia Nominal a Compresión axil es: P_n = 970,3 kN

(4) Verificación de la ecuación de Interacción (Capítulo H, Sección H.1)

Se verifica la Combinación crítica C.2-2

Resistencias Requeridas (Figura Ej. 9-4(d) P_u = 11,21 kN M_{ux} = 200,54 kNm

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{11{,}21}{0{,}85 \times 970{,}3} \cong 0{,}014 < 0{,}2 $$

La ecuación de interacción es (Ecuación H.1-1b)

$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} = \dfrac{11{,}21}{2 \times 0{,}85 \times 970{,}3} + \dfrac{200{,}54}{0{,}9 \times 259{,}4} \cong 0{,}87 < 1{,}0 \qquad \text{VERIFICA} $$

(5) Verificación de condiciones de servicio ( Capítulo L, Sección L.4)

Se verifica el desplazamiento lateral máximo. Para la Combinación C.2-2 en servicio (en C_1) resulta: Δ_s = 2,63 cm

la relación (Δ_s/L_c) = 2,63 / 600 = (1/228) < (1/160) (Tabla L.3-1) VERIFICA

**(B) Dimensionado de columna C_1 con Resistencias Requeridas determinadas por el MLE. Verificación de condiciones de aplicabilidad.**

**(1) Determinación de B_1 y B_2**

- Cálculo de B_2. El B_2 se determina para el nivel y se aplica para todas las columnas. Por ello de calcula para la Combinación crítica (Combinación C.2-2).

$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{e2}}} \qquad \text{Ec. (A-8-9)} $$

$$ \sum P_{e2} = \sum \dfrac{\pi^{2}EI_{i}}{(k_{2}L_{i})^{2}}(10)^{-1} \text{ (kN)} \qquad \text{Ec. (A-8-10)} $$

Siendo en la Combinación crítica la columna C_1 la única comprimida no hay influencia de las otras columas sobre su carga de pandeo. Luego

$$ \sum P_{e2} = P_{e2} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1{,}60 \times 600)^{2}}(10)^{-1} = 4.666\text{ kN } \quad \text{(para } k_{C1} = 1{,}60 \text{ ver Ej. Nº 9, pag. 13)} $$

$$ B_{2} = \dfrac{1}{1 - \dfrac{11{,}08}{4.666}} = 1{,}002 < 1{,}5 \qquad \text{se VERIFICA aplicabilidad} $$

Siendo B_2 = 1,002 ≅ 1,0 no hay efectos P-Δ

- Cálculo de B_1 (Se calcula para cada columna)

$$ B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \qquad \text{Ec. (A-8-3)} $$

La columna C_1 se halla sometida a momentos en los extremos producidos por los empotramientos y también a una carga uniformemente distribuida (Presión del viento).

Se adopta conservadoramente C_m = 1,0

$$ P_{e1} = \dfrac{\pi^{2}EI_{i}}{(k_{1}L_{i})^{2}}(10)^{-1} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1 \times 600)^{2}}(10)^{-1} = 11.946\text{ kN} \qquad \text{Ec. (A-8-5)} $$

$$ B_{1} = \dfrac{1{,}00}{\left[1 - \dfrac{11{,}08}{11.946}\right]} = 1{,}0 \;\Rightarrow\; \text{No hay efectos } P\text{-}\delta $$

- No habiendo efectos P- δ ni P-Δ se verifica la sección adoptada para la Columna C_1 con las solicitaciones determinadas por el Análisis de Primer Orden para la Combinación crítica (Comb.C.2-2, Ejemplo Nº 9, Figura Ej. 9-4(d)). La Resistencia de Diseño a compresión se determinará con k = 1,60 para ejemplificar el caso general aunque según la Sección 7.3.2(2) siendo B_2 < 1,1 se puede utilizar para dimensionar la columna k = 1,0.

(2) Resistencia Nominal a flexión alrededor de x-x (Sección F.7)

idem que para columna C_1 con MAPO

(3) Resistencia Nominal a Compresión axil (Secciones E.3 y E.7)

**- ala**

$$ \lambda_{f} = b/t_{f} = (18-0{,}476)/0{,}635 = 27{,}6 < \lambda_{r} = 665\sqrt{\dfrac{1}{F_{y}}} = 665\sqrt{\dfrac{1}{235}} = 43{,}4 \quad \text{(Tabla B.4-1a*, caso 8)} $$

ala no esbelta

**- alma**

λ_w = h_w / t_w = (47,5-2x0,635)/0,476 = 98,5 > λ_r = 43,4 alma esbelta

*Nota de transcripción:* la cuenta da 97,1.


$$ \lambda_{cx} = \dfrac{1}{\pi} \cdot \dfrac{k \cdot L_{x}}{r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{1{,}6 \times 600}{17{,}72} \times \sqrt{\dfrac{235}{200000}} = 0{,}59 < 1{,}5 \qquad \text{Ec. (E.3-4)} $$

$$ \lambda_{cy} = \dfrac{1}{\pi} \cdot \dfrac{k_{y} \cdot L_{y}}{r_{y}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1}{\pi} \times \dfrac{1{,}0 \times 600}{7{,}81} \times \sqrt{\dfrac{235}{200000}} = 0{,}84 < 1{,}5 \qquad \text{Ec. (E.3-4)} $$

Pandea alrededor del eje y-y

Factor Q_a (Sección E.7.2)

$$ \text{En alma: cuando} \quad \left(\dfrac{b}{t}\right) \ge 665\sqrt{\dfrac{1}{f}} \qquad b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

F_{cr} determinado con Q = 1

$$ F_{cr} = \left(0{,}658^{\lambda_{cy}^{2}}\right)F_{y} = \left(0{,}658^{0{,}84^{2}}\right) \times 235 = 175{,}1\text{ MPa} \qquad \text{Ec. (E.3-2)} $$

$$ b_{e} = 855 \times 0{,}476 \times \sqrt{\dfrac{1}{175{,}1}} \times \left[1 - \dfrac{150}{98{,}5} \times \sqrt{\dfrac{1}{175{,}1}}\right] = 27{,}2\text{ cm } < 46{,}23 = h_{w} $$

A_{ef} =69,41 – (46,23-27,2)x0,476x2 = 51,29 cm^2

Q_a = A_{ef}/A_g = 51,29/69,41 = 0,74 Q = Q_a (todos elementos rigidizados) Ec. (E.7-16)

$$ F_{cr} = Q\left(0{,}658^{Q\lambda_{cy}^{2}}\right)F_{y} = 0{,}74 \times \left(0{,}658^{0{,}74 \times 0{,}84^{2}}\right) \times 235 = 139{,}8\text{ MPa} \qquad \text{Ec. (E.7-2)} $$

$$ P_{n} = F_{cr} \cdot A_{g} \cdot (10^{-1}) = 139{,}8 \times 69{,}41 \times (10^{-1}) = 970{,}3 \text{ kN} \qquad \text{Ec. (E.7-1)} $$

**Luego:** La Resistencia Nominal a Compresión axil es: P_n = 970,3 kN

(4) Verificación de la ecuación de Interacción (Capítulo H, Sección H.1)

Se verifica la Combinación crítica C.2-2

Resistencias Requeridas (Figura Ej. 9-4(d) P_u = 11,21 kN M_{ux} = 198,23 kNm

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{11{,}21}{0{,}85 \times 970{,}3} \cong 0{,}014 < 0{,}2 $$

La ecuación de interacción es (Ecuación H.1-1b)

$$ \dfrac{P_{u}}{2 \cdot \phi \cdot P_{n}} + \dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} = \dfrac{11{,}21}{2 \times 0{,}85 \times 970{,}3} + \dfrac{198{,}23}{0{,}9 \times 259{,}4} \cong 0{,}856 < 1{,}0 \qquad \text{VERIFICA} $$

Se observa que la solicitación por flexión es menor que la obtenida por el MAPO (200,54 kNm). Ello porque no hay efectos de Segundo Orden (columnas rígidas y carga axil pequeña con flexión que determina la dimensión) y en el MAPO las fuerzas horizontales adicionales son mayores.

(5) Verificación de condiciones de servicio ( Capítulo L, Sección L.4)

Se verifica el desplazamiento lateral máximo. Para la Combinación C.2-2 en servicio (en C_3) resulta: Δ_s = 2,60 cm

la relación (Δ_s/L_c) = 2,60 / 600 = (1/230) < (1/160) (Tabla L.3-1) VERIFICA

Dado que para la Combinación crítica C:2-2 no hay amplificación de momentos, como ejemplo de aplicación del Método de Amplificación de Momentos de Primer Orden (Apéndice 8) se analiza la Columna C_1 para la Combinación C.1-1 (Combinación B.2-3). (Ver Figura Ej. 9-6(a))

Los Momentos M_{nt} y M_{lt} son los siguientes (Figura Ej. 17-2)

![](figuras/fig-p131-3.jpg)

*Descripción de la figura:* momentos de la columna C1, en kNm, como suma de los diagramas sin y con traslación lateral.

| Extremo | $M_{nt}$ | $M_{lt}$ | $M_u$ |
|---|---|---|---|
| Superior | 57,64 | 16,16 (signo contrario) | 41,48 |
| Inferior | 28,65 | 38,78 (signo contrario) | 10,13 |

**Figura Ej. 17-2**

**(1) Determinación de B_1 y B_2**

- Cálculo de B_2. El B_2 se determina para el nivel y se aplica para todas las columnas.

$$ B_{2} = \dfrac{1}{1 - \dfrac{\sum P_{u}}{\sum P_{e2}}} \qquad \text{Ec. (A-8-9)} $$

$$ \sum P_{e2} = \sum \dfrac{\pi^{2}EI_{i}}{(k_{2}L_{i})^{2}}(10)^{-1} \text{ (kN)} \qquad \text{Ec. (A-8-10)} $$

El P_{e2} se calcula para las columnas que aportan rigidez lateral (C_1 y C_3)

Columna C_1

$$ P_{e21} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1{,}64 \times 600)^{2}}(10)^{-1} = 4.441{,}5\text{ kN } \quad \text{(para } k_{C1} = 1{,}64 \text{ ver Ej. Nº 9, pag. 11)} $$

Columna C_3 (Momento de inercia I_{C3} = I_{C1}/1,5 =21.786/1,5 = 14.525 cm^4

$$ P_{e23} = \dfrac{\pi^{2} \times 200000 \times 14.525}{(2{,}18 \times 800)^{2}}(10)^{-1} = 942{,}7\text{ kN } \quad \text{(para } k_{C3} = 2{,}18 \text{ ver Ej. Nº 9, pag. 11)} $$

Σ P_u = 50,85+129,47+50,06 = 230,38 kN ( Figura Ej. 9-6(a), Ejemplo Nº 9)

$$ B_{2} = \dfrac{1}{1 - \dfrac{230{,}38}{(4.441{,}5 + 942{,}7)}} = 1{,}045 < 1{,}5 \qquad \text{se VERIFICA aplicabilidad} $$

- Cálculo de B_1 (Se calcula para cada columna)

$$ \text{Columna } C_{1} \qquad B_{1} = \dfrac{C_{m}}{\left[1 - \dfrac{P_{u}}{P_{e1}}\right]} \ge 1 \qquad \text{Ec. (A-8-3)} $$

La columna C_1 se halla sometida a momentos en los extremos producidos por los empotramientos  
C_m = 0,6- 0,4 (M_1/M_2) = 0,6 – 0,4[-(10,13/41,48)] = 0,70 Ec. (A-8-4)

$$ P_{e1} = \dfrac{\pi^{2}EI_{i}}{(k_{1}L_{i})^{2}}(10)^{-1} = \dfrac{\pi^{2} \times 200000 \times 21.786}{(1 \times 600)^{2}}(10)^{-1} = 11.946 \text{ kN} \qquad \text{Ec. (A-8-5)} $$

$$ B_{1} = \dfrac{0{,}70}{\left[1 - \dfrac{50{,}85}{11.946}\right]} = 0{,}71 < 1{,}0 \;\Rightarrow\; B_{1} = 1{,}00 \qquad \text{No hay efectos } P\text{-}\delta $$

Los Momentos amplificados de la Columna C_1 son: M_u = B_1.M_{nt}+B_2.M_{lt} Ec. (A-8-1)

Extremo superior M_u = 57,64x1 – 16,16x1,045 = 40,76 kNm

Extremo inferior M_u = 28,65x1 – 38,78x1,045 = 11,88 kNm

*Nota de transcripción:* la cuenta da −11,88; el original omite el signo.

