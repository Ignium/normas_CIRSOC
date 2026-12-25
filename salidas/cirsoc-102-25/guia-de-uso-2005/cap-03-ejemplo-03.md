# 3.3. Ejemplo 3. Edificio en altura para oficinas

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 32–42.*

![](figuras/fig-p032-1.jpg)

*Descripción de la figura:* edificio prismático de 30 m × 60 m en planta y 48 m de altura total, con parapeto de 1 m.

**Figura 3.5. Dimensiones del edificio.**

En este ejemplo se determinarán las presiones de viento para un edificio de oficinas estándar, que se muestra en la Figura 3.5. Los datos disponibles son:

Ubicación: Ciudad de la Provincia de Buenos Aires.  
Topografía: Plana.  
Terreno: Suburbano.  
Dimensiones: 30 m x 60 m en planta.  
Altura de la cubierta: 47 m, con 1 m de parapeto adicional. Cubierta plana.  
Configuración Estructural: Pórticos de hormigón armado en ambas direcciones.  
Las losas de entrepisos y de cubierta se comportan como rígidas en su plano.  
Frecuencia natural fundamental mayor que 1 Hz. (Así se estima cuando la relación altura/menor dimensión horizontal es menor que cuatro).  
Revestimientos: Montantes para paneles vidriados de 3,3 m de luz entre losas, y espaciados 1,50 m.  
Los paneles de vidrio son de 1,50 m de ancho y 1,65 m de altura y son resistentes al impacto de proyectiles en los 18 m más bajos.

**Tipo de exposición y clasificación del edificio**

El edificio se ubica en el área suburbana, por lo tanto le corresponde el tipo de exposición B según el artículo 5.6. Se trata de un edificio de oficinas, y no se considera esencial albergar a 300 personas en un área del mismo. En consecuencia, es apropiada la Categoría II según la Tabla A-1.

**Velocidad básica del viento**

La elección de la velocidad básica del viento se extrae del artículo 5.4. de este Reglamento, y corresponde en el presente caso adoptar V = 46 m/s, según la Figura 1.

**Presión dinámica**

La expresión para determinar la presión dinámica es:

**q_z = 0,613 K_z K_{zt} K_d V^2 I**

Para este ejemplo, K_z se obtiene de la Tabla 5 (Caso 2, Exposición B), K_{zt} = 1,0 (terreno plano), en tanto que I = 1,0 para edificios de Categoría II (Tabla 1). K_d = 0,85 para edificios, de la Tabla 6. Sustituyendo en la expresión resulta:

q_z = 0,613 x 1,0 x 0,85 x 46^2 x 1,0 Kz = 1103 K_Z N/m^2

Los valores de K_z y las presiones dinámicas resultantes se llevaron a la Tabla siguiente. La presión dinámica a la altura media de cubierta q_h es 1235 N/m^2.

**Presiones dinámicas K_z**

| Altura (m) | K_z | q_z (N/m^2) |
|---|---|---|
| 0-5 | 0,59 ⁽*⁾ | 650 |
| 10 | 0,72 | 794 |
| 15 | 0,81 | 893 |
| 25 | 0,93 | 1025 |
| 35 | 1,03 | 1136 |
| Cubierta 47 | 1,12 | 1235 |
| Parapeto 48 | 1,13 | 1246 |

**Nota:** ⁽*⁾ Para C&R (caso 1), z ≤ 10 m, K_z = 0,72, q_z = 794 N/m^2

**Presiones de viento de diseño para el SPRFV**

Las expresiones para determinar las presiones de diseño en edificios están dadas en el artículo 5.12.2. de este Reglamento. La expresión para el SPRFV (el edificio no es flexible) es:

**p = q GC_p – q_i (GC_{pi})**

siendo

q = q_z para paredes a barlovento, a la altura z sobre el terreno.  
q = q_h para paredes a sotavento, paredes laterales y cubierta, a la altura h.

q_i = q_h para paredes a barlovento, paredes laterales, paredes a sotavento y cubierta de edificios cerrados y para la evaluación de la presión interna negativa en edificios parcialmente cerrados.  
q_i = q_z para la evaluación de la presión interna positiva en edificios parcialmente cerrados donde la altura z está definida como el nivel de la abertura más elevada del edificio que puede afectar la presión interna positiva. Para edificios ubicados en regiones donde se pueda dar el arrastre de partículas por el viento, el vidriado en los 20 m inferiores que no sea resistente a impacto o esté protegido con una cubierta resistente a impacto, se debe tratar como una abertura de acuerdo con el artículo 5.9.3. Para la evaluación de la presión interna positiva, q_i se puede calcular conservativamente a la altura h (q_i = q_h).

