=== p032R1
**Tabla 2.1. Peligrosidad sísmica**

| Zona sísmica | Peligrosidad |
|---|---|
| 0 | Muy reducida |
| 1 | Reducida |
| 2 | Moderada |
| 3 | Elevada |
| 4 | Muy elevada |

=== p033R1
**Figura 2.1. Zonificación sísmica de la República Argentina.**

{{IMG}}

*Descripción de la figura:* mapa de la República Argentina a escala 1:5.000.000, con las zonas sísmicas 0 a 4 en colores y el aviso «Consultar www.inpres.gov.ar». La zona 4 abarca el sur de San Juan y el norte de Mendoza. La rodean la zona 3 (oeste de La Rioja, resto de San Juan y centro de Mendoza) y la zona 2. Hay otra zona 3 en Salta y Jujuy, y una tercera en el oeste de Tierra del Fuego. El listado por departamento está en el Anexo A. La leyenda del mapa da:

| Zona | Peligrosidad sísmica | Aceleración máxima del suelo |
|---|---|---|
| 0 | Muy reducida | 0,04 g |
| 1 | Reducida | 0,10 g |
| 2 | Moderada | 0,18 g |
| 3 | Elevada | 0,25 g |
| 4 | Muy elevada | 0,35 g |

*Nota de transcripción: para las zonas 1 y 2 la leyenda del mapa (0,10 g y 0,18 g) no coincide con los valores a_s de la Tabla 3.1 (0,08 y 0,15). Los espectros de diseño se definen con la Tabla 3.1.*

=== p034R1
**Tabla 2.2. Clasificación del sitio – Influencia del suelo**

| Tipo espectral | Sitio | Descripción del perfil de suelos | Velocidad media de la onda de corte, V_{sm} (m/s) | Nº de golpes medio del ensayo de penetración normalizado, N_m | Resistencia media al corte no drenado, S_{um} (kPa) |
|---|---|---|---|---|---|
| Tipo 1 | S_A | Formación de roca dura, con presencia superficial y escasa meteorización. | >1500 | - | - |
| Tipo 1 | S_B | Formación de roca dura con pequeña capa de suelo denso y/o roca meteorizada <3m | 760 a 1500 | - | - |
| Tipo 1 | S_C | Formación de roca blanda o meteorizada que No cumple con S_A y S_B. Gravas y/o arenas muy densas. Suelo cohesivo pre-consolidado, muy duro. Gravas y/o arenas de densidad media. | 360 a 760 | >50 | >100 |
| Tipo 2 | S_D | Suelo cohesivo consistente, de baja plasticidad. Gravas y/o arenas de baja densidad. | 180 a 360 | 15 a 50 | 50 a 100 |
| Tipo 3 | S_E | Suelo cohesivo blando de baja plasticidad. | <180 | <15 | <50 |
| (no asignado) | S_F | Suelos dinámicamente inestables. Requieren estudios especiales. | (vacía) | (vacía) | (vacía) |

=== p035R1
$$ V_{sm} = \frac{30}{\left[\Sigma\left(\dfrac{t_i}{V_{si}}\right)\right]} \tag{2.1} $$

$$ N_m = \frac{30}{\left[\Sigma\left(\dfrac{t_i}{N_i}\right)\right]} \tag{2.2} $$

$$ S_{um} = \frac{30}{\left[\Sigma\left(\dfrac{t_i}{S_{ui}}\right)\right]} \tag{2.3} $$

=== p037R1
**Tabla 2.3. Condiciones de regularidad en planta**

| Línea | Condiciones | Ver Sección |
|---|---|---|
| 1_a | Son estructuras torsionalmente regulares o con irregularidad torsional baja cuando en todos los niveles o masas se cumple: Δ_{bk}/Δ_{mk} ≤ 1,2 | |
| 1_b | Son estructuras con irregularidad torsional media cuando en algún nivel o masa se cumple: 1,2 < Δ_{bk}/Δ_{mk} ≤ 1,4 | |
| 1_c | Son estructuras con irregularidad torsional extrema cuando en algún nivel o masa se cumple: Δ_{bk}/Δ_{mk} ≥ 1,4 | 2.6.3- a) |
| 2_a | Son estructuras regulares cuando los elementos resistentes para acción sísmica son continuos en altura y el esfuerzo se mantiene en un único plano vertical | |
| 2_b | Son estructuras irregulares todos los casos no incluidos en 2_a | 2.6.3- b) |
| 3_a | Son estructuras regulares los sistemas formados por elementos perpendiculares o con doble simetría | 3.2 |
| 3_b | Son estructuras irregulares todos los casos no incluidos en 3_a | 3.2. |
| 4_a | Son estructuras regulares de esquinas entrantes cuando la proyección de la planta se extiende más allá de la esquina entrante una longitud menor al 15% de las dimensiones de la planta en las direcciones de análisis | |
| 4_b | Son estructuras irregulares de esquinas entrantes todas aquéllas no incluidas en 4_a | 2.6.3. e) |

