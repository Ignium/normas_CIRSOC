# 3.9. Ejemplo 9. Edificio con cubierta de una pendiente, con voladizo

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 74–85.*

En este ejemplo se determinan las presiones de diseño para un depósito de ventas por menor. Los datos del edificio son:

Ubicación: Ciudad de Necochea, Pcia. de Buenos Aires.  
Topografía: Homogénea.  
Terreno: Suburbano.  
Dimensiones: 12 m x 24 m en planta.  
Cubierta en monopendiente de 14º, con alero de 2,10m en planta.  
Altura de paredes: 4,50 m en el frente y 7,50 m atrás.  
Configuración Estructural: Paneles de hormigón liviano en todos los costados apoyados en sus bordes inferior y superior. Entramado de acero en el frente para alojar ventanas vidriadas y puertas.  
Las vigas de cubierta salvan una luz de 12,36 m, más 2,16 m de volado. Su separación es de 1,50 m entre ejes.  
Revestimientos: Las medidas de puertas y vidrios varían. Estos últimos no se consideran resistentes a impactos de proyectiles generados por el viento.  
Los paneles de cubierta son de 0,60 m de ancho y 6 m de largo.

![](figuras/fig-p074-1.jpg)

*Descripción de la figura:* planta de 24 m × 12 m, más un voladizo de 2,1 m a lo largo de uno de los lados de 24 m. En el corte, cubierta de una pendiente con paredes de 4,5 m y 7,5 m, separadas 12 m; el voladizo de 2,1 m está del lado de la pared baja.

**Figura 3.27. Dimensiones del depósito.**

**Exposición y clasificación del edificio**

El edificio se ubica en un terreno suburbano, por lo que se debe usar Exposición B.

Se considera que en el depósito no entrarán 300 personas simultáneamente, y le corresponde por lo tanto la Categoría II.

**Velocidad básica del viento**

Para Necochea se usa la velocidad básica 50 m/s.

**Presiones dinámicas**

Se calculan con la expresión: q_z = 0,613 K_z K_{zt} K_d V^2 I (N/m^2)

donde:

K_z se obtiene de la Tabla 3 [sic: 5],  
K_{zt} = 1,0 (terreno homogéneo),  
K_d = 0,85 se obtiene de la Tabla 6,  
I = 1,0 para edificios de categoría II,  
V = 50 m/s, velocidad básica de viento.

Las presiones dinámicas q se basan en Exposición B para el SPRFV. Para el diseño de los componentes y revestimientos de edificios con altura media h < 20 m se emplean las presiones dinámicas q_h usando la exposición definida en el artículo 5.6.3.1. La altura media en el presente caso es de 6,0 m.

**Presiones dinámicas q_z y q_h, (N/m^2)**

| Altura h (m) | K_z, Exposición B, Caso 1 ⁽*⁾ | K_z, Exposición B, Caso 2 ⁽*⁾ | q_z, q_h, Exposición B, Caso 1 ⁽*⁾ | q_z, q_h, Exposición B, Caso 2 ⁽*⁾ |
|---|---|---|---|---|
| 0-5 | 0,72 | 0,59 | 938 | 769 |
| 6 | 0,72 | 0,62 | 938 | 808 |
| 7,5 | 0,72 | 0,66 | 938 | 860 |

**Nota:** ⁽*⁾ Ver Notas de Tabla 5. Caso 1 C&R, Caso 2 SPRFV

**Presiones de diseño para el SPRFV**

La expresión para edificios de todas las alturas es, según el artículo 5.12.2.1.:

**p = q GC_p – q_i(GC_{pi})**

donde:

q = q_z para pared a barlovento y q_h para pared a sotavento, paredes laterales y cubierta.  
q_i = q_h para la evaluación de la presión interna negativa en edificios parcialmente cerrados.  
q_i = q_z para evaluar la presión interna positiva, que en forma conservativa se puede calcular a la altura h (q_i = q_h).  
G se determina según artículo 5.8.1., en tanto que los valores de C_p se obtienen de la Figura 3 y (GC_{pi}) de la Tabla 7.

