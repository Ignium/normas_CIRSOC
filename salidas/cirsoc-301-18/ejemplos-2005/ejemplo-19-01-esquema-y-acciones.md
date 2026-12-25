# Ejemplo 19 (nave con entrepiso), parte 1: esquema estructural y análisis de acciones

> **Atención: edición 2005.** Estos ejemplos y tablas aplican el CIRSOC 301-**2005** (basado en AISC LRFD 1999), reemplazado por el CIRSOC 301-2018. Los números de sección, tabla y ecuación citados son los de 2005 y no coinciden con los de 2018. También cambiaron fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo. En el Ejemplo 19 el factor de carga de viento es 1,3.

*Ejemplos de Aplicación del CIRSOC 301-2005 (2005), páginas 1–8.*

EJEMPLO N° 19

**Enunciado**

Realizar el diseño y cálculo de una nave con entrepiso.

**Esquema estructural**

La estructura (ver Figura Ej. 19-1, Ej.19-2, Ej.19-3 y Ej.19-4) presenta en dirección E-O pórticos hiperestáticos P_1 y P_2 con capacidad resistente a fuerzas horizontales (pórticos no arriostrados) y pórticos hipostáticos P_3 (pórticos arriostrados) estabilizados por vigas longitudinales de contraviento (sistema horizontal) que transmiten las acciones horizontales a los pórticos P_2 (sistema vertical).  
En dirección N-S las acciones horizontales son tomadas por vigas transversales de contraviento en el plano del techo y por el entrepiso rígido en su plano (sistema horizontal) y llevadas a los planos laterales formados por pórticos P_4 y P_5 (arriostrados en su plano). Para hacer el entrepiso rígido en su plano se deberá unir adecuadamente el entablonado a las vigas secundarias VE_2 y VE_4.  
Las acciones verticales y horizontales llegan a los planos resistentes (pórticos) a través del sistema formado por:  
a- Chapas de cerramiento y correas para techo y cerramientos laterales.  
b- Entablonado y vigas secundarias para el entrepiso.

**Desarrollo del ejemplo**

En el ejemplo se dimensionan:  
a- La correa de techo CoT_3 y la viga secundaria del entrepiso.  
b- Las vigas y columnas del pórtico P_2.  
c- La base de la columna C_7 – C_9 (Pórtico P_2).  
d- La columna central del Pórtico P_1  
e- La columna del pórtico P_3.

**Esquemas estructurales**

![](figuras/fig-p181-1.jpg)

*Descripción de la figura:* planta de techo de 1680 cm (E-O) × 4000 cm (N-S), con voladizos de 100 cm en los extremos N y S. Pórticos cada 500 cm, de norte a sur: P1 (C1, C3; viga VT1), P1 (C4, C6; VT2), P2 (C7, C9; VT3), P3 (C10, C11; VT4) tres veces, P2 (C7, C9; VT3), P1 (C4, C6; VT2) y P1 (C1, C3; VT1). Correas cada 140 cm: CoT1 en el borde, CoT2 y CoT3. Contravientos transversales CV1 en los dos módulos extremos, en todo el ancho, y longitudinales CV2 de 420 cm de ancho junto a los lados E y O, entre los dos pórticos P2. Pórticos P4 en los módulos extremos y P5 en los centrales, en los planos laterales.

**Planta de Techo (dimensiones en cm) Figura Ej.19-1**

![](figuras/fig-p182-1.jpg)

*Descripción de la figura:* planta del entrepiso de 1680 cm × 4000 cm. Hay entrepiso en los dos módulos de 500 cm de cada extremo; los 2000 cm centrales quedan sin entrepiso. Vigas principales VE1 (C1–C2–C3), VE3 (C4–C5–C6) y VE5 (C7–C8–C9); vigas secundarias VE2 en los bordes y VE4 cada 140 cm, con entablonado. Las columnas centrales C2, C5 y C8 están a mitad de la luz.

**Planta de entrepiso (Dimensiones en cm) Figura Ej.19-2**

**Vista Lateral**  
**(Estructura de fachada lateral)**

![](figuras/fig-p183-1.jpg)

