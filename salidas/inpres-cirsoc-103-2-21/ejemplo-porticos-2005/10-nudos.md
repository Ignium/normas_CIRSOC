# 1.6. Diseño de nudos viga-columna

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas 227–234.*

**[2.4., R.II.]**

#### 1.6.1. Ancho efectivo del nudo

**[2.4.1., R.II.]**

Teniendo en cuenta que los anchos b_w de las vigas de los niveles 1; 5 y 10, son menores que los correspondientes anchos b_c o h_c de la línea de columna 3, los anchos efectivos de los nudos de estos niveles resultan:

$$ b_j = b_c \quad\text{ó}\quad b_j = b_w + 0{,}50 h_c $$

**Nudo nivel 1**

$$ b_w = 400\ mm $$

$$ b_c = 750\ mm $$

$$ h_c = 750\ mm $$

$$ \text{(a)}\quad b_j^{(\text{nivel 1})} = b_c $$

$$ b_j^{(\text{nivel 1})} = 750\ mm $$

$$ \text{(b)}\quad b_j^{(\text{nivel 1})} = 400\ mm + 0{,}50 \times 750\ mm $$

$$ b_j^{(\text{nivel 1})} = 775\ mm $$

Por lo tanto, el ancho efectivo del nudo resulta ser $b_j^{(\text{nivel 1})} = 750$ mm.

**Nudo nivel 5**

$$ b_w = 350\ mm $$

$$ b_c = 700\ mm $$

$$ h_c = 700\ mm $$

$$ \text{(a)}\quad b_j^{(\text{nivel 5})} = b_c $$

$$ b_j^{(\text{nivel 5})} = 700\ mm $$

$$ \text{(b)}\quad b_j^{(\text{nivel 5})} = 350\ mm + 0{,}50 \times 700\ mm $$

$$ b_j^{(\text{nivel 5})} = 700\ mm $$

Por lo tanto, el ancho efectivo del nudo resulta ser $b_j^{(\text{nivel 5})} = 700$ mm.

**Nudo nivel 10**

$$ b_w = 300\ mm $$

$$ b_c = 550\ mm $$

$$ h_c = 550\ mm $$

$$ \text{(a)}\quad b_j^{(\text{nivel 10})} = b_c $$

$$ b_j^{(\text{nivel 10})} = 550\ mm $$

$$ \text{(b)}\quad b_j^{(\text{nivel 10})} = 300\ mm + 0{,}50 \times 550\ mm $$

$$ b_j^{(\text{nivel 10})} = 575\ mm $$

Por lo que el ancho efectivo del nudo resulta ser $b_j^{(\text{nivel 10})} = 550$ mm.

#### 1.6.2. Limitación de la tensión nominal horizontal de corte

**[2.4.2., R.II.]**

Se especifica un límite superior de la tensión horizontal nominal de corte a través de un área efectiva, para salvaguardar al hormigón del núcleo de tensiones excesivas de compresión diagonal.

La tensión nominal horizontal de corte está dada por:

$$ v_{jh} = \dfrac{V_{jh}}{b_j h_c} $$

La tensión v_{jh} cuando se emplea hormigones con f'_c ≤ 30MPa, que es el caso que nos ocupa (f'_c = 25MPa), debe cumplir la siguiente condición:  
v_{jh} < 0,16 f'_c.

El esfuerzo de corte horizontal V_{jh} en el nudo, se calcula considerando la capacidad flexional de la sección extrema de la viga que concurre al nudo, excepto en los casos en que se permite que se rotule la sección extrema de la columna, que no es nuestro caso. Se debe tomar φ = 1.

Para el caso de nudos externos con rótulas plásticas en las secciones extremas de vigas, V_{jh} se calcula como:

$$ V_{jh} = \lambda_o f_y A_s - V_u $$

La verificación de la tensión nominal horizontal de corte v_{jh} de los nudos vigas-columnas de los niveles 1; 5 y 10 de los pórticos Y4 y X1 se resume en las Planillas N1 y N2.

#### 1.6.3. Anclaje

**[2.4.3., R.II.]**

El diámetro de las barras longitudinales de vigas pasante a través de nudo interiores deberá ser como máximo igual a h_c/25.

Teniendo en cuenta que los diámetros máximos de las armaduras longitudinales flexionales empleados en las vigas de los pórticos Y4 y X1 en los diferentes niveles resultaron:

$$ \text{Nivel 1: } d_{b\,máx} = 20\ mm $$

$$ h_c = 750\ mm \Rightarrow \dfrac{h_c}{25} = 30\ mm $$

$$ \text{Nivel 5: } d_{b\,máx} = 20\ mm $$

$$ h_c = 700\ mm \Rightarrow \dfrac{h_c}{25} = 28\ mm $$

$$ \text{Nivel 10: } d_{b\,máx} = 16\ mm $$

