# 3.10. Ejemplo 10. Cartel de señalización en ruta

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 86–92.*

En este ejemplo se determinan las fuerzas de viento de diseño para un cartel de señalización elevado sobre el terreno. El ejemplo se presta para ilustrar la aplicación de dos items:

1. el factor de efecto de ráfaga para estructuras flexibles, y  
2. el uso de coeficientes de fuerza para otras estructuras.

Los datos del cartel son:

Ubicación: Autopista en la provincia de Mendoza.  
Terreno: Plano y abierto.  
Dimensiones: 15 m de ancho por 6 m de altura. El cartel se montó sobre dos columnas circulares de acero de 400 mm de diámetro. El borde inferior del mismo se encuentra a 18 m sobre el terreno.  
Configuración Estructural: Estructura alta y flexible. La frecuencia fundamental estimada es de 0,7 Hz y la relación de amortiguamiento crítico es 0,01.  
(La frecuencia natural de una estructura se puede calcular de diferentes maneras, y ha sido predeterminada en este ejemplo).

![](figuras/fig-p086-1.jpg)

**Figura 3.32. Dimensiones de un cartel de señalización en una ruta interprovincial.**

*Descripción de la figura:* cartel de 6 m de altura y 15 m de ancho sobre dos columnas de 18 m de altura, separadas 9 m entre sí y a 3 m de cada borde lateral.

**Exposición y características de la construcción**

El cartel se ubica en un área abierta, en consecuencia se trata de Exposición C.

El colapso del cartel implica un escaso riesgo para la vida humana puesto que se emplaza lejos de la carretera y no se localiza en un área populosa. La estructura se clasifica por lo tanto como de Categoría I de la Tabla A-1.

**Velocidad básica de viento**

Se determina en base al mapa de la Figura 1. La velocidad básica se fija en 40 m/s.

**Presiones dinámicas**

Las presiones dinámicas se computan mediante:

q_z = 0,613 K_z K_{zt} K_d V^2 I (N/m^2)  
donde:

V = 40 m/s  
K_d = 0,85 para carteles sólidos, ver Tabla 6.  
I = 0,87 para Categoría I (Tabla 2 [sic: 1]).  
K_{zt} = 1,0 por ser el terreno plano.  
K_z = valores de la Tabla 5 para z igual a 9,18 [sic: 9, 18] y 24 m. Más divisiones de z no se justifican debido a que las cargas sobre las columnas circulares son pequeñas comparadas con las que actúan sobre el cartel elevado.

**Presiones dinámicas, N/m^2**

| Altura (m) | K_z | q_z (N/m^2) |
|---|---|---|
| 9,0 | 0,98 | 711 |
| 18,0 | 1,13 | 820 |
| 24,0 | 1,21 | 878 |

**Fuerzas de diseño para el SPRFV**

La expresión dada en la Tabla 1 [sic: artículo 5.13] es:

**F = q_z G_f C_f A_f**

donde:

q_z es el valor determinado en la Tabla anterior.  
G_f es el factor de efecto de ráfaga, se calcula según el artículo 5.8.2. o mediante un análisis racional que cumpla con las disposiciones del artículo 5.8.3., debido a que f < 1 Hz.  
C_f son los valores de los coeficientes de fuerza de Tablas 10 y 11.  
A_f = 6 x 15 = 90 m^2. Para viento normal y oblicuo ver Nota 4 de la Tabla 11.

**Coeficiente de fuerza C_f**

Este cartel califica como un cartel sobre el nivel del suelo con M / N = 15 / 6 = 2,5; C_f = 1,2 (Tabla 11).

Los soportes son redondos.

De la Tabla 10:

$$ D \sqrt{q_z} = 0{,}40 \sqrt{711} = 10{,}67 > 5{,}3 \quad \text{y} \quad \frac{h}{D} = \frac{18}{0{,}40} = 45 $$

Para una superficie moderadamente suave, C_f = 0,7

**Factor de efecto de ráfaga G_f**

El factor de efecto de ráfaga G_f se determina con la expresión 6 del artículo 5.8.2.:

$$ G_f = 0{,}925 \left( \frac{1 + 1{,}7 \, I_{\bar z} \sqrt{g_Q^2 \, Q^2 + g_R^2 \, R^2}}{1 + 1{,}7 \, g_v \, I_{\bar z}} \right) $$

donde:  

$I_{\bar z}$ se obtiene de la expresión (3).  
g_Q y g_v se toman igual a 3,4 según el artículo 5.8.2.  
g_R se obtiene de la expresión (7).  
Q se determina con la expresión (4).  
R se determina con la expresión (8).  
$\bar z$ es la altura equivalente de la estructura, que se usa para determinar el valor nominal de $I_{\bar z}$; para edificios el valor recomendado es 0,6 h, pero para el cartel se debe tomar a la mitad del área del mismo o sea 21 m.  
c, ℓ, α, $\bar\alpha$, $\bar\varepsilon$, etc., se obtienen de la Tabla 4.

$$ I_{\bar z} = c \left( \frac{10}{\bar z} \right)^{1/6} = 0{,}2 \left( \frac{10}{21} \right)^{1/6} = 0{,}176 \tag{3} $$

