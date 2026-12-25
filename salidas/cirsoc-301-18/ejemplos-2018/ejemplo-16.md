# Ejemplo 16. Viga columna sometida a flexión disimétrica y axil

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 115–124.*

EJEMPLO N° 16

Viga columna sometida a flexión disimétrica y axil. Aplicación Capítulos B, C, E, F, H y Anexo  
1.

**Enunciado:**

Verificar la viga-columna de sección cajón propuesta sometida a compresión axil y a flexión en dos direcciones.

La sección adoptada y las solicitaciones requeridas determinadas por el MAD (Sección C.2) se indican el la Figura Ej.16-1. Se incluyen los efectos de Segundo Orden.  
Acero de F_y = 235 MPa.

Se supone la barra arriostrada en sus extremos contra desplazamientos laterales según “x” y según “y”, no existiendo arriostramiento lateral en el tramo.  
Resulta (Sección C.3) k_x = k_y = 1.

![](figuras/fig-p115-1.jpg)

*Descripción de la figura:* barra de 500 cm articulada en los extremos con carga axil $P_u$ y momentos de extremo. Alrededor de x: $M_{ux1}$ (abajo) y $M_{ux2}$ (arriba), del mismo lado del diagrama. Alrededor de y: $M_{uy1}$ (abajo) y $M_{uy2}$ (arriba), en lados opuestos. Sección cajón: alas de $b_f$ = 30 y $t_f$ = 0,635, almas de $h_w$ = 60 y $t_w$ = 1,27, con las alas sobresaliendo 1 a cada lado. Dimensiones en cm.

**M_{ux1} = 300 kN m A_g = 2[0,635x30+60x1,27] = 190,5 cm^2**  
**M_{ux2} = 250 kN m Z_x = 3 441,1 cm^3**  
**M_{uy1} = 50 kN m Z_y = 2 323 cm^3 S_x = 2 635,6 cm^3.**  
**M_{uy2} = 120 kN m I_x = 80 741 cm^4 S_y = 2 007,3 cm^3.**  
**P_u = 1 000 kN I_y = 30 109 cm^4**  
**r_x = 20,6 cm r_y = 12,57 cm**

$$ J = \dfrac{2 \cdot (b \cdot h)^{2}}{(b/t_{1}) + (h/t_{2})} = \dfrac{2 \times (26{,}73 \times 60{,}635)^{2}}{(26{,}73/0{,}635) + (60{,}635/1{,}27)} = 50\,480{,}6 \text{ cm}^{4} \quad \text{[sic]} $$

*Nota de transcripción:* la cuenta da 58 480 cm⁴, que es el valor usado más adelante en la expresión de $L_p$.

**Figura Ej.16-1**

Se debe verificar la ecuación de Interacción H.1-1a o H.1-1b para flexocompresión (Sección H.1.1).  
Se determinarán las Resistencias Nominales a compresión axil (Capítulo E) y a flexión en las dos direcciones (Capítulo F).

I – RESISTENCIA NOMINAL A FLEXIÓN ALREDEDOR DE “x”

I –a – Pandeo local de ala

Tabla B-4-1b (\*) - Caso 19

b según Sección B.4.1(b) (c) b =30 – 1 x 2 = 28 cm

$$ \lambda = \dfrac{b}{t} = \dfrac{28}{0{,}635} = 44{,}1 \qquad \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

$$ \lambda > \lambda_{r} \;\Rightarrow\; \text{Ala esbelta} \;\Rightarrow\; \text{Sección F.7.3} \qquad F_{cr} = \dfrac{S_{eff}}{S_{x}} \cdot F_{y} \qquad \text{Ec. (F.7-15)} $$

Se determinar S_{eff}. Se aplica Sección E.7.2.

$$ \text{Cuando } \dfrac{b}{t} > \dfrac{665}{\sqrt{f}} \text{ corresponde} $$

$$ b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

La máxima tensión será F_y = 235 MPa. Para esa tensión el ancho efectivo es:

$$ b_{e} = \dfrac{855 \times 0{,}635}{\sqrt{235}}\left[1 - \dfrac{150}{44{,}1 \times \sqrt{235}}\right] = 27{,}6 \text{ cm} \cong 28 \text{ cm} = b \;\Rightarrow\; b_{e} = b = 28 \text{ cm} $$