*Descripción de la figura:* vista lateral con las alturas 450, 350 y 230 cm (total 1030 cm), arriostrada en cruz en los pórticos P4 (módulos extremos) y P5 (dos módulos centrales). Pórtico P1: viga reticulada VT1 (VT2) de 150 cm de altura en el centro, viga de entrepiso VE1 (VE3) a 450 cm, columnas C1 (C4), C2 (C5) y C3 (C6) articuladas en la base. Pórtico P2: VT3, VE5 a 450 cm y columnas C7 y C9 empotradas, C8 central. Pórtico P3: VT4 sobre columnas C10 y C11 de 800 cm, articuladas. Luces de 840 + 840 cm. Vista frontal: fachada con dos niveles y columnas C1, C2 y C3.

**Figura Ej.19-3**  
**(Dimensiones en cm)**

**ANÁLISIS DE ACCIONES GRAVITATORIAS (valores nominales según CIRSOC 101)**

**Para Correa de Techo**

- Cubierta
- Chapa calibre N°22 (c/accesorios) 0,07 kN/m^2
- Aislación 0,02 kN/m^2
- Cielorraso de Durlock 0,15 kN/m^2
- Instalación 0,05 kN/m^2

0,29 kN/m^2

- Peso propio correa 0,049 kN/ml → 0,035 kN/m^2
- Sobrecarga útil 0,30 kN/m^2

**Para vigas secundarias de entrepiso**

- Peso propio entablonado 0,5 kN/m^2
- Peso propio perfiles 0,22 kN/ml
- Sobrecarga 5 kN/m^2

**ANÁLISIS DE ACCIONES DEBIDAS AL VIENTO**  
**(Valores nominales de acuerdo al CIRSOC 102).**

Presión dinámica de cálculo q_z= 0,65 kN/m^2

Coeficiente de presión “c” según Figura Ej.19-4

![](figuras/fig-p184-1.jpg)

*Descripción de la figura:* coeficientes de presión según la dirección del viento, en las paredes (planta) y en los faldones (corte):

| Viento | Barlovento | Sotavento | Paredes paralelas al viento | Faldones |
|---|---|---|---|---|
| S-N | 1,00 (presión) | 0,75 (succión) | 0,75 y 0,75 (succión) | 0,65 y 0,65 (succión) |
| O-E | 1,10 (presión) | 0,80 (succión) | 0,80 y 0,80 (succión) | 0,90 y 0,60 (succión) |

**Figura Ej.19-4**

**Resolución estática de vigas de contraviento**

A continuación se plantean los esquemas estáticos de las vigas de contraviento y se los resuelve mediante análisis estructural

**Contraviento CV_1 (transversal)**

Se ubica en los extremos N y S sobre la planta de techo.  
El esquema estático es el siguiente:

![](figuras/fig-p185-1.jpg)

*Descripción de la figura:* planta del contraviento CV1: reticulado de 4 × 420 cm y 500 cm de altura entre VT1 y VT2, con diagonales T1, montantes CoT1 y CoT3, fuerzas P2, P3 y P2 en los nudos interiores de VT1 y reacciones $R_A$ en los extremos de VT2. Vista de frente: altura de influencia sobre el nivel de entrepiso de 500 cm en el borde, 520 y 540 cm en los límites de la faja y 580 cm en la cumbrera (cordón superior VT1).

**Figura Ej.19-5**

Se obtienen las fuerzas debidas al viento que presionan o succionan la fachada frontal

- Para viento S-N (↑) (presión) (c=1)

$$ P_{2} = 1 \cdot \dfrac{5{,}4\text{m}}{2} \cdot 4{,}2\text{m} \cdot 0{,}65\text{ kN/m}^{2} = 7{,}37\text{kN} $$

$$ P_{3} = 1 \cdot \dfrac{5{,}7\text{m}}{2} \cdot 4{,}2\text{m} \cdot 0{,}65\text{ kN/m}^{2} = 7{,}78\text{kN} $$

- Para viento N-S (↓) (succión) (c=0,75)

P_2 = 0,75 ⋅ 7,37 = 5,53 kN  
P_3 = 0,75 ⋅ 7,78 = 5,84 kN

- Para viento E-O (↓) (succión) (c=0,8)

