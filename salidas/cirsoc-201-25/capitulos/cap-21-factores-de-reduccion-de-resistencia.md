# Capítulo 21. Factores de reducción de resistencia

*Reglamento CIRSOC 201-25 (julio 2025). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 397–402.*

## 21.1. Alcance

**21.1.1.** Este capítulo aplica a la selección de los factores de reducción de resistencia usados en el dimensionamiento, excepto en lo que se permite en el Capítulo 27.

> **Comentario C 21.1.1.** Los propósitos de los factores de reducción de resistencia φ son:
>
> (1) tener en cuenta la probabilidad de existencia de elementos con una resistencia baja debida a variaciones en la resistencia de los materiales y las dimensiones,
>
> (2) tener en cuenta inexactitudes en las ecuaciones de cálculo,
>
> (3) reflejar la ductilidad disponible y la confiabilidad requerida para el elemento sometido a los efectos de carga en consideración, y
>
> (4) reflejar la importancia del elemento en la estructura (MacGregor, 1976; Winter, 1979).

## 21.2. Factores de reducción de resistencia para elementos de hormigón estructural y conexiones

**21.2.1.** Los factores de reducción de resistencia, φ, deben cumplir con la Tabla 21.2.1, excepto lo modificado por los artículos 21.2.2, 21.2.3 y 21.2.4.

**Tabla 21.2.1. Factores de reducción de resistencia, φ**

| | Acción o elemento estructural | φ | Excepciones |
|---|---|---|---|
| (a) | Momento, fuerza axial o momento y fuerza axial combinados | 0,65 a 0,90 de acuerdo con 21.2.2 | Cerca de los extremos de elementos pretesados donde los cordones no se han anclado totalmente, φ debe cumplir con 21.2.3. |
| (b) | Corte | 0,75 | Se presentan requisitos adicionales en 21.2.4 para estructuras proyectadas para resistir efectos sísmicos. |
| (c) | Torsión | 0,75 | — |
| (d) | Aplastamiento | 0,65 | — |
| (e) | Zonas de anclajes de postesado | 0,85 | — |
| (f) | Ménsulas cortas | 0,75 | — |
| (g) | Puntales, tensores, zonas nodales y áreas de apoyo dimensionadas de acuerdo con el método puntal-tensor del Capítulo 23 | 0,75 | — |
| (h) | Componentes de conexiones de elementos prefabricados controlados por fluencia de elementos de acero a tracción | 0,90 | — |
| (i) | Elementos de hormigón simple | 0,60 | — |
| (j) | Anclajes en elementos de hormigón | 0,45 a 0,75 de acuerdo con el Capítulo 17 | — |

> **Comentario C 21.2.1.** En este Reglamento, los factores de reducción de resistencia son compatibles con las combinaciones de carga del ASCE/SEI 7-10, cuyo texto se ha adaptado para el desarrollo del Reglamento CIRSOC 101-25 y Reglamento CIRSOC 102-25, las cuales forman la base para las combinaciones de mayoración de carga requeridas por el Capítulo 5.
>
> (e) Los resultados experimentales sobre zonas de anclaje de postesado (Breen et al. 1994) reflejan una amplia dispersión de resultados. Estos resultados se consideran usando un factor φ igual a 0,85 y limitando la resistencia nominal a compresión del hormigón no confinado en la zona general a 0,7λf'_{ci} en el artículo 25.9.4.5.2, donde λ se define en el artículo 19.2.4. En consecuencia, la resistencia efectiva de cálculo para hormigón no confinado es 0,85×0,7λf'_{ci} = 0,6λf'_{ci} en la zona general.
>
> (f) El comportamiento de la ménsulas cortas es controlado principalmente por corte; por lo tanto, se usa un solo valor de φ = 0,75 para todos los modos potenciales de falla.
>
> (i) El factor de resistencia, φ, para los elementos de hormigón simple se ha hecho igual para todos los modos de falla potenciales. Dado que tanto la resistencia a tracción por flexión como la resistencia a corte para el hormigón simple dependen de las características de resistencia a tracción del hormigón, sin una reserva de resistencia o ductilidad por la ausencia de la armadura, se ha considerado apropiado usar factores de reducción de la resistencia iguales tanto para flexión como para corte.

**21.2.2.** El factor de reducción de resistencia para momento, fuerza axial o momento y fuerza axial combinados debe ser el dado por la Tabla 21.2.2.