$$ h_c = 550\ mm \Rightarrow \dfrac{h_c}{25} = 22\ mm $$

Se observa que en todos los niveles se verifica la restricción impuesta por el Reglamento.

La limitación del diámetro máximo de las barras longitudinales de vigas intenta prevenir una pérdida excesiva de adherencia de las barras dentro del nudo.

#### 1.6.4. Armadura transversal

**[2.4.4., R.II.]**

La resistencia al corte de un nudo viga–columna ante cargas horizontales monotónicamente crecientes está provista por dos mecanismos: un mecanismo de biela y un mecanismo de celosía. El primer mecanismo está compuesto por una biela de hormigón que atraviesa diagonalmente el nudo. Esta biela es capaz de equilibrar las compresiones transmitidas por el hormigón de vigas y columnas y una parte del esfuerzo de corte trasmitido por las barras longitudinales dentro del ancho de la biela. El mecanismo de celosía trasmite los esfuerzos de las barras longitudinales de vigas y columnas mediante un campo en compresión diagonal provisto por armaduras horizontales y verticales que equilibran las compresiones generadas en las bielas comprendidas entre grietas.

Existe una importante controversia en relación con la función de la armadura horizontal en un nudo.

**[2.4.2., R.II.]**

**NUDOS VIGA-COLUMNA (Niveles 1; 5 y 10 – Pórtico Y4)**

**Planilla N1: Verificación de la tensión nominal horizontal de corte**

| Viga | b_w [mm] | b_c [mm] | h_c [mm] | Ancho efectivo del nudo b_j [mm] | Armadura arriba | Armadura abajo | A'_s [mm^2] | A_s [mm^2] | φ^o, sismo izquierda | φ^o, sismo derecha | V_E [kN] | V_{u col} [kN] | f_y [MPa] | λ_o | V_{jh} [kN] | v_{jh} [MPa] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 148 | 400 | 750 | 750 | 775 | 4 d_b 20 + 1 d_b 16 | 4 d_b 20 + 1 d_b 16 | 1457 | 1457 | 1,56 | 1,94 | 186,8 | **579,8** | 420,0 | 1,4 | 276,9 | 0,48 |
| 548 | 350 | 700 | 700 | 700 | 5 d_b 16 | 5 d_b 16 | 1005 | 1005 | 1,57 | 2,13 | 150,0 | **511,2** | 420,0 | 1,4 | 79,7 | 0,16 |
| 1048 | 300 | 550 | 550 | 575 | 2 d_b 16 + 1 d_b 12 | 2 d_b 16 + 1 d_b 12 | 515 | 515 | 6,00 | 10,27 | 24,8 | **407,5** | 420,0 | 1,4 | 104,7 | 0,33 |

*Nota de transcripción:* en los niveles 1 y 10 la planilla usa b_j = 775 mm y 575 mm. Según el punto 1.6.1, los anchos efectivos son 750 mm y 550 mm. En el nivel 10, λ_o f_y A_s − V_{u col} da −104,7 kN: el original pone el valor absoluto.

**[2.4.2., R.II.]**

**NUDOS VIGA-COLUMNA (Niveles 1; 5 y 10 – Pórtico X1)**

**Planilla N2: Verificación de la tensión nominal horizontal de corte**

| Viga | b_w [mm] | b_c [mm] | h_c [mm] | Ancho efectivo del nudo b_j [mm] | Armadura arriba | Armadura abajo | A'_s [mm^2] | A_s [mm^2] | φ^o, sismo izquierda | φ^o, sismo derecha | V_E [kN] | V_{u col} [kN] | f_y [MPa] | λ_o | V_{jh} [kN] | v_{jh} [MPa] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 102 | 400 | 750 | 750 | 775 | 5 d_b 20 | 5 d_b 20 | 1571 | 1571 | 1,81 | 1,78 | 296,90 | **859,8** | 420,0 | 1,4 | 987,7 | 1,70 |
| 103 | 400 | 750 | 750 | 775 | 5 d_b 20 | 5 d_b 20 | 1571 | 1571 | 1,81 | 1,78 | 296,90 | **859,8** | 420,0 | 1,4 | 987,7 | 1,70 |
| 502 | 350 | 700 | 700 | 700 | 4 d_b 20 | 4 d_b 20 | 1257 | 1257 | 2,02 | 1,97 | 263,00 | **850,0** | 420,0 | 1,4 | 850,0 [sic] | 1,73 [sic] |
| 503 | 350 | 700 | 700 | 700 | 4 d_b 20 | 4 d_b 20 | 1257 | 1257 | 2,02 | 1,97 | 263,00 | **850,0** | 420,0 | 1,4 | 850,0 [sic] | 1,73 [sic] |
| 1002 | 300 | 550 | 550 | 575 | 2 d_b 16 + 1 d_b 12 | 2 d_b 16 + 1 d_b 12 | 515 | 515 | 6,10 | 5,78 | 56,80 | **554,4** | 420,0 | 1,4 | 554,4 [sic] | 1,75 [sic] |
| 1003 | 300 | 550 | 550 | 575 | 2 d_b 16 + 1 d_b 12 | 2 d_b 16 + 1 d_b 12 | 515 | 515 | 6,10 | 5,78 | 56,80 | **554,4** | 420,0 | 1,4 | 554,4 [sic] | 1,75 [sic] |