Luego:

$$ S_{effx} = S_{x} = 2635{,}6 \text{ cm}^{3} \quad \text{y} \quad F_{cr} = \dfrac{2635{,}6}{2635{,}6} \cdot F_{y} = F_{y} = 235 \text{ MPa} $$

M_p = Z_x. F_y. 10^{-3} = 3441,1 x 235 x 10^{-3} = 808,6 kN m

M_{nx} = S_x. F_{cr}. 10^{-3} = 2635,6 x 235 x 10^{-3} = 619,3 kN m < M_p =808,6 kN m Ec.(F.7-13)

I -b– Pandeo local de alma

Aplicamos Tabla B-4.1b(\*) - caso 21. Por lo tanto

$$ \lambda_{pw} = 1680\sqrt{\dfrac{1}{F_{y}}} = 1680\sqrt{\dfrac{1}{235}} = 109{,}6 \qquad \lambda_{rw} = 2550\sqrt{\dfrac{1}{F_{y}}} = 2550\sqrt{\dfrac{1}{235}} = 166{,}3 $$

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{60}{1{,}27} = 47{,}2 \qquad \lambda_{w} < \lambda_{pw} \;\Rightarrow\; M_{n} = M_{p} $$

M_p = Z_x. F_{yf}. 10^{-3} = 3441,1 x 235 x 10^{-3} = 808,6 kNm

**M_{nx} = 808,6 kNm**

I -c– Pandeo lateral Torsional

**L_b = 5 m**

$$ L_{p} = \dfrac{26 \cdot r_{y}}{M_{px}} \cdot \sqrt{J \cdot A_{g}} = \dfrac{26 \times 12{,}57}{808{,}6} \cdot \sqrt{58480{,}6 \times 190{,}5} = 1349{,}05 \qquad \text{Ec. (F.7-6)*} $$

L_b < L_p ⇒ M_n = M_p =808,6 kNm (A.F.1-1)

- De I –a, I –b y I –c la menor Resistencia Nominal a flexión alrededor de x-x es la que corresponde a I –a ( Pandeo local de ala):

**M_{nx} = 619,3 kNm**

II –RESISTENCIA NOMINAL A FLEXIÓN ALREDEDOR DE “y”

II -a– Pandeo local de ala

Tabla B-4-1b (\*) - Caso 19

b según Sección B.4.1(b) (c) b = 60 cm

$$ \lambda = \dfrac{b}{t} = \dfrac{60}{1{,}27} = 47{,}3 \qquad \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

$$ \lambda > \lambda_{r} \;\Rightarrow\; \text{Ala esbelta} \;\Rightarrow\; \text{Sección F.7.3} \qquad F_{cr} = \dfrac{S_{eff}}{S_{x}} \cdot F_{y} \qquad \text{Ec. (F.7-15)} $$

Se determinar S_{eff}. Se aplica Sección E.7.2.

$$ \text{Cuando } \dfrac{b}{t} > \dfrac{665}{\sqrt{f}} \text{ corresponde} $$

$$ b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

La máxima tensión será F_y = 235 MPa. Para esa tensión el ancho efectivo es:

$$ b_{e} = \dfrac{855 \times 1{,}27}{\sqrt{235}}\left[1 - \dfrac{150}{47{,}3 \times \sqrt{235}}\right] = 56{,}18 \text{ cm} < b = 60 \text{ cm} \;\Rightarrow\; b_{e} = 56{,}18 \text{ cm} $$

b – b_e = 60 – 56,18 = 3,82 cm

Se debe calcular S_{yeff} sobre la sección efectiva.

Para ello se descuenta del ala comprimida la porción (b-b_e) quedando la sección asimétrica respecto del eje de flexión, lo cual hace necesario determinar el nuevo eje de flexión.  
Por ser en este caso muy pequeña la porción del ala a descontar, puede descontarse la misma de ambas alas, con lo que la sección efectiva se mantiene simétrica, lo que simplifica el cálculo y no genera un error apreciable. (ver Figura Ej. 16-2)

![](figuras/fig-p118-1.jpg)