=== p038R1
**Tabla 2.4. Condiciones de regularidad en altura**

| Línea | Condiciones | Ver Sección |
|---|---|---|
| 1_a | Son estructuras regulares o con irregularidad baja en rigidez cuando en todos los niveles o masas se cumple: Δ_{mk} ≤ 1,4 Δ_{mk+1} | |
| 1_b | Son estructuras con irregularidad de rigidez media cuando en algún nivel se cumple: 1,4 Δ_{mk+1} < Δ_{mk} ≤ 1,7 Δ_{mk+1} | |
| 1_c | Son estructuras con irregularidad de rigidez extrema cuando en algún nivel se cumple: 1,7 Δ_{mk+1} ≤ Δ_{mk} | 2.6.3- a) |
| 2 | Son estructuras con regularidad de masas cuando las masas de cada nivel varían menos de 30% respecto de los niveles adyacentes ⁽¹⁾ | 2.7.2. |
| 3 | Son estructuras con regularidad geométrica cuando en todos los niveles la dimensión horizontal del sistema resistente varía menos del 30% respecto de los niveles adyacentes | |
| 4_a | Son estructuras regulares cuando los elementos verticales son continuos en altura o los retranqueos en su plano son inferiores a la longitud del elemento. Las dimensiones de los componentes son constantes o crecientes hacia abajo | |
| 4_b | Son estructuras irregulares todos los casos no incluidos en 4_a | 2.6.3- b), 2.6.3- c) |
| 5_a | Son estructuras regulares en resistencia cuando en todos los niveles la resistencia lateral es superior al 80% de la resistencia del nivel inmediato superior | 2.6.3.d) |
| 5_b | Son estructuras irregulares todos los casos no incluidos en 5_a (piso débil) | 2.6.3.a), 2.6.3.d) |

=== p039R1
**Tabla 2.5. Condiciones para la aplicación del método estático**

| Zona sísmica | Altura máxima de la construcción (m): A_o | Altura máxima (m): A | Altura máxima (m): B | Regularidad en planta, Tabla 2.3 – Línea: A_o | Regularidad en planta: A | Regularidad en planta: B | Regularidad en altura, Tabla 2.4 – Línea: A_o | Regularidad en altura: A | Regularidad en altura: B |
|---|---|---|---|---|---|---|---|---|---|
| 3 y 4 | 12 | 30 | 45 | 1_a, 3_a, 4_a | 1_b, 4_a | 1_b | 1_a, 2, 3, 5_a | 1_b, 2, 3, 5_a | 1_b, 2, 3, 5_a |
| 0\*, 1 y 2 | 16 | 45 | 60 | 1_b | 1_b | 1_b | 1_a, 2, 3 | 1_b, 2, 3 | 1_b, 2, 3 |

=== p131C1
**Figura C 2.1. Regularidad en planta**

{{IMG}}

*Descripción de la figura:* tres partes.

a) Evaluación de la regularidad torsional: plantas superpuestas de los niveles K-2, K-1 y K, con la del nivel K desplazada y girada. Se marcan los desplazamientos relativos de los bordes Δ_{bk mín} y Δ_{bk máx} y el promedio Δ_{mk} = (Δ_{bk máx} + Δ_{bk mín})/2. Regularidad: Δ_{bk}/Δ_{mk} ≤ 1,2. Irregularidad media: 1,2 < Δ_{bk}/Δ_{mk} ≤ 1,4. Irregularidad extrema: Δ_{bk}/Δ_{mk} ≥ 1,4.

b) Ortogonalidad y simetría: cuatro plantas con tabiques. Son regulares las que tienen los tabiques en dos direcciones perpendiculares, tabiques perpendiculares más cuatro a 45° en las esquinas, y la hexagonal con tres tabiques en lados alternados. Es irregular la que tiene tabiques oblicuos sin simetría.

c) Definición de desplazamiento y retranqueo: edificio en perspectiva con los elementos E_1 y E_2. «d_1 es el desplazamiento paralelo al plano del elemento E_1. d_2 es el retranqueo en el plano del elemento E_2.»

=== p133C1
**Figura C 2.2. Regularidad en altura**

{{IMG}}

*Descripción de la figura:* esquemas en elevación.