*Nota de transcripción:* φ^o, V_E, V_{u col}, V_{jh} y v_{jh} tienen un solo valor por nivel. En el nivel 1, V_{jh} = λ_o f_y (A_s + A'_s) − V_{u col} = 987,7 kN. Con la misma cuenta, en los niveles 5 y 10 daría 628,2 kN y 51,2 kN: el original repite ahí los valores de V_{u col}. En los niveles 1 y 10 usa b_j = 775 mm y 575 mm, en lugar de los 750 mm y 550 mm del punto 1.6.1.

De acuerdo con la escuela neocelandesa, cuando el nudo se encuentra sometido a solicitaciones cíclicas reversibles con plastificaciones importantes en las barras de la armadura, la adherencia se ve comprometida y el mecanismo de biela se empieza a deteriorar ya que la biela se encuentra sometida a compresiones en su eje y tracciones normales a su eje. De esta manera, mientras la escuela neocelandesa le asigna un papel preponderante al mecanismo de celosía, la escuela norteamericana, en cambio, se lo da al mecanismo de biela. De acuerdo con lo anterior, para la escuela neocelandesa, la armadura horizontal en un nudo tiene como función resistir el corte horizontal; para la escuela norteamericana, en cambio, la armadura horizontal tiene como función confinar a la biela comprimida de forma de que pueda mantener su resistencia sin degradaciones importantes.

En la versión original de la Parte II del Reglamento INPRES-CIRSOC 103 del año 1983, se especificaban 2 tipos de hormigones sismorresistentes, el denominado hormigón sismorresistente convencional y el hormigón sismorresistente dúctil. Para el diseño de nudos viga–columna, el primero seguía la escuela norteamericana, mientras que el segundo seguía los criterios de la escuela neocelandesa. Este enfoque, pretendía aunar ambas escuelas tratando de que los criterios no fueran excluyentes sino complementarios. Posteriormente, con la puesta en vigencia del Reglamento se comprobó que la aplicación de la teoría neocelandesa conducía frecuentemente a congestiones importantes de armadura, que dificultaban el colado del hormigón. A raíz de esto, se desarrolló un programa experimental en el Laboratorio de Estructuras del Instituto Nacional de Prevención Sísmica (INPRES), donde se comprobó que los nudos armados con los requerimientos de la escuela norteamericana, tenían también un buen comportamiento. Siendo su diseño más simple y su materialización en obra menos dificultosa. Con base en los resultados obtenidos, en la edición 1991 de la Parte II del Reglamento INPRES-CIRSOC 103 se adoptaron los criterios de la escuela norteamericana.

En la versión 2005 de la Parte II, se mantiene el criterio norteamericano de confinamiento (ver esquema nudo viga-columna).

#### 1.6.5. Armadura vertical

**[2.4.5., R.II.]**

El Reglamento establece que la armadura vertical en el nudo debe ubicarse en los planos paralelos al de flexión de las vigas y disponerse dentro del ancho efectivo del nudo, entre las barras de esquina de la columna. Esta armadura debe ser como mínimo igual al 40% de la máxima sección de la armadura longitudinal de la columna que se encuentra ubicada en un plano perpendicular al de flexión de las vigas que concurren al nudo.

Esta condición se cumple sobradamente en los nudos de los niveles 1; 5 y 10 de los pórticos Y4 y X1, debido a que el ancho efectivo del nudo en todos los casos es igual al ancho de las columnas.

Las columnas en todos los casos están armadas con 6 barras longitudinales por cara (disposición uniforme) por lo que entre las barras de esquinas siempre existen cuatro barras longitudinales intermedias que arrojan un porcentaje igual al 66% mayor que el 40% que establece el Reglamento, es decir, que verifica (ver esquema nudo viga-columna).

La armadura vertical también contribuye al confinamiento del nudo y, al mismo tiempo, completa el mecanismo de celosía.

![](figuras/fig-p234-1.jpg)

*Descripción de la figura:* elevación del nudo entre una columna y una viga. La columna tiene seis barras longitudinales por cara, que atraviesan el nudo. La armadura transversal (estribos múltiples) sigue dentro del nudo con separación similar a la de las columnas superior e inferior. El original rotula las barras de la columna inferior como «armadura longitudinal columna superior» [sic].

**Esquema nudo viga-columna**