> **Comentario C 21.2.2.** La resistencia nominal de un elemento sometido a momento, fuerza axial o a una combinación de fuerza axial y momento se alcanza cuando la deformación específica en la fibra extrema en compresión es igual al límite de deformación específica supuesto de 0,003. La deformación neta de tracción, ε_t, es la deformación específica de tracción calculada en la armadura longitudinal más traccionada en el estado de resistencia nominal, sin considerar las deformaciones específicas debidas al pretensado, fluencia lenta, contracción y temperatura. La deformación específica neta de tracción en la armadura longitudinal más traccionada se determina a partir de una distribución de deformaciones específicas lineal en el estado de resistencia nominal, como se aprecia en la Figura C 21.2.2a para un elemento no pretensado.
>
> Los elementos sometidos solamente a compresión axial se consideran controlados por compresión y los elementos sometidos solamente a tracción axial se consideran controlados por tracción.
>
> Cuando la deformación unitaria neta de tracción de la armadura longitudinal más traccionada es suficientemente grande (≥ ε_{ty} + 0,003), la sección se define como controlada por tracción, para la cual se puede esperar una clara advertencia previa de falla con flechas y fisuración excesivas. El límite de (≥ ε_{ty} + 0,003) provee suficiente ductilidad en la mayoría de los casos. En la versión anterior del presente Reglamento, el límite del comportamiento controlado por tracción estaba definido como ε_t = 0,005, establecido primariamente con base en armaduras pasivas con f_y = 420 MPa y armaduras pretensadas, con algunas consideraciones basadas en armaduras pasivas con resistencias mayores (Mast 1992). A partir del presente Reglamento, para tener en cuenta armaduras pasivas de mayor resistencia, el límite de comportamiento controlado por tracción de ε_t en la Tabla 21.2.2 se define como ε_{ty} + 0,003. Esta expresión es congruente con la recomendación de Mast (1992) para el caso general de armaduras con resistencias diferentes a 420 MPa, y resultados de ensayos que muestran que la expresión conduce a elementos con ductilidad adecuada.
>
> Una condición donde se requiere una ductilidad mayor corresponde a la redistribución de momentos en elementos continuos y pórticos, la cual está cubierta en el artículo 6.6.5. Dado que la redistribución de momentos depende de la ductilidad disponible en las zonas de articulación plástica, la redistribución de momentos se limita a secciones que tengan una deformación específica neta de tracción de al menos 0,0075.
>
> Cuando la deformación específica neta de tracción en la armadura longitudinal más traccionada es pequeña (≤ ε_{ty}), se puede esperar una condición de falla frágil por compresión, sin advertencia clara de una falla inminente. Con anterioridad, en el documento CIRSOC 201-05, el límite de deformación unitaria controlada por compresión se definía como 0,002 para armaduras con f_y = 420 MPa y todas las armaduras pretensadas, pero no estaba definido explícitamente para otros tipos de armaduras. El límite de deformación específica controlado por compresión, ε_{ty}, se define en los artículos 21.2.2.1 y 21.2.2.2 para las armaduras pasivas conformadas y pretensadas, respectivamente.
>
> Normalmente las vigas y losas están controladas por tracción, en cambio las columnas pueden estar controladas por compresión. Algunos elementos, como aquellos con carga axial pequeña y momento a flexión grande, tienden a tener deformaciones específicas netas de tracción en la armadura más traccionada dentro de los límites de ε_{ty} y (ε_{ty} + 0,003). Estas secciones se encuentran en una región de transición entre las secciones controladas por compresión y las controladas por tracción.
>
> Esta sección prescribe los factores de reducción de resistencia aplicables a las secciones controladas por tracción y las secciones controladas por compresión, y para los casos intermedios en las regiones de transición. La expresión (ε_{ty} + 0,003) define en la Tabla 21.2.2 el límite para ε_t para comportamiento controlado por tracción. Para las secciones sometidas a combinación de fuerza axial y momento, las resistencias de cálculo se determinan multiplicando tanto P_n como M_n por el valor único apropiado de φ.
>
> Para las secciones controladas por compresión, se usa un factor φ menor que para las secciones controladas por tracción porque las secciones controladas por compresión tienen menor ductilidad, son más sensibles a las variaciones en la resistencia del hormigón y generalmente se presentan en elementos que soportan áreas cargadas mayores que los elementos con secciones controladas por tracción. A las columnas con zuncho en espiral se les asigna un factor φ mayor que a las columnas con otro tipo de armadura transversal porque las columnas con zunchos en espiral tienen mayor ductilidad y tenacidad. Para las secciones que se encuentran dentro de la región de transición, el valor de φ puede ser determinado por interpolación lineal, como se aprecia en la Figura C 21.2.2b.
>
> **Figura C 21.2.2a. Distribución de deformaciones específicas y deformación específica neta de tracción en un elemento no pretensado.**
>
> ![](../figuras/fig-C21.2.2.jpg)
>
> *Descripción de la figura:* sección de un elemento no pretensado con la distribución lineal de deformaciones específicas: deformación de compresión $\varepsilon_{cu} = 0{,}003$ en la fibra extrema, profundidad del eje neutro $c$, altura $d_t$ hasta la armadura más cercana a la cara en tracción, y deformación específica neta de tracción $\varepsilon_t$ en esa armadura.
>
> **Figura C 21.2.2b. Variación de φ con la deformación específica neta de tracción en el acero extremo a tracción $\varepsilon_t$.**
>
> ![](../figuras/fig-C21.2.2-p401C1.jpg)
>
> *Descripción de la figura:* φ en función de $\varepsilon_t$: constante (0,75 para espiral; 0,65 para otros) en la zona controlada por compresión ($\varepsilon_t \le \varepsilon_{ty}$), variación lineal en la zona de transición hasta 0,90 en $\varepsilon_t = \varepsilon_{ty} + 0{,}003$, y constante 0,90 en la zona controlada por tracción.
>
> ε_t.