*Descripción de la figura:* sección efectiva para flexión alrededor de y. A la izquierda, sección para cálculo exacto: se descuentan 3,82 cm del elemento comprimido y el eje de flexión se desplaza («nuevo eje de flexión»). A la derecha, sección para cálculo aproximado: se descuenta lo mismo en los dos lados y la sección sigue siendo simétrica.

**Figura Ej.16-2**

I_{yeff} = I_y – 2.[(b -b_e).t_w.(b_f – 2cm-t_w)^2/ 4] = 30109 - 2[3,82x1,27x(30-2-1,27)^2/4] = 28376 cm^4

S_{yeff} =28.376/15 = 1891,7 cm^3

$$ F_{cr} = \dfrac{S_{yeff}}{S_{y}} \cdot F_{y} = \dfrac{1891{,}7}{2\,007{,}3} \times 235 = 221{,}5 \text{ MPa} $$

M_{ny} = S_y. F_{cr}. 10^{-3} = 2007,3 x 221,5 x 10^{-3} = 444,6 kN m < M_{py} Ec. (F.7-13)

**Observaciones:** No es necesario modificar el momento de inercia con respecto a x-x por ser prácticamente nula la incidencia de la reducción de sección en el alma comprimida (ver Figura Ej. 16-2).

II -b– Pandeo local de alma

Aplicamos Tabla B-4.1b(\*) - caso 21. Por lo tanto

$$ \lambda_{pw} = 1680\sqrt{\dfrac{1}{F_{y}}} = 1680\sqrt{\dfrac{1}{235}} = 109{,}6 \qquad \lambda_{rw} = 2550\sqrt{\dfrac{1}{F_{y}}} = 2550\sqrt{\dfrac{1}{235}} = 166{,}3 $$

$$ \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{28}{0{,}635} = 44{,}1 \qquad \lambda_{w} < \lambda_{pw} \;\Rightarrow\; M_{n} = M_{p} $$

M_p = Z_y. F_{yf}. 10^{-3} = 2323 x 235 x 10^{-3} = 545,9 kNm

**M_{ny} = 545,9 kNm**

**II -c– Pandeo lateral Torsional**

No se verifica este Estado Límite respecto al eje de menor inercia.

- De II –a, II –b y II –c la menor resistencia nominal es la que corresponde a II –a. ( Pandeo local de ala):

**M_{ny} = 444,6 kN m**

III –RESISTENCIA A COMPRESIÓN AXIL

Aplicación Capítulo E

Aplicamos la Tabla B-4.1a (\*) - caso 8, para clasificar la sección.

**Ala**

$$ \lambda = \dfrac{b}{t} = \dfrac{28}{0{,}635} = 44{,}1 \qquad \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

λ > λ_r ⇒ Ala esbelta

**Alma**

$$ \lambda = \dfrac{h_{w}}{t_{w}} = \dfrac{60}{1{,}27} = 47{,}2 \qquad \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

λ > λ_r ⇒ Alma esbelta

Se debe determinar el valor de Q <1. Siendo todos los elementos de la sección transversal rigidizados resulta Q = Q_a. Se aplica Sección E.7.2.

$$ \text{Cuando } \dfrac{b}{t} > \dfrac{665}{\sqrt{f}} \text{ corresponde} $$

$$ b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

Se adopta f = F_{cr} determinada según la Sección E.7 con Q = 1,0 lo que equivale a aplicar la Sección E.3.

Determinamos la esbeltez reducida λ_c en ambas direcciones.

$$ \lambda_{cx} = \dfrac{k \cdot L}{\pi \cdot r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1 \times 500}{\pi \times 20{,}6} \times \sqrt{\dfrac{235}{200\,000}} = 0{,}265 \qquad \text{Ec. (E.3-4)} $$

$$ \lambda_{cy} = \dfrac{k \cdot L}{\pi \cdot r_{y}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1 \times 500}{\pi \times 12{,}57} \times \sqrt{\dfrac{235}{200000}} = 0{,}434 $$

Al ser λ_{cx} < λ_{cy} La barra pandeará alrededor de “y”. Se calcula la tensión crítica con el mayor valor de λ_c ⇒ λ_c = λ_{cy} =0,434 < 1,5

