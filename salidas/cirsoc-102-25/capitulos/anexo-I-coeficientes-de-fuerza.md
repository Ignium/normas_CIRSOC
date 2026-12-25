# Anexo I. Coeficientes de fuerza para estructuras o elementos estructurales con sección transversal uniforme

*Parte del Reglamento CIRSOC 102-25 (julio 2025). Páginas del PDF original: 265–274.*

## I.1. Introducción

Las cargas de viento sobre estructuras o partes de estructuras con relaciones de esbeltez 8 ≤ ℓ/b < 40 se determinarán utilizando las siguientes expresiones:

$$ F = G C_f K_e A_f q_z \quad [\text{N}] \tag{I.1} $$

$$ F_x = G C_{fx} K_e A_f q_z \quad [\text{N}] \tag{I.2} $$

$$ F_y = G C_{fy} K_e A_f q_z \quad [\text{N}] \tag{I.3} $$

siendo:

q_z la presión dinámica evaluada a la altura z del baricentro del área A_f usando la exposición definida en el artículo 5.6.3.2 [sic]. *Nota de transcripción:* el original remite a los artículos 5.6.3.2 (exposición) y 5.8 (factor de efecto de ráfaga), que en esta edición no tratan esos temas; la exposición está en el artículo 1.7 y el factor de efecto de ráfaga en el artículo 1.9.

G el factor de efecto de ráfaga del artículo 5.8 [sic].

C_f el coeficiente de fuerza neta de las Tablas I.1 y I.2.

C_{fx} ,C_{fy} los coeficientes de fuerza en la dirección de los ejes x, y de la estructura o elemento estructural de las Tablas I.3A, I.3B y I.4.

A_f el área proyectada normal al viento = b·ℓ

b la dimensión transversal definida en las Tablas I.1 a I.5.

ℓ la longitud de la estructura o elemento.

K_e el factor de corrección por esbeltez de la Tabla I.6.

## I.2. Formas prismáticas con secciones transversales redondeadas en las aristas

Los coeficientes de fuerza para formas prismáticas con secciones transversales redondeadas en las aristas se obtendrán de Tabla I.1 en función de V_z·b. Para valores intermedios de V_z·b se acepta la interpolación lineal. La velocidad V_z a la altura z se calcula mediante:

$$ V_z = \left(\frac{z}{10}\right)^{\hat{\alpha}} V $$

siendo:

V_z la velocidad de ráfaga a la altura z.

z la altura del baricentro del área A_f, en metros.

V la velocidad básica del viento obtenida de las Figuras 1.5-1 A-D.

α̂ la inversa del exponente α para la ley potencial de la velocidad de ráfaga de 3 segundos de la Tabla 1.9-1.

**Tabla I.1. Coeficientes de fuerza para formas prismáticas redondeadas**

![](../figuras/tab-I.1.jpg)

*Descripción de la figura:* secciones con el viento $V$ de izquierda a derecha; $b$ es la dimensión perpendicular al viento, $d$ la paralela y $r$ el radio de redondeo de las aristas.

| Forma de la sección transversal | $C_f$ para $V_z \cdot b$ < 4 m²/s | $C_f$ para $V_z \cdot b$ > 10 m²/s |
|---|---|---|
| Círculo de diámetro $b$, superficie rugosa o con salientes | 1,2 | 1,2 |
| Círculo de diámetro $b$, superficie lisa | 1,2 | 0,6 |
| Elipse, $b/d = 1/2$ | 0,7 | 0,3 |
| Elipse, $b/d = 2$ | 1,7 | 1,5 |
| Cuadrado con una cara frente al viento, aristas redondeadas, $b/d = 1$; $r/b = 1/3$ | 1,2 | 0,6 |
| Cuadrado con una cara frente al viento, aristas redondeadas, $b/d = 1$; $r/b = 1/16$ | 1,3 | 0,7 |
| Rectángulo con el lado menor frente al viento, extremos redondeados, $b/d = 1/2$; $r/b = 1/2$ | 0,4 | 0,3 |

**Tabla I.1 (continuación). Coeficientes de fuerza para formas prismáticas redondeadas**

![](../figuras/tab-I.1-p267U1.jpg)

*Descripción de la figura:* secciones con el viento $V$ de izquierda a derecha; $b$ es la dimensión perpendicular al viento, $d$ la paralela y $r$ el radio de redondeo de las aristas. En el cuadrado girado 45°, $a$ es el lado y $b$ y $d$ son las diagonales.

