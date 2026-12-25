# Ejemplo 10. Columna sometida a compresión centrada

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 53–58.*

**EJEMPLO N°10**

Columna sometida a compresión centrada  
Aplicación Capítulos B, E y Anexo 1

**Enunciado**

Dimensionar una columna con una Carga axil requerida P_u = 200 kN con las siguientes alternativas de sección:  
(a). Perfil doble te IPE  
(b). Tubo sin costura de sección circular  
(c). Sección armada cuadrada con elementos esbeltos.

El acero tiene F_y=235 MPa y F_u=370 MPa.

La columna es biarticulada en ambos sentidos: k_y = k_x = 1, y L_{px}= L_{py} = 650 cm.

Alternativa (a). Perfil Doble te IPE ( según IRAM-IAS U 500-215-5)

Se prefija λ = 120. Por lo tanto el radio de giro mínimo debe ser:

$$ r_{mín} = \dfrac{k \cdot L}{\lambda} = \dfrac{1 \times 650}{120} = 5{,}42 \text{ cm} $$

$$ \lambda_{c} = \dfrac{1}{\pi}\dfrac{kL}{r}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.3-4)} $$

$$ \lambda_{c} = \dfrac{1}{\pi} \times 120 \times \sqrt{\dfrac{235}{200.000}} = 1{,}31 < 1{,}5 $$

Se supone Q=1 (sección no esbelta). Corresponde aplicar la Sección E.3.  
Como λ_c < 1,5 la tensión crítica se determina de la siguiente manera:

$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \qquad \text{Ec. (E.3-2)} $$

$$ F_{cr} = \left(0{,}658^{1{,}31^{2}}\right) \times 235 = 114{,}6 \text{ MPa} $$

De acuerdo a Secciones E.1 y E.3 la Resistencia de Diseño a compresión para pandeo flexional de miembros sin elementos esbeltos (sección no esbelta) resulta P_d = φ_c .P_n, dónde:  
φ_c=0.85  
P_n =F_{cr}. A_g. (10^{-1}) Ec. (E.3-1)  
Entonces debe ser

P_d = φ_c .P_n = 0,85 x 114,6 x A_g x 0,1 = P_u = 200 kN y

$$ A_{g} = \dfrac{200}{0{,}85 \times 114{,}6 \times 0{,}1} = 20{,}53\text{ cm}^{2} $$

No existe un perfil IPE con radio de giro similar al mínimo con área tan pequeña. Entones se aumenta la esbeltez de diseño.

Para λ = 200 (máxima esbeltez según Sección E.2).

$$ r_{mín} = \dfrac{k \cdot L}{\lambda} = \dfrac{650}{200} = 3{,}25\text{ cm} $$

Se elige entones un perfil IPE 300 con A_g = 53,8 cm^2 (Area del perfil) y r_{min} = 3,35 (radio de giro alrededor del eje debil y-y).

La esbeltez resulta:

$$ \lambda = \dfrac{k_{x} \cdot L}{r_{min}} = \dfrac{1 \times 650}{3{,}35} = 194 < 200 \qquad \text{VERIFICA Sección E.2.} $$

$$ \lambda_{c} = \dfrac{1}{\pi} \times 194 \times \sqrt{\dfrac{235}{200000}} = 2{,}117 > 1{,}5 $$

Se supone Q=1 (Sección no esbelta). Corresponde aplicar la Sección E.3.

Como λ_c > 1,5 la tensión crítica se determina de la siguiente manera:

$$ F_{cr} = \left(\dfrac{0{,}877}{\lambda_{c}^{2}}\right) \cdot F_{y} \qquad \text{Ec. (E.3-3)} $$

$$ F_{cr} = \left(\dfrac{0{,}877}{2{,}117^{2}}\right) \times 235 = 46{,}0 \text{ MPa} $$

R_d = φ_c .P_n = 0,85 x 46,0 x53,8 x 0,1 = 210,3 kN > P_u = 200 kN VERIFICA

- Se verifica que Q=1, con las relaciones ancho-espesor de alas y alma. (Tabla B.4-1a (\*))

