# Anexo 1. Tablas de prescripciones y longitudes de anclaje

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas A 1–A 11.*

> **Sin digitalizar:** las páginas A 12 a A 142 del Anexo 1. Son las planillas de cálculo de las demás vigas (R, C, S, F, Pc, Ce, Cc, Ch, Ct, Cx, Ec y sus planillas auxiliares y de resumen) para los niveles 5 y 10 del pórtico Y4 y los niveles 1, 5 y 10 del pórtico X1. Tienen el mismo formato que las del nivel 1 del pórtico Y4, incluidas en los capítulos 1.3 y 1.4. Cuando el texto dice «consultar Anexo 1» para esas vigas, hay que ir al PDF oficial: partes 3 (desde la A 12) y 4.

**Tabla A.1: CARACTERÍSTICAS MECÁNICAS DE LOS MATERIALES (1.2.; R.II.)**

| Materiales | Zonas sísmicas | Características mecánicas |
|---|---|---|
| Hormigón | 3 y 4 | 20 MPa ≤ f'_c ≤ 40 MPa |
| Hormigón | 1 y 2 | 20 MPa ≤ f'_c ≤ 45 MPa |
| Acero | 1; 2; 3 y 4 | f_y ≤ 420 MPa |

f’_c: Resistencia especificada a la compresión del hormigón, en MPa  
f_y: Tensión de fluencia especificada de la armadura longitudinal, en MPa

- La tensión de fluencia especificada de la armadura transversal f_{yt}, no será mayor que 500MPa, cuando se dispongan alambres o mallas soldadas.
- Para el caso de Diafragmas (Capítulo 5), se aceptará el uso de mallas soldadas con una tensión de fluencia especificada f_y de 500 MPa, cuando no colaboren con la resistencia de las vigas.

**Tabla A.2: FACTORES DE MAYORACION DE CARGAS (1.3.1.; R.II.)**

| Sobrecargas y distintas configuraciones de techo | f_1 | f_2 |
|---|---|---|
| Lugares de concentración de público donde la sobrecarga sea mayor a 5,00 KN/m^2 y playas de estacionamiento | 1,00 | -- |
| Otras sobrecargas | 0,50 | -- |
| Configuraciones particulares de techos (dientes de sierra, etc.), que no permiten evacuar la nieve acumulada | -- | 0,70 |
| Otras configuraciones de techo | -- | 0,20 |

f_1: factor de mayoración de la sobrecarga  
f_2: factor de mayoración de la carga de nieve

**Tabla A.3: FACTORES DE REDUCCIÓN DE RESISTENCIA (1.6.; R.II.)**

| Resistencia según el tipo de solicitación | Factor de reducción de resistencia (φ) |
|---|---|
| a) Cuando la resistencia requerida se basa en las solicitaciones máximas posibles que se desarrollan teniendo en cuenta la sobrerresistencia de las rótulas plásticas. | 1,00 |
| b) Cuando la resistencia requerida se basa en las solicitaciones provenientes de la combinación de los estados de carga **(1.3., R.II.)**: Flexión con o sin tracción o compresión axial | 0,90 |
| b) (continuación) Corte y torsión | 0,85 |
| b) (continuación) Aplastamiento del hormigón | 0,70 |

**Tabla A.4: LIMITACIONES DIMENSIONALES DE VIGAS (2.2.1.; R.II.)**

| Forma de la sección | Dimensiones límites |
|---|---|
| Secciones rectangulares, con momentos aplicados en ambos extremos por vigas adyacentes, columnas o ambas **(2.2.1.1., R.II.)** | b_w ≥ L_n/25; h_b ≤ 100 b_w^2/L_n |
| Secciones rectangulares de vigas en voladizo **(2.2.1.2., R.II.)** | b_w ≥ L_n/15; h_b ≤ 60 b_w^2/L_n |
| Ancho mínimo de la zona comprimida, de secciones rectangulares, T, L o I **(2.2.1.3., R.II.)** | b_w ≥ 200 mm |
| Ancho del alma de vigas T o L, en donde el ala o las alas hayan sido construidas monolíticamente con el alma **(2.2.1.4., R.II.)** | b_w ≥ 0,70 L_n/25; b_w ≥ 0,70 L_n/15 |

