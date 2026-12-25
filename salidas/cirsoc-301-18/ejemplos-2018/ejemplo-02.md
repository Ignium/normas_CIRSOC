# Ejemplo 2. Miembro sometido a tracción. Unión soldada a chapa de nudo

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 7–10.*

**EJEMPLO N°2**

Miembro sometido a tracción. Unión soldada a chapa de nudo.  
Aplicación Capítulos B, D y J.

**Enunciado:**

Dimensionar: una miembro formado por dos perfiles ángulos sometido a tracción; la chapa de nudo y la unión soldada.  
La fuerza de tracción requerida es T_u=220 kN.  
El acero del ángulo y de la chapa de nudo tiene F_y=235 MPa y F_u=370 MPa.  
Electrodo con F_{exx}=480 MPa  
El miembro es una diagonal de una viga reticulada.

![](figuras/fig-p007-1.jpg)

*Descripción de la figura:* diagonal de una viga reticulada de 1400 mm de altura, de 2130 mm de longitud, con dos ángulos de 50,8 mm unidos por el ala a ambos lados de la chapa del Nudo A e inclinados 49°. La sección 1-1 muestra los dos ángulos con la distancia 14,9 mm del centro de gravedad a la cara externa del ala. Dimensiones en mm.

**Dimensiones en mm.**

**Figura Ej. 2-1**

**1) Dimensionamiento del perfil**

- Para el Estado Límite de fluencia en la sección bruta (Sección D.2.(a)), la mínima área bruta A_g es la que satisface

T_u= φ_t. P_n  
con P_n= F_y. A_g. (10^{-1}) Ec. (D.2-1)

despejando A_g necesaria

$$ A_{g} = \dfrac{T_{u} \cdot 10}{\phi_{t} \cdot F_{y}} $$

$$ A_{g} = \dfrac{220 \times 10}{0{,}9 \times 235} = 10{,}40 \text{ cm}^{2} \tag{Ej. 2-1} $$

- Para el Estado Límite de rotura en la sección neta (Sección D.2(b)), la mínima área neta efectiva necesaria A_e resulta, con igual razonamiento anterior, desde la Ec. (D.2-2)

$$ A_{e} = \dfrac{T_{u} \cdot 10}{\phi_{t} \cdot F_{u}} $$

$$ A_{e} = \dfrac{220 \times 10}{0{,}75 \times 370} = 7{,}93 \text{ cm}^{2} \tag{Ej. 2-2} $$

Se adopta como criterio de proyecto U = 0,8 (Sección D.3.(2)(b)).  
El área bruta A_g por D.3(2)(b) resulta de Ec. (D.3-3)

$$ A_{g} = \dfrac{A_{e}}{U} = \dfrac{7{,}93}{0{,}8} = 9{,}91 \text{ cm}^{2} \tag{Ej. 2-3} $$

De (Ej. 2-1) y (Ej. 2-3) resulta para los 2 perfiles ángulo: A_g =10,4 cm^2.

$$ \text{Para cada perfil, el área bruta necesaria } A_{g1} = \dfrac{10{,}4}{2} = 5{,}2 \text{ cm}^{2} . $$

Por lo tanto, se adoptan dos perfiles ángulo de 50,8x6,4 mm (2”x1/4”) con

A_{g1} = 6,17 cm^2 Área del perfil > 5,2 cm^2 (VERIFICA)  
r_{min} = 0,97 cm radio de giro mínimo

$t_f$ = 0,64 cm espesor del ala del ángulo  
$\bar{x}$ = 1,49 cm distancia del centro de gravedad a la cara externa del ala

Se verifica la esbeltez con el perfil adoptado (Sección D.1.)

$$ \dfrac{k \cdot L}{r_{mín}} = \dfrac{1 \times 213}{0{,}97} = 215 < 300 (\text{VERIFICA}) $$

No es necesario colocar forros intermedios.

**2) Dimensionamiento de la unión soldada**

Longitud de filete necesaria:

a) Por área neta efectiva del cordón

Se adoptó U=0,8 con lo que el Estado Límite determinante es la fluencia en la sección bruta.  
Con los perfiles adoptados A_g= 6,17 x 2 = 12,34 cm^2.

Siendo de (Ej. 2-1) A_{gnecesaria}=10,40 cm^2 y con A_e = A_g. U Ec. (D.3-3)

$$ \text{El } U_{mínimo} \text{ será } U = \dfrac{A_{e}}{A_{g}} = \dfrac{7{,}93}{12{,}34} = 0{,}64 $$

$$ \text{La mínima longitud } L \text{ del filete resulta de } U = 1 - \dfrac{\bar{x}}{L} $$