$$ \text{Esbeltez de ala: para el Caso 1} \qquad \lambda_{f} = \dfrac{b}{t} = \dfrac{b_{f}}{2 \cdot t_{f}} = \dfrac{150}{2 \times 10{,}7} = 7{,}01 $$

$$ \lambda_{r} = \dfrac{250}{\sqrt{F_{y}}} = \dfrac{250}{\sqrt{235}} = 16{,}31 > 7{,}01 \quad \text{Luego al ser } \lambda_{f} < \lambda_{r} \text{, el ala no es esbelta} \tag{Ej. 10-1} $$

$$ \text{Esbeltez del alma: Para el Caso 5} \qquad \lambda_{w} = \dfrac{h_{w}}{t_{w}} = \dfrac{(300 - 2 \times (10{,}7 + 15))}{7{,}1} = 35{,}02 $$

$$ \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}38 > 35{,}02 \quad \text{Luego al ser } \lambda_{w} < \lambda_{r} \text{, el alma no es esbelta} \tag{Ej. 10-2} $$

Por (Ej. 10-1) y (Ej. 10-2) la sección ES NO ESBELTA, y por lo tanto, el coeficiente Q=1.

**Se adopta IPE 300**  
**Peso/metro: 42,2 kg.**

**Alternativa b). Tubo sin costura de sección circular**

Se adopta tubo φ168,3x4 mm con A_g = 20,65 cm^2 (área) y r_{min} = 5,81 cm (radio de giro).

La esbeltez resulta:

$$ \lambda = \dfrac{k_{x} \cdot L}{r_{min}} = \dfrac{1 \times 650}{5{,}81} = 111{,}9 < 200 \qquad \text{VERIFICA Sección E.2} $$

$$ \lambda_{c} = \dfrac{1}{\pi}\dfrac{kL}{r}\sqrt{\dfrac{F_{y}}{E}} \qquad \text{Ec. (E.3-4)} $$

$$ \lambda_{c} = \dfrac{1}{\pi} \times 111{,}9 \times \sqrt{\dfrac{235}{200.000}} = 1{,}22 < 1{,}5 $$

Se supone Q=1 (Sección no esbelta). Corresponde aplicar la Sección E.3.

Como λ_c < 1,5 la tensión crítica se determina de la siguiente manera:

$$ F_{cr} = \left(0{,}658^{\lambda_{c}^{2}}\right) \cdot F_{y} \qquad \text{Ec. (E.3-2)} $$

$$ F_{cr} = \left(0{,}658^{1{,}22^{2}}\right) \times 235 = 126{,}04 \text{ MPa} $$

P_d = φ_c .P_n = 0,85 x 126,04 x 20,65 x 0,1 = 221,2, kN > P_u = 200 kN VERIFICA

Se verifica que Q=1, calculando la relación diámetro-espesor del tubo. (Tabla B.4-1a (\*))

Esbeltez de pared del tubo: Para el Caso 10 λ_t = (D/t) = 168,3/4 = 42,08

λ_r = 0,11 (E/F_y) = 0,11x(200.000/235) = 93,61 > 42,08

Por lo tanto al ser λ_t < λ_r la sección del tubos ES NO ESBELTA. Luego Q=1.

Se adopta tubo sin costura de sección circular φ168,3x4 mm

**Peso/metro: 16,2 kg.**

**Alternativa c). Sección cajón armada soldada.**

Se adopta.

![](figuras/fig-p056-1.jpg)

*Descripción de la figura:* sección cajón cuadrada armada con cuatro chapas de 2,5 mm de espesor soldadas en las esquinas, de 180 mm × 180 mm. Dimensiones en mm.

**Figura Ej.10-1**

Se determinan las propiedades mecánicas.

$$ A_{g} = [18 \times 2 + (18 - 0{,}25 \times 2) \times 2] \times 0{,}25 = 17{,}75 \text{ cm}^{2} \qquad I = \dfrac{(18^{4} - 17{,}5^{4})}{12} = 932{,}24 \text{ cm}^{4} $$

$$ r_{x} = r_{y} = r = \sqrt{\dfrac{932{,}24}{17{,}75}} = 7{,}247\text{ cm} $$