**21.2.2.1.** Para armaduras pasivas conformadas, ε_{ty} debe ser igual a f_y / E_s. Para armaduras pasivas conformadas con f_y = 420 MPa, se permite tomar ε_{ty} igual a 0,002.

**21.2.2.2.** Para las armaduras pretensadas, ε_{ty} debe tomarse como 0,002.

**Tabla 21.2.2. Factor de reducción de resistencia, φ, para momento, fuerza axial, o combinación de momento y fuerza axial**

| Deformación específica neta de tracción, $\varepsilon_t$ | Clasificación | φ – Zunchos en espiral que cumplen con 25.7.3 | | φ – Otro tipo de armadura transversal | |
|---|---|---|---|---|---|
| $\varepsilon_t \le \varepsilon_{ty}$ | Controlada por compresión | 0,75 | (a) | 0,65 | (b) |
| $\varepsilon_{ty} < \varepsilon_t < \varepsilon_{ty} + 0{,}003$ | Transición ⁽¹⁾ | $0{,}75 + 0{,}15\dfrac{(\varepsilon_t - \varepsilon_{ty})}{(0{,}003)}$ | (c) | $0{,}65 + 0{,}25\dfrac{(\varepsilon_t - \varepsilon_{ty})}{(0{,}003)}$ | (d) |
| $\varepsilon_t \ge \varepsilon_{ty} + 0{,}003$ | Controlada por tracción | 0,90 | (e) | 0,90 | (f) |

⁽¹⁾ Para las secciones clasificadas como de transición, se permite usar el valor de φ correspondiente a secciones controladas por compresión.

**21.2.3.** Para secciones en elementos flexionados pretesados donde no todos los cordones están anclados completamente (distancia al extremo del elemento menor que la longitud de anclaje), φ para momento debe calcularse de acuerdo con la Tabla 21.2.3, donde ℓ_{tr} se calcula con la ecuación (21.2.3), donde φ_p es el valor de φ determinado de acuerdo con la Tabla 21.2.2 en la sección transversal más cercana al extremo del elemento donde todos los cordones están anclados y ℓ_d se obtiene de acuerdo con el artículo 25.4.8.1.

$$ \ell_{tr} = \left(\frac{f_{se}}{21}\right) d_b \tag{21.2.3} $$

**Tabla 21.2.3. Factor de reducción de resistencia, φ, para secciones cercanas al extremo de elementos pretesados**

