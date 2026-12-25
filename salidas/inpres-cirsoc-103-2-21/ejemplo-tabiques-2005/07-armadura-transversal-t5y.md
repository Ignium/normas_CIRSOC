# 1.8. Determinación de la armadura transversal (Tabique T5Y)

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «P.I.» es la Parte I-1991 y «R.P.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Tabiques en Voladizo de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (mayo 2008), páginas 113–123.*

**[3.5.6., R.P.II.]**

Siguiendo la secuencia que se indica en el punto anterior, se procede a continuación a determinar la sección de armadura transversal a disponer en todos los niveles del tabique (T5Y)

#### 1.8.1. Control del pandeo de las barras longitudinales

**[3.5.6.2., R.P.II.]**

El tabique ha sido diseñado, en toda la altura, con dos capas de armadura longitudinal, cuya cuantía total en cada uno de los sectores que se han definido son:

- Nivel 1: ρ_l = 0,0086 > 2/f_y = 0,00476

- Nivel 5: ρ_l = 0,0095 > 2/f_y = 0,00476

- Nivel 7: ρ_l = 0,0086 > 2/f_y = 0,00476

- Nivel 8: ρ_l = 0,0086 > 2/f_y = 0,00476

Considerando que la cuantía de armadura longitudinal provista en los distintos niveles del tabique resulta ρ_l > 2/f_y se deberá proveer armadura transversal para prevenir el pandeo de las barras longitudinales en toda la altura del tabique.

El área de una rama de estribos viene dada por:

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{6 d_b} $$