| Forma de la sección transversal | $C_f$ para $V_z \cdot b$ < 4 m²/s | $C_f$ para $V_z \cdot b$ > 10 m²/s |
|---|---|---|
| Rectángulo con el lado menor frente al viento, aristas redondeadas, $b/d = 1/2$; $r/b = 1/6$ | 0,7 | 0,7 |
| Rectángulo con el lado mayor frente al viento, aristas redondeadas, $b/d = 2$; $r/b = 1/12$ | 1,9 | 1,9 |
| Rectángulo con el lado mayor frente al viento, extremos redondeados, $b/d = 2$; $r/b = 1/4$ | 1,6 | 0,6 |
| Cuadrado girado 45°, con una arista redondeada frente al viento, $r/a = 1/3$ | 1,2 | 0,5 |
| Cuadrado girado 45°, con una arista redondeada frente al viento, $r/a = 1/12$ | 1,6 | 1,6 |
| Cuadrado girado 45°, con una arista redondeada frente al viento, $r/a = 1/48$ | 1,6 | 1,6 |

**Tabla I.1 (continuación). Coeficientes de fuerza para formas prismáticas redondeadas**

![](../figuras/tab-I.1-p268U1.jpg)

*Descripción de la figura:* triángulos de aristas redondeadas con radio $r$ y lado $b$ perpendicular al viento $V$, que va de izquierda a derecha.

| Forma de la sección transversal | $C_f$ para $V_z \cdot b$ < 4 m²/s | $C_f$ para $V_z \cdot b$ > 10 m²/s |
|---|---|---|
| Triángulo con una arista frente al viento, $r/b = 1/4$ | 1,2 | 0,5 |
| Triángulo con una arista frente al viento, $r/b = 1/12$ | 1,4 | 1,4 |
| Triángulo con una arista frente al viento, $r/b = 1/48$ | 1,3 | 1,3 |
| Triángulo con una cara frente al viento, $r/b = 1/4$ | 1,3 | 0,5 |
| Triángulo con una cara frente al viento, $1/12 > r/b > 1/48$ | 2,1 | 2,1 |

Notas:

1. Los valores en Tabla I.1 se han derivado de los ensayos en túnel de viento que se describen en el trabajo Delaney, N.K. y Sorensen, N.E., “Low-speed Drag of Cylinders of Various Shapes”, National Advisory Committee for Aeronautics, Technical Note 3038, 1953.
2. Los coeficientes de fuerza para formas prismáticas con secciones transversales redondeadas en las aristas dependen del número de Reynolds ($Re$):

$$ Re = \frac{V\,b}{\nu} $$

   siendo:

   - $V$ la velocidad básica del viento en m/s de las Figuras 1.5-1 A-D.
   - $b$ una dimensión de la sección transversal, en m.
   - $\nu$ la viscosidad cinemática

3. Para aire a presión y temperatura constantes, $Re$ es proporcional a $V \cdot b$. En flujo turbulento de gran escala el número de Reynolds “crítico” varía en un amplio rango en el cual se puede interpolar linealmente.

## I.3. Formas prismáticas con secciones transversales de aristas vivas

Los coeficientes de fuerza para formas prismáticas con secciones transversales de aristas vivas, con excepción de los prismas rectangulares, se obtendrán de la Tabla I.2.

Nota: Los coeficientes de fuerza para secciones de aristas vivas son independientes del número de Reynolds. La Tabla I.2 presenta los valores para las secciones transversales poligonales más comunes, con excepción de los prismas rectangulares, que se tratan separadamente en el artículo I.4.

## I.4. Prismas de seccion rectangular

Los coeficientes de fuerza C_{fx} y C_{fy} para prismas de sección rectangular se obtendrán de Tablas I.3A y I.3B.

Para estructuras con relaciones d/b > 1, inclinadas con respecto al viento un ángulo θ ≤ 15º, los valores de C_{fx} obtenidos de Tabla I.3A deberán incrementarse por el factor [1 + (d/b) tg θ].

Para estructuras con relaciones d/b ≤ 1, inclinadas con respecto al viento un ángulo θ ≤ 15º no se requiere incrementar los valores C_{fx}.

## I.5. Perfiles estructurales

Los coeficientes de fuerza C_{fx} y C_{fy} para secciones de perfiles, simples o compuestas, se obtienen de Tabla I.4. En la misma, el ángulo θ de dirección del viento debe medirse siempre en sentido antihorario.

## I.6. Coeficientes de fuerza para tirantes, cables y tuberías de esbeltez infinita

Los coeficientes de fuerza C_f para tirantes, cables y tuberías de esbeltez infinita se obtendrán de la Tabla I.5.

## I.7. Correcciones por esbeltez