| Condición cercana al extremo del elemento | Tensión en el hormigón bajo carga de servicio ⁽¹⁾ | Distancia desde el extremo del elemento hasta la sección en consideración | φ | |
|---|---|---|---|---|
| Todos los cordones adheridos | No aplica | $\le \ell_{tr}$ | 0,75 | (a) |
| Todos los cordones adheridos | No aplica | $\ell_{tr}$ a $\ell_d$ | Interpolación lineal entre 0,75 y $\phi_p$ ⁽²⁾ | (b) |
| Uno o más cordones con adherencia inhibida | Los cálculos no indican tracción | $\le (\ell_{db} + \ell_{tr})$ | 0,75 | (c) |
| Uno o más cordones con adherencia inhibida | Los cálculos no indican tracción | $(\ell_{db} + \ell_{tr})$ a $(\ell_{db} + \ell_d)$ | Interpolación lineal entre 0,75 y $\phi_p$ ⁽²⁾ | (d) |
| Uno o más cordones con adherencia inhibida | Los cálculos indican tracción | $\le (\ell_{db} + \ell_{tr})$ | 0,75 | (e) |
| Uno o más cordones con adherencia inhibida | Los cálculos indican tracción | $(\ell_{db} + \ell_{tr})$ a $(\ell_{db} + 2\ell_d)$ | Interpolación lineal entre 0,75 y $\phi_p$ ⁽²⁾ | (f) |

⁽¹⁾ La tensión calculada en la fibra extrema de hormigón de la zona de tracción precomprimida bajo cargas de servicio después del ajuste debido a todas las pérdidas de pretensado en la sección en consideración, usando las propiedades de la sección transversal bruta.
⁽²⁾ Se permite usar un factor de reducción de resistencia de 0,75.

> **Comentario C 21.2.3.** Si se presenta una sección crítica de un elemento pretesado en una zona donde no todos los cordones se han anclado completamente, la falla puede ocurrir por adherencia. Ese tipo de falla se asemeja a una falla frágil por corte, de ahí la exigencia de un valor φ reducido para flexión con respecto al valor de φ de una sección donde todos los cordones se han anclado completamente. Para las secciones que se encuentran entre el final de la longitud de transferencia y el final de la longitud de anclaje, el valor de φ puede ser determinado por interpolación lineal, como se muestra en la Figura C 21.2.3a, donde φ_p corresponde al valor de φ en la sección transversal más cercana al extremo del elemento donde todos los cordones están totalmente anclados.
>
> Cuando la adherencia de uno o más cordones no se extienda hasta el extremo del elemento, en vez de un análisis más riguroso, φ debería tomarse como 0,75 desde el extremo del elemento hasta el extremo de la longitud de transferencia del cordón teniendo en cuenta la mayor longitud no adherida. Más allá de este punto, φ puede variar de manera lineal a φ_p en la sección transversal donde se han anclado todos los cordones, como se muestra en la Figura C 21.2.3b. Alternativamente, el valor de φ puede tomarse como 0,75 hasta llegar al punto donde todos los cordones están completamente anclados. Se considera que el embebido del cordón no adherido se inicia en el punto donde terminan las vainas que inhiben la adherencia. Más allá de ese punto, las disposiciones del artículo 25.4.8.1 se usan para determinar si los cordones se anclan en una longitud ℓ_d ó 2ℓ_d dependiendo de la tensión calculada en la zona de tracción precomprimida bajo cargas de servicio (Figura C 21.2.3b).
>
> **Figura C 21.2.3a. Variación de φ con la distancia desde el extremo libre del cordón en elementos pretesados con cordones completamente adheridos.**
>
> **Figura C 21.2.3b. Variación de φ con la distancia desde el extremo libre del cordón en elementos pretesados con cordones con adherencia inhibida.**
>
> ![](../figuras/fig-C21.2.3.jpg)
>
> *Descripción de las figuras:* (a) cordones completamente adheridos: φ = 0,75 desde el extremo libre del cordón hasta el final de la longitud de transferencia $\ell_{tr}$; luego varía linealmente hasta $\phi = \phi_p$ al final de la longitud de anclaje $\ell_d$. (b) cordones con adherencia inhibida: longitud no adherente $\ell_{db}$ desde el extremo del elemento; φ = 0,75 hasta $\ell_{db} + \ell_{tr}$; luego varía linealmente hasta $\phi_p$ al final de la longitud de anclaje, ubicada a $\ell_d$ ó $2\ell_d$ más allá de $\ell_{db}$. Nota: la localización del final de la longitud de anclaje depende de las tensiones calculadas, bajo cargas de servicio, en la fibra extrema de hormigón de la zona de tracción precomprimida.

**21.2.4.** Para elementos sismorresistentes el valor del factor de minoración de resistencia φ se establece en INPRES-CIRSOC 103 - Parte II - 2026.
