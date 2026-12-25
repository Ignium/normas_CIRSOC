# 12. Losas armadas en dos direcciones

> **Atención: edición 2005.** Estos ejemplos aplican el CIRSOC 201-**2005** (basado en ACI 318-02), reemplazado por el CIRSOC 201-25. Los números de artículo citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplos de Aplicación del CIRSOC 201-2005 (agosto 2005), páginas 191–206.*

## Diseño de losas armadas en dos direcciones

## Método directo – entrepiso sin vigas

#### Ejemplo 12.I

**Enunciado:** Predimensionar y calcular la faja del entrepiso sin vigas indicada en la figura.

**Materiales:**

- Hormigón: H–30 (f'_c = 30 MPa)
- Acero: ADN 420 (f_y = 420 MPa)

![](figuras/fig-p191-1.jpg)

*Descripción de la figura:* planta del entrepiso sin vigas. Tres tramos de 5,45 m en la dirección de la faja y tramos de 4,25 m en la otra. La «Faja de cálculo» (rayada) es la correspondiente a una línea interior de columnas, con medio tramo de 4,25 m a cada lado. El lado izquierdo de la planta continúa.

Altura de piso: 2,70 m

Dimensiones columnas: 0,40 m × 0,40 m

Las fuerzas de viento son resistidas por el núcleo de escaleras y ascensores

No hay vigas de borde

Los contrapisos, solados, terminaciones y tabiques se representan a través de una carga repartida de 1 kN/m^2

La sobrecarga de uso vale 2 kN/m^2

Se analizará en detalle una columna de borde.

**Resolución:**

**a) Predimensionado**

Dado que todos los paños tienen idénticas dimensiones, el cálculo de la altura mínima que exime de verificar deformaciones debe realizarse sobre un paño exterior sin ábaco y sin viga de borde, es decir: [tabla 9.5.c), CIRSOC 201-2005]

h = ℓ_n / 30 = 5,05 m / 30 = 0,17 m  
donde: ℓ_n = Luz libre mayor = 5,45 m – 0,40 m = 5,05 m

La altura anterior es mayor que el mínimo absoluto de 0,12 m establecido por el CIRSOC 201-2005, artículo 9.5.3.2, para losas sin ábacos.

**b) Verificación aproximada frente a corte y punzonamiento**

**b.1.) Carga de cálculo**

Peso propio losa = 0,17 m · 25 kN/m^3 = 4,25 kN/m^2

q_{Du} = carga permanente mayorada = 1,2 · (4,25 kN/m^2 + 1,00 kN/m^2) = 6,30 kN/m^2  
q_{Lu} = sobrecarga mayorada = 1,6 · 2,00 kN/m^2 = 3,2 kN/m^2  
q_u = carga total mayorada = 6,30 kN/m^2 + 3,20 kN/m^2 = 9,50 kN/m^2  
q_u > 1,4 · (4,25 kN/m^2 + 1,00 kN/m^2) = 7,35 kN/m^2

**b.2.) Verificación al corte como “Viga Ancha”**

Se trata de una rotura “lineal” cuya sección crítica se ubica a una distancia “d” del filo de las columnas (artículo 11.1.3.1). La sección crítica más desfavorable es normal a la luz mayor.

![](figuras/fig-p192-1.jpg)

*Descripción de la figura:* la misma planta (tramos de 5,45 m y 4,25 m) con las secciones críticas «VA» para la verificación al corte como viga ancha: líneas paralelas a los tramos de 4,25 m, a ambos lados de cada línea interior de columnas y del lado interno de las líneas de borde.

Adoptando un recubrimiento de 20 mm y suponiendo que la armadura de flexión según la luz mayor tendrá 12 mm de diámetro se tiene:  
d = 0,17 m – 0,02 m – 0,012 m / 2  
d = 0,144 m

Las líneas indicadas como “VA” muestran la ubicación de las secciones críticas.

En forma aproximada la solicitación por metro puede considerarse como:

v_u = q_u · (ℓ_n / 2 – d)  
v_u = 9,50 kN/m^2 · (5,05 m / 2 – 0,144 m)  
v_u = 22,62 kN/m

Por su parte la resistencia al corte por metro de ancho puede calcularse como (artículo 11.3.1.1):

v_c = f'_c^{1/2} · d / 6 = 30^{1/2} MPa · 0,144 m · (1000 kN / MN) / 6 = 131,45 kN/m

Por lo tanto se verifica:

v_u = 22,62 kN/m < φ · v_n = φ · v_c = 0,75 · 131,45 kN/m = 98,59 kN/m

**b.3) Verificación al punzonamiento**