$$ F_{cr} = (0{,}658^{\lambda_{c}^{2}} \cdot F_{y}) = (0{,}658^{0{,}434^{2}} \times 235) = 217{,}18 \text{ MPa} \qquad \text{Ec. (E.3-2)} $$

Se determina b_e para el ala y el alma con la Ecuación (E.7-17)\*

$$ b_{e} = \dfrac{855 \times 0{,}635}{\sqrt{217{,}18}} \times \left[1 - \dfrac{150}{(44{,}1) \times \sqrt{217{,}18}}\right] = 28{,}34 \text{ cm} > b = 28 \text{ cm} \;\Rightarrow\; b_{e} = b = 28 \text{ cm} $$

$$ b_{e} = \dfrac{855 \times 1{,}27}{\sqrt{217{,}18}} \times \left[1 - \dfrac{150}{(47{,}2) \times \sqrt{217{,}18}}\right] = 57{,}80 \text{ cm} < b = 60 \text{ cm} \;\Rightarrow\; b_{e} = 57{,}80 \text{ cm} $$

A_{eff} = A_g - Σ ( b - b_e).t = 190,5 – 2 (60-57,80)x1,27 = 184,91 cm^2

Q = Q_a = A_{eff} / A_g = 184,91/190,5 = 0,97

$$ \lambda_{c}\sqrt{Q} = 0{,}434\sqrt{0{,}97} = 0{,}428 < 1{,}5 $$

$$ F_{cr} = Q \cdot (0{,}658^{Q \cdot \lambda_{c}^{2}} \cdot F_{y}) = 0{,}97 \times (0{,}658^{0{,}97 \times 0{,}434^{2}} \times 235) = 211{,}17 \text{ MPa} \qquad \text{Ec. (E.7-2)} $$

Resistencia Nominal a Compresión.(Sección E.7)

P_n = F_{cr}. A_g. (10)^{-1} = 211,17x190,5x0,1 = 4022,8 kN Ec. (E.7-1)

**P_n = 4022,8 kN**

Resistencia de Diseño a Compresión

P_d =φ_c.P_n =0,85x4022,8 = 3419 kN > P_u = 1000 kN

**V - VERIFICACIÓN DE LA ECUACIÓN DE INTERACCIÓN**

Se toman los momentos requeridos mayores en toda la longitud de la barra:

M_{ux} = M_{u1x} = 300 kN m  
M_{uy} = M_{uy2} = 120 kN m

Se aplica Capítulo H- Sección H.1.1

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{1000}{0{,}85 \times 4022{,}8} = 0{,}292 > 0{,}2 $$

Se aplica la Ecuación H.1-1a

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} + \dfrac{8}{9} \cdot \left[\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}}\right] \le 1 \qquad \text{(H.1-1a)} $$

$$ \dfrac{1000}{0{,}85 \times 4022{,}8} + \dfrac{8}{9} \times \left[\dfrac{300}{0{,}9 \times 619{,}3} + \dfrac{120}{0{,}9 \times 444{,}6}\right] = 0{,}292 + \dfrac{8}{9}(0{,}538 + 0{,}30) = 1{,}037 > 1 $$

⇒ NO VERIFICA

**Aunque la diferencia es pequeña y podría aceptarse en función que las Resistencias Nominales a flexión se determinaron conservadoramente, se corregirá el dimensionado como ejemplo.**

Observando los resultados de la fórmula de interacción el mayor aporte a la interacción está dado por la flexión.  
Analizando las Resistencias Nominales a flexión se observa que en ambas direcciones el Estado límite crítico es el pandeo de ala que en ambos casos resulta esbelta.  
Observando los términos de la fórmula de interacción se ve que el mayor aporte es el debido a la flexión alrededor de "x”. Por ello se hace compacta el ala referida a la flexión alrededor de “x” con lo que se mejora la resistencia de la sección con un pequeño incremento de sección.

Para que el ala sea compacta el t_f debe ser:

De Tabla B.4.1b (\*) - caso 19

$$ \lambda_{p} = \dfrac{500}{\sqrt{F_{y}}} = \dfrac{500}{\sqrt{235}} = 32{,}62 $$

$$ \text{con } b = 28 \text{ cm} \;\Rightarrow\; t_{f} \ge \dfrac{28}{32{,}62} = 0{,}86 \;\Rightarrow\; \text{se adopta } t_{f} = 0{,}952 \text{ cm} $$