Los factores de corrección por esbeltez K_e se obtendrán de Tabla I.6, donde la relación de esbeltez de la estructura o elemento estructural es mayor que 8,0.

Nota:

Cuando la esbeltez de la estructura o elemento estructural se reduce se facilita el flujo de aire alrededor de sus extremos. Este trayecto adicional de aire reduce la magnitud de la fuerza promedio actuante.

**Tabla I.2. Coeficientes de fuerza para prismas con aristas vivas**

![](../figuras/tab-I.2.jpg)

*Descripción de la figura:* secciones con el viento $V$ de izquierda a derecha y la dimensión $b$ de cada una. En el cuadrado con arista frente al viento, $b$ es el lado; en las demás, la dimensión perpendicular al viento.

| Forma de la sección | Coeficiente de fuerza, $C_f$ |
|---|---|
| Cuadrado con cara frente al viento | 2,2 |
| Cuadrado con arista frente al viento | 1,5 |
| Triángulo equilátero con arista frente al viento | 1,2 |
| Triángulo equilátero con cara frente al viento | 2,0 |
| Triángulo rectángulo (el ángulo recto frente al viento) | 1,55 |
| Octógono | 1,4 |
| Dodecágono | 1,3 |

**Tabla I.3A. Coeficientes de fuerza $C_{fx}$ para prismas rectangulares**

![](../figuras/tab-I.3A.jpg)

*Descripción de la figura:* rectángulo de lado $d$ en la dirección de $F_x$ y lado $b$ perpendicular a ella; $\theta$ es el ángulo entre la dirección del viento y la de $F_x$.

| Relación de dimensiones, $d/b$ | Coeficiente de fuerza, $C_{fx}$ |
|---|---|
| 0,10 | 2,2 |
| 0,65 | 3,0 |
| 1 | 2,2 |
| 2 | 1,6 |
| 4 | 1,3 |
| ≥ 10 | 1,1 |

**Tabla I.3B. Coeficientes de fuerza $C_{fy}$ para prismas rectangulares**

![](../figuras/tab-I.3B.jpg)

*Descripción de la figura:* rectángulo de lados $d$ y $b$, con $F_y$ en la dirección del lado $b$; $\theta$ es el ángulo entre la dirección del viento y la del lado $d$.

| Relación de dimensiones, $d/b$ | Coeficiente de fuerza, $C_{fy}$ |
|---|---|
| 0,5 | ± 1,2 |
| 1,5 | ± 0,8 |
| 2,5 | ± 0,6 |
| 4 | ± 0,8 |
| ≥ 20 | ± 1,0 |

Notas:

1. Los datos de la Tabla I.3A se tomaron de Jancauskas, E.D., “The Cross-Wind Exitation [sic] of Bluff Structuras [sic]”, Ph.D.Thesis, Monash University, 1983. El valor máximo de $C_{fx}$ que se obtiene para secciones con relaciones $d/b$ alrededor de 0,65, fueron presentados por primera vez por Nakaguchi, N., Hashimoto, K. y Muto, S. “An Experimental Study on Aerodynamic Drag of Rectangular Cylinders”, Journal Japan Society for Aeronautical and Space Sciences, Vol.16, 1968.
2. La Tabla I.3B contiene valores máximos de $C_{fy}$ para ángulos $\theta < 20°$. Este tipo de variación puede ocurrir en flujo turbulento nominalmente paralelo a una cara.
3. Para direcciones oblicuas de viento $\theta > 20°$, se necesita de información más detallada o el consejo de especialistas.

**Tabla I.4. Coeficientes de fuerza $C_{fx}$, $C_{fy}$ para perfiles estructurales**

![](../figuras/tab-I.4.jpg)

*Descripción de la figura:* nueve perfiles (a a i, de izquierda a derecha y de arriba abajo; las letras no figuran en el original). Cada uno indica la dirección del viento para $\theta$ = 0°, los sentidos positivos de $F_x$ y $F_y$ y las dimensiones $b$ y $d$. Salvo en el perfil b, que está girado, $F_x$ tiene la dirección del viento a 0° y $b$ es perpendicular a ella.