Las especificaciones de este Reglamento no permiten el uso de los coeficientes de presión externa (GC_{pf}) dados en la Figura 4. Los valores de esta figura fueron obtenidos mediante estudios en túnel de viento de edificios rígidos con cubierta a dos aguas. Su empleo en el caso de cubiertas en monopendiente no es apropiado. El Ejemplo 8 con un pórtico a dos aguas ilustra el uso de los coeficientes de presión de la Figura 4, y los comentarios de este Reglamento sirven para fundamentar los valores de (GC_{pf}).

Para la evaluación de la presión positiva interior este Reglamento permite que q_i sea evaluado conservativamente a la altura h (q_i = q_h). El artículo 5.11.1.1. permite la reducción de GC_{pi} para un edificio parcialmente cerrado que contiene un gran volumen único no particionado según el factor:

$$ R_i = 0{,}5 \left[ 1 + \frac{1}{\sqrt{1 + \dfrac{V_i}{6954 \, A_{og}}}} \right] \leq 1 $$

$$ R_i = 0{,}5 \left[ 1 + \frac{1}{\sqrt{1 + \dfrac{24 \times 12 \times 6}{6954 \, (50\% \times 4{,}5 \times 24)}}} \right] = 0{,}9987 \cong 1 $$

> **Nota de transcripción:** la cuenta da 0,9989; no cambia el resultado adoptado.

donde

V_i volumen interior no particionado,  
A_{og} área total de las aberturas en la envolvente del edificio (50% de la pared frontal).

**Factor de efecto de ráfaga, G**

El factor de efecto de ráfaga para edificios no flexibles, según el artículo 5.8.1. es: G = 0,85.

**Coeficientes de presión externa para paredes, C_p**

Los valores para la pared a sotavento dependen de L/B, y son diferentes para las dos direcciones siguientes:

1) viento paralelo a la pendiente de cubierta, y  
2) viento normal a la pendiente de cubierta.

**Coeficientes de presión en paredes, C_p**

| Superficie | Dirección del viento | L/B | C_p |
|---|---|---|---|
| Pared a sotavento | ∥ a la pendiente de cubierta | 0,5 | -0,5 |
| Pared a sotavento | ⊥ a la pendiente de cubierta | 2,0 | -0,3 |
| Pared a barlovento | - | - | 0,8 |
| Paredes laterales | - | - | -0,7 |

**Coeficientes de presión externa para cubierta, C_p**

Dado que el edificio tiene una cubierta monopendiente, la superficie de cubierta para viento dirigido paralelamente a la pendiente puede ser una superficie a barlovento o a sotavento. En este caso el valor de h/L es 0,5.

Cuando el viento es normal a la pendiente de cubierta, el ángulo θ = 0 y h/L = 0,25.

**Coeficientes de presión en cubierta, C_p**

| Dirección del viento | h/L | θº | C_p |
|---|---|---|---|
| ∥ a la pendiente de cubierta | 0,5 | 14 | -0,74 como pendiente a barlovento |
| ∥ a la pendiente de cubierta | 0,5 | 14 | -0,50 como pendiente a sotavento |
| ⊥ a la pendiente de cubierta | 0,25 | 0 | -0,90 (0-6 m) ⁽*⁾ |
| ⊥ a la pendiente de cubierta | 0,25 | 0 | -0,50 (6-12 m) |
| ⊥ a la pendiente de cubierta | 0,25 | 0 | -0,30 (12-24 m) |

**Nota:** ⁽*⁾ Distancia desde el borde a barlovento de la cubierta.

Para el voladizo, el artículo 5.11.4.1. especifica: C_p = 0,8.

**Coeficientes de presión interna (GC_{pi})**

La velocidad básica del viento es 50 m/s y el vidriado no es capaz de resistir impactos de proyectiles. El edificio satisface las condiciones de la Tabla 7. Independientemente de las aberturas en paredes y cubierta, los coeficientes de presión interna son:

(GC_{pi}) = ± 0,55

**Cálculo típico para las presiones de diseño en SPRFV**

Viento paralelo a la pendiente con la pared de 4,50 m a barlovento

Presión sobre la pared a sotavento:  
p = q_h GC_p – q_h (±GC_{pi}) = 808 (0,85) (-0,5) – 808 (0,55) = -788 N/m^2 para presión interna positiva  
y p = 808 (0,85) (-0,5) – 808 (-0,55) = 101 N/m^2 para presión interna negativa

