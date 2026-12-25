# Anexo a los Comentarios del Capítulo 9. Fundaciones

*Parte de los Comentarios al INPRES-CIRSOC 103 Parte I-2018 (julio 2018): texto orientativo, NO vinculante. Páginas del PDF de Comentarios: 68–71.*

## A 9.0. Simbología

A_g área bruta de la sección transversal.

B ancho de la zapata / ancho del área efectiva de la fundación.

D_f profundidad de fundación respecto de la superficie libre dentro de la zona de falla.

F_{cs}, F_{qs}, F_{γs} factores de forma.

F_{cd}, F_{qd}, F_{γd} factores de profundidad.

F_{ci}, F_{qi}, F_{γi} factores por inclinación de la carga.

L largo de la zapata / largo del área efectiva de la fundación.

N_c, N_q, N_γ factores de capacidad de carga adimensionales que están en función del ángulo de fricción del suelo.

c cohesión del suelo.

f_y tensión de fluencia especificada de la armadura longitudinal en MPa.

k_{pγ} coeficiente de empuje pasivo.

q esfuerzo efectivo al nivel de desplante de la fundación (γ D_f).

φ ángulo de fricción interna del suelo.

γ peso específico del suelo.

β inclinación de la carga respecto a la vertical.

## A 9.1. Determinación de la capacidad de carga de fundaciones

La capacidad última de las fundaciones podrá evaluarse a partir de los parámetros geotécnicos del suelo. Las expresiones de la capacidad de carga última corresponden a distintas teorías de origen. Se recomiendan las siguientes según el tipo de fundación y solicitación:

a) para fundaciones superficiales: fórmula de capacidad de carga de Terzaghi, Hipótesis de Meyerhof para ancho efectivo de carga excéntrica.

b) para fundaciones profundas: análisis de Bishop para pilotes en arcillas, soluciones de Broms para cargas horizontales últimas.

Fórmula de Terzaghi:

$$ q_u = c \cdot N_c + q \cdot N_q + 1/2\,\gamma \cdot B \cdot N_\gamma \qquad \text{(zapata corrida)} \tag{C 9.1} $$

$$ N_c = \operatorname{cotg}\phi \cdot (N_q - 1) \tag{C 9.2} $$

$$ N_q = e^{2 \cdot (3\pi/4 - \phi/2) \cdot \tan\phi} / [2 \cdot \cos^2(45° + \phi/2)] \tag{C 9.3} $$

$$ N_\gamma = 1/2\,[(K_{p\gamma}/\cos^2\phi) - 1] \cdot \tan\phi \tag{C 9.4} $$

Ecuación general de capacidad de carga (Meyerhof):

$$ q_u = c \cdot N_c \cdot F_{cs} \cdot F_{cd} \cdot F_{ci} + q \cdot N_q \cdot F_{qs} \cdot F_{qd} \cdot F_{qi} + 1/2\,\gamma \cdot B \cdot N_\gamma \cdot F_{\gamma s} \cdot F_{\gamma d} \cdot F_{\gamma i} \tag{C 9.5} $$

$$ N_c = \operatorname{cotg}\phi \cdot (N_q - 1) \tag{C 9.6} $$

$$ N_q = \tan^2(45° + \phi/2) \cdot e^{\pi \cdot \tan\phi} \tag{C 9.7} $$

$$ N_\gamma = 2 \cdot (N_q + 1) \cdot \tan\phi \tag{C 9.8} $$

Factores de forma (para L>B):

$$ F_{cs} = 1 + (B/L) \cdot (N_q/N_c) \tag{C 9.9} $$

$$ F_{qs} = 1 + (B/L) \cdot \tan\phi \tag{C 9.10} $$

$$ F_{\gamma s} = 1 - 0{,}4 \cdot (B/L) \tag{C 9.11} $$

Factores de profundidad (para D_f/B≤1):

$$ F_{cd} = 1 + 0{,}4 \cdot (D_f/B) \tag{C 9.12} $$

$$ F_{qd} = 1 + 2 \cdot \tan\phi \cdot (1 - \operatorname{sen}\phi)^2 \cdot (D_f/B) \tag{C 9.13} $$

