=== p462R1
**Tabla 24.2.2. Flecha máxima calculada admisible**

| Elemento | Condición | | Flecha considerada | Límite de flecha |
|---|---|---|---|---|
| Cubiertas planas | Que no soporten ni estén unidos a elementos no estructurales susceptibles de sufrir daños debido a grandes flechas | | Flecha inmediata debida a $L_r$, $S$ y $R$ | $\ell/180$ ⁽¹⁾ |
| Entrepisos | Que no soporten ni estén unidos a elementos no estructurales susceptibles de sufrir daños debido a grandes flechas | | Flecha inmediata debida a $L$ | $\ell/360$ |
| Cubiertas o entrepisos | Que soporten o estén unidos a elementos no estructurales | Susceptibles de sufrir daños debido a grandes flechas | La parte de la flecha total que ocurre después de que los elementos no estructurales se unan (la suma de la flecha a largo plazo debida a todas las cargas de larga duración, y la flecha inmediata debida a cualquier sobrecarga adicional) ⁽²⁾ | $\ell/480$ ⁽³⁾ |
| Cubiertas o entrepisos | Que soporten o estén unidos a elementos no estructurales | No susceptibles de sufrir daños debido a grandes flechas | (ídem) ⁽²⁾ | $\ell/240$ ⁽⁴⁾ |

=== p463R1
$$ M_{cr} = \frac{f_r I_g}{y_t} \tag{24.2.3.5} $$

**Tabla 24.2.3.5. Momento de inercia efectivo, $I_e$**

| Momento en servicio | Momento efectivo de inercia, $I_e$, mm⁴ | |
|---|---|---|
| $M_a \le (2/3)\,M_{cr}$ | $I_g$ | (a) |
| $M_a > (2/3)\,M_{cr}$ | $\dfrac{I_{cr}}{1 - \left(\dfrac{(2/3)\,M_{cr}}{M_a}\right)^2\left(1 - \dfrac{I_{cr}}{I_g}\right)}$ | (b) |

=== p464R1
$$ I_e = \left(\frac{M_{cr}}{M_a}\right)^3 I_g + \left[1 - \left(\frac{M_{cr}}{M_a}\right)^3\right] I_{cr} \tag{24.2.3.9a} $$

=== p464R2
$$ M_{cr} = \frac{(f_r + f_{pe})\,I_g}{y_t} \tag{24.2.3.9b} $$