Como simplificación se supondrá que las líneas de corte nulo pasan por el centro de los paños cualquiera sea la posición de la columna analizada. Por otra parte, los perímetros críticos se calculan, de acuerdo con el artículo 11.12.1.2, a una distancia “d/2” de los filos de las columnas.

Para estos cálculos se toma una altura “d” media:  
d = 0,17 m – 0,02 m – 0,012 m = 0,138 m

Se presentarán entonces las cuatro situaciones mostradas en la figura siguiente.

**b.3.1) Solicitación**

![](figuras/fig-p193-1.jpg)

*Descripción de la figura:* las cuatro situaciones de columna y sus áreas tributarias.

- A: columna de borde, sobre el borde normal a la luz de 5,45 m.
- B: columna de esquina.
- C: columna interior.
- D: columna de borde, sobre el borde normal a la luz de 4,25 m.

Se acotan 5,45 m, (5,45 / 2) m, 4,25 m y (4,25 / 2) m.

| CASO | Área tributaria [m²] (1) | b_o = Perímetro crítico [m] (2) | Área en planta encerrada por el perímetro crítico [m²] (3) | V_u = [(1) – (3)] · q_u [kN] (4) | V_u / m = (4) / (2) |
|---|---|---|---|---|---|
| A | 4,25 · (5,45 / 2 + 0,2) = 12,43 m² | (0,40 + 2 · 0,138 / 2) + 2 · (0,40 + 0,138 / 2) = 1,476 m | (0,40 + 2 · 0,138 / 2) · (0,40 + 0,138 / 2) = 0,252 m² | 9,50 · (12,43 – 0,252) = 115,70 kN | 78,39 kN/m |
| B | (4,25 / 2 + 0,2) · (5,45 / 2 + 0,2) = 6,80 m² | (0,40 + 0,138 / 2) + (0,40 + 0,138 / 2) = 0,938 m | (0,40 + 0,138 / 2) · (0,40 + 0,138 / 2) = 0,220 m² | 9,50 · (6,80 – 0,220) = 62,52 kN | 66,65 kN/m |
| C | 4,25 · 5,45 = 23,16 m² | 4 · (0,40 + 2 · 0,138 / 2) = 2,152 m | (0,40 + 2 · 0,138 / 2)² = 0,289 m² | 9,50 · (23,16 – 0,289) = 217,29 kN | 100,97 kN/m |
| D | (4,25 / 2 + 0,2) · 5,45 = 12,67 m² | 2 · (0,40 + 0,138 / 2) + (0,40 + 2 · 0,138 / 2) = 1,476 m | (0,40 + 0,138 / 2) · (0,40 + 2 · 0,138 / 2) = 0,252 m² | 9,50 · (12,67 – 0,252) = 117,98 kN | 79,93 kN/m |

**b.3.2) Resistencia**

Según el CIRSOC 201-2005, artículo 11.12.2.1, el aporte resistente del hormigón se obtiene a partir de las siguientes expresiones:

$$ V_c \leq \begin{cases} V_c = \left( 1 + \dfrac{2}{\beta} \right) \cdot \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{6} \\[2ex] V_c = \left( \dfrac{\alpha_s \cdot d}{b_o} + 2 \right) \cdot \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{12} \\[2ex] V_c = \dfrac{\sqrt{f'_c} \cdot b_o \cdot d}{3} \end{cases} $$

donde  
β: Relación entre el lado mayor y el lado menor del área cargada efectiva. En columnas rectangulares es igual al cociente entre el lado mayor y el lado menor de la columna. Para este caso vale 1.

$$ \alpha_s : \begin{cases} 40 \text{ para columnas interiores} \\ 30 \text{ para columnas de borde} \\ 20 \text{ para columnas de esquina} \end{cases} $$

b_o: Perímetro de la sección crítica

d: Altura útil en la sección crítica

$\sqrt{f'_c}$ : f'_c en MPa, el resultado de la raíz en MPa

Para columnas cuadradas y espesores usuales decide la tercera de las ecuaciones por lo que se tendrá:

V_c / m = 30^{1/2} MPa · (1000 kN / MN) · 0,138 m / 3 = 251,95 kN/m

Siempre deberá verificarse que:

V_u / m ≤ φ · V_n / m = φ · V_c / m = 0,75 · 251,95 kN/m = 188,96 kN/m

Se aprecia que existe una gran diferencia entre los valores solicitantes y los resistentes minorados por lo que se considera satisfecha la verificación de espesor aunque en el cálculo definitivo algunas tensiones solicitantes se incrementen por efecto de la transferencia de momentos entre losa y columna.

c) Verificación de la aplicabilidad del Método Directo (artículo 13.6.1)

- El mínimo de tramos en una dirección es igual a tres
- La relación de lados de los paños es menor que 2 (5,45 m / 4,25 m = 1,28)
- Las longitudes de tramos sucesivos son iguales
- Las columnas están alineadas
- Las cargas son gravitatorias, uniformemente distribuidas y la sobrecarga es menor que dos veces la carga permanente
- No existen vigas en el sistema

Por lo tanto se verifican todos los requerimientos exigidos por el CIRSOC 201-2005 para poder aplicar el método.

**d) Momentos mayorados en losas**

d.1) Momento estático total para cargas mayoradas (artículo 13.6.2.2)