- a) Ángulo de alas desiguales, $d = 0{,}5b$: ala larga $b$ vertical, a sotavento, y ala corta $d$ horizontal, arriba.
- b) Ángulo de alas iguales, $d = b$, girado, con la abertura hacia el viento a 0°. $F_x$ y $F_y$ son paralelas a las alas.
- c) Dos ángulos en cruz, $x = 0{,}1b$, $d = b$.
- d) Dos ángulos enfrentados que forman una T, separados $x = 0{,}1b$, con $d = 0{,}45b$: alas $b$ hacia el viento a 0°.
- e) T armada con chapas y dos ángulos, $d = 1{,}1b$: ala $b$ hacia el viento a 0°.
- f) Perfil U, $d = 0{,}43b$: abertura hacia el viento a 0°, alma $b$ a sotavento.
- g) Perfil doble T, $d = 0{,}48b$: alma $b$ perpendicular al viento a 0°.
- h) Perfil doble T, $d = b$: alma $b$ perpendicular al viento a 0°.
- i) Sección cajón de dos perfiles U con platabandas, $d = 1{,}6b$.

| $\theta$ | a) $C_{fx}$ | a) $C_{fy}$ | b) $C_{fx}$ | b) $C_{fy}$ | c) $C_{fx}$ | c) $C_{fy}$ |
|---|---|---|---|---|---|---|
| 0° | +1,9 | +0,95 | +1,8 | +1,8 | +1,75 | +0,1 |
| 45° | +1,8 | +0,8 | +2,1 | +1,8 | +0,85 | +0,85 |
| 90° | +2,0 | +1,7 | -1,9 | -1,0 | +0,1 | +1,75 |
| 135° | -1,8 | -0,1 | -2,0 | +0,3 | -0,75 | +0,75 |
| 180° | -2,0 | +0,1 | -1,4 | -1,4 | -1,75 | -0,1 |

| $\theta$ | d) $C_{fx}$ | d) $C_{fy}$ | e) $C_{fx}$ | e) $C_{fy}$ | f) $C_{fx}$ | f) $C_{fy}$ |
|---|---|---|---|---|---|---|
| 0° | +1,6 | 0 | +2,0 | 0 | +2,05 | 0 |
| 45° | +1,5 | -0,1 | +1,2 | +0,9 | +1,85 | +0,6 |
| 90° | -0,95 | +0,7 | -1,6 | +2,15 | 0 | +0,6 |
| 135° | -0,5 | +1,05 | -1,1 | +2,4 | -1,6 | +0,4 |
| 180° | -1,5 | 0 | -1,7 | ±2,1 | -1,8 | 0 |

| $\theta$ | g) $C_{fx}$ | g) $C_{fy}$ | h) $C_{fx}$ | h) $C_{fy}$ | i) $C_{fx}$ | i) $C_{fy}$ |
|---|---|---|---|---|---|---|
| 0° | +2,05 | 0 | +1,6 | 0 | +1,4 | 0 |
| 45° | +1,95 | +0,6 | +1,5 | +1,5 | +1,2 | +1,6 |
| 90° | ±0,5 | +0,9 | 0 | +1,9 | 0 | +2,2 |

**Tabla I.4 (continuación). Coeficientes de fuerza $C_{fx}$, $C_{fy}$ para perfiles estructurales**

Nota:

Estos datos no se publicaron y aparecen por primera vez en las normas suizas SIA Technische Normen Nr.160, “Normen für Belastungsannahmen, die Inbetriebnahme und die Uberwachung Bauten”, 1956. Se debe notar que la dimensión $b$ utilizada en la definición de los coeficientes de fuerza no siempre es normal a la dirección del flujo.

**Tabla I.5. Coeficientes de fuerza para cables, tirantes y tuberías**

| Elemento | Características del flujo de aire | Características de la superficie | $C_f$ |
|---|---|---|---|
| Cables | $V_z b$ < 0,6 m²/s | Trenzados finos | 1,20 |
| Cables | $V_z b$ < 0,6 m²/s | Trenzados gruesos | 1,30 |
| Cables | $V_z b$ ≥ 0,6 m²/s | Trenzados finos | 0,90 |
| Cables | $V_z b$ ≥ 0,6 m²/s | Trenzados gruesos | 1,10 |
| Tirantes y tuberías | $V_z b$ < 0,6 m²/s | Lisa | 1,20 |
| Tirantes y tuberías | $V_z b$ < 0,6 m²/s | Moderadamente rugosa | 1,20 |
| Tirantes y tuberías | $V_z b$ ≥ 0,6 m²/s | Lisa | 0,50 |
| Tirantes y tuberías | $V_z b$ ≥ 0,6 m²/s | Moderadamente rugosa | 0,70 |

**Tabla I.6. Factor de corrección por relación de esbeltez**

| Relación de esbeltez, $\ell/b$ | Factor de corrección, $K_e$ |
|---|---|
| 8 | 0,7 |
| 14 | 0,8 |
| 30 | 0,9 |
| 40 o más | 1,0 |

Nota: Para valores intermedios de la relación de esbeltez ($\ell / b$), se permite la interpolación lineal.