$$ L = \dfrac{\bar{x}}{1 - U} = \dfrac{1{,}49}{1 - 0{,}64} = 4{,}20 \text{ cm} \tag{Ej. 2-4} $$

b) Por resistencia de unión soldada  
Se dimensiona la unión soldada. Se utiliza soldadura de filete (Sección J.2.2). La fuerza T_u produce corte en el área efectiva. El Factor de Resistencia y la Resistencia Nominal se obtienen de la Tabla J.2-5:  
φ = 0, 60 y F_{nw} = 0,60. F_{EXX}

Para F_{EXX} = 480 MPa, F_{nw} = 0,60 x 480 = 288 MPa

Lado del filete: (Sección J.2.2(b))

Lado mínimo

$t_f$ = 6,4 mm; $t_{ch}$ = 6,4 mm. De tabla J.2-4: $d_w$ = 5 mm = 0,5 cm

lado máximo d_w = 6,40 - 2 = 4,40 mm

Se adopta menor al lado máximo d_w = 4 mm = 0,4 cm

de Sección J.2.4, la Resistencia de Diseño para 1 cm de filete

R_d= φ. F_{nw}. A_{we}. (10^{-1}) = φ. F_{nw}. e_g. 1. (10^{-1}) (Ej. 2-5)

![](figuras/fig-p009-2.jpg)

*Descripción de la figura:* filete de soldadura de lado $d_w$ con su garganta efectiva $e_g$.

**Figura Ej. 2-2**

e_g(espesor efectivo de garganta) = 0,707. d_w (Figura Ej. 2-2)

$$ \text{debe ser } R_{d} = \dfrac{T_{u}}{4} = \dfrac{220}{4} = 55\text{ kN} \tag{Ej. 2-6} $$

de (Ej. 2-5) y (Ej. 2-6) la longitud de cada filete es:

$$ L = \dfrac{55\text{ kN} \times 10}{0{,}60 \times 288 \times 0{,}707 \times 0{,}4} = 11{,}3\text{ cm} \tag{Ej. 2-7} $$

La longitud efectiva mínima (Sección J.2.2(b))

4.d_w = 4 x 0,4 = 1,6 cm < 11,3 cm (VERIFICA)

La longitud efectiva máxima:

$$ \dfrac{L}{d_{w}} = \dfrac{11{,}3}{0{,}4} = 29 < 100 \Rightarrow \beta = 1 ; L_{e} = L \Rightarrow \text{ toda la longitud es efectiva} $$

De (Ej. 2-4) y (Ej. 2-7) se adopta L=12 cm

**3) Verificación de la chapa de nudo**

Se proponen las siguientes dimensiones para la chapa de nudo (ver Figura Ej. 2-3): 280x250x6,40 mm

![](figuras/fig-p010-1.jpg)

*Descripción de la figura:* chapa de nudo de 280 mm de largo con el ángulo soldado con dos cordones de 120 mm; la proyección inclinada de la unión mide 167 mm. A la derecha, ancho de cálculo $b_c$ con distribución de la fuerza a 30° desde el comienzo de los cordones.

Dimensiones en mm

**Figura Ej. 2-3**

El ancho de cálculo de la chapa (distribución de la carga a 30°) es

b_c = 12 x 2 x tg.30° + 5,08 = 18,94 cm

A_g = 18,94 x 0,64 = 12,12 cm^2

$$ \text{De Sección D.3. }(2)(d) \text{ con} \qquad \dfrac{L}{W} = \dfrac{12}{5{,}08} = 2{,}36 > 2 \text{ resulta} \qquad U = 1{,}00 $$

A_e= A_n = 1,00 A_g Ec. (D.3-5)

De (Sección J.4.1(b)) A_e = A_n = 0,85. A_g = 0,85 x 12,12 = 10,30 cm^2

Las Resistencias de Diseño son:

- Para fluencia en la Sección bruta (Sección J.4.1(a))

R_d = φ. A_g .F_y .(10^{-1}) (J.4-1)

R_d = 0,9 x 12,22 x 235 x 0,1 = 254,4 kN > T_u = 220 kN ⇒ VERIFICA

*Nota de transcripción:* el área calculada antes es 12,12 cm² y con ella la cuenta da 256,3 kN; con 12,22 cm² da 258,4 kN.


- Para rotura en la Sección neta (Sección J.4.1(b))

φ R_n = φ. A_e F_u .(10^{-1}) (J.4-2)

R_d = φ R_n = 0,75 x 10,30 x 370 x 0,1 = 285,8 kN > T_u=220 kN ⇒ VERIFICA

- Por rotura de bloque de corte (Sección J.4.3.)

Por la distribución de la fuerza de tracción no es aplicable este Estado Límite.