M_o = q_u · ℓ_2 · ℓ_n^2 / 8 = 9,50 kN/m^2 · 4,25 m · 5,05^2 m^2 / 8 = 128,71 kNm

d.2) Distribución del momento estático total (artículos 13.6.3.2 y 13.6.3.3)

| Tramo | Momento | Momento Total [kNm] | Momento Faja Columna [kNm] | Momento Total para las dos media Fajas Intermedias [kNm] |
|---|---|---|---|---|
| Tramo Extremo | Negativo Exterior | 0,26 · M_o = 33,46 kNm | 1,00 · 0,26 · M_o = 33,46 kNm | 0,00 · 0,26 · M_o = 0,00 kNm |
| Tramo Extremo | Positivo | 0,52 · M_o = 66,93 kNm | 0,60 · 0,52 · M_o = 40,16 kNm | 0,40 · 0,52 · M_o = 26,77 kNm |
| Tramo Extremo | Negativo Interior | 0,70 · M_o = 90,10 kNm | 0,75 · 0,70 · M_o = 67,57 kNm | 0,25 · 0,70 · M_o = 22,52 kNm |
| Tramo Interior | Positivo | 0,35 · M_o = 45,05 kNm | 0,60 · 0,35 · M_o = 27,03 kNm | 0,40 · 0,35 · M_o = 18,02 kNm |
| Tramo Interior | Negativo | 0,65 · M_o = 83,66 kNm | 0,75 · 0,65 · M_o = 62,75 kNm | 0,25 · 0,65 · M_o = 20,92 kNm |

**e) Momentos mayorados en columnas**

e.1) Momentos transferidos a las columnas interiores (artículo 13.6.9.2)

M_{u TOTAL} = 0,07 · (0,5 · q_{Lu} · ℓ_2 · ℓ_n^2) = 0,07 · 0,5 · 1,6 · 2,00 kN/m^2 · 4,25 m · 5,05^2 m^2  
M_{u TOTAL} = 12,14 kNm

Dado que los tramos superior e inferior tienen la misma rigidez cada uno de ellos deberá resistir la mitad del momento anterior, es decir: M_u = 6,07 kNm

**Nota:** El cálculo de este momento, que representa en la realidad el “salto” del momento que se genera en un apoyo interior, se omite cuando se efectúa un análisis exacto del pórtico como ser el Método del Pórtico equivalente.

**e.2) Momentos transferidos a las columnas exteriores**

Estas columnas deben resistir el momento negativo exterior de los tramos extremos. Dado que el tramo superior y el inferior tienen igual rigidez, el momento a resistir por cada uno de ellos será: M_u = 33,46 kNm / 2 = 16,73 kNm

Cuando no existan vigas y se utilice el Método Directo, el CIRSOC 201-2005 artículo 13.6.3.6, obliga a que en la unión losa–columna se determine la fracción del momento no balanceado, transferido por excentricidad de corte, a partir del siguiente momento:  
0,30 · M_o = 0,30 · 128,71 kNm = 38,61 kNm

**f) Armaduras de flexión para efectos generales**

El ancho de la faja de columna y de la intermedia es: b = 4,25 m / 2 = 2,125 m y además  
d = 0,144 m

Las alturas elegidas conducen a secciones con cuantías comprendidas entre las mínimas y las correspondientes a las máximas admisibles sin utilizar doble armadura. Como ya se ha visto en los ejemplos de “Flexión Simple”, el camino de cálculo es:

M_n = M_u / φ = M_u / 0,90;  
a_{s mín} = 1,4 · b_w · d / f_y = 1,4 MPa · (1000 mm / m) · 144 mm / 420 MPa

a_{s mín} = 480 mm^2/m (4,8 cm^2/m)