b_w: ancho del alma [mm]  
h_b: altura de la viga [mm]  
L_n: longitud libre de un elemento [mm]

**Tabla A.5: DETERMINACIÓN DE RIGIDECES (2.2.2., R.II.)**

| Forma de la sección transversal | Momento de inercia efectivo (I_e) |
|---|---|
| Rectangular | 0,40 I_g |
| «T» o «L» | 0,35 I_g |

I_e: momento de inercia efectivo de la sección [mm^4]  
I_g: momento de inercia de la sección bruta [mm^4]

**Tabla A.6: ARMADURA LONGITUDINAL (2.2.6., R.II.)**

| Ubicación de las secciones | Cuantías (ρ) y áreas de armadura longitudinal superior (A'_s) e inferior (A_s) |
|---|---|
| En cualquier sección de la viga dentro de una zona de formación potencial de rótulas plásticas. (La cuantía deberá calcularse empleando el ancho del alma b_w del elemento) | ρ_{máx} ≤ (f'_c + 10)/(6 f_y) o ρ_{máx} ≤ 0,025 |
| En cualquier sección de la viga dentro de una zona de formación potencial de rótulas plásticas | A'_s ≥ 0,5 A_s |
| En cualquier sección de una viga. (La cuantía deberá calcularse empleando el ancho del alma b_w del elemento) | ρ_{mín} ≥ √f'_c/(4 f_y) |
| En toda la longitud de la viga | ≥ 0,25 A'_s superior ó 4 φ 12 (mínimo) |

ρ_{máx}: cuantía máxima de la armadura longitudinal traccionada (tanto para la armadura superior como para la inferior) calculada usando el ancho del alma b_w  
A_s: armadura longitudinal inferior en vigas [mm^2]  
A’_s: armadura longitudinal superior en vigas [mm^2]  
f’_c: resistencia especificada a la compresión del hormigón [MPa]  
f_y: tensión de fluencia especificada de la armadura longitudinal [MPa]

**Tabla A.7: LIMITACIONES DIMENSIONALES DE COLUMNAS (2.3.1.; R.II.)**

| Forma de la sección | Dimensiones límites |
|---|---|
| Secciones rectangulares, con momentos aplicados en ambos extremos por vigas adyacentes **(2.3.1.1., R.II.)** | b_c ≥ L_n/25; h_c ≤ 100 b_c^2/L_n |
| Secciones rectangulares de columnas en voladizo **(2.3.1.2., R.II.)** | b_c ≥ L_n/15; h_c ≤ 60 b_c^2/L_n |
| Ancho mínimo de la zona comprimida, de secciones rectangulares, T, L o I **(2.3.1.3., R.II.)** | b_c ≥ 200 mm |

b_c: ancho de la columna [mm]  
h_c: altura de la columna, paralela al eje longitudinal de la viga [mm]  
L_n: longitud libre de un elemento [mm]

**Tabla A.8: DETERMINACIÓN DE RIGIDECES (2.3.2., R.II.)**

| Nivel de esfuerzo axial | Momento de inercia efectivo (I_e) |
|---|---|
| P_u/(f'_c A_g) > 0,50 | 0,80 I_g |
| P_u/(f'_c A_g) = 0,20 | 0,60 I_g |
| P_u/(f'_c A_g) ≤ −0,50 [sic] | 0,40 I_g |

I_e: momento de inercia efectivo de la sección [mm^4]  
I_g: momento de inercia de la sección bruta [mm^4]  
P_u: esfuerzo axial de diseño [N]  
f’_c: resistencia especificada a la compresión del hormigón [MPa]  
A_g: área bruta de la sección transversal [mm^2]

**Tabla A.9: ARMADURA LONGITUDINAL (2.3.8., R.II.)**

| Ubicación de las secciones | Área armadura longitudinal |
|---|---|
| En cualquier sección | A_{st} ≥ 0,008 A_g; A_{st} ≤ 18 A_g/f_y |
| En zona de empalmes | A_{st} ≤ 24 A_g/f_y |

A_{st}: armadura longitudinal total de columna [mm^2]  
A_g: área bruta de la sección transversal [mm^2]  
f_y: tensión de fluencia especificada de la armadura longitudinal [MPa]

**Tabla A.10: ARMADURA TRANSVERSAL (2.3.9., R.II.)**

| Tipo de estribos | Cuantía volumétrica «ρ_s» o área total efectiva «A_{sh}» | Separación vertical (emplear la menor) |
|---|---|---|
| Circular o en espiral **(2.3.9.1., R.II.)** | $\rho_s = \dfrac{(1{,}30 - \rho_t m)}{2{,}40} \dfrac{A_g}{A_c} \dfrac{f'_c}{f_{yt}} \dfrac{P_u}{\phi f'_c A_g} - 0{,}0084$, con A_g/A_c ≥ 1,20 y ρ_t m < 0,40 | 0,25 Φ_c o 6 d_b |
| Circular o en espiral **(2.3.9.1., R.II.)** | $\rho_s = \dfrac{A_{st}}{110\, d''} \dfrac{f_y}{f_{yt}} \dfrac{1}{d_b}$ | 0,25 Φ_c o 6 d_b |
| Rectangular **(2.3.9.1., R.II.)** | $A_{sh} = \dfrac{(1{,}30 - \rho_t m)}{3{,}30} \dfrac{A_g}{A_c} \dfrac{f'_c}{f_{yt}} \dfrac{P_u}{\phi f'_c A_g} - 0{,}0060\, s\, h''$ [sic], con A_g/A_c ≥ 1,20 y ρ_t m < 0,40 | 0,25 (d_c o h_c) o 6 d_b |

*Nota de transcripción:* en la expresión de A_{sh} falta el factor s h'' en el primer término. La expresión (2.3-18), en el punto 1.5.5, lo incluye.

- **ρ_s**: cuantía volumétrica de estribos circulares o en espiral
- **ρ_t**: cuantía de la armadura longitudinal total de la columna (ρ_t = A_{st}/A_g)
- **m**: relación definida como: m = f_y/(0,85 f'_c)
- **A_g**: área bruta de la sección transversal [mm^2]
- **A_{st}**: armadura longitudinal total de columna [mm^2]
- **A_c**: área del núcleo confinado de hormigón medida desde el perímetro externo de los estribos [mm^2]
- **P_u**: esfuerzo axial de diseño [N]
- **φ**: factor de reducción de resistencia
- **f'_c**: resistencia especificada a la compresión del hormigón [MPa]
- **f_y**: tensión de fluencia especificada de la armadura longitudinal [MPa]
- **f_{yt}**: tensión de fluencia especificada de la armadura transversal [MPa]
- **d''**: diámetro del núcleo confinado de una columna circular medido desde el perímetro externo de los estribos circulares o espirales [mm]
- **d_b**: diámetro de las barras longitudinales [mm]
- **s**: separación de la armadura transversal tomada en dirección paralela al eje longitudinal del elemento [mm]
- **h''**: altura del núcleo confinado de una sección rectangular [mm]
- **d_c**: ancho de la columna [mm]
- **h_c**: altura de la columna, paralela al eje longitudinal de la viga [mm]
- **Φ_c**: diámetro de la columna circular [mm]

**Anclaje de barras traccionadas con ganchos normales**

**f_y = 420 MPa**

**Factor de reducción por recubrimiento:** α_1= 0,7

\* Para barras con d_b ≤ 32mm, con recubrimiento lateral (normales al plano del gancho) ≥ 60mm y con recubrimiento en el extremo del gancho ≥ 50mm

![](figuras/fig-p258-1.jpg)

*Descripción de la figura:* barra de diámetro d_b con gancho a 90° en el extremo. La longitud l_{dh} se mide desde la sección crítica hasta el borde exterior del gancho. El tramo recto después del doblez es ≥ 12 d_b.

**Tabla A.11: l_{dh} [mm]**

| f'_c [MPa] | d_b 10 mm | d_b 12 mm | d_b 16 mm | d_b 20 mm | d_b 25 mm | d_b 32 mm |
|---|---|---|---|---|---|---|
| 20 | 157 | 188 | 250 | 313 | 391 | 501 |
| 25 | **150** | 168 | 224 | 280 | 350 | 448 |
| 30 | **150** | 153 | 204 | 256 | 320 | 409 |
| 35 | **150** | **150** | 189 | 237 | 296 | 379 |
| 40 | **150** | **150** | 177 | 221 | 277 | 354 |
| 45 | **150** | **150** | 167 | 209 | 261 | 334 |

**l_{dh} ≥ 8 d_b; l_{dh} ≥ 150 mm**

$$ l_{dh} = l_{hb}\, \alpha_1;\qquad l_{hb} = 100\, d_b / \sqrt{f'_c} $$

- **l_{dh}**: longitud de anclaje con gancho a 90º [mm]
- **l_{hb}**: longitud básica de anclaje [mm]
- **d_b**: diámetro de las barras longitudinales
- **f'_c**: resistencia especificada a la compresión del hormigón [MPa]

**Anclaje de barras traccionadas con ganchos normales**

**f_y = 420 MPa**

**Factor de reducción por estribos:** α_2= 0,8

\* Para barras con d_b ≤ 32mm, con ganchos confinados vertical u horizontalmente por estribos, separados a lo largo de la longitud total de anclaje, l_{dh}, no más de 3 d_b

![](figuras/fig-p259-1.jpg)

*Descripción de la figura:* barra de diámetro d_b con gancho a 90° en el extremo. La longitud l_{dh} se mide desde la sección crítica hasta el borde exterior del gancho. El tramo recto después del doblez es ≥ 12 d_b.

**Tabla A.12: l_{dh} [mm]**

| f'_c [MPa] | d_b 10 mm | d_b 12 mm | d_b 16 mm | d_b 20 mm | d_b 25 mm | d_b 32 mm |
|---|---|---|---|---|---|---|
| 20 | 179 | 215 | 286 | 358 | 447 | 572 |
| 25 | 160 | 192 | 256 | 320 | 400 | 512 |
| 30 | **150** | 175 | 234 | 292 | 365 | 467 |
| 35 | **150** | 162 | 216 | 270 | 338 | 433 |
| 40 | **150** | 152 | 202 | 253 | 316 | 405 |
| 45 | **150** | **150** | 191 | 239 | 298 | 382 |

l_{dh} ≥ 8d_b; l_{dh} ≥ 150 mm

$$ l_{dh} = l_{hb}\, \alpha_2;\qquad l_{hb} = 100\, d_b / \sqrt{f'_c} $$

l_{dh}: longitud de anclaje con gancho a 90º [mm]  
l_{hb}: longitud básica de anclaje [mm]  
d_b: diámetro de las barras longitudinales  
f’_c: resistencia especificada a la compresión del hormigón [MPa]

**Anclaje de barras traccionadas con ganchos normales**

**f_y = 420 MPa**

**Factor de reducción por recubrimiento:** α_1= 0,7  
**Factor por reducción de estribos:** α_2= 0,8

\* Para barras con d_b ≤ 32mm, con recubrimiento lateral (normales al plano del gancho) ≥ 60mm y con recubrimiento en el extremo del gancho ≥ 50mm

\* Para barras con d_b ≤ 32mm, con ganchos confinados vertical u horizontalmente por estribos, separados a lo largo de la longitud total de anclaje, l_{dh}, no más de 3 d_b

![](figuras/fig-p260-1.jpg)

*Descripción de la figura:* barra de diámetro d_b con gancho a 90° en el extremo. La longitud l_{dh} se mide desde la sección crítica hasta el borde exterior del gancho. El tramo recto después del doblez es ≥ 12 d_b.

**Tabla A.13: l_{dh} [mm]**

| f'_c [MPa] | d_b 10 mm | d_b 12 mm | d_b 16 mm | d_b 20 mm | d_b 25 mm | d_b 32 mm |
|---|---|---|---|---|---|---|
| 20 | **150** | 150 | 200 | 250 | 313 | 401 |
| 25 | **150** | **150** | 179 | 224 | 280 | 358 |
| 30 | **150** | **150** | 164 | 204 | 256 | 327 |
| 35 | **150** | **150** | 151 | 189 | 237 | 303 |
| 40 | **150** | **150** | **150** | 177 | 221 | 283 |
| 45 | **150** | **150** | **150** | 167 | 209 | 267 |

**l_{dh} ≥ 8 d_b; l_{dh} ≥ 150 mm**

$$ l_{dh} = l_{hb}\, \alpha_1 \alpha_2;\qquad l_{hb} = 100\, d_b / \sqrt{f'_c} $$

- **l_{dh}**: longitud de anclaje con gancho a 90º [mm]
- **l_{hb}**: longitud básica de anclaje [mm]
- **d_b**: diámetro de las barras longitudinales
- **f'_c**: resistencia especificada a la compresión del hormigón [MPa]

**Anclaje de barras traccionadas con ganchos normales**

**f_y = 420 MPa**

**Factor de reducción:** α= 1

![](figuras/fig-p261-1.jpg)

*Descripción de la figura:* barra de diámetro d_b con gancho a 90° en el extremo. La longitud l_{dh} se mide desde la sección crítica hasta el borde exterior del gancho. El tramo recto después del doblez es ≥ 12 d_b.

**Tabla A.14: l_{dh} [mm]**

| f'_c [MPa] | d_b 10 mm | d_b 12 mm | d_b 16 mm | d_b 20 mm | d_b 25 mm | d_b 32 mm |
|---|---|---|---|---|---|---|
| 20 | 224 | 268 | 358 | 447 | 559 | 716 |
| 25 | 200 | 240 | 320 | 400 | 500 | 640 |
| 30 | 183 | 219 | 292 | 365 | 456 | 584 |
| 35 | 169 | 203 | 270 | 338 | 423 | 541 |
| 40 | 158 | 190 | 253 | 316 | 395 | 506 |
| 45 | **150** | 179 | 239 | 298 | 373 | 477 |

**l_{dh} ≥ 8 d_b; l_{dh} ≥ 150 mm**

$$ l_{dh} = l_{hb}\, \alpha;\qquad l_{hb} = 100\, d_b / \sqrt{f'_c} $$

- **l_{dh}**: longitud de anclaje con gancho a 90º [mm]
- **l_{hb}**: longitud básica de anclaje [mm]
- **d_b**: diámetro de las barras longitudinales
- **f'_c**: resistencia especificada a la compresión del hormigón [MPa]

**Anclaje de barras conformadas sometidas a tracción**

**f_y = 420 MPa**

\* Separación libre entre barras que se empalman o anclan ≥ d_b  
\* Recubrimiento libre ≥ d_b  
\* Estribos a lo largo de l_d ≥ que el mínimo reglamentario  
\* Separación libre entre barras que se empalman o anclan ≥ 2d_b y el recubrimiento libre ≥ d_b

**l_d: longitud de anclaje [mm]**

**Tabla A.15: Barras superiores**

| f'_c [MPa] | d_b 10 mm | d_b 12 mm | d_b 16 mm | d_b 20 mm | d_b 25 mm | d_b 32 mm |
|---|---|---|---|---|---|---|
| 20 | 590 | 700 | 940 | 1470 | 1830 | 2340 |
| 25 | 520 | 630 | 840 | 1310 | 1640 | 2100 |
| 30 | 480 | 570 | 770 | 1200 | 1500 | 1910 |
| 35 | 440 | 530 | 710 | 1110 | 1380 | 1770 |
| 40 | 410 | 500 | 660 | 1040 | 1290 | 1660 |
| 45 | 390 | 470 | 630 | 980 | 1220 | 1560 |

**Tabla A.16: Barras inferiores**

| f'_c [MPa] | d_b 10 mm | d_b 12 mm | d_b 16 mm | d_b 20 mm | d_b 25 mm | d_b 32 mm |
|---|---|---|---|---|---|---|
| 20 | 450 | 540 | 720 | 1130 | 1410 | 1800 |
| 25 | 400 | 480 | 650 | 1010 | 1260 | 1610 |
| 30 | 370 | 440 | 590 | 920 | 1150 | 1470 |
| 35 | 340 | 410 | 550 | 850 | 1060 | 1360 |
| 40 | 320 | 380 | 510 | 800 | 1000 | 1280 |
| 45 | 300 | 360 | 480 | 750 | 940 | 1200 |

$$ \dfrac{l_d}{d_b} = \dfrac{12 f_y \alpha\beta\lambda}{25 \sqrt{f'_c}} \quad \text{para } d_b \leq 16;\qquad \dfrac{l_d}{d_b} = \dfrac{3 f_y \alpha\beta\lambda}{5 \sqrt{f'_c}} \quad \text{para } d_b \leq 16\ \text{[sic]} $$

*Nota de transcripción:* la segunda expresión es para d_b > 16: es la que reproduce los valores de las tablas A.15 y A.16 para d_b de 20, 25 y 32 mm.

f'_c: resistencia especificada a la compresión del hormigón [MPa]  
d_b: diámetro de las barras longitudinales [mm]  
α = 1,3; 1,0 (factor por ubicación de la armadura)  
β = 1,0 (factor por revestimiento)  
λ = 1,0 (factor por hormigón de agregado liviano)

**Anclaje de barras conformadas sometidas a tracción**

**f_y = 420 MPa**

**\*Otros casos**

**l_d: longitud de anclaje [mm]**

**Tabla A.17: Barras superiores**

| f'_c [MPa] | d_b 10 mm | d_b 12 mm | d_b 16 mm | d_b 20 mm | d_b 25 mm | d_b 32 mm |
|---|---|---|---|---|---|---|
| 20 | 880 | 1050 | 1410 | 2200 | 2750 | 3520 |
| 25 | 790 | 940 | 1260 | 1970 | 2460 | 3140 |
| 30 | 720 | 860 | 1150 | 1790 | 2240 | 2870 |
| 35 | 660 | 800 | 1060 | 1660 | 2080 | 2660 |
| 40 | 620 | 750 | 990 | 1550 | 1940 | 2490 |
| 45 | 590 | 700 | 940 | 1470 | 1830 | 2340 |

**Tabla A.18: Barras inferiores**

| f'_c [MPa] | d_b 10 mm | d_b 12 mm | d_b 16 mm | d_b 20 mm | d_b 25 mm | d_b 32 mm |
|---|---|---|---|---|---|---|
| 20 | 680 | 810 | 1080 | 1690 | 2110 | 2700 |
| 25 | 600 | 730 | 970 | 1510 | 1890 | 2420 |
| 30 | 550 | 660 | 880 | 1380 | 1730 | 2210 |
| 35 | 510 | 610 | 820 | 1280 | 1600 | 2040 |
| 40 | 480 | 570 | 770 | 1200 | 1490 | 1910 |
| 45 | 450 | 540 | 720 | 1130 | 1410 | 1800 |

$$ \dfrac{l_d}{d_b} = \dfrac{18 f_y \alpha\beta\lambda}{25 \sqrt{f'_c}} \quad \text{para } d_b \leq 16;\qquad \dfrac{l_d}{d_b} = \dfrac{9 f_y \alpha\beta\lambda}{10 \sqrt{f'_c}} \quad \text{para } d_b \leq 16\ \text{[sic]} $$

*Nota de transcripción:* la segunda expresión es para d_b > 16: es la que reproduce los valores de las tablas A.17 y A.18 para d_b de 20, 25 y 32 mm.

f'_c: resistencia especificada a la compresión del hormigón [MPa]  
d_b: diámetro de las barras longitudinales [mm]  
α = 1,3; 1,0 (factor por ubicación de la armadura)  
β = 1,0 (factor por revestimiento)  
λ = 1,0 (factor por hormigón de agregado liviano)