G factor de efecto de ráfaga del artículo 5.8.  
C_p coeficiente de presión externa de la Figura 3 ó de la Tabla 8.  
GC_{pi} coeficiente de presión interna de la Tabla 7.

**Factor de efecto de ráfaga G**

Las dimensiones de este edificio, con h / (ancho menor) = 1,6 < 4, indican que se trata de una estructura rígida.

$$ G = 0{,}925 \left\{ \frac{1 + 1{,}7 \, g_Q \, I_{\bar z} \, Q}{1 + 1{,}7 \, g_V \, I_{\bar z}} \right\} \tag{2} $$

g_Q = g_V = 3,4 (artículo 5.8.1.)

$$ \bar z = 0{,}6 \times 47 = 28{,}20 \text{ m} \quad \text{(controla)} $$

$$ \bar z > z_{min} = 9{,}20 \text{ m} \quad \text{(Tabla 4)} $$

$$ c = 0{,}30 \; ; \quad \ell = 98 \text{ m} \; ; \quad \bar\varepsilon = 1/3 \quad \text{(Tabla 4)} $$

$$ I_{\bar z} = c \left( \frac{10}{\bar z} \right)^{1/6} = 0{,}30 \left( \frac{10}{28{,}20} \right)^{1/6} = 0{,}25 $$

$$ L_{\bar z} = \ell \left( \frac{\bar z}{10} \right)^{\bar\varepsilon} = 98 \left( \frac{28{,}20}{10} \right)^{1/3} = 138{,}46 $$

$$ Q = \sqrt{\frac{1}{1 + 0{,}63 \left( \dfrac{B + h}{L_{\bar z}} \right)^{0{,}63}}} \tag{4} $$

B = 30 m (el valor menor conduce a un G mayor)

$$ Q = \sqrt{\frac{1}{1 + 0{,}63 \left( \dfrac{30 + 47}{138{,}46} \right)^{0{,}63}}} = 0{,}83 $$

$$ G = 0{,}925 \left\{ \frac{1 + 1{,}7 \times 3{,}4 \times 0{,}25 \times 0{,}83}{1 + 1{,}7 \times 3{,}4 \times 0{,}25} \right\} = 0{,}83 $$

**Coeficientes de presión externa C_p para paredes**

Los valores de este coeficiente para las diversas superficies de paredes se obtienen de la Figura 3.

El coeficiente de presión para paredes a barlovento es 0,8.  
El coeficiente de presión para paredes laterales es –0,7.  
El coeficiente de presión para paredes a sotavento es una función de la relación L/B.  
Para viento normal a la cara de 60 m de ancho es L/B = 30/60 = 0,5, y en consecuencia, el coeficiente de presión a sotavento es -0,5.  
Para viento paralelo a la misma cara, L/B = 60/30 = 2,0, por lo cual el coeficiente de presión en la pared a sotavento es -0,3.

**Coeficientes de presión C_p para paredes**

| Superficie | Dirección del viento | L/B | C_p |
|---|---|---|---|
| Pared a barlovento | Todas | Todas | 0,80 |
| Pared a sotavento | ⊥ a la cara de 60 m | 0,5 | -0,50 |
| Pared a sotavento | ∥ a la cara de 60 m | 2,0 | -0,30 |
| Paredes laterales | Todas | Todas | -0,70 |

Coeficiente de presión externa C_p para cubierta (viento normal a la cara de 60 m)

Para h/L = 47/30 ≅ 1,6 > 1,0, y θ < 10º, se especifican dos zonas:  
0 a h/2, C_p = -1,3  
\> h/2, C_p = -0,7

El coeficiente C_p = -1,3 se puede reducir con el área sobre la cual se aplica:

Area = 60 x 23,5 = 1410 m^2  
Factor de reducción = 0,8  
C_p reducido = 0,8 x (-1,3) = -1,04

**Coeficientes de presión C_p para cubierta**

| Distancia desde el borde de referencia | C_p |
|---|---|
| 0 hasta h/2 | -1,04 |
| > h/2 | -0,70 |

**Nota:** h = 47 m

Coeficiente de presión externa C_p para cubierta (viento paralelo a la cara de 60 m)

Para h/L = 47/60 ≅ 0,8, es necesario interpolar en la Figura 3

**Coeficientes C_p para cubierta**

| Distancia desde el borde a barlovento | h/L ≤ 0,5 | h/L = 0,8 | h/L ≥ 1,0 |
|---|---|---|---|
| 0 hasta h/2 | -0,90 | -0,98 | -1,04 |
| h/2 hasta h | -0,90 | -0,78 | -0,70 |
| h hasta 2h | -0,50 | -0,62 | -0,70 |