Presión sobre la superficie superior del alero:

**p = q_h GC_p**

= 808 (0,85) (-0,74) = -508 N/m^2

Presión sobre la superficie inferior del alero (idem a la presión externa en pared a barlovento):

**p = q_z GC_p**

= 769 (0,85) (0,8) = 523 N/m^2

**Presiones de diseño para el SPRFV: Viento paralelo a la pendiente de la cubierta**

| Dirección del viento | Superficie | z (m) | q_z, q_h (N/m^2) | C_p externa ⁽*⁾ | Presión de diseño (N/m^2) (+GC_{pi}) | Presión de diseño (N/m^2) (-GC_{pi}) |
|---|---|---|---|---|---|---|
| Pared a barlovento 4,5 m | Pared a barlovento | 0-5 | 769 | 0,80 | 79 | 967 |
| Pared a barlovento 4,5 m | Pared a sotavento | 0-7,5 | 808 | -0,50 | -788 | 101 |
| Pared a barlovento 4,5 m | Pared lateral | Todas | 808 | -0,70 | -925 | -36 |
| Pared a barlovento 4,5 m | Cubierta | -- | 808 | -0,74 | -953 | -64 |
| Pared a barlovento 4,5 m | Volado (superior) | -- | 808 | -0,74 | -508 ⁽**⁾ | -508 ⁽**⁾ |
| Pared a barlovento 4,5 m | Volado (inferior) | -- | 769 | 0,80 | 523 ⁽**⁾ | 523 ⁽**⁾ |
| Pared a barlovento 7,5 m | Pared a barlovento | 0-5 | 769 | 0,80 | 79 | 967 |
| Pared a barlovento 7,5 m | Pared a barlovento | 5-6 | 808 | 0,80 | 105 | 994 |
| Pared a barlovento 7,5 m | Pared a barlovento | 6-7,5 | 860 | 0,80 | 140 | 1029 |
| Pared a barlovento 7,5 m | Pared a sotavento | Todas | 808 | -0,50 | -788 | 101 |
| Pared a barlovento 7,5 m | Pared lateral | Todas | 808 | -0,70 | -925 | -36 |
| Pared a barlovento 7,5 m | Cubierta | -- | 808 | -0,50 | -788 | 101 |
| Pared a barlovento 7,5 m | Volado (superior) | -- | 808 | -0,50 | 343 ⁽**⁾ [sic: -343] | -343 ⁽**⁾ |
| Pared a barlovento 7,5 m | Volado (inferior) | -- | -- | -- | 0 ⁽**⁾ | 0 ⁽**⁾ |

**Notas:** ⁽*⁾ El cálculo de las presiones externas incluye G = 0,85

⁽**⁾ Las presiones sobre el voladizo no están afectadas por las presiones internas. Conservativamente se toma q_i = q_h

**Presiones de diseño para el SPRFV: Viento normal a la pendiente de la cubierta**

| Superficie | z ó Distancia ⁽***⁾ (m) | q_z, q_h (N/m^2) ⁽*⁾ | C_p | Presión de diseño (N/m^2) (+GC_{pi}) ⁽**⁾ | Presión de diseño (N/m^2) (-GC_{pi}) ⁽**⁾ |
|---|---|---|---|---|---|
| Pared a barlovento | 0-5 | 769 | 0,8 | 79 | 967 |
| Pared a barlovento | 5-6 | 808 | 0,8 | 105 | 994 |
| Pared a barlovento | 6-7,5 | 860 | 0,8 | 140 | 1029 |
| Pared a sotavento | todas | 808 | -0,3 | -650 | 238 |
| Pared lateral | todas | 808 | -0,7 | -925 | -36 |
| Cubierta ⁽****⁾ | 0-6 | 808 | -0,9 | -1063 | -174 |
| Cubierta ⁽****⁾ | 6-12 | 808 | -0,5 | -788 | 101 |
| Cubierta ⁽****⁾ | 12-24 | 808 | -0,3 | -650 | 238 |

**Notas:**

⁽*⁾ El cálculo de las presiones externas incluye G = 0,85