k_{a mín} = 1,4 MPa / (0,85 · f'_c) = 0,055  
k_{a máx} = k_{c máx} · β_1 = 0,375 · β_1 = 0,375 · 0,85 = 0,319

M_n = 0,85 · f'_c · b_w · a · (d – a / 2) = 0,85 · f'_c · b_w · d^2 · k_a · (1 – k_a / 2) y llamando

m_n = M_n / (0,85 · f'_c · b_w · d^2) = k_a · (1 – k_a / 2) resulta k_a = 1 – (1 – 2 · m_n)^{1/2}

a) Si k_a ≤ k_{a mín} se adopta A_s = A_{s mín} = 0,85 · f'_c · b_w · k_{a mín} · d / f_y y A'_s = 0

b) Si k_{a mín} < k_a ≤ k_{a máx} se calcula A_s = 0,85 · f'_c · b_w · k_a · d / f_y y A'_s = 0

Se adopta armadura mínima para momentos menores que:

M_u = 0,9 · M_n = 0,90 · 0,85 · 30000 kN/m^2 · 2,125 m · 0,144^2 m^2 · 0,055 · (1 – 0,055 / 2)  
M_u = 54,00 kNm

| Tramo | Momento | M_u Col [kNm] | M_u Int [kNm] | M_n Col [kNm] | M_n Int [kNm] | m_n Col | m_n Int | k_a Col | k_a Int | A_s Col [mm²] | A_s Int [mm²] | a_s = A_s / b_w Col [mm²/m] | a_s = A_s / b_w Int [mm²/m] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extr. | Neg. Exterior | 33,46 | 0,00 | 37,18 | 0,00 | ----- | ----- | ----- | ----- | ----- | ----- | 480 | 480 |
| Extr. | Positivo | 40,16 | 26,77 | 44,62 | 29,75 | ----- | ----- | ----- | ----- | ----- | ----- | 480 | 480 |
| Extr. | Neg. Interior | 67,57 | 22,52 | 75,08 | 25,03 | 0,067 | ----- | 0,069 | ----- | 1286 | ----- | 605 | 480 |
| Int | Positivo | 27,03 | 18,02 | 30,03 | 20,02 | ----- | ----- | ----- | ----- | ----- | ----- | 480 | 480 |
| Int | Negativo | 62,75 | 20,92 | 69,72 | 23,24 | 0,062 | ----- | 0,064 | ----- | 1191 | ----- | 560 | 480 |

Col: Faja de columna. Int: Faja intermedia.

La armadura mínima se cubre con d_b12 c/0,23 m = 491 mm^2/m (4,91 cm^2/m) con lo que se verifica adecuadamente la separación máxima (artículo 7.6.5): 2,5 · h = 2,5 · 0,17 m = 0,425 m y además no mayor que 0,30 m.

La armadura mínima anterior también cubre la armadura mínima por contracción y temperatura (artículo 7.12.2.1) que vale:  
0,0018 · 170 mm · 1000 mm/m = 306 mm^2/m (3,06 cm^2/m)

En los apoyos que requieren una armadura mayor se intercala a la armadura anterior d_b8 c/0,46 m: 491 mm^2/m + 109 mm^2/m = 601 mm^2/m (6,01 cm^2/m) (dif. ∼ 0,5 %)

**g) Armaduras de flexión para transferencia de momentos no balanceados**

Los momentos no balanceados (momentos transferidos a las columnas) son resistidos localmente mediante un mecanismo de flexión que transfiere momentos “frontalmente” a las columnas y un mecanismo de corte que lo hace a través de esfuerzos tangenciales que actúan sobre el perímetro de la columna (y antes sobre el perímetro crítico de punzonamiento).

Según el CIRSOC 201-2005, artículo 13.5.3.2, la proporción de los momentos no balanceados que se transfiere por flexión puede valorarse a través del siguiente coeficiente:

$$ \gamma_f = \frac{1}{1 + \dfrac{2}{3} \cdot \sqrt{\dfrac{b_1}{b_2}}} $$

donde “b_1” y “b_2” son los lados del perímetro crítico.

Los momentos transferidos por flexión deben considerarse resistidos por anchos efectivos iguales al ancho de la columna o capitel más una vez y media el espesor total de la losa o del ábaco a cada lado de los mismos. En este caso:  
0,40 m + 2 · 1,5 · 0,17 m = 0,91 m

| | Columna interior | Columna exterior |
|---|---|---|
| b_1 [m] | 0,40 + 2 · 0,138 / 2 = 0,538 m | 0,40 + 0,138 / 2 = 0,469 m |
| b_2 [m] | 0,40 + 2 · 0,138 / 2 = 0,538 m | 0,40 + 2 · 0,138 / 2 = 0,538 m |
| γ_f | 0,60 | 0,61635 ≈ 0,62 ó 1 (\*) |
| M_u no balanceado | 12,14 kNm | 33,46 kNm |
| M_{uf} | 0,60 · 12,14 = 7,28 kNm | 20,75 kNm ó 33,46 kNm (\*) |
| M_{uf} por metro | 7,28 / 0,91 = 8,00 kNm/m | 22,80 kNm/m ó 36,77 kNm/m (\*) |