Resulta la sección:

A= 209,52 cm^2  
Z_x = 4 026,80 cm^3  
Z_y = 2 465,3 cm^3  
I_x = 98 776,6 cm^4  
I_y = 31 526,7 cm^4  
S_x = 3 191,28 cm^3

S_y = 2 108,8 cm^3

*Nota de transcripción:* más adelante el ejemplo usa $S_y$ = 2101,8 cm³, que es el valor de $I_y$/15.

r_y = 12,27 cm  
J = 69 788 cm^4

![](figuras/fig-p121-3.jpg)

*Descripción de la figura:* sección cajón corregida: alas de $b_f$ = 30 y $t_f$ = 0,952, almas de $h_w$ = 60 y $t_w$ = 1,27, con las alas sobresaliendo 1 a cada lado. Dimensiones en cm.

**Figura Ej. 16-3**

I –RESISTENCIA NOMINAL A FLEXIÓN ALREDEDOR DE “x”

I -a– Pandeo local de ala

Tabla B-4-1b (\*) - Caso 19

$$ \lambda = \dfrac{b}{t} = \dfrac{28}{0{,}952} = 29{,}41 < \lambda_{p} = 32{,}62 \;\Rightarrow\; \text{Ala compacta} $$

M_n = M_p = 235 x 4026,80 .(10^{-3}) = 946,3 kNm

I -b– Pandeo local de alma

Igual a la sección anterior

M_n = M_p = 946,3 kNm

I -c– Pandeo lateral torsional

$$ L_{p} = \dfrac{26 \cdot r_{y}}{M_{p}} \cdot \sqrt{J \cdot A} = \dfrac{26 \times 12{,}27}{946{,}3} \cdot \sqrt{69788 \times 209{,}52} = 1289\text{ cm } > L_{b} = 500 \text{ cm} \qquad \text{Ec. (F.7-6)*} $$

M_n = M_p = 946,3 kNm

De I–a, I–b y I–c resulta la Resistencia Nominal a flexión alrededor de x-x

M_{nx} = M_p =946,3 kN m

II –RESISTENCIA NOMINAL A FLEXIÓN ALREDEDOR DE “y”

II -a– Pandeo local de ala

Igual procedimiento que en la sección anterior

b_e=56,18 cm; I_{yeff} = 28376 cm^4; S_{yeff} =1891,7 cm^3

$$ F_{cr} = \dfrac{S_{yeff}}{S_{y}} \cdot F_{y} = \dfrac{1891{,}7}{2101{,}8} \times 235 = 211{,}5 \text{ MPa.} $$

M_{ny} = S_y. F_{cr}. 10^{-3} = 2101,8 x 211,5 x 10^{-3} = 444,6 kNm < M_{py}

II -b– Pandeo local de alma

Igual a la sección anterior

M_{ny} = M_p = Z_y. F_{yf}. 10^{-3} = 2465,3 x 235 x 10^{-3} = 579,3 kNm

**M_{ny} = 579,3 kNm**

II -c– Pandeo lateral torsional

Igual a la sección anterior. No es un Estado Límite aplicable.

- De II –a, II –b y II –c la menor resistencia nominal es la que corresponde a II –a. ( Pandeo local de ala):

**M_{ny} = 444,6 kN m**

III –RESISTENCIA A COMPRESIÓN AXIL

Aplicación Capítulo E

Aplicamos la Tabla B-4.1a (\*) - caso 8, para clasificar la sección.

**Ala**

$$ \lambda = \dfrac{b}{t} = \dfrac{28}{0{,}952} = 29{,}4 \qquad \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

λ > λ_r ⇒ Ala no esbelta

**Alma**

$$ \lambda = \dfrac{h_{w}}{t_{w}} = \dfrac{60}{1{,}27} = 47{,}2 \qquad \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

λ > λ_r ⇒ Alma esbelta

Se debe determinar el valor de Q <1. Siendo todos los elementos de la sección transversal rigidizados resulta Q = Q_a. Se aplica Sección E.7.2.

$$ \text{Cuando } \dfrac{b}{t} > \dfrac{665}{\sqrt{f}} \text{ corresponde} $$

$$ b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

