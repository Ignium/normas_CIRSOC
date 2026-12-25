# Ejemplo 8. Unión abulonada sometida a corte y flexión

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 35–38.*

**EJEMPLO N°8**

Unión abulonada sometida a corte y flexión.  
Aplicación Capítulos C y J.

**Enunciado**

Verificar la unión de una placa vertical de 300x180x15,9 mm abulonada a la columna armada doble te de 350x180x12.7 mm. La placa tiene soldado un perfil PNI180 que está solicitado a una carga P_u = 75 kN ubicada a una distancia e = 500 mm del borde externo del ala de la columna (ver Figura Ej.8-1). Los perfiles y la chapa tienen acero de F_y = 235 MPa y F_u= 370 MPa. Los bulones son tipo ISO 8.8, con rosca excluida del plano de corte y agujeros normales. La disposición y diámetro de bulones se indica en la Figura Ej.8-2. La unión es de tipo aplastamiento.

![](figuras/fig-p035-1.jpg)

*Descripción de la figura:* placa vertical de 300 mm × 180 mm × 15,9 mm abulonada al ala (180 mm de ancho y 12,7 mm de espesor) de una columna doble Te de 350 mm de altura; la placa lleva soldado un PNI 180 (ala de 82 mm) que recibe la carga $P_u$ a $e$ = 500 mm. Planta, vista frontal y vista lateral. Dimensiones en mm.

**Figura Ej. 8-1**

**DETALLE UNIÓN**  
**ABULONADA**

![](figuras/fig-p035-2.jpg)

*Descripción de la figura:* placa de 180 mm × 300 mm con seis bulones en dos columnas separadas 100 mm (40 mm a cada borde lateral) y tres filas separadas 110 mm (40 mm a los bordes superior e inferior). El eje de gravedad pasa por la fila central.

Bulones ISO 8.8  
Diámetro = 16 mm  
Cantidad: 6

**Figura Ej. 8-2**

De acuerdo a la Sección C.2.1, se determinan las solicitaciones requeridas para la unión abulonada.

El momento M_u = P_u. e = 75 x 50 x 10^{-2} = 37,5 kNm.  
y el corte V_u = P_u = 75 kN.

De acuerdo a la Figura Ej.8-2 se verifican las distancias mínimas y máximas al borde (se supone bordes cortados mecánicamente) y las separaciones máximas y mínimas entre bulones (ver Secciones J.3.3, J.3.4 y J.3.5).

Se determinan las distancias máximas y mínimas (Sección J.3.3., J.3.4 y J.3.5)  
s_{min}= 3.d = 3 x 1,6 = 4,8 cm = 48 mm  
s_{máx} = 24 x 12,7 = 304,8 mm ó < 300 mm  
d_{bmin} = 1,75. d = 1,75 x 1,6 = 28 mm  
d_{bmax} = 12 x 12,7 = 152,4 mm ó < 150 mm.

Se verifican a continuación  
s_1 = 100 mm > 48 mm VERIFICA  
s_2 = 110 mm < 300 mm VERIFICA  
d_b = 40 mm > 28 mm VERIFICA  
d_b = 40 mm < 150 mm VERIFICA

De acuerdo a Sección J.1.1., utilizando el Análisis Elástico Lineal se determinan las solicitaciones requeridas en los bulones.

La fuerza de corte por bulón es: P_V = V_u / 6 = 75 / 6 = 12,5 kN

El momento tracciona los bulones superiores y comprime la chapa. Se puede tomar, según la figura, la fuerza en cada bulón traccionado:

![](figuras/fig-p036-1.jpg)

*Descripción de la figura:* equilibrio de la unión: la tracción T en la fila superior de bulones y la compresión C, resultante de un diagrama triangular de 15 cm de altura, separadas 21 cm (11 cm de T al eje de gravedad y 10 cm del eje a C).

$$ T_{M} = \dfrac{37{,}5 \times 100}{2 \times 21} = 89{,}3 \text{ kN} $$

**Figura Ej.8-3**

Se verificará el bulón más solicitado a tracción y corte en unión de tipo APLASTAMIENTO.

- Resistencia a tracción (Sección J.3.7.)

La Rsistencia de Dseño a tracción de un bulón sometido a corte y tracción combinados es

R_d = φ. F'_{n t}. A_b. 0,1

dónde φ = 0,75  
F'_{nt} = resistencia nominal a tracción según tabla J.3.6., en función de f_v (tensión de corte Requerida mayorada)  
A_b = área del bulón = 2,01 cm^2

La tensión requerida al corte es (sección circular maciza):

$$ f_{v} = \dfrac{P_{V}}{A_{b} \cdot 10^{-1}} = \dfrac{12{,}5}{2{,}01 \times 0{,}1} = 62{,}20 \text{ MPa} $$

De acuerdo a Tabla J.3.5, para bulones tipo 8.8 ISO, con rosca excluida de los planos de corte, la tensión F'_{nt} es igual a:

F'_{nt} = (806 – 2,0. f_v) = 806-2x62,20 = 681,6 MPa > 620 MPa, por lo tanto F'_{nt} = 620 MPa

Entonces R_d = 0,75 x 620 x 2,01 x 0,1 = 93,4 kN > T_M = 89,3 kN VERIFICA

- La Resistencia de Diseño a corte por bulón es (Sección J.3.6.)

R_d = φ. R_n = φ. F_{nv}. A_b .0,1 Ec. (J.3-1)  
De tabla J.3.2: φ = 0,75 y F_{nv} = 415 MPa  
El área del bulón es A_b=2,01 cm^2

R_d = 0,75 x 415 x 2,01 x 0,1 = 62,56 kN por bulón (Ej. 8-1)

- La Resistencia de Diseño al Aplastamiento de la chapa en los agujeros (ver Sección J.3.10.) es:

Por ser los agujeros normales y al considerar en el proyecto la deformación alrededor del agujero para cargas de servicio (deformación no permitida), se adopta la siguiente ecuación (Sección J.3.10(a))

R_d = φ.R_n φ = 0,75  
R_n = 1,2. L_c. t. F_u. 0,1 ≤ 2,4. d. t. F_u. 0,1 por cada bulón Ec.(J.3-6a)

El menor espesor de la chapa es t = 1,27 cm

R_n = 1,2x(4 – 1,8x0,5 )x1,27x370x0,1 = 174,8 kN < 180,44 = 2,4x1,6x1,27x370x0,1

R_d = 0,75x174,8 = 131,1 kN (Ej. 8-2)

La Resistencia efectiva de cada bulón es la menor entre la Resistencia al corte y la Resistencia al aplastamiento de la chapa

De (Ej. 8-1) y (Ej. 8-2) R_d = 62,56 kN > 12,5 kN VERIFICA