**Coeficientes de presión interna (GC_{pi})**

Los valores de GC_{pi} para edificios se obtienen de la Tabla 7.

Se supone que las aberturas se distribuyen uniformemente en las paredes. En consecuencia, de la Tabla 7:

GC_{pi} = ± 0,18

**Presiones netas para el SPRFV**

p = q GC_p – q_i (GC_{pi}) (artículo 5.12.2.1.)

Cálculo para la pared a barlovento, a 10 m, viento normal a la cara de 60 m

p = 794 x 0,83 x 0,80 – 1235 x (± 0,18)  
p = 305 N/m^2 con presión interna positiva  
p = 750 N/m^2 con presión interna negativa, (succión)

Cálculo para la cubierta, para 0-23,5 m desde el borde, viento normal a la cara de 60 m

p = 1235 x 0,83 x (-1,04) – 1235 x (± 0,18)  
p = -1288 N/m^2 con presión interna positiva  
p = -844 N/m^2 con presión interna negativa

**Presiones netas para el SPRFV: Viento normal a la cara de 60 m**

| Superficie | z (m) | q (N/m^2) | C_p | Presión externa | Presión neta (N/m^2) con (+GC_{pi}) | Presión neta (N/m^2) con (-GC_{pi}) |
|---|---|---|---|---|---|---|
| Pared a barlovento | 0-5 | 650 | 0,80 | 432 | 210 | 654 |
| Pared a barlovento | 10 | 794 | 0,80 | 527 | 305 | 749 |
| Pared a barlovento | 15 | 893 | 0,80 | 593 | 371 | 815 |
| Pared a barlovento | 25 | 1025 | 0,80 | 681 | 459 | 903 |
| Pared a barlovento | 35 | 1136 | 0,80 | 754 | 532 | 976 |
| Pared a barlovento | 47 | 1235 | 0,80 | 820 | 598 | 1042 |
| Pared a sotavento | Todas | 1235 | -0,50 | -513 | -735 | -291 |
| Paredes laterales | Todas | 1235 | -0,70 | -718 | -940 | -496 |
| Cubierta | 0-23,5 ⁽*⁾ | 1235 | -1,04 | -1066 | -1288 | -844 |
| Cubierta | 23,5-30,0 | 1235 | -0,70 | -718 | -940 | -496 |

**Notas:** ⁽*⁾ Distancia al borde a barlovento

q_h = 1235 N/m^2, G = 0,83, (GC_{pi}) = ± 0,18

**Carga de parapeto sobre el SPRFV**

Para la contribución de la carga de parapeto al SPRFV, éste se puede considerar como una estructura de cartel a nivel del terreno.

Coeficiente de fuerza para ν = 1,0/60,0 < 3,0, C_f = 1,2 (Tabla 11)

Para edificios abiertos y otras estructuras la expresión se presenta en el artículo 5.13:

**F = q_z GC_f A_f**

Nota: para carteles k_d = 0,85; por lo tanto q_z = 1246 N/m [sic: N/m^2]

Si para A_f se considera 1 m de ancho por 1 m de altura:

F = 1246 x (0,83) (1,2)(1,0) = 1241 N/m

Esta fuerza se debe aplicar sobre los parapetos a barlovento y a sotavento.

Para el diseño del parapeto se deben consultar las cargas sobre las componentes y revestimientos.

![](figuras/fig-p038-1.jpg)

*Descripción de la figura:* corte por el lado de 30 m, con el viento desde la izquierda. Cotas: 5, 10, 15, 25, 35, 47 m (cubierta) y 48 m (parapeto).

- Pared a barlovento, hacia adentro: 210 N/m^2 (0 a 5 m), 305 (5 a 10 m), 371 (10 a 15 m), 459 (15 a 25 m), 532 (25 a 35 m) y 598 (35 a 47 m).
- Pared a sotavento, hacia afuera: 735 N/m^2 en toda la altura.
- Cubierta, hacia arriba: 1288 N/m^2 en los primeros 23,50 m desde el borde a barlovento y 940 N/m^2 en el resto.
- Parapetos: 1241 N/m en cada uno, en la dirección del viento.

**Notas**

1.- Se puede considerar una carga similar con presión interna negativa (succión) que producirá un levantamiento reducido de la cubierta y no afectará el corte total horizontal.  
2.- Los intervalos para la distribución de la carga sobre la pared a barlovento son idénticos a los de q_z.

**Figura 3.6. Presiones netas para SPRFV con viento normal a la cara de 60 m y presión interna positiva.**