(\*) Si se verifica el punzonamiento sin tener en cuenta en forma precisa el efecto del momento no balanceado, debe considerarse que el 100% del mismo es transferido por flexión.

En rigor el dimensionamiento de armaduras no debería hacerse en forma independiente de la flexión global de las fajas. En las zonas de transferencia de momentos no balanceados habría que sumar los momentos por metro de ancho y dimensionar con dicho momento.

Columna interior: 67,57 kNm / 2,125 m + 8,00 kNm/m = 39,80 kNm/m (696 mm^2/m)

Columna exterior: 36,77 kNm/m (641 mm^2/m)

Realizando los cálculos correspondientes se llega a la necesidad de modificar las armaduras necesarias en las zonas de 0,91 m de ancho centradas con las columnas. En las columnas internas la diferencia es mínima y será suficiente con adicionar 2 barras de 8 mm de diámetro con lo que, en esa zona, las barras de 8 mm de diámetro quedarán separadas 0,23 m entre sí. En el caso de las columnas exteriores se reemplazarán las barras de 8 mm de diámetro por d_b10, de esta manera en el ancho de transferencia de la columna exterior nos queda: d_b12 c/ 0,23 m + d_b10 c/ 0,46 m.

Observamos que en las columnas exteriores se ha determinado la armadura, en el ancho de transferencia, considerando que todo el momento no balanceado se transfiere por flexión, válida al cumplirse: V_u ≤ 0,75 · φ · V_c (verificación indicada más adelante). De esta manera se colocará armadura mínima en toda la faja de diseño menos en el ancho de transferencia que lo cubrirá la armadura calculada.

**Nota:** No se descarta el análisis de transferir el momento no balanceado mediante la transferencia por flexión y por excentricidad de corte. Ante esta situación se determinará la armadura en la faja de columna considerando el momento no balanceado y luego se verificará si la armadura dispuesta en el ancho de transferencia resiste el momento no balanceado transferido por flexión. Esta situación requiere especial atención en la verificación al punzonado dado que el momento transferido por excentricidad de corte no será nulo.

**h) Punzonamiento**

Se analizan sólo las columnas “A” y “C” pertenecientes a la faja en estudio. Si bien se sigue a continuación la línea de razonamiento más utilizada en la bibliografía norteamericana, vale un comentario. En efecto, es costumbre analizar el efecto desfavorable de los momentos transferidos a las columnas solamente por la flexión producida en la dirección en estudio. Esto realmente parecería no tiene sentido físico dado que podrían esperarse momentos no balanceados en la dirección normal. Lo que en realidad ocurre es que para obtener los momentos máximos en la dirección en estudio hay que cargar los paños que se encuentran a ambos lados de la fila de columnas que define el eje de la faja en estudio. Esto hace que los momentos no balanceados en la dirección normal no sean significativos mientras la faja que se esté estudiando sea interior.

**h.1) Columnas interiores**

El momento no balanceado transferido por flexión vale:

M_f = γ_f · 12,14 kNm = 0,60 · 12,14 kNm = 7,28 kNm  
donde  
γ_f = 1 / [1 + 2 · (b_1 / b_2)^{1/2} / 3] = 0,60  
b_1 = dimensión del perímetro crítico en la dirección de ℓ_n = 0,538 m  
b_2 = dimensión del perímetro crítico en la dirección de ℓ_2 = 0,538 m

La tensión tangencial afectada por el momento transferido será (artículo C11.12.6.2):

v_u = V_u / A_c + γ_v · M_u / (J / c)

donde:  
V_u = esfuerzo de punzonamiento = 217,29 kN  
A_c = área de la sección crítica = b_o · d = 2,152 m · 0,138 m = 0,297 m^2  
γ_v · M_u = (1 – γ_f) · M_u = M_u – M_f = 4,86 kNm

J / c = [b_1 · d · (b_1 + 3 · b_2) + d^3] / 3  
J / c = [0,538 m · 0,138 m · (0,538 m + 3 · 0,538 m) + 0,138^3 m^3] / 3 =  
J / c = 0,05413 m^3

v_u = 217,29 kN / 0,297 m^2 + 4,86 kNm / 0,054 m^3 = 731,69 kN/m^2 + 89,70 kN/m^2  
v_u = 821,39 kN/m^2 = 0,82 MPa

La resistencia nominal por unidad de superficie vale:

v_n = v_c = 30^{1/2} MPa / 3 = 1,83 MPa = 1830 kN/m^2

Por lo tanto se verifica: v_u = 0,82 MPa < φ · v_n = 0,75 · 1,83 MPa = 1,37 MPa