$$ L_{\bar z} = \ell \left( \frac{\bar z}{10} \right)^{\bar\varepsilon} = 152 \left( \frac{21}{10} \right)^{1/5} = 176 \text{ m} \tag{5} $$

$$ g_R = \sqrt{2 \ln(3600 \, n_1)} + \frac{0{,}577}{\sqrt{2 \ln(3600 \, n_1)}} $$

$$ = \sqrt{2 \ln(3600 \times 0{,}7)} + \frac{0{,}577}{\sqrt{2 \ln(3600 \times 0{,}7)}} = 4{,}1035 \tag{7} $$

$$ Q^2 = \frac{1}{1 + 0{,}63 \left( \dfrac{B + h}{L_{\bar z}} \right)^{0{,}63}} = \frac{1}{1 + 0{,}63 \left( \dfrac{15 + 6}{176} \right)^{0{,}63}} = 0{,}858 \tag{4} $$

Nota: En la expresión 4, B y h son las dimensiones del cartel.

$$ \overline V_{\bar z} = \bar b \left( \frac{\bar z}{10} \right)^{\bar\alpha} V = 0{,}65 \left( \frac{21}{10} \right)^{1/6{,}5} 40 = 29{,}14 \text{ m/s} \tag{12} $$

Nota: V es la velocidad básica de viento.

$$ N_1 = \frac{n_1 \, L_{\bar z}}{\overline V_{\bar z}} = \frac{0{,}7 \times 176}{29{,}14} = 4{,}23 \tag{10} $$

Nota: n_1 es la frecuencia natural de la estructura.

$$ R_n = \frac{7{,}47 \, N_1}{(1 + 10{,}3 \, N_1)^{5/3}} = 0{,}056 \tag{9} $$

$$ \text{Para } R_h: \quad \eta = \frac{4{,}6 \, n_1 \, h}{\overline V_{\bar z}} = \frac{4{,}6 \times 0{,}7 \times 24}{29{,}14} = 2{,}652 \tag{11} $$

Nota: h se toma igual a 24 m por cuanto la respuesta resonante depende de la altura total.

$$ R_h = \frac{1}{\eta} - \frac{1}{2 \, \eta^2} \left( 1 - e^{-2\eta} \right) = 0{,}3063 \tag{11a} $$

$$ \text{Para } R_B: \quad \eta = \frac{4{,}6 \times 0{,}7 \times 15}{29{,}14} = 1{,}657 \quad \text{(siendo } B = 15 \text{ m)} $$

R_B = 0,4280

$$ \text{Para } R_L: \quad \eta = \frac{15{,}4 \times 0{,}7 \times 0{,}60}{29{,}14} = 0{,}222 \quad \text{(suponiendo la profundidad } L = 0{,}60 \text{ m)} $$

R_L = 0,8671

$$ R^2 = \frac{1}{\beta} \, R_n \, R_h \, R_B \, (0{,}53 + 0{,}47 \, R_L) = \frac{1}{0{,}01} \times 0{,}056 \times 0{,}3063 \times 0{,}4280 \times (0{,}53 + 0{,}47 \times 0{,}8671) = 0{,}688 \tag{8} $$

$$ G_f = 0{,}925 \left[ \frac{1 + 1{,}7 \times 0{,}176 \sqrt{3{,}4^2 \times 0{,}858 + 4{,}104^2 \times 0{,}688}}{1 + 1{,}7 \times 3{,}4 \times 0{,}176} \right] = 1{,}095 \tag{6} $$

**Fuerza de diseño**

Fuerza, F = q_z G_f C_f A_f

Para cada soporte:

Para 0 a 9 m F = 711×1,095×0,7×0,40 = 218 N/m  
Para 9 a 18 m F = 820×1,095×0,7×0,40 = 251 N/m

Para los dos soportes: 0 a 9 m: 436 N/m; 9 a 18 m: 503 N/m

Para el cartel:  
F = 878×1,095×1,2×15 = 17305 N/m

La fuerza sobre el cartel sigue dos casos:

1. fuerza en el centro geométrico.  
2. fuerza a 0,2×15 = 3 m hacia cualquier lado del centro geométrico (ver nota 4 de la Tabla 11).

**Limitación**

En ciertas circunstancias para elementos circulares, la respuesta transversal al viento debida a desprendimiento de vórtices puede ser crítica. Este Reglamento no brinda un procedimiento para encarar la respuesta transversal al viento, pero sugiere obtener una guía a partir de bibliografía reconocida.

**Fuerza sobre componentes y revestimientos**

La expresión dada en el artículo 5.13. es:

**F = q_z G C_f A_f**

Los valores de q_z son iguales que para SPRFV. Las fuerzas de diseño se pueden determinar usando los C_f y A_f apropiados para cada componente o panel de revestimiento.

![](figuras/fig-p091-1.jpg)

*Descripción de la figura:* a la izquierda, fuerzas por metro de altura: 436 N/m entre 0 y 9 m ⁽*⁾, 503 N/m entre 9 y 18 m y 17305 N/m entre 18 y 24 m. A la derecha, los dos casos de posición de la línea de fuerza sobre el cartel: Caso 1, en el centro, a 7,5 m de cada borde; Caso 2, a 4,5 m de un borde y 10,5 m del otro.

⁽*⁾ Combinada para dos soportes

**Figura 3.33. Fuerzas de diseño para el cartel de señalización.**