**Presiones netas para el SPRFV: Viento paralelo a la cara de 60 m**

| Superficie | z (m) | q (N/m^2) | C_p | Presión externa | Presión neta (N/m^2) con (+GC_{pi}) | Presión neta (N/m^2) con (-GC_{pi}) |
|---|---|---|---|---|---|---|
| Pared a barlovento | 0-5 | 650 | 0,80 | 432 | 210 | 654 |
| Pared a barlovento | 10 | 794 | 0,80 | 527 | 305 | 749 |
| Pared a barlovento | 15 | 893 | 0,80 | 593 | 371 | 815 |
| Pared a barlovento | 25 | 1025 | 0,80 | 681 | 459 | 903 |
| Pared a barlovento | 35 | 1136 | 0,80 | 754 | 532 | 976 |
| Pared a barlovento | 47 | 1235 | 0,80 | 820 | 598 | 1042 |
| Pared a sotavento | Todas | 1235 | -0,30 | -308 | -530 | -86 |
| Paredes laterales | Todas | 1235 | -0,70 | -718 | -940 | -496 |
| Cubierta | 0-23,5 | 1235 | -0,98 | -1005 | -1227 | -783 |
| Cubierta | 23,5-47 | 1235 | -0,78 | -800 | -1022 | -578 |
| Cubierta | 47-60 | 1235 | -0,62 | -636 | -858 | -414 |

**Notas:** q_h = 1235 N/m^2, G = 0,83, (GC_{pi}) = ± 0,18

![](figuras/fig-p039-1.jpg)

*Descripción de la figura:* corte por el lado de 60 m, con el viento desde la izquierda. Cotas: 5, 10, 15, 25, 35, 47 m (cubierta) y 48 m (parapeto).

- Pared a barlovento, hacia adentro: 210 N/m^2 (0 a 5 m), 305 (5 a 10 m), 371 (10 a 15 m), 459 (15 a 25 m), 532 (25 a 35 m) y 598 (35 a 47 m).
- Pared a sotavento, hacia afuera: 530 N/m^2 en toda la altura.
- Cubierta, hacia arriba y desde el borde a barlovento: 1227 N/m^2 (primeros 23,50 m), 1022 (23,50 m siguientes) y 858 (resto).
- Parapetos: 1241 N/m en cada uno, en la dirección del viento.

**Nota:** Ver Figura 3.6.

**Figura 3.7. Presiones netas para SPRFV con viento paralelo a la cara de 60 m y presión interna positiva.**

**Presiones de diseño para componentes y revestimientos, C&R**

La expresión para presiones de diseño en componentes y revestimientos de edificios con altura mayor que 20 m está contenida en el artículo 5.12.4.2. y es:

p = q (GC_p) – q_i (GC_{pi})

siendo:  
q = q_z para paredes a barlovento a la altura z  
q = q_h para paredes a sotavento, paredes laterales, y cubiertas  
q_i = q_h para paredes a barlovento, paredes laterales, paredes a sotavento y cubiertas de edificios cerrados  
(GCp) coeficiente de presión externa según la Figura 8.

**Presiones de diseño en paredes**

Los coeficientes de presión (GC_p) son función del área efectiva de viento. La definición de esta última para un componente o un panel de revestimiento es la longitud multiplicada por un ancho efectivo que no debe ser menor que un tercio de la longitud del tramo (según la definición en Capítulo 2).

Las áreas efectivas de viento, A, para los componentes de la pared son:

Montantes: A = 3,30 x 1,50 ≅ 5,0 m^2 (valor a adoptar)  
ó A = 3,30 x 3,30/3 ≅ 3,60 m^2  
Panel vidriado: A = 1,50 x 1,65 ≅ 2,5 m^2 (valor a adoptar)  
ó A = 1,50 x 1,50/3 ≅ 0,75 m^2  
Ancho de zona 5: a = 0,10 x 30 = 3,0 m

**(GC_p) en paredes**

| Componente | A (m^2) | GC_p, zonas 4 y 5 (+GC_p) | GC_p, zona 4 (-GC_p) | GC_p, zona 5 (-GC_p) |
|---|---|---|---|---|
| Montante | 5,0 | 0,81 | -0,84 | -1,55 |
| Panel | 2,5 | 0,87 | -0,88 | -1,72 |

**Nota:** El coeficiente de presión interna (GC_{pi}) = ± 0,18

**Cálculo típico de la presión de diseño**

Montante en zona 4 (presión negativa)  
p = 1235 [(-0,84) – (± 0,18)]  
p = -1260 N/m^2 con presión interna positiva (valor a adoptar)  
p = -815 N/m^2 con presión interna negativa