⁽**⁾ La presión interna está asociada con conservativamente q_h = 808 N/m^2.

⁽***⁾ La distancia a lo largo de la cubierta se mide desde el borde a barlovento dominante.

⁽****⁾ Sobre el voladizo actúa solamente la presión externa.

![](figuras/fig-p079-1.jpg)

*Descripción de la figura:* dos cortes por el lado de 12 m, con el viento desde la izquierda y la pared baja, con el voladizo, a barlovento. Presiones, en N/m^2:

| Superficie | Presión interna positiva (+GC_{pi}) | Presión interna negativa (-GC_{pi}) |
|---|---|---|
| Pared a barlovento | 79 hacia adentro | 967 hacia adentro |
| Voladizo, cara superior | 508 hacia arriba | 508 hacia arriba |
| Voladizo, cara inferior | 523 hacia arriba | 523 hacia arriba |
| Cubierta | 953 hacia arriba | 64 hacia arriba |
| Pared a sotavento | 788 hacia afuera | 101 hacia adentro |

**Figura 3.28. Presiones de diseño para el SPRFV, viento paralelo a la pendiente de cubierta.**

![](figuras/fig-p080-1.jpg)

*Descripción de la figura:* dos cortes por el lado de 12 m, con el viento desde la izquierda y la pared alta a barlovento; el voladizo queda a sotavento. Presiones, en N/m^2:

| Superficie | Presión interna positiva (+GC_{pi}) | Presión interna negativa (-GC_{pi}) |
|---|---|---|
| Pared a barlovento, 0 a 5 m | 79 hacia adentro | 967 hacia adentro |
| Pared a barlovento, 5 a 6 m | 105 hacia adentro | 994 hacia adentro |
| Pared a barlovento, desde 6 m hasta arriba | 140 hacia adentro | 1029 hacia adentro |
| Cubierta | 788 hacia arriba | 101 hacia abajo |
| Voladizo | 343 hacia arriba | 343 hacia arriba |
| Pared a sotavento | 788 hacia afuera | 101 hacia adentro |

**Figura 3.29. Presiones de diseño para el SPRFV, viento paralelo a la pendiente de cubierta.**

![](figuras/fig-p081-1.jpg)

*Descripción de la figura:* dos cortes por el lado de 24 m, con el viento desde la izquierda. Presiones, en N/m^2:

| Superficie | Presión interna positiva (+GC_{pi}) | Presión interna negativa (-GC_{pi}) |
|---|---|---|
| Pared a barlovento, 0 a 5 m | 79 hacia adentro | 967 hacia adentro |
| Pared a barlovento, 5 a 6 m | 105 hacia adentro | 994 hacia adentro |
| Pared a barlovento, 6 a 7,5 m | 140 hacia adentro | 1029 hacia adentro |
| Cubierta, primeros 6 m | 1063 hacia arriba | 174 hacia arriba |
| Cubierta, 6 m siguientes | 788 hacia arriba | 101 hacia abajo |
| Cubierta, resto | 650 hacia arriba | 238 hacia abajo |
| Pared a sotavento | 650 hacia afuera | 238 hacia adentro |

**Figura 3.30. Presiones de diseño para el SPRFV, viento normal a la pendiente de cubierta.**

**Presiones de diseño para componentes y revestimientos (C&R)**

La expresión para las presiones de diseño sobre componentes y revestimientos en el caso de edificios con altura media h ≤ 20 m está dada en el artículo 5.12.4.1. y es la siguiente:

**q_h[(GC_p) – (GC_{pi})]**

siendo:  
q_h la presión dinámica correspondiente a la altura media de la cubierta, usando la exposición definida en el artículo 5.6.3.1.  
GC_p los coeficientes de presión externa extraídos de Figuras 5A y 7A.  
GC_{pi} = ± 0,55, previamente determinados de la Tabla 7.

**Presiones de diseño en paredes**

En razón de que los paneles de paredes están apoyados en sus bordes superior e inferior, el área efectiva de viento depende de la longitud de los mismos.

Area efectiva de viento:  
para tramos de 4,5 m A = 4,5 (4,5/3) = 6,75 m^2  
para tramos de 6 m A = 6 (6/3) = 12 m^2  
para tramos de 7,5 m A = 7,5 (7,5/3) = 18,75 m^2