$$ F_{\gamma d} = 1 \tag{C 9.14} $$

Factores de inclinación:

$$ F_{ci} = F_{qi} = (1 - \beta°/90°)^2 \tag{C 9.15} $$

$$ F_{\gamma i} = (1 - \beta/\phi)^2 \tag{C 9.16} $$

Cuando se presente una solicitación por M en una dirección, se deberán utilizar los valores de B y L correspondientes al área efectiva (B−2e) ó (L−2e) siendo e la excentricidad generada por las solicitaciones, la menor de las dos dimensiones es el ancho efectivo. Para factores de forma reemplazar B y L por el valor del área efectiva. No afectar los factores de profundidad por las áreas efectivas.

Para la capacidad de otras estructuras de fundación será necesaria la opinión fundada del especialista en geotecnia.

## A 9.2. Mínimos constructivos para pilotes o cilindros de hormigón armado

a) La cuantía mínima de la armadura longitudinal será:

(a.1) No menor que 2,40/f_y para pilotes con un área bruta de la sección A_g igual o menor a 0,50x10^6mm^2.

(a.2) No menor que 1,20/f_y para pilotes con un área bruta de la sección A_g igual o mayor que 2,00x10^6mm^2.

(a.3) No menor que: 2400/f_y·(2Ag)^{1/2} para pilotes con un área bruta de la sección A_g comprendida entre 0,50x10^6mm^2 y 2,00x10^6mm^2.

b) La armadura transversal, deberá cumplir con lo siguiente:

(b.1) En las zonas de formación potencial de rótula plástica, según lo especificado para columnas en 2.3.9.1. de la parte II de este Reglamento.

(b.2) En las zonas adyacentes a la zona de formación potencial de rótula plástica en una distancia igual a la mayor entre 3 veces el diámetro del pilote (d), 3 veces la altura total de la sección o la longitud de la zona de formación potencial de rótula plástica, según lo especificado para columnas en 2.3.9.2. de la parte II de este Reglamento.

(b.3) En el resto del pilote la separación entre ejes de estribos no deberá ser mayor que el diámetro del pilote (d).

## A 9.3. Tipos de arriostramientos

En construcciones de mampostería rigen las disposiciones de la parte III de este Reglamento.

a) Riostras de dimensiones y armadura mínimas dadas por la Tabla A-C 9.1. para el caso de hormigón armado.

Las armaduras dadas en la Tabla A-C 9.1. corresponden a aceros con f_y≥420MPa. Para aceros de otros tipos se colocará la sección mecánicamente equivalente con los diámetros mínimos indicados.

b) Losas de espesor mínimo 10cm y con la misma capacidad local que se requiere a las riostras.

c) En construcciones de hasta 2 pisos de los grupos A, B o C se acepta un contrapiso de 10cm de hormigón simple construido en el mismo plano que las riostras para suministrar rigidez transversal a la dirección de las riostras.

d) Se admiten otros tipos de arriostramientos, que deberán ser dimensionados para los esfuerzos indicados en 9.2.4.1. y de acuerdo con las exigencias de las partes II, III y IV de este Reglamento.

**Tabla C 9.1. Dimensiones y armadura mínima de arriostramientos.**

| Zona sísmica | Tipo de suelo | Dimensiones | Armadura longitudinal | Estribos |
|---|---|---|---|---|
| 1 y 2 | 1 y 2 | 20cm x 20cm | 4 φ 8 | φ 4,2 c/20cm |
| 1 y 2 | 3 y 4 | 20cm x 20cm | 4 φ 10 | φ 6 c/20cm |
| 3 y 4 | 1 y 2 | 20cm x 20cm | 4 φ 12 | φ 6 c/15cm |
| 3 y 4 | 3 y 4 | 20cm x 20cm | 4 φ 12 | φ 6 c/15cm |

*Nota de transcripción: el texto la cita como «Tabla A-C 9.1.». Los «tipos de suelo 1 a 4» no están definidos en este Reglamento, que clasifica los sitios en tipos espectrales 1 a 3 (Tabla 2.2).*