La presión negativa dominante se obtiene con la presión interna positiva y la presión positiva dominante con la presión interna negativa.

**Presiones de diseño en montantes, N/m^2**

| Componente | z (m) | Zona 4, positiva | Zona 4, negativa | Zona 5, positiva | Zona 5, negativa |
|---|---|---|---|---|---|
| Montante | 0-5 | 865 | -1260 | 865 | -2137 |
| Montante | 5-10 | 865 | -1260 | 865 | -2137 |
| Montante | 10-15 | 946 | -1260 | 946 | -2137 |
| Montante | 15-25 | 1053 | -1260 | 1053 | -2137 |
| Montante | 25-35 | 1142 | -1260 | 1142 | -2137 |
| Montante | 35-47 | 1223 | -1260 | 1223 | -2137 |

**Presiones de diseño en paneles, N/m^2**

| Componente | z (m) | Zona 4, positiva | Zona 4, negativa | Zona 5, positiva | Zona 5, negativa |
|---|---|---|---|---|---|
| Panel | 0-5 | 913 | -1309 | 913 | -2347 |
| Panel | 5-10 | 913 | -1309 | 913 | -2347 |
| Panel | 10-15 | 999 | -1309 | 999 | -2347 |
| Panel | 15-25 | 1114 | -1309 | 1114 | -2347 |
| Panel | 25-35 | 1211 | -1309 | 1211 | -2347 |
| Panel | 35-47 | 1297 | -1309 | 1297 | -2347 |

**Presiones de diseño sobre parapetos**

Aunque este Reglamento no provee presiones de diseño específicas para parapetos, los valores de GC_p dados en la Figura 8 posibilitan una estimación razonable de estas presiones. Para un parapeto situado sobre la cara a barlovento del edificio, la presión neta resulta de la suma algebraica de la presión positiva para paredes en zonas 4 y 5 y la presión negativa para cubierta en zona 2. Si el parapeto se ubica sobre la cara a sotavento del edificio o en la esquina de dicha cara. la presión neta surge de la suma algebraica de las presiones positiva y negativa para paredes (zonas 4 y 5). El área efectiva de viento depende de las dimensiones y detalles de estructuración del parapeto. En el presente ejemplo, el área efectiva de viento se supone igual a 1,0 x 1,0 = 1,0 m^2.

Parapeto a barlovento:

p = 1246 x (0,9) – 1235 x (-2,3) = 3962 N/m^2 (Dirigida hacia adentro)

Parapeto a sotavento o de esquina:

Zona 4: p = 1246 x (0,9) – 1235 x (-0,9) = 2233 N/m^2 (dirigida hacia afuera)

Zona 5: p = 1246 x (0,9) – 1235 x (-1,8) = 3344 N/m^2 (dirigida hacia afuera)

**Presiones de diseño sobre cubierta**

Los coeficientes de presión de cubierta para montantes y revestimientos están dados en la Figura 8. Los coeficientes de presión son función del área efectiva de viento. Dado que los componentes específicas de la cubierta no están identificados, las presiones de diseño se presentan para varias áreas efectivas de viento A.

**(GC_p) para cubierta**

| A (m^2) | Coeficiente de presión externa, zona 1 (-GC_p) | Coeficiente de presión externa, zonas 2 y 3 (-GC_p) ⁽*⁾ |
|---|---|---|
| ≤ 1,0 | -1,4 | -2,30 |
| 2,0 | -1,31 | -2,18 |
| 10,0 | -1,11 | -1,89 |
| 25,0 | -0,99 | -1,72 |
| 40,0 | -0,93 | -1,64 |
| ≥ 50,0 | -0,90 | -1,60 |

**Nota:** ⁽*⁾ La nota 7 en la Figura 8 permite el tratamiento de la zona 3 como zona 2 si se dispone de un parapeto de altura ≥ 1,0 m.

Las presiones de diseño resultan de la suma de presiones externas e internas. Las presiones internas positivas se suman a las presiones externas negativas que controlan el diseño. Estas presiones de diseño actúan del interior al exterior de la superficie de la cubierta.

**Presiones de diseño sobre cubierta, N/m^2**

| A (m^2) | Presiones negativas de diseño, zona 1 | Presiones negativas de diseño, zonas 2 y 3 |
|---|---|---|
| ≤ 1,0 | -1951 | -3063 |
| 2,0 | -1840 | -2915 |
| 10,0 | -1593 | -2556 |
| 25,0 | -1445 | -2347 |
| 40,0 | -1371 | -2248 |
| 50,0 | -1334 | -2198 |