**Coeficientes de presión externa en paredes (GC_p)**

| Area (m^2) | Coeficientes de presión, Zonas 4 y 5 (GC_p) | Zona 4 (-GC_p) | Zona 5 (-GC_p) |
|---|---|---|---|
| 6,75 | 0,85 | -0,95 | -1,11 |
| 12 | 0,81 | -0,91 | -1,02 |
| 18,75 | 0,77 | -0,87 | -0,95 |

Ancho de zona 5 (Figura 5A)  
a = 0,1 (12) = 1,20 m (valor a adoptar)  
ó 0,4 (6) = 2,40 m  
pero > 0,04 (12) = 0,48 m  
\> 1,00 m

Las presiones de diseño son críticas cuando la suma algebraica de las presiones externas e internas es un máximo. A continuación se calculan las presiones de diseño en paredes.

**Cálculo típico para las presiones de diseño en paredes de 4,50 m, Zona 4**

p = 938 [(0,85)-(-0,55)] = 1313 N/m^2  
p = 938 [(-0,95)-(0,55)] = -1407 N/m^2

**Presiones de diseño en paredes, N/m^2**

| Altura de pared (m) | Presiones de diseño, N/m^2, Zonas 4 y 5, Positiva | Zona 4, negativa | Zona 5, Negativa |
|---|---|---|---|
| 4,5 | 1313 | -1407 | -1557 |
| 6,0 | 1276 | -1369 | -1473 |
| 7,5 | 1238 | -1332 | -1407 |

Notas: q_h = 938 N/m^2. Las presiones corresponden al caso 1 para terrenos en exposición B de la Tabla 5.

Los paneles de pared se deben calcular para presiones determinadas para zonas 4 y 5 usando las áreas tributarias correspondientes.

Las presiones de diseño para puertas y vidriados se pueden estimar usando coeficientes de presión apropiados, asociados con sus áreas efectivas de viento.

**Presiones de diseño en cubierta**

Area efectiva de viento:  
Vigas de cubierta, A = (12,36 + 2,16) x 1,50 = 21,78 m^2  
ó = (14,52)(14,52)/3 = 70,28 m^2 (valor a adoptar)  
Panel de cubierta, A = (1,5)(0,60) = 0,90 m^2 (valor a adoptar)  
ó = (1,5)(1,5)/3 = 0,75 m^2

Aún cuando el área efectiva de las vigas de cubierta sea mayor que 70 m^2, sus coeficientes de presión externa (GC_p) se determinan sobre la base de componentes y revestimientos. El artículo 5.12.1.3., según el cual se pueden usar para un componente principal especificaciones para el SPRFV, es válido solamente si el área tributaria es mayor que 70 m^2. El área tributaria para una viga de cubierta es 21,78 m^2.

El artículo 5.11.4.2. dispone que los coeficientes de presión para los voladizos de cubierta se obtengan de la Figura 5B. Las zonas para ménsulas de cubierta en la Figura 5B son diferentes de las zonas para cubiertas de pendiente única de Figura 7A.

Coeficientes de presión externa en cubierta (GC_p), θ = 14º

| Coeficientes de presión de | Componente | Area (m^2) | Zonas 1, 2 y 3 (GC_p) | Zona 1 (-GC_p) | Zona 2 (-GC_p) | Zona 3 (-GC_p) |
|---|---|---|---|---|---|---|
| Figura 7ª [sic: 7 A] | Viga | 70,28 | 0,3 | -1,1 | -1,2 | -2,0 |
| Figura 7ª [sic: 7 A] | Panel | 0,90 | 0,4 | -1,3 | -1,6 | -2,9 |
| Figura 5B | Viga | 70,28 | 0,3 | -0,8 | -2,2 | -2,5 |
| Figura 5B | Panel | 0,90 | 0,5 | -0,9 | -2,2 | -3,7 |

Ancho de zona (distancia a)

a = 0,1(12) = 1,2 m (valor a adoptar)  
ó = 0,4(6) = 2,40 m  
\> 0,04(12) = 0,48 m  
\> 1,0 m

Los anchos y longitudes de zonas 2 y 3 para una cubierta de pendiente única se muestran en la Figura 7A (varían entre a y 4a), y para los volados en la Figura 5B.