Se adopta f = F_{cr} determinada según la Sección E.7 con Q = 1,0 lo que equivale a aplicar la Sección E.3.

Determinamos la esbeltez reducida λ_c en ambas direcciones.

$$ \lambda_{cx} = \dfrac{k \cdot L}{\pi \cdot r_{x}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1 \times 500}{\pi \times 21{,}71} \times \sqrt{\dfrac{235}{200\,000}} = 0{,}251 \qquad \text{Ec. (E.3-4)} $$

$$ \lambda_{cy} = \dfrac{k \cdot L}{\pi \cdot r_{y}} \cdot \sqrt{\dfrac{F_{y}}{E}} = \dfrac{1 \times 500}{\pi \times 12{,}27} \times \sqrt{\dfrac{235}{200000}} = 0{,}445 $$

Al ser λ_{cx} < λ_{cy} La barra pandeará alrededor de “y”. Se calcula la tensión crítica con el mayor valor de λ_c ⇒ λ_c = λ_{cy} =0,434 < 1,5

$$ F_{cr} = (0{,}658^{\lambda_{c}^{2}} \cdot F_{y}) = (0{,}658^{0{,}445^{2}} \times 235) = 216{,}34 \text{ MPa} \qquad \text{Ec. (E.3-2)} $$

Se determina b_e para el ala y el alma con la Ecuación (E.7-17)\*

ala no esbelta ⇒ b_e = b = 28 cm

$$ b_{e} = \dfrac{855 \times 1{,}27}{\sqrt{216{,}34}} \times \left[1 - \dfrac{150}{(47{,}2) \times \sqrt{216{,}34}}\right] = 57{,}87 \text{ cm} < b = 60 \text{ cm} \;\Rightarrow\; b_{e} = 57{,}87 \text{ cm} $$

A_{eff} = A_g - Σ ( b - b_e).t = 209,52 – 2 (60-57,87)x1,27 = 204,1 cm^2

Q = Q_a = A_{eff} / A_g = 204,1/209,52 = 0,974

$$ \lambda_{c}\sqrt{Q} = 0{,}445\sqrt{0{,}974} = 0{,}439 < 1{,}5 $$

$$ F_{cr} = Q \cdot (0{,}658^{Q \cdot \lambda_{c}^{2}} \cdot F_{y}) = 0{,}974 \times (0{,}658^{0{,}974 \times 0{,}445^{2}} \times 235) = 211{,}2 \text{ MPa} \qquad \text{Ec. (E.7-2)} $$

Resistencia Nominal a Compresión.(Sección E.7)

P_n = F_{cr}. A_g. (10)^{-1} = 211,2x209,52x0,1 = 4424 kN Ec. (E.7-1)

**P_n = 4424 kN**

Resistencia de Diseño a Compresión

P_d =φ_c.P_n =0,85x4424 = 3760,5 kN > P_u = 1000 kN

**V - VERIFICACIÓN DE LA ECUACIÓN DE INTERACCIÓN**

Se toman los momentos requeridos mayores en toda la longitud de la barra:

M_{ux} = M_{u1x} = 300 kN m  
M_{uy} = M_{uy2} = 120 kN m

Se aplica Capítulo H- Sección H.1.1

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} = \dfrac{1000}{0{,}85 \times 4437 \text{ [sic]}} = 0{,}265 > 0{,}2 $$

*Nota de transcripción:* la resistencia nominal calculada es $P_n$ = 4424 kN.

Se aplica la Ecuación H.1-1a

$$ \dfrac{P_{u}}{\phi \cdot P_{n}} + \dfrac{8}{9} \cdot \left[\dfrac{M_{ux}}{\phi_{b} \cdot M_{nx}} + \dfrac{M_{uy}}{\phi_{b} \cdot M_{ny}}\right] \le 1 \qquad \text{(H.1-1a)} $$

$$ \dfrac{1000}{0{,}85 \times 4424} + \dfrac{8}{9} \times \left[\dfrac{300}{0{,}9 \times 946{,}3} + \dfrac{120}{0{,}9 \times 444{,}6}\right] = 0{,}266 + \dfrac{8}{9}(0{,}353 + 0{,}30) = 0{,}846 < 1 $$

⇒ VERIFICA
