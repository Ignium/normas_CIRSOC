# Ejemplo 3. Unión soldada sometida a corte y torsión

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 11–12.*

**EJEMPLO N°3**

Unión soldada sometida a corte y momento en el plano.  
Aplicación Capítulo J

**Enunciado:**

Dimensionar la unión soldada de la ménsula de la Figura siguiente sometida a corte y a momento en el plano. La fuerza requerida aplicada es P_u=260 kN para ambas ménsulas, a una distancia de 40 cm del borde de la columna de sección cajón. Electrodo con F_{EXX} = 480 MPa. Las dimensiones de la columna y ménsula son (Figura Ej. 3-1):

![](figuras/fig-p011-1.jpg)

*Descripción de la figura:* planta y vista de la unión: columna cajón de 300 mm × 170 mm con espesor 14,3 mm y dos ménsulas de chapa de 15,9 mm de espesor y 200 mm de alto, una por cara, que sobresalen 400 mm. Cada chapa se suelda a la columna con dos cordones horizontales de 250 mm y uno vertical de 200 mm. Carga por ménsula en el extremo: $P_{u1}$ = (260/2) kN = 130 kN.

**Figura Ej. 3-1**

Se utilizará soldadura de filete (Sección J.2.2). El Factor de Resistencia y la Resistencia Nominal se obtienen de la tabla J.2-5:

φ = 0,60 y F_{nw} = 0,60. F_{EXX}

Para F_{EXX} = 480 MPa, F_{nw} = 0,60 x 480 = 288 MPa

Para la determinación de esfuerzos y el cálculo de la unión se utilizará el Análisis Elástico  
Lineal (ver Sección J.1.1)  
Se supone el lado de la soldadura unitario (d_w=1 cm)  
Se predimensiona la soldadura en todo el perímetro.

A_w= d_w. ΣL_i = 1 x (25+20+25) = 70 cm^2

El centro de gravedad (x_G) de la soldadura se obtiene por Varignon tomando momentos respecto del borde exterior del cordón vertical (Figura Ej. 3-2). Es igual a:

![](figuras/fig-p011-2.jpg)

*Descripción de la figura:* grupo de soldadura en C de lado unitario (10 mm): dos cordones horizontales de 250 mm y uno vertical de 200 mm, con el centro de gravedad a $x_G$ del borde exterior del cordón vertical. En el punto A, extremo del cordón superior, actúan $f_{xM}$ (horizontal), $f_{yM}$ y $f_{yV}$ (verticales).

$$ x_{g} = \dfrac{(25 \times 1 \times 2) \times (12{,}5 + 1) + 20 \times 1 \times (1/2)}{70} = 9{,}78 \text{ cm} $$

Se calcula el momento de inercia polar I_p = I_x + I_y

**Figura Ej. 3-2**

$$ I_{x} = \dfrac{20^{3} \times 1}{12} + 25 \times 1 \times 10{,}5^{2} \times 2 = 6179 \text{ cm}^{4} $$

$$ I_{y} = 20 \times 1 \times (9{,}78 - 0{,}5)^{2} + (8{,}78^{3} + 16{,}22^{3}) \times \dfrac{1}{3} \times 2 = 5018 \text{ cm}^{4} $$

**I_P = 6179 + 5018 = 11197 cm^4**

El momento y el corte requerido con respecto al centro de gravedad de la soldadura son

M_{ug} = 130 x (40+25+1-9,78) = 7309 kN cm =73,09 kN.m

V_{ug} = 130 kN

Las tensiones en el punto más solicitado (A de la Fig. Ej. 3-2) son:

$$ f_{xM} = \dfrac{M_{ug} y_{A}}{I_{P}} \times 10 = \dfrac{7309 \times 11}{11197} \times 10 = 71{,}8 \text{ MPa} $$

$$ f_{yM} = \dfrac{M_{ug}\,x_{A}}{I_{P}} \times 10 = \dfrac{7309 \times 16{,}22}{11197} \times 10 = 105{,}88 \text{ MPa} $$

$$ f_{yV} = \dfrac{P_{u}}{A_{w}} \times 10 = \dfrac{130}{70} \times 10 = 18{,}57\text{ MPa} $$

La tensión combinada actuante en el punto más solicitado del cordón resulta:

$$ f = \sqrt{(f_{yM} + f_{yV})^{2} + (f_{xM})^{2}} = \sqrt{(105{,}88 + 18{,}57)^{2} + 71{,}8^{2}} = 143{,}68 \text{ MPa} \tag{Ej. 3-1} $$

La Resistencia de Diseño para un cordón de lado d_w =1 cm y longitud L unitaria, será de acuerdo a la Sección J.2.4.

R_d = φ. F_{nw}. A_{we}. 0,1 = φ. F_{nw}. 1. e_g. 0,1 ,siendo e_g el espesor de garganta efectivo de la soldadura.

e_g = d_w. 0,707 =1 x 0,707 = 0,707 cm

Por lo tanto

R_d = φ. F_{nw}. A_{ew} .0,1 = 0,60 x 288 x (0,707 x 1)x 0,1 = 12,22 kN para d_w=1 cm (Ej. 3-2)

El lado (d_w) de la soldadura necesario se obtiene comparando (Ej.3-1) y (Ej. 3-2)

$$ d_{w} = \dfrac{143{,}68\text{ MPa}}{12{,}22\text{ kN} \times 10} = 1{,}18 \text{ cm} $$

De acuerdo a los espesores de la chapa (t =15,9 mm) y la columna (t =14,3 mm= 9/16”), el lado mínimo (d_w) es 6 mm (Tabla J.2-4) y el lado máximo es 15,87 -2 = 13,87 mm = 1,39 cm. (Sección J.2.2.(b))

Se adopta d_w = 1,2 cm