**h.2) Columnas exteriores**

Aquí podría procederse como para el caso de las columnas interiores sólo que teniendo en consideración las particularidades geométricas del perímetro crítico[^1] (en este caso es abierto). Para abarcar las diferentes posibilidades que permite el Reglamento, se aplicará un criterio simplificado que permite omitir la verificación del efecto de los momentos siempre que el punzonamiento solicitante sea menor que el 75% de la resistencia minorada aportada por el hormigón, artículo 13.5.3.3 (para el caso de las columnas de esquina este porcentaje pasa a ser el 50%). Para el caso en estudio la condición se expresa como: V_u ≤ 0,75 · φ · V_c

Trabajando en valores por metro de perímetro crítico se tendrá:

V_u / m = 78,39 kN/m < 0,75 · 0,75 · 251,95 kN/m = 141,72 kN/m

Por lo tanto no es necesario hacer verificaciones más afinadas.

**i) Trazado de armaduras**

Se utiliza el trazado propuesto por el CIRSOC 201-2005, figura 13.3.8, que se transcribe a continuación.

[^1]: γ_f = 1 / [1 + 2 · (b_1 / b_2)^{1/2} / 3] = 0,616

    b_1 = dimensión del perímetro crítico en la dirección de ℓ_1 = 0,469 m

    b_2 = dimensión del perímetro crítico en la dirección de ℓ_2 = 0,538 m

    A_c = b_o · d; J / c = [2 · b_1^2 · d · (b_1 + 2 · b_2) + d^3 · (2 · b_1 + b_2)] / (6 · b_1)

    A su vez, debe recordarse que, al utilizar el Método Directo, el momento a transferir por excentricidad de corte debe ser: γ_v · 0,30 · M_o = γ_v · 0,30 · 128,71 kNm = γ_v · 38,61 kNm

![](figuras/fig-p200-1.jpg)

*Descripción de la figura:* trazado de armaduras de losas sin vigas, tomado de la figura 13.3.8 del CIRSOC 201-2005. Longitudes mínimas de las barras, medidas desde la cara de los apoyos (ℓ_n: luz libre, distancia entre las caras de los apoyos; ℓ: longitud entre centros de apoyos; c_1: dimensión del apoyo).

| Faja | Ubicación | Porcentaje mínimo de A_s en la sección | Losas sin ábacos | Losas con ábacos |
|---|---|---|---|---|
| Faja de columna | Arriba | 50 % | 0,30 ℓ_n | 0,33 ℓ_n |
| Faja de columna | Arriba | Restante | 0,20 ℓ_n | 0,20 ℓ_n |
| Faja de columna | Abajo | 100 % | Barras o alambres continuos | Barras o alambres continuos |
| Faja central | Arriba | 100 % | 0,22 ℓ_n | 0,22 ℓ_n |
| Faja central | Abajo | 50 % | Barras hasta los apoyos, con empalme de 150 mm sobre el apoyo interior | Barras hasta los apoyos, con empalme de 150 mm sobre el apoyo interior |
| Faja central | Abajo | Restante | Se interrumpen a una distancia máx. 0,15 ℓ_n del apoyo interior | Se interrumpen a una distancia máx. 0,15 ℓ_n del apoyo interior |

- En el apoyo exterior (losa sin continuidad), las barras de abajo penetran 150 mm desde la cara del apoyo, y las de arriba terminan en gancho.
- Faja de columna, abajo: como mínimo, se deben colocar dos barras o alambres de acuerdo con el artículo 13.3.8.5.
- Faja de columna, abajo: los empalmes están permitidos en la zona del apoyo interior, dentro de la longitud de las barras superiores del 50 % (0,30 ℓ_n y 0,33 ℓ_n a cada lado).

## Método pórtico equivalente – entrepiso sin vigas

#### Ejemplo 12.II

**Enunciado:** Predimensionar y calcular la faja del entrepiso sin vigas indicada en la figura.

**Materiales:**

- Hormigón: H–30 (f'_c = 30 MPa)
- Acero: ADN 420 (f_y = 420 MPa)

![](figuras/fig-p201-1.jpg)

*Descripción de la figura:* la misma planta del Ejemplo 12.I: tres tramos de 5,45 m en la dirección de la faja y tramos de 4,25 m en la otra, con la «Faja de cálculo» rayada sobre una línea interior de columnas.

Altura de piso: 2,70 m

Dimensiones columnas: 0,40 m × 0,40 m

Las fuerzas de viento son resistidas por el núcleo de escaleras y ascensores

No hay vigas de borde

Los contrapisos, solados, terminaciones y tabiques se representan a través de una carga repartida de 1 kN/m^2

La sobrecarga de uso vale 2 kN/m^2

**Resolución:**

**a) Predimensionado**