$$ \text{La esbeltez global resulta:} \qquad \dfrac{k \cdot L}{r} = \dfrac{1 \times 650}{7{,}247} = 89{,}70 < 200 \qquad \text{VERIFICA Sección E.2} $$

Se verifica la esbeltez local. De acuerdo al caso 8 de la Tabla B.4-1(a)

$$ \lambda_{r} = \dfrac{665}{\sqrt{F_{y}}} = \dfrac{665}{\sqrt{235}} = 43{,}4 $$

$$ \lambda_{f} = \lambda_{w} = \dfrac{18}{0{,}25} = 72 > 43{,}4 = \lambda_{r} \quad \text{por lo tanto la sección ES ESBELTA} $$

De acuerdo a Sección E.7.2 (Elementos comprimidos rigidizados) se determinará el ancho

$$ \text{efectivo cuando } \dfrac{b}{t} \ge \dfrac{665}{\sqrt{f}} \text{ por:} $$

$$ b_{e} = 855 \cdot t \cdot \sqrt{\dfrac{1}{f}} \cdot \left[1 - \dfrac{150}{\left(\dfrac{b}{t}\right)} \cdot \sqrt{\dfrac{1}{f}}\right] \le b \qquad \text{Ec. (E.7-17)*} $$

siendo  
f = F_{cr} con F_{cr} determinada según la Sección E.7 con Q = 1,0  
b = ancho real de un elemento comprimido  
t = espesor del elemento

$$ \text{De Sección E.7 } \lambda_{e} = \sqrt{\dfrac{F_{y}}{F_{e}}} \qquad \text{siendo } F_{e} = \dfrac{\pi^{2}E}{(kL/r)^{2}} \qquad \text{Ec. (E.3-4a)} $$

Con Q = 1,0

$$ F_{e} = \dfrac{\pi^{2} \times 200000}{(89{,}70)^{2}} = 245{,}3\text{ MPa} \qquad \lambda_{e} = \sqrt{\dfrac{235}{245{,}3}} = 0{,}979 < 1{,}5 = 1{,}5 \cdot Q = 1{,}5 \times 1 $$

$$ F_{cr} = \left(0{,}658^{Q\lambda_{e}^{2}}\right) \cdot F_{y} = \left(0{,}658^{1 \times 0{,}979^{2}}\right) \times 235 = 157{,}34 \text{ MPa} \qquad \text{Ec. (E.7-2)} $$

Luego f = 157,34 MPa para usar en Ecuación (E.7-17)\*

$$ b_{e} = 855 \times 0{,}25 \times \sqrt{\dfrac{1}{157{,}34}} \times \left[1 - \dfrac{150}{(72)} \times \sqrt{\dfrac{1}{157{,}34}}\right] = 14{,}21 \text{ cm } < 18 \text{ cm} = b $$

El área efectiva es:

A_{ef} = A_g - ∑ (b – b_e). t = 17,75 – [2.x(18 -14,21)-2x(17,75-14,21)] x 0,25 = 14,085 cm^2.

*Nota de transcripción:* el resultado corresponde a sumar los dos términos del corchete, no a restarlos.


y el factor de reducción Q

$$ Q = Q_{a} = \dfrac{A_{ef}}{A_{g}} = \dfrac{14{,}085}{17{,}75} = 0{,}794 $$

Se determina la Resistencia de Diseño de acuerdo a las Secciones E.1 y E.7

P_d = φ_c .P_n con φ_c=0.85

P_n =F_{cr}. A_g. (10^{-1}) Ec. (E.7-1)

λ_e = 0,979

$$ \lambda_{e} \cdot \sqrt{Q} = 0{,}979 \times \sqrt{0{,}794} = 0{,}872 < 1{,}5 $$

$$ F_{cr} = Q\left(0{,}658^{Q\lambda_{e}^{2}}\right) \cdot F_{y} = 0{,}794\left(0{,}658^{0{,}794 \times 0{,}979^{2}}\right) \times 235 = 135{,}70 \text{ MPa} \qquad \text{Ec. (E.7-2)} $$

P_d = 0,85x135,70x17,75x0,1= 204,7 kN > P_u = 200kN VERIFICA

**Se adopta Sección armada 180x180x2,5**  
**Peso / metro: 14,2 kg.**

58