En forma similar a la determinación de las presiones de diseño sobre paredes, las presiones críticas de diseño sobre cubiertas resultan de la suma algebraica de las presiones externas e internas. Las presiones de diseño en las áreas en voladizos se basan en coeficientes de presión obtenidos de la Figura 5B.

**Cálculo típico para presiones en vigas**

Zona 2:  
p = 938 [0,3-(-0,55)] = 797 N/m^2  
p = 938[(-1,2)-(0,55)] = -1642 N/m^2

**Presiones de diseño en cubierta, N/m^2**

| Componente | Presiones de diseño, N/m^2, Zonas 1, 2 y 3 ⁽*⁾ positiva | Zona 1 negativa | Zona 2 negativa | Zona 3 negativa |
|---|---|---|---|---|
| Viga | 797 | -1548 | -1642 | -2392 |
| Viga en voladizo | 500 ⁽**⁾ | -750 | -2064 | -2345 |
| Panel | 891 | -1735 | -2017 | -3236 |
| Panel en voladizo | 500 | -844 | -2064 | -3471 |

**Notas:** q_h = 938 N/m^2. Las presiones de diseño corresponden al caso 1 para exposición B de la Tabla 5.

⁽*⁾ Zonas en voladizo según la Figura 5B.

⁽**⁾ El artículo 1.4. especifica un mínimo de 500 N/m^2.

Las zonas para la cubierta con pendiente única y su voladizo se muestran en la Figura 3.22 [sic: 3.31]. Los paneles se deben calcular para las presiones indicadas.

![](figuras/fig-p084-2.jpg)

*Descripción de la figura:* arriba, planta de la cubierta de 24 m, dividida en franjas de 2,4 m (borde alto), 9,6 m (centro) y 2,1 m (voladizo).

- Cubierta: Zona 3 en las dos esquinas del borde alto, de 4,8 m × 2,4 m; Zona 2 en el resto de esa franja y en una franja de 1,2 m de ancho en cada borde lateral; Zona 1 en el interior (sin rótulo).
- Alero: Zona 3 en las esquinas, de 1,2 × 1,2 m; Zona 2, de 1,2 m de ancho, en el borde y sobre los lados; Zona 1, de 0,9 m de ancho, junto a la pared.
- La Viga 1 está en el borde lateral y la Viga 2 en el interior. Las flechas «Viento para carga 1» y «2» llegan desde la izquierda y en diagonal, la 3 desde el borde alto y la 4 desde el borde del alero.

Abajo, cargas sobre las vigas, todas hacia arriba, en N/m^2. Los tramos se miden desde el apoyo alto:

| Viga | Carga | Tramo de 2,4 m | Tramo de 9,6 m | Voladizo de 2,1 m |
|---|---|---|---|---|
| Viga 1 | Carga 1 | 2392 | 1642 | 2064 |
| Viga 1 | Carga 2 | 1642 (uniforme en los 12 m) | 1642 (uniforme en los 12 m) | 2345 |
| Viga 2 | Carga 3 | 1642 | 1548 | 750 |
| Viga 2 | Carga 4 | 1548 (uniforme en los 12 m) | 1548 (uniforme en los 12 m) | 2064 |

**Figura 3.31. Presiones de diseño para vigas típicas y zonas de presión para las componentes y revestimientos de cubierta.**

Las presiones de diseño para las vigas de cubierta exigen una cuidadosa interpretación. Las altas presiones en las esquinas o áreas de alero no se presentan simultáneamente en ambos extremos. Los casos de carga sobre dos vigas son los siguientes y se muestran en la Figura 3.22 [sic: 3.31]:

- Viga 1, carga 1: zonas 2 y 3 para cubierta y zona 2 para voladizo
- Viga 1, carga 2: zona 2 para cubierta y zonas 2 y 3 para voladizo
- Viga 2, carga 3: zonas 1 y 2 para cubierta y zona 1 para voladizo
- Viga 2, carga 4: Zona 1 para cubierta y zonas 1 y 2 para voladizo

Por simplicidad, en la Figura 3.22. [sic: 3.31] se usó solamente una zona para las presiones sobre el voladizo.