Vale lo visto para el Método Directo. Se adopta una losa de 0,17 m de espesor.

**b) Verificación aproximada frente a corte y punzonamiento**

Vale lo visto para el Método Directo.

**c) Verificación de la aplicabilidad del Método del Pórtico Equivalente**

El método es de aplicación dado que las columnas se encuentran alineadas sobre una trama ortogonal.

d) Geometría general del pórtico equivalente (artículo 13.7.2)

Si bien el pórtico podría calcularse íntegro (considerando la totalidad de sus pisos), el método permite aislar un piso cualquiera suponiendo que sus columnas se encuentran superior e inferiormente empotradas en los pisos adyacentes (siempre que existan ambos).

![](figuras/fig-p202-1.jpg)

*Descripción de la figura:* pórtico equivalente de un piso: tres tramos de 5,45 m y columnas de 2,70 m arriba y abajo del dintel, empotradas en sus extremos.

**e) Rigideces de los diferentes elementos del pórtico equivalente**

Para las columnas se tiene:

![](figuras/fig-p202-2.jpg)

*Descripción de la figura:* diagrama de rigideces de la columna de un entrepiso sin vigas, de altura ℓ_c entre ejes de losas. En la zona libre la rigidez es E_{cc} I_c; dentro del espesor de las losas, I_c = ∞.

ℓ_c = 2,70 m

y en su zona libre:

E_{cc} = 4700 · 30^{1/2} MPa = 25743 MPa

I_c = (0,40 m)^4 / 12 = 2,133 · 10^{-3} m^4

Para la zona libre de la losa-viga se tiene:

E_{cs} = E_{cc} = 4700 · 30^{1/2} MPa = 25743 MPa

![](figuras/fig-p202-3.jpg)

*Descripción de la figura:* diagrama de rigideces de la losa-viga de un entrepiso sin vigas, de luz ℓ_1 entre ejes de columnas de lado c_1.

- Sección A-A (zona libre): losa de ancho ℓ_2 y espesor h, con momento de inercia I_1.
- Sección B-B (dentro de la columna): momento de inercia I_1 / (1 – c_2 / ℓ_2)^2.
- Diagrama: rigidez E_{cs} I_1 en la luz libre ℓ_n y E_{cs} I_1 / (1 – c_2 / ℓ_2)^2 en una longitud c_1 / 2 junto a cada extremo.

ℓ_1 = 5,45 m

ℓ_2 = 4,25 m

h = 0,17 m

c_1 = c_2 = 0,40 m

I_1 = ℓ_2 · h^3 / 12  
I_1 = 4,25 m · (0,17 m)^3 / 12 = 1,74 · 10^{-3} m^4

I_1 / (1 – c_2 / ℓ_2)^2 = 2,12 · 10^{-3} m^4

En la Figura se ha representado el modelo de cálculo que incluye los elementos torsionales que simulan la unión no rígida entre el dintel y las columnas. Un modelo más afinado se lograría vinculando los dinteles y las columnas a través de resortes torsionales puesto que de esa forma se tendría en consideración también la deformación axial de las columnas y dinteles. El modelo aquí utilizado no es de menor precisión que el planteado en el CIRSOC 201-2005 y permite el cálculo mediante cualquier programa de cálculo de solicitaciones de estructuras de barras. El planteo que hace el reglamento obliga a la utilización del Método de Cross u otro similar. Los elementos que unen las columnas con los dinteles se denominan elementos torsionales. La rigidez aportada por un elemento torsional de longitud “ℓ_2 / 2” es:  
k_t = E_c · J_t / ℓ_2 siendo: J_t = 9 · C / (1 – c_2 / ℓ_2)^3

![](figuras/fig-p203-1.jpg)

*Descripción de la figura:* modelo espacial de cálculo. Los dinteles se unen a cada una de las cuatro columnas por medio de un elemento torsional de longitud ℓ_2 / 2, normal al plano del pórtico. Las columnas están empotradas en sus extremos superior e inferior.

En nuestro caso existe un elemento torsional a cada lado de la columna por lo que se considerará: J_t = 18 · C / (1 – c_2 / ℓ_2)^3

En las expresiones anteriores “c_2” es la dimensión de la columna en la dirección normal a la del eje del pórtico equivalente y “C” se determina a partir de la expresión:

C = Σ (1 – 0,63 · x / y) · x^3 · y / 3 (artículo 13.0)

La constante anterior se determina dividiendo la sección transversal del elemento torsional en rectángulos de lado menor “x” y lado mayor “y”. Si la sección admite diferentes subdivisiones se adoptará la que conduzca al mayor valor de “C”. En nuestro caso hay un solo rectángulo (altura de la losa × ancho de la columna en la dirección del eje del pórtico) por lo que:

C = (1 – 0,63 · 0,17 m / 0,40 m) · (0,17 m)^3 · 0,40 m / 3 = 4,797 · 10^{-4} m^4  
resultando  
J_t = 18 · 4,797 · 10^{-4} m^4 / (1 – 0,40 m / 4,25 m)^3 = 0,01161 m^4

**f) Cargas**

Peso propio losa = 0,17 m · 25 kN/m^3 = 4,25 kN/m^2

q_{Du} = carga permanente mayorada = 1,2 · (4,25 kN/m^2 + 1,00 kN/m^2) = 6,30 kN/m^2  
q_{Lu} = sobrecarga mayorada = 1,6 · 2,00 kN/m^2 = 3,2 kN/m^2  
q_u = carga total mayorada = 6,30 kN/m2 + 3,20 kN/m2 = 9,50 kN/m^2  
q_u > 1,4 · (4,25 kN/m^2 + 1,00 kN/m^2) = 7,35 kN/m^2

Dado que: q_{Lu} = 3,2 kN/m^2 < 0,75 · q_{Du} = 0,75 · 6,30 kN/m^2 = 4,725 kN/m^2

el pórtico equivalente puede ser analizado bajo un único estado de cargas correspondiente a la carga total mayorada (artículo 13.7.6.2).

Transformando la carga por metro cuadrado en carga lineal por metro de pórtico equivalente, obtenemos: 9,50 kN/m^2 · 4,25 m = 40,38 kN/m

**g) Resultados del análisis**

Utilizando un programa de cálculo de solicitaciones de estructuras de barras, se llegó a los siguientes resultados de momentos en los ejes y filos de columnas (artículo 13.7.7.1):

![](figuras/fig-p204-1.jpg)

*Descripción de la figura:* diagrama de momentos del pórtico, simétrico, en kNm:

| Sección | En el eje de la columna | En el filo de la columna |
|---|---|---|
| Columna exterior | 63,00 | 41,80 |
| Columna interior, lado del tramo extremo | 115,23 | 94,03 |
| Columna interior, lado del tramo interior | 104,69 | 83,49 |

Momentos positivos: 60,79 kNm en los tramos extremos y 45,22 kNm en el tramo interior.

h) Distribución del momento estático total (artículo 13.7.7.5)

| Tramo | Momento | Momento Total [kNm] | Momento Faja Columna [kNm] | Momento Total para las dos media Fajas Intermedias [kNm] |
|---|---|---|---|---|
| Tramo Extremo | Negativo Exterior | 41,80 (33,46) kNm (\*) | 1,00 · 41,80 kNm = 41,80 kNm | 0,00 · 41,80 kNm = 00,00 kNm |
| Tramo Extremo | Positivo | 60,79 (66,93) kNm (\*) | 0,60 · 60,79 kNm = 36,47 kNm | 0,40 · 60,79 kNm = 24,32 kNm |
| Tramo Extremo | Negativo Interior | 94,03 (90,10) kNm (\*) | 0,75 · 94,03 kNm = 70,52 kNm | 0,25 · 94,03 kNm = 23,51 kNm |
| Tramo Interior | Positivo | 45,22 (45,05) kNm (\*) | 0,60 · 45,22 kNm = 27,13 kNm | 0,40 · 45,22 kNm = 18,09 kNm |
| Tramo Interior | Negativo | 83,49 (83,66) kNm (\*) | 0,75 · 83,49 kNm = 62,62 kNm | 0,25 · 83,49 kNm = 20,87 kNm |

(\*) Los valores entre paréntesis son los obtenidos utilizando el Método Directo

**i) Momentos mayorados en columnas**

Las columnas extremas reciben de los elementos torsionales un momento igual a 63,00 kNm que se repartirá en partes iguales entre el tramo superior e inferior. Evaluando en el borde de la columna el momento es igual a 41,80 kNm (utilizando el Método Directo se habría asignado a este momento un valor de 33,46 kNm).

En las columnas interiores los elementos torsionales transfieren a las columnas un momento igual a: 115,23 kNm – 104,69 kNm = 10,54 kNm (utilizando el Método Directo se habría asignado a este momento un valor de 12,14 kNm). Este momento se reparte en partes iguales entre el tramo superior e inferior de la columna.

**j) Verificaciones de punzonamiento y dimensionamiento de armaduras de flexión**

Dado que estos puntos han sido desarrollados en el ejemplo del Método Directo y que los valores de los momentos no han variado significativamente, no se vuelve a repetir el procedimiento dado que no aportaría nada nuevo respecto al ejemplo anteriormente citado.