$$ A_{te} = \dfrac{314\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{120\ mm}{6 \times 20\ mm} = 19{,}6\ mm^2 $$

**Estribos para controlar el pandeo de las barras longitudinales (base):** φ8 c/120 mm

**Armadura transversal a disponer en las distintas zonas del tabique**

**A – Zona de formación potencial de rótula plástica**

(i) En este caso, la altura de dicha zona es igual L_w = 8 m.

(ii) Se dispondrá la armadura transversal de la siguiente manera:

Como la separación entre las barras longitudinales es uniforme e igual a 188 mm; se colocarán estribos cerrados φ = 8 mm tomando cada una de las barras longitudinales (ver esquema de armado), en toda la longitud del tabique.  
La separación de estribos a lo largo de las barras longitudinales, será de 6 db = 120 mm.

**B – Fuera de la zona de formación potencial de rótula plástica**

A partir de los 8 metros de altura, la armadura transversal a disponer será:

(i) El diámetro del estribo en cada zona del tabique será igual a d_b / 4

Para d_b = 20 mm, d_{te} > 5 mm (ø 6 mm)

Para d_b = 16 mm, d_{te} > 4 mm (ø 6 mm)

Para d_b = 12 mm, d_{te} > 3 mm (ø 6 mm)

(ii) La separación entre estribos será s_h < 12d_b

Para d_b = 20 mm, s_{te} < 240 mm

Para d_b = 16 mm, s_{te} < 192 mm

Para d_b = 12 mm, s_{te} < 144 mm

Para d_b = 10 mm, s_{te} < 120 mm

Para barras (d_b = 20 mm) - Separación vertical: s_h = 200 mm

$$ A_{te} = \dfrac{314\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{200\ mm}{6 \times 20\ mm} = 32{,}7\ mm^2 $$

Estribos para controlar el pandeo de las barras φ20 longitudinales: φ8 c/200 mm

Para barras (d_b = 16 mm) - Separación vertical: s_h = 190 mm

$$ A_{te} = \dfrac{200\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{190\ mm}{6 \times 16\ mm} = 24{,}7\ mm^2 $$

Estribos para controlar el pandeo de las barras φ16 longitudinales: φ6 c/190 mm

Para barras (d_b = 12 mm) - Separación vertical: s_h = 140 mm

$$ A_{te} = \dfrac{113\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{140\ mm}{6 \times 12\ mm} = 13{,}7\ mm^2 $$

Estribos para controlar el pandeo de las barras φ12 longitudinales: φ6 c/140 mm

Para barras (d_b = 10 mm) - Separación vertical: s_h = 120 mm

$$ A_{te} = \dfrac{78{,}5\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{120\ mm}{6 \times 10\ mm} = 9{,}81\ mm^2 $$

Estribos para controlar el pandeo de las barras φ10 longitudinales: φ6 c/120 mm

#### 1.8.2. Confinamiento de la zona comprimida

**[3.5.6.3., R.P.II.]**

(i) Con cualquiera de los métodos de análisis utilizados, se puede definir la profundidad del eje neutro “c”, el cual debe ser comparado con el valor crítico dado por:

$$ c = 1{,}01\ m \qquad c_{crit} = \dfrac{0{.}30 \phi_w^o}{\mu}\, L_w; \quad c_{crit} = \dfrac{0{,}30 \times 1{,}55}{4} \times 8\ m = 0{,}93\ m $$

siendo:

$$ \phi_w^o = \dfrac{M_w^o}{M_E^w} = \dfrac{\lambda_o M_n^{w}}{M_E^w} $$

(ii) En este caso, como el eje neutro obtenido del análisis es mayor al crítico c > c_{crit}, la extensión horizontal de la zona a confinar deberá tener una longitud dada por:

c' = c − 0.70c_c ≥ 0.50c

c' = 1009,6 mm − 0,70 × 930 mm = 651mm > 0,50 × 1009,6 mm = 504,8 mm

*Nota de transcripción:* 651 mm es el producto 0,70 × 930 mm; la resta da 358,6 mm, menor que 0,50 c = 504,8 mm. El original sigue el cálculo con 651 mm.

(iii) Deberá disponerse armadura transversal para confinamiento en cada una de las dos direcciones ortogonales de la sección a confinar, tal que:

$$ A_{sh} = \left(\dfrac{\mu}{40} + 0{.}10\right) s_h h''\, \dfrac{A_g^*}{A_c^*}\, \dfrac{f_c'}{f_{yh}} \left(\dfrac{c}{L_W} - 0{.}07\right) $$

$$ A_{sh} = \left(\dfrac{4}{40} + 0{,}10\right) 120\ mm \times 651\ mm\, \dfrac{260400\ mm^2}{173910\ mm^2} \times \dfrac{25\ MPa}{420\ MPa} \left(\dfrac{1009{,}6\ mm}{8000\ mm} - 0{.}07\right) = 78{,}3\ mm^2 $$

(iv) La separación de estribos a lo largo de las barras longitudinales no deberá ser mayor que 6 veces el diámetro de la barra longitudinal 6d_b que restringe, ½ del espesor de la pared en la zona confinada o 150 mm.  
**Estribos para confinamiento de la zona comprimida en la base:** φ8 c/120 mm

#### 1.8.3. DISEÑO AL CORTE

**[3.6., R.P.II.]**

##### 1.8.3. a. Esfuerzo de corte de diseño

**[3.6.1., R.P.II.]**

El esfuerzo de corte de diseño en el nivel “i” para tabiques sismorresistentes en voladizo, se evaluará según la siguiente expresión:

$$ V_{ui} = \omega_v \phi_w^o V_{Ei} \leq \mu \dfrac{V_{Ei}}{\phi} $$

donde:

φ_w^{o} = 1,55, factor de sobrerresistencia flexional (ver pag. 86)

ω_v: Factor de amplificación dinámica, que deberá tomarse como:

(a) Cuando se utilicen análisis estáticos:

Para el edificio de 10 pisos (n = 10):

$$ \omega_v = 1{,}30 + \dfrac{10}{30} = 1{,}63 \leq 1{,}80 $$

(b) Cuando se utilizan análisis dinámicos:

Para todos los casos:

ω_v = 1

En la siguiente planilla se presentan los valores de corte máximo generado por las fuerzas laterales solamente, actuante sobre el tabique T5Y, obtenidos mediante el programa ETABS 8.1.3.

| Nivel | Tabique | Carga | Ubicación | V_Y [KN] |
|---|---|---|---|---|
| 10 | T5Y | FY | Capitel | 431,55 |
| 10 | T5Y | FY | Base | 431,55 |
| 9 | T5Y | FY | Capitel | 781,67 |
| 9 | T5Y | FY | Base | 781,67 |
| 8 | T5Y | FY | Capitel | 1104,57 |
| 8 | T5Y | FY | Base | 1104,57 |
| 7 | T5Y | FY | Capitel | 1416,04 |
| 7 | T5Y | FY | Base | 1416,04 |
| 6 | T5Y | FY | Capitel | 1704,3 |
| 6 | T5Y | FY | Base | 1704,3 |
| 8 | T5Y | FY | Capitel | 1949,34 |
| 8 | T5Y | FY | Base | 1949,34 |
| 4 | T5Y | FY | Capitel | 2147,78 |
| 4 | T5Y | FY | Base | 2147,78 |
| 3 | T5Y | FY | Capitel | 2312,74 |
| 3 | T5Y | FY | Base | 2312,74 |
| 2 | T5Y | FY | Capitel | 2439,42 |
| 2 | T5Y | FY | Base | 2439,42 |
| 1 | T5Y | FY | Capitel | 2512,7 |

*Nota de transcripción:* en el original la planilla repite el nivel «8» en las filas con 1949,34 KN, que corresponden al nivel 5 (véase la planilla de momentos del punto 1.4.2), y no incluye la base del nivel 1.

**Esfuerzo de corte máximo por piso generado por las fuerzas laterales solamente – TABIQUE (T5Y)**

A continuación se determinan los valores del corte de diseño y corte de comparación según lo establecido en el artículo 3.6.1.1. (INPRES-CIRSOC 103, Parte II).

| Piso | Corte de diseño V_{ui} [KN] | Corte de comparación μ V_{ei}/φ |
|---|---|---|
| 10 | 1125,48 | 1726,2 |
| 9 | 2038,60 | 3126,68 |
| 8 | 2880,72 | 4418,28 |
| 7 | 3693,03 | 5664,16 |
| 6 | 4444,81 | 6817,2 |
| 5 | 5083,88 | 7797,36 |
| 4 | 5601,41 | 8591,12 |
| 3 | 6031,63 | 9250,96 |
| 2 | 6362,01 | 9757,68 |
| 1 | 6553,12 | 10050,8 |

**Esfuerzo de corte de diseño y esfuerzo de corte de comparación para todos los niveles del TABIQUE (T5Y)**

##### 1.8.3. b. Resistencia al corte

**[3.6.2., R.P.II.]**

##### 1.8.3. b.1. Tensión nominal de corte

**[3.6.2.1., R.P.II.]**

La tensión nominal total de corte en el tabique se calcula como:

$$ v_n = \dfrac{V_n}{0{.}80 b_w L_w} = \dfrac{V_u}{\phi} \left(\dfrac{1}{0{.}80 b_w L_w}\right) $$

donde:

V_u = 2512,7KN − Corte último (ver tabla en página 117)

φ, deberá tomarse igual a 1

$$ v_n = \dfrac{2512700\ N}{1} \left(\dfrac{1}{0{,}80 \times 400\ mm \times 8000\ mm}\right) = 0{,}98\ MPa $$

(i) En la zona de formación potencial de rótula plástica, la tensión nominal de corte antes definida no supera el valor:

$$ v_n = \left(\dfrac{\phi_w^o}{\mu} + 0{,}15\right) \sqrt{f'_c} $$

$$ v_n = \left(\dfrac{1{,}55}{4} + 0{,}15\right) \sqrt{25} = 2{,}69\ MPa $$

(ii) En las secciones del tabique donde no se espere la formación de rótulas plásticas, se verifica que la tensión nominal de corte no supere el mayor de los siguientes valores.

- 0,20f'_c = 5,0 MPa

- $1{,}10 \sqrt{f'_c} = 5{,}5\ MPa$

- 9,0 MPa

**Nivel 4:**

$$ v_n = \dfrac{2147780\ N}{1} \left(\dfrac{1}{0{,}80 \times 300\ mm \times 8000\ mm}\right) = 1{,}12\ MPa $$

**Nivel 8:**

$$ v_n = \dfrac{1104570\ N}{1} \left(\dfrac{1}{0{,}80 \times 200\ mm \times 8000\ mm}\right) = 0{,}86\ MPa $$

Se observa que tanto en la zona de formación potencial de rótulas plásticas como en los niveles superiores (fuera de la zona de formación potencial de rótulas plásticas), se cumplen las prescripciones reglamentarias en cuanto al límite superior de la tensión nominal de corte.

##### 1.8.3. b.2. Contribución del hormigón a la resistencia al corte

**[3.6.2.4., R.P.II.]**

(i) En tabiques sismorresistentes sometidos a una carga de compresión P_u, la contribución del hormigón a la resistencia al corte v_c en la zona de formación potencial de rótula plástica, no deberá ser mayor que:

$$ v_c = 0{,}60 \sqrt{\dfrac{P_u}{A_g}} = 0{,}60 \sqrt{\dfrac{5226450\ N}{400\ mm \times 8000\ mm}} = 1{,}28\ MPa $$

*Nota de transcripción:* 1,28 MPa es el valor de la raíz sin multiplicar por 0,60; la fórmula da 0,77 MPa. El original usa 1,28 MPa en el cálculo de la armadura horizontal del punto 1.8.3. c. Con 0,77 MPa resultan 30,4 mm^2, también menos que el mínimo de 100 mm^2 que se adopta.

En este caso la carga axial P_u es de compresión

(ii) En las secciones del tabique donde no se espere la formación de rótula plástica, la contribución del hormigón a la resistencia al corte se tomará como el menor de los siguientes valores:

**Nivel 4:** P_u = 3490120N

$$ v_c = 0{,}27 \sqrt{f'_c} + \dfrac{P_u}{4 A_g} = 0{,}27 \times 5\ MPa + \dfrac{3490120\ N}{4 \times 300\ mm \times 8000\ mm} = 1{,}71\ MPa $$

$$ v_c = 0{,}05 \sqrt{f'_c} + \dfrac{L_w \left(0{,}10 \sqrt{f'_c} + 0{,}20 \dfrac{P_u}{A_g}\right)}{\dfrac{M_u}{V_u} - \dfrac{L_w}{2}} $$

donde:

P_u en este caso, se toma positivo por ser de compresión;

$$ v_c = 0{,}05 \times 5\ MPa + \dfrac{8000\ mm \left(0{,}10 \times 5\ MPa + 0{,}20 \dfrac{3490120\ N}{300\ mm \times 8000\ mm}\right)}{\dfrac{2263000000\ Nmm}{2268980\ N} - \dfrac{8000\ mm}{2}} = \text{No es aplicable} $$

*Nota de transcripción:* al momento del original le falta un cero: según las solicitaciones del nivel 4, M_u = 22630,0 KNm = 22630000000 Nmm. Con ese valor la ecuación es aplicable y da v_c = 1,31 MPa, menor que los 1,71 MPa que adopta el original.

**Nivel 8:** P_u = 1466570N

$$ v_c = 0{,}27 \sqrt{f'_c} + \dfrac{P_u}{4 A_g} = 0{,}27 \times 5\ MPa + \dfrac{1466570\ N}{4 \times 200\ mm \times 8000\ mm} = 1{,}58\ MPa $$

$$ v_c = 0{,}05 \sqrt{f'_c} + \dfrac{L_w \left(0{,}10 \sqrt{f'_c} + 0{,}20 \dfrac{P_u}{A_g}\right)}{\dfrac{M_u}{V_u} - \dfrac{L_w}{2}} $$

donde:

P_u en este caso, se toma positivo por ser de compresión;

$$ v_c = 0{,}05 \times 5\ MPa + \dfrac{8000\ mm \left(0{,}10 \times 5\ MPa + 0{,}20 \dfrac{1466570\ N}{200\ mm \times 8000\ mm}\right)}{\dfrac{592500000\ Nmm}{1235120\ N} - \dfrac{8000\ mm}{2}} = \text{No es aplicable} $$

*Nota de transcripción:* al momento del original le falta un cero: según las solicitaciones del nivel 8, M_u = 5925,0 KNm = 5925000000 Nmm. Con ese valor el denominador es positivo (797 mm) y la ecuación da 7,11 MPa, por lo que v_c = 1,58 MPa sigue siendo el menor de los dos valores.

(iii) En las secciones ubicadas entre la base del tabique y la menor distancia entre:

L_w / 2 = 3500mm [sic: 4000 mm, con L_w = 8 m]

h_w / 2 = 16250mm

La contribución del hormigón será la calculada a la distancia L_w / 2 (zona de formación potencial de rótula plástica)

##### 1.8.3. c. Diseño de la armadura de corte

**[3.6.2.5., R.P.II.]**

**(a) Armadura horizontal**

La sección de armadura horizontal de corte se calculará en cada una de las zonas previamente definidas en el tabique, como:

$$ A_{vh} = \dfrac{(v_n - v_c) b_w s_h}{f_y} \geq \dfrac{0{,}70 b_w s_h}{f_y} $$

(i) En la zona de formación potencial de rótula plástica:

$$ A_{vh} = \dfrac{(0{,}98\ MPa - 1{,}28\ MPa) \times 400\ mm \times 150\ mm}{420\ MPa} = 42{,}9\ mm^2 $$

*Nota de transcripción:* el resultado es −42,9 mm^2; el original omite el signo.

$$ A_{vh} = 42{,}9\ mm^2 < \dfrac{0{,}70 \times 400\ mm \times 150\ mm}{420\ MPa} = 100\ mm^2 $$

**Estribos para absorber el corte en la base:** 2φ8 c/150 mm

(ii) En las secciones del tabique donde no se espere la formación de rótulas plásticas, se verificó que la tensión nominal de corte no superara el menor de los siguientes valores.

- 0,20f'_c = 5,0MPa

- $1{,}10 \sqrt{f'_c} = 5{,}5\ MPa$

- 9,0 MPa

La separación de la armadura horizontal de corte s_h será la menor de:

- $\dfrac{L_w}{5} = \dfrac{8000\ mm}{5} = 1600\ mm$

- 3b_w = 3 × 400 mm = 1200 mm
- 450 mm

**Nivel 4:**

$$ A_{vh} = \dfrac{(1{,}12\ MPa - 1{,}71\ MPa) \times 300\ mm \times 200\ mm}{420\ MPa} = -84{,}3\ mm^2 $$

$$ A_{vh} = -84{,}3\ mm^2 < \dfrac{0{,}70 \times 300\ mm \times 200\ mm}{420\ MPa} = 100\ mm^2 $$

**Estribos para absorber el corte:** 2φ8 c/200 mm

**Nivel 8:**

$$ A_{vh} = \dfrac{(0{,}86\ MPa - 1{,}58\ MPa) \times 200\ mm \times 150\ mm}{420\ MPa} = -51{,}4\ mm^2 $$

$$ A_{vh} = -51{,}4\ mm^2 < \dfrac{0{,}70 \times 200\ mm \times 150\ mm}{420\ MPa} = 50\ mm^2 $$

**Estribos para absorber el corte:** 2φ6 c/150 mm

La armadura horizontal estará anclada en los extremos del tabique sismorresistente o en los elementos de borde por medio de ganchos.

**(b) Armadura vertical**

Se dispondrá una armadura vertical de corte no menor que:

(i) En la zona de potencial formación de rótulas plásticas (Z. P. R. P) resulta:

$$ A_{vv} = \dfrac{0{,}70 b_w s_v}{f_y} = \dfrac{0{,}70 \times 400\ mm \times 250\ mm}{420\ MPa} = 167\ mm^2 $$

**Armadura vertical de corte:** φ16 c/239 mm  
(Esta armadura queda cubierta por la de flexión, ver página 91)

(ii) Fuera de la zona de potencial formación de rótulas plásticas resulta:

**Nivel 4:**

$$ A_{vv} = \dfrac{0{,}70 b_w s_v}{f_y} = \dfrac{0{,}70 \times 300\ mm \times 250\ mm}{420\ MPa} = 83{,}3\ mm^2 $$

*Nota de transcripción:* la cuenta da 125 mm^2; 83,3 mm^2 corresponde a un espesor de 200 mm, no de 300 mm.

**Armadura vertical para absorver [sic] corte:** φ12 c/239 mm  
(Esta armadura queda cubierta por la de flexión, ver página 91)

**Nivel 8:**

$$ A_{vv} = \dfrac{0{,}70 b_w s_v}{f_y} = \dfrac{0{,}70 \times 200\ mm \times 240\ mm}{420\ MPa} = 80\ mm^2 $$

**Armadura vertical para absorver [sic] corte:** φ8 c/239 mm  
(Esta armadura queda cubierta por la de flexión, ver página 91)

La separación de la armadura vertical de corte s_v no será mayor que ninguno de los siguientes valores:

- $\dfrac{L_w}{3} = \dfrac{8000\ mm}{3} = 2666{,}7\ mm$

- 3b_w = 3 × 400 mm = 1200 mm
- 450 mm

![](figuras/fig-p123-2.jpg)

*Descripción de la figura:* cuatro secciones horizontales del extremo del tabique T5Y, con tres tipos de armadura transversal en la leyenda: armadura transversal (estribos) para controlar el pandeo de las barras longitudinales, armadura horizontal de corte (A_{vh}) y estribos para confinamiento de la zona comprimida.

| Desde nivel | Hasta nivel | Espesor | Armadura longitudinal A_{sl} | Separación de barras | Estribos (pandeo) | A_{vh} (corte) | En zona de empalmes se colocará |
|---|---|---|---|---|---|---|---|
| +27,1 m | +32,5 m | 0,20 m | 44 φ12 + 42 φ10 | 188 mm | φ6 c/120 mm | 2 φ6 c/150 mm | – |
| +21,65 m | +27,1 m | 0,30 m | 44 φ12 + 42 φ16 | 188 mm | φ6 c/140 mm | 2 φ6 c/150 mm | 1 φ8 c/120 mm |
| +8,0 m | +21,65 m | 0,40 m | 46 φ20 + 42 φ16; 88 φ20 | 188 mm | φ8 c/200 mm | 2 φ8 c/200 mm | 1 φ8 c/120 mm |
| +0,0 | +8,0 m | 0,40 m | 88 φ20 | 188 mm | φ8 c/120 mm | 2 φ8 c/150 mm | – |

La zona comprimida de la sección de base se acota en 651 mm.

**Fig. 29: ESQUEMA DE VARIACIÓN DE ARMADURA TRANSVERSAL EN ALTURA TABIQUE (T5Y)**