P_2 = 0,8 ⋅ 7,37 = 5,90 kN  
P_3 = 0,8 ⋅ 7,78 = 6,22 kN

Resolviendo el sistema estático de la viga de contraviento mediante análisis estructural (Capítulo C), se obtienen las siguientes solicitaciones nominales.

| Elemento | Viento S-N | Viento N-S | Viento E-O |
|---|---|---|---|
| CoT_1 (kN) | -11,26 | -8,45 | -9,01 |
| T_1 (kN) | 14,75 | 11,03 | 11,77 |
| CoT_3 (kN) | -11,26 | -8,45 | -9,01 |
| VT_1 (kN) | -12,73 | 7,10 | 7,57 |
| VT_2 (kN) | 9,46 | -9,55 | -10,18 |
| R_A (kN) | 11,26 | 8,45 | 9,01 |
| M_m (kN.m) | 63,63 | 47,72 | 50,91 |

Al encontrarse la viga de contraviento CV_1 sobre el faldón, aparece un efecto espacial que trata de volcar la viga. Se genera entonces como reacción al momento de vuelco, fuerzas en las columnas de los dos pórticos extremos que equilibran el momento de vuelco. Además se generan esfuerzos en los cordones superiores e inferiores de las cabriadas de dichos pórticos como resultado del equilibrio estático. (Ver Figura Ej. 19-6)

![](figuras/fig-p186-2.jpg)

*Descripción de la figura:* perspectiva de los dos pórticos extremos, separados 500 cm, con las fuerzas P2, P3 y P2 en los nudos de la viga de contraviento y las fuerzas F, de sentido contrario, en las columnas. $d_3$ = 80 cm y $d_2$ = 40 cm; $M = (P_3 \cdot d_3 + P_2 \cdot d_2 \cdot 2)$; F = M/5 m.

**Figura Ej.19-6**

Como estamos analizando el pórtico interior, la fuerza F será de succión cuando el viento succione sobre la cara frontal (más desfavorable).

- Para viento N-S (c=0,75)

M=5,84. 0,8 + 5,53. 0,4. 2 = 9,10 kN.m  
F=9,70 [sic: M = 9,10] / 5=1,82 kN (↑)

- Para viento E-O (c=0,80)

M=6,22. 0,8 + 5,9. 0,4. 2 = 9,70 kN.m  
F=9,70 / 5 = 1,94 kN (↑)

**Contraviento CV_2 (longitudinal)**

Se encuentra sobre la fachada lateral en el plano de techo y lleva los esfuerzos horizontales de los pórticos hiperestáticos P_2. El esquema estático es el siguiente:

![](figuras/fig-p187-1.jpg)

*Descripción de la figura:* planta del contraviento CV2: reticulado de 4 × 500 cm y 420 cm de altura entre CoT3 y CoT1, con diagonales T2 y montantes VT3, VT4, VT4, VT4 y VT3; tres fuerzas P1 en los nudos interiores y reacciones $R_A$ en los extremos. Diagrama de momentos poligonal con el máximo $M_c$ en el centro.

**Figura Ej.19-7**

Se obtienen las fuerzas en las correas debidas al momento que resulta de las fuerzas que presionan o succionan sobre las paredes laterales.

- Para viento O-E (en contraviento O)

P_1 = (4 + 1,5). 5. 1,1. 0,65 = 19,66 kN (↑) presión  
M_c = 196,6 kN.m  
VT_4 = 29,49 kN  
CoT_3 = + 35,11 kN  
CoT_1 = - 46,81 kN  
R_A = 29,49 kN

Para viento O-E (en contraviento E)  
P_1 = (4 + 1,5). 5. 0,8. 0,65 = 14,30 kN (↑) succión  
M_c = 143 kN.m  
VT_4 = 21,45 kN  
CoT_3 = - 34,04 kN  
CoT_1 = 25,54 kN  
R_A= 21,45 kN

![](figuras/fig-p187-2.jpg)

*Descripción de la figura:* fuerza P1 en la cabeza de las columnas C10, de 800 cm más 150 cm de altura de la viga, separadas 500 cm.

**Figura Ej.19-8**