=== p464R3
$$ \lambda_\Delta = \frac{\xi}{1 + 50\,\rho'} \tag{24.2.4.1.1} $$

=== p465C1
**Figura C 24.2.4.1. Factor multiplicador para las flechas a largo plazo.**

{{IMG}}

*Descripción de la figura:* curva del factor dependiente del tiempo ξ (0 a 2,0) en función de la duración de las cargas (0 a 60 meses): crece rápidamente al principio (≈1,0 a los 3 meses, ≈1,2 a los 6, ≈1,4 a los 12) y tiende a 2,0 a los 60 meses.

=== p465R2
**Tabla 24.2.4.1.3. Factor dependiente del tiempo para cargas de larga duración**

| Tiempo de la carga de larga duración, meses | Factor dependiente del tiempo, ξ |
|---|---|
| 3 | 1,0 |
| 6 | 1,2 |
| 12 | 1,4 |
| 60 ó más | 2,0 |

=== p467R1
**Tabla 24.3.2. Separación máxima de la armadura con adherencia en vigas y losas en una dirección pretensadas Clase C y no pretensadas**

| Tipo de armadura | | Separación máxima, $s$, mm |
|---|---|---|
| Barras o alambres conformados | Menor de: | $380\left(\dfrac{280}{f_s}\right) - 2{,}5c_c$ |
| | | $300\left(\dfrac{280}{f_s}\right)$ |
| Armadura de pretensado con adherencia | Menor de: | $\left(\dfrac{2}{3}\right)\left[380\left(\dfrac{280}{\Delta f_{ps}}\right) - 2{,}5c_c\right]$ |
| | | $\left(\dfrac{2}{3}\right)\left[300\left(\dfrac{280}{\Delta f_{ps}}\right)\right]$ |
| Combinación de barras o alambres conformados y armadura de pretensado con adherencia | Menor de: | $\left(\dfrac{5}{6}\right)\left[380\left(\dfrac{280}{\Delta f_{ps}}\right) - 2{,}5c_c\right]$ |
| | | $\left(\dfrac{5}{6}\right)\left[300\left(\dfrac{280}{\Delta f_{ps}}\right)\right]$ |

=== p471R1
**Tabla 24.5.2.1. Clasificación de los elementos pretensados sometidos a flexión basada en $f_t$**

| Comportamiento supuesto | Clase | Límites de $f_t$ |
|---|---|---|
| No fisurado | U ⁽¹⁾ | $f_t \le 0{,}62\sqrt{f'_c}$ |
| Transición entre fisurado y no fisurado | T | $0{,}62\sqrt{f'_c} < f_t \le \sqrt{f'_c}$ |
| Fisurado | C | $f_t > \sqrt{f'_c}$ |

⁽¹⁾ Los sistemas de losas pretensadas en dos direcciones deben ser diseñadas como Clase U con $f_t \le 0{,}5\sqrt{f'_c}$.

=== p472R1
**Tabla C 24.5.2.1. Requisitos de diseño comportamiento en servicio**

| | Pretensado Clase U | Pretensado Clase T | Pretensado Clase C | No pretensado |
|---|---|---|---|---|
| Comportamiento supuesto | No fisurado | Transición entre no fisurado y fisurado | Fisurado | Fisurado |
| Propiedades de la sección para calcular las tensiones bajo cargas de servicio | Sección bruta 24.5.2.2 | Sección bruta 24.5.2.2 | Sección fisurada 24.5.2.3 | No hay requisitos |
| Tensión admisible en la transferencia | 24.5.3 | 24.5.3 | 24.5.3 | No hay requisitos |
| Tensión de compresión admisible basado en la sección no fisurada | 24.5.4 | 24.5.4 | No hay requisitos | No hay requisitos |
| Tensión a tracción bajo cargas de servicio 24.5.2.1 | $\le 0{,}62\sqrt{f'_c}$ | $0{,}62\sqrt{f'_c} < f_t \le \sqrt{f'_c}$ | No hay requisitos | No hay requisitos |
| Base para el cálculo de las flechas | 24.2.3.8, 24.2.4.2 Sección bruta | 24.2.3.9, 24.2.4.2 Sección fisurada, bilineal | 24.2.3.9, 24.2.4.2 Sección fisurada, bilineal | 24.2.3, 24.2.4.1 Momento de inercia efectivo |
| Control de fisuración | No hay requisitos | No hay requisitos | 24.3 | 24.3 |
| Cálculo de $\Delta f_{ps}$ o $f_s$ para el control de fisuración | — | — | Análisis de sección fisurada | $M/(A_s \times \text{brazo de palanca})$ ó $(2/3)f_y$ |
| Armadura superficial | No hay requisitos | No hay requisitos | 9.7.2.3 | 9.7.2.3 |

=== p473R1
**Tabla 24.5.3.1. Límites para las tensiones a compresión en el hormigón después de la aplicación del pretensado**

| Ubicación | Límite de la tensión de compresión |
|---|---|
| En los extremos de elementos simplemente apoyados | $0{,}70f'_{ci}$ |
| En otras ubicaciones | $0{,}60f'_{ci}$ |

=== p473R2
**Tabla 24.5.3.2. Límites para las tensiones de tracción en el hormigón después de la aplicación del pretensado, sin armadura adicional con adherencia en la zona traccionada**

| Ubicación | Límite de la tensión de tracción en el hormigón |
|---|---|
| En los extremos de elementos simplemente apoyados | $0{,}5\sqrt{f'_{ci}}$ |
| En otras ubicaciones | $0{,}25\sqrt{f'_{ci}}$ |

=== p473R3
**Tabla 24.5.4.1. Límite para las tensiones de compresión bajo cargas de servicio**

| Condición de carga | Límite de la tensión a compresión en el hormigón |
|---|---|
| Pretensado más cargas permanentes en el tiempo | $0{,}45f'_c$ |
| Pretensado más todas las cargas | $0{,}60f'_c$ |