- a) Regularidad de rigidez. Regular: Δ_{mk} ≤ 1,4 Δ_{mk+1}. Irregularidad media: 1,4 Δ_{mk+1} ≤ Δ_{mk} ≤ 1,7 Δ_{mk+1}. Irregularidad extrema: Δ_{mk} > 1,7 Δ_{mk+1}.
- b) Regularidad de masas: 0,7 ≤ W_k/W_{k+1} ≤ 1,3.
- c) Regularidad geométrica: 0,7 ≤ L_k/L_{k+1} ≤ 1,3, con L_k la dimensión horizontal en el nivel k.
- d) Regularidad de resistencia: V_{uk}/V_{uk+1} ≥ 0,80.
- e.1) Regularidad de elementos: tabique continuo en toda la altura (H_E = H); tabique cuya longitud crece hacia abajo (L_k > L_{k+1}); tabique con un retranqueo en su plano, L_R, menor que la longitud del elemento, L_E.
- e.2) Irregularidad de elementos: tabique que no llega al nivel superior (H_E < H); tabique cuya longitud disminuye hacia abajo (L_k < L_{k+1}, L_1 < L_2); tabique con un retranqueo L_R mayor que la longitud del elemento L_E.

=== p135C1
**Tabla C 2.1. Aplicabilidad de los métodos de análisis estructural**

| Tipo de regularidad | Condición de regularidad | Línea | Caso | Zonas 3 y 4: A_o | Zonas 3 y 4: A | Zonas 3 y 4: B | Zonas 0, 1 y 2: A_o | Zonas 0, 1 y 2: A | Zonas 0, 1 y 2: B |
|---|---|---|---|---|---|---|---|---|---|
| Regularidad en planta, Tabla 2.3. | 1 Torsional | 1_a | Regular | E | E | E | E | E | E |
| Regularidad en planta, Tabla 2.3. | 1 Torsional | 1_b | Irregularidad media | D | E | E | E | E | E |
| Regularidad en planta, Tabla 2.3. | 1 Torsional | 1_c | Irregularidad extrema | R | R | R | R | D | D |
| Regularidad en planta, Tabla 2.3. | 2 Continuidad de elementos | 2_a | Regular | E | E | E | E | E | E |
| Regularidad en planta, Tabla 2.3. | 2 Continuidad de elementos | 2_b | Irregular | E | E | E | E | E | E |
| Regularidad en planta, Tabla 2.3. | 3 Ortogonalidad | 3_a | Regular | E | E | E | E | E | E |
| Regularidad en planta, Tabla 2.3. | 3 Ortogonalidad | 3_b | Irregular | E | E | E | E | E | E |
| Regularidad en planta, Tabla 2.3. | 4 Esquinas entrantes | 4_a | Regular | E | E | E | E | E | E |
| Regularidad en planta, Tabla 2.3. | 4 Esquinas entrantes | 4_b | Irregular | D | D | E | E | E | E |
| Regularidad en altura, Tabla 2.4. | 1 Rigidez | 1_a | Regular | E | E | E | E | E | E |
| Regularidad en altura, Tabla 2.4. | 1 Rigidez | 1_b | Irregularidad media | D | E | E | D | E | E |
| Regularidad en altura, Tabla 2.4. | 1 Rigidez | 1_c | Irregularidad extrema | R | R | R | R | D | E |
| Regularidad en altura, Tabla 2.4. | 2 Masas | (vacía) | Regular | E | E | E | E | E | E |
| Regularidad en altura, Tabla 2.4. | 2 Masas | (vacía) | Irregular | D | D | D | D | D | E |
| Regularidad en altura, Tabla 2.4. | 3 Dimensiones horizontales | (vacía) | Regular | E | E | E | E | E | E |
| Regularidad en altura, Tabla 2.4. | 3 Dimensiones horizontales | (vacía) | Irregular | D | D | D | D | D | E |
| Regularidad en altura, Tabla 2.4. | 4 Retranqueos en su plano | 4_a | Regular | E | E | E | E | E | E |
| Regularidad en altura, Tabla 2.4. | 4 Retranqueos en su plano | 4_b | Irregular | E | E | E | E | E | E |
| Regularidad en altura, Tabla 2.4. | 5 Resistencia horizontal | 5_a | Regular | E | E | E | E | E | E |
| Regularidad en altura, Tabla 2.4. | 5 Resistencia horizontal | 5_b | Irregular | R | R | R | R | D | E |

**E**: Método Estático; **D**: Métodos Dinámicos; **R**: Rediseñar la Estructura

*Nota de transcripción: esta tabla, orientativa, no coincide en todo con la Tabla 2.5 del Reglamento, que es la obligatoria. Por ejemplo, para el grupo A_o en zonas 3 y 4 la Tabla 2.5 exige la línea 3_a, y aquí la línea 3_b figura con método estático; y para el grupo B en zonas 0, 1 y 2 exige las líneas 2 y 3, y aquí el caso irregular figura con método estático.*
