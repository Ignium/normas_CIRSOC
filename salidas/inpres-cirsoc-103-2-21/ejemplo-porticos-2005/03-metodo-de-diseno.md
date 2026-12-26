# 1.2. Método de diseño

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «R.I.» es la Parte I-1991 y «R.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Pórticos de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (2.ª edición, julio de 2013), páginas 20–62.*

Mediante el uso del programa STAAD III, se obtuvieron los desplazamientos δ_k en cada nivel del edificio, resultantes de la aplicación del estado de cargas laterales F_k en cada una de las direcciones principales de análisis. Se observa en las planillas correspondientes a cada dirección que los valores de las distorsiones de piso en cada nivel del edificio resultaron menores o iguales que los valores límites que establece el Reglamento.

**[1.5., R.II.]**

Las predicciones actuales de las características probables de los terremotos destructivos, no son sino estimaciones burdas. Así, por ejemplo, los terremotos recientes muestran demandas de resistencia mucho mayores – 3 a 4 veces – que las resistencias mínimas que especifican los reglamentos actuales. Esta crudeza en la estimación de la demanda, obliga a pensar en una estrategia de diseño que, dentro de ciertos límites, se independice de la demanda, y centre la atención en la capacidad que tienen las estructuras de disipar la energía sísmica mediante fuertes incursiones en el campo inelástico o deformaciones plásticas. Centrarse fundamentalmente en la capacidad, en el caso sísmico, significa crear estructuras que sean ampliamente tolerantes a las deformaciones impuestas, esto es, que tengan una capacidad de deformación inelástica muy superior a la máxima demanda esperada, la cual, como se expresó, es altamente incierta. En este marco, la resistencia mínima especificada por los reglamentos actuales (demanda), es sólo un valor razonable de referencia, que más tiene que ver con el comportamiento observado de estructuras ante terremotos destructivos, y con “herencias históricas”, que con las demandas reales.

Si bien, desde el punto de vista de la práctica profesional aceptada, se pretende estimar el comportamiento de una estructura que va a incursionar en el campo inelástico, mediante métodos de análisis elásticos, debe tenerse presente que esto es, en general, imposible. Esto no significa que no puedan diseñarse estructuras que se comporten satisfactoriamente ante un terremoto destructivo, sino que el análisis estructural elástico, aunque necesario, tiene una relativa importancia, debiéndose poner énfasis en los procedimientos de diseño y detallado de las estructuras de hormigón armado.

Precisamente el denominado diseño por capacidad, es un procedimiento de diseño –no de análisis– determinístico, racional y relativamente simple, desarrollado en Nueva Zelanda durante los últimos veinte años que, ha sido adoptado, también por otros países. El procedimiento se caracteriza por lo siguiente:

Se definen claramente las zonas de formación potencial de rótulas plásticas (mecanismo de colapso), las que se diseñan para que tengan una resistencia nominal tan cercana como sea posible a la resistencia requerida que proviene de las combinaciones de estados de carga especificadas en 1.3 (Cap.1, R.II.). A continuación estas zonas se detallan cuidadosamente para asegurar que las demandas estimadas de ductilidad puedan acomodarse confiablemente. Esto se logra, principalmente, con armadura transversal con pequeña separación y bien anclada.

Se inhiben, en los elementos que tienen rótulas plásticas, los modos indeseables de deformación inelástica, tales como los que podrían originarse por fallas de corte o anclaje e inestabilidad, asegurando que la resistencia de estos modos sea mayor que la de las rótulas plásticas cuando éstas desarrollan su sobrerresistencia flexional (capacidad).

Las zonas potencialmente frágiles, o aquellas componentes que no puedan tener una disipación estable de energía, se protegen asegurando que su resistencia sea mayor que las demandas que se originan por la sobrerresistencia flexional de las rótulas plásticas. Por lo tanto, estas zonas se diseñan para que permanezcan elásticas independientemente de la intensidad del terremoto y de las magnitudes de las deformaciones inelásticas que pudieran ocurrir. Este enfoque posibilita que el detallado de estos elementos sea el convencional especificado en el Reglamento CIRSOC 201 - 2005.

#### 1.2.1. Rigidez

**[2.2.2., R.II.]**

**[2.2.2.1., R.II.]** Para obtener predicciones reales de las deformaciones y de las solicitaciones internas en estructuras estáticamente indeterminadas, y para estimar el periodo de vibración, deben tenerse en cuenta los efectos del agrietamiento en la determinación de la rigidez de los elementos. Aunque los efectos de agrietamiento en la rigidez flexional, varían a lo largo del elemento de acuerdo con las características del diagrama de momentos, pueden adoptarse valores promedio de las propiedades efectivas de las secciones. Estos valores promedios deberán aplicarse a todas las secciones de los elementos prismáticos.

**[2.2.2.2., R.II.]** Los valores recomendados para vigas y columnas se muestran en las Tablas 2-1; 2-2 (R.II.), respectivamente.

En este ejemplo, los valores adoptados de los momentos de inercia efectivos de la sección I_e, para los elementos estructurales son los que a continuación se detallan, en función de los momentos de inercia de la sección bruta I_g:

**Vigas**

$$ I_e = 0{,}40\, I_g \qquad \text{(secciones «T» o «L»)} $$

**Columnas**

$$ I_{e(ext)} = 0{,}60\, I_g \qquad \text{(columnas exteriores)} $$

$$ I_{e(int)} = 0{,}80\, I_g \qquad \text{(columnas interiores)} $$

La determinación de los momentos de inercia efectivos I_e de vigas y columnas se muestran en las Figs.5 y 6, respectivamente. Por otro lado, de la Fig. 4 se obtienen los anchos efectivos de las vigas con alas.

Para la determinación de los momentos de inercia de las secciones T de las vigas se ha empleado el factor "f" que se obtiene de las curvas de la Fig.7, en función de la relación "α_b" entre el ancho de colaboración de la losa "b" y el ancho del alma "b_w".

**[2.2.4., R.II.]**

![](figuras/fig-p023-1.jpg)

*Descripción de la figura:* secciones «T» y «L» de viga con losa: ancho de colaboración b, ancho del alma b_w, espesor de la losa h_s y distancia l_{ny} a la viga adyacente.

| Sección | Ancho b para la resistencia flexional (el menor) | Ancho b para la rigidez (el menor) |
|---|---|---|
| T | b_w + 16 h_s | b_w + 8 h_s |
| T | b_w + l_{ny} | b_w + l_{ny}/2 |
| T | l_x/4 | l_x/8 |
| L | b_w + 6 h_s | b_w + 3 h_s |
| L | b_w + l_{ny}/2 | b_w + l_{ny}/4 |
| L | b_w + l_x/12 | b_w + l_x/24 |

l_x: luz de la viga (según X). l_{ny}: distancia a la viga adyacente. b: ancho de colaboración. b_w: ancho del alma. h_s: espesor de la losa.

Anchos de colaboración calculados, en m. En negrita, el valor adoptado (el menor de los tres):

| Nivel | b_w [m] | d [m] | Sección | l_{ny} = l_x [m] | Rigidez: b_1 | Rigidez: b_2 | Rigidez: b_3 | Resistencia flexional: b_1 | Resistencia flexional: b_2 | Resistencia flexional: b_3 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1º a 4º | 0,40 | 0,80 | L | 4,50 | 0,85 | 1,53 | **0,59** | 1,30 | 2,65 | **0,78** |
| 1º a 4º | 0,40 | 0,80 | L | 6,50 | 0,85 | 2,03 | **0,67** | 1,30 | 3,65 | **0,94** |
| 1º a 4º | 0,40 | 0,80 | T | 4,50 | 1,60 | 2,25 | **0,56** | 2,80 | 4,90 | **1,13** |
| 1º a 4º | 0,40 | 0,80 | T | 6,50 | 1,60 | 3,65 | **0,81** | 2,80 | 6,90 | **1,63** |
| 5º a 7º | 0,35 | 0,70 | L | 4,50 | 0,80 | 1,48 | **0,54** | 1,25 | 2,60 | **0,73** |
| 5º a 7º | 0,35 | 0,70 | L | 6,50 | 0,80 | 1,98 | **0,62** | 1,25 | 3,60 | **0,89** |
| 5º a 7º | 0,35 | 0,70 | T | 4,50 | 1,55 | 2,25 | **0,56** | 2,75 | 4,85 | **1,13** |
| 5º a 7º | 0,35 | 0,70 | T | 6,50 | 1,55 | 3,60 | **0,81** | 2,75 | 4,85 [sic] | **1,63** |
| 8º a 10º | 0,30 | 0,60 | L | 4,50 | 0,75 | 1,43 | **0,49** | 1,20 | 2,55 | **0,68** |
| 8º a 10º | 0,30 | 0,60 | L | 6,50 | 0,75 | 1,93 | **0,57** | 1,20 | 3,55 | **0,84** |
| 8º a 10º | 0,30 | 0,60 | T | 4,50 | 1,50 | 2,25 | **0,56** | 2,70 | 4,80 | **1,13** |
| 8º a 10º | 0,30 | 0,60 | T | 6,50 | 1,50 | 3,55 | **0,81** | 2,70 | 6,80 | **1,63** |

*Nota de transcripción:* en los niveles 5º a 7º, para la sección T con 6,50 m, b_w + l_{ny} = 0,35 + 6,50 = 6,85 m; el original dice 4,85. No influye en el valor adoptado.

**Fig. 4: ANCHOS EFECTIVOS DE VIGAS CON ALAS**

**[2.2.2.2., R.II.]**

| Nivel | Vigas | Forma | b_w [m] | h_b [m] | b [m] | b/b_w | h_f/h_b | f | I_g [m^4] | I_e [m^4] |
|---|---|---|---|---|---|---|---|---|---|---|
| 1º a 4º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,40 | 0,80 | 0,59 | 1,47 | 0,19 | 1,16 | 0,0198 | **0,0069** |
| 1º a 4º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,40 | 0,80 | 0,67 | 1,68 | 0,19 | 1,23 | 0,0210 | **0,0073** |
| 1º a 4º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,40 | 0,80 | 0,56 | 1,41 | 0,19 | 1,15 | 0,0196 | **0,0069** |
| 1º a 4º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,40 | 0,80 | 0,81 | 2,03 | 0,19 | 1,33 | 0,0227 | **0,0079** |
| 5º a 7º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,35 | 0,70 | 0,54 | 1,54 | 0,21 | 1,20 | 0,0120 | **0,0042** |
| 5º a 7º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,35 | 0,70 | 0,62 | 1,77 | 0,21 | 1,27 | 0,0127 | **0,0044** |
| 5º a 7º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,35 | 0,70 | 0,56 | 1,61 | 0,21 | 1,22 | 0,0122 | **0,0043** |
| 5º a 7º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,35 | 0,70 | 0,81 | 2,32 | 0,21 | 1,42 | 0,0142 | **0,0050** |
| 8º a 10º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,30 | 0,60 | 0,49 | 1,63 | 0,25 | 1,24 | 0,0067 | **0,0023** |
| 8º a 10º | 1-2-3-4-8-24-28-29-30-31-32-33-34-35-36-41-54-59-60-61-62-63 | L | 0,30 | 0,60 | 0,57 | 1,90 | 0,25 | 1,32 | 0,0071 | **0,0025** |
| 8º a 10º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,30 | 0,60 | 0,56 | 1,88 | 0,25 | 1,32 | 0,0071 | **0,0025** |
| 8º a 10º | 5-6-7-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-25-26-27-37-38-39-40-42-43-44-45-46-47-48-49-50-51-52-53-55-56-57-58 | T | 0,30 | 0,60 | 0,81 | 2,71 | 0,25 | 1,53 | 0,0083 | **0,0029** |

*Nota de transcripción:* los valores de I_e de la tabla corresponden a 0,35 I_g, no a 0,40 I_g como indica el texto.

**Fig. 5: DETERMINACIÓN DE MOMENTOS DE INERCIA EFECTIVOS (I_e) DE VIGAS**

**[2.2.2.2., R.II.]**

| Nivel | Tipo de columna | b_c = h_c [m] | Ubicación | I_g [m^4] | I_e [m^4] |
|---|---|---|---|---|---|
| 1º a 4º | 1 | 0,75 | Exterior | 0,0264 | **0,0158** |
| 1º a 4º | 2 | 0,85 | Interior | 0,0435 | **0,0348** |
| 1º a 4º | 3 | 0,95 | Interior | 0,0679 | **0,0543** |
| 5º a 7º | 1 | 0,70 | Exterior | 0,0200 | **0,0120** |
| 5º a 7º | 2 | 0,80 | Interior | 0,0341 | **0,0273** |
| 5º a 7º | 3 | 0,85 | Interior | 0,0435 | **0,0348** |
| 8º a 10º | 1 | 0,55 | Exterior | 0,0076 | **0,0046** |
| 8º a 10º | 2 | 0,65 | Interior | 0,0149 | **0,0119** |
| 8º a 10º | 3 | 0,70 | Interior | 0,0200 | **0,0160** |

| Tipo | Columnas |
|---|---|
| 1 | 1-2-3-4-5-10-11-16-17-22-23-28-29-34-35-36-37-38 |
| 2 | 6-7-8-9-12-15-18-21-24-27-30-31-32-33 |
| 3 | 13-14-19-20-25-26 |

NOTA:

La numeración de columnas se incrementa en 100 unidades por nivel a partir del 1º piso

**Fig. 6: DETERMINACIÓN DE MOMENTOS DE INERCIA**  
**EFECTIVOS (I_e) DE COLUMNAS**

![](figuras/fig-p026-1.jpg)

*Descripción de la figura:* ábaco del coeficiente f (de 1,00 a 3,40) en función de α_b = b/b_w (de 1 a 21), con una curva para cada β_h = 0,10; 0,15; 0,20; 0,25; 0,30; 0,35 y 0,40. Las curvas representan la expresión de f escrita abajo, que permite calcularlo sin leer el gráfico.

$$ I_g = f \left(\dfrac{b_w h^3}{12} \right) $$

$$ f = 1 + (\alpha_b - 1)\beta_h^3 + \dfrac{3(1-\beta_h)^2 \beta_h (\alpha_b - 1)}{1 + \beta_h (\alpha_b - 1)} $$

con α_b = b/b_w y β_h = h_f/h.

**Ejemplo:** determinar el momento de inercia de la viga «T» de la figura «A», con b = 1,40 m; h_f = 0,12 m; h = 0,75 m y b_w = 0,35 m.

$$ \alpha_b = \dfrac{1{,}4}{0{,}35} = 4{,}00 \qquad \beta_h = \dfrac{0{,}12}{0{,}75} = 0{,}16 $$

Interpolando entre las curvas de 0,15 y 0,20 se obtiene f = 1,70; luego:

$$ I_g = 1{,}70 \left[ \dfrac{0{,}35(0{,}75)^3}{12} \right] = 0{,}0209\ m^2 \text{ [sic: m}^4\text{]} $$

**Fig. 7: MOMENTOS DE INERCIA I_g DE SECCIONES “T”**

#### 1.2.2. Análisis estructural

**[1.3., R.II.]**

**[1.3.1., R.II.]** Además de lo establecido en los artículos 11.2 (R.I.) y 11.4. (R.I.), el Reglamento (1.3.1. R.II.), establece que deberá adoptarse la combinación más desfavorable de efectos correspondientes a las siguientes alternativas:

$$ 1{,}20 D \pm 1{,}00 E + f_1 L + f_2 S $$

0,90D ± 1,00E

donde D representa las cargas permanentes debidas al peso de los elementos estructurales y de los elementos que actúan en forma permanente sobre la estructura; E el efecto provocado por las componentes horizontal y vertical de la acción sísmica; L la sobrecarga debida a la ocupación y a los equipos móviles y S la carga de nieve.

**[1.3.2., R.II.]** Además, establece, que los efectos provocados por la acción sísmica (1.3.2. R.II.), se determinarán de la siguiente forma:

$$ E = E_H \pm E_V $$

Siendo E_H la componente horizontal del efecto sísmico de acuerdo con lo especificado en el Capítulo 14 de la Parte I “CONSTRUCCIONES EN GENERAL”, tomando los valores de ductilidad global especificados en el Reglamento INPRES-CIRSOC 103 - 2005, Parte II y E_V la componente vertical del efecto sísmico que se determina según la expresión siguiente:

$$ E_V = 0{,}20\, b\, D\, \gamma_d $$

**[1.3.3., R.II.]** La estructura debe, además, verificarse con las combinaciones de estados de cargas pertinentes que no incluyan la acción sísmica de acuerdo con lo establecido en el artículo 9.2 del Reglamento CIRSOC 201 - 2005. Las combinaciones de estados de cargas que no incluyen la acción sísmica consideradas en este ejemplo son:

**1,40D**

1,20D + 1,60L

Para el análisis estructural tridimensional del edificio del ejemplo, se modeló la estructura (ver Fig.1) empleando el programa STAAD III.

Se definieron 5 estados de cargas puros, es decir:

**ESTADO I: Cargas Permanentes "D"**

**ESTADO II: Sobrecargas "L"**

**ESTADO III: Sismo horizontal** E_H: s/X – X

**ESTADO IV: Sismo horizontal** E_H: s/Y – Y

**ESTADO V: Sismo vertical** E_V ↓

Se realizaron las siguientes hipótesis de combinaciones de estados de cargas:

**1) 1,40D**

2) 1,20D + 1,60L

$$ \text{3)}\quad 1{,}20 D + 0{,}50 L + E_V $$

$$ \text{4)}\quad 0{,}90 D - E_V $$

$$ \text{5)}\quad 1{,}20 D + 0{,}50 L + E_V + \overrightarrow{E}_H $$

$$ \text{6)}\quad 1{,}20 D + 0{,}50 L - E_V + \overrightarrow{E}_H $$

$$ \text{7)}\quad 0{,}90 D + E_V + \overrightarrow{E}_H $$

$$ \text{8)}\quad 0{,}90 D - E_V + \overrightarrow{E}_H $$

$$ \text{9)}\quad 1{,}20 D + 0{,}50 L + E_V - \overrightarrow{E}_H $$

$$ \text{10)}\quad 1{,}20 D + 0{,}50 L - E_V - \overrightarrow{E}_H $$

$$ \text{11)}\quad 0{,}90 D + E_V - \overrightarrow{E}_H $$

$$ \text{12)}\quad 0{,}90 D - E_V - \overrightarrow{E}_H $$

Estos estados combinados se realizaron para cada una de las dos direcciones principales del edificio, es decir: dir. X-X y dir. Y-Y.

En ambas direcciones principales los estados combinados que resultaron más desfavorables se indican a continuación:

**Direcciones X-X e Y-Y (sismo izquierda)**

$$ \text{(1)}\quad 1{,}20 D + 0{,}50 L + E_V + \overrightarrow{E}_H $$

$$ \text{(2)}\quad 0{,}90 D - E_V + \overrightarrow{E}_H $$

**Direcciones X-X e Y-Y (sismo derecha)**

$$ \text{(3)}\quad 1{,}20 D + 0{,}50 L + E_V - \overrightarrow{E}_H $$

$$ \text{(4)}\quad 0{,}90 D - E_V - \overrightarrow{E}_H $$

##### 1.2.2.a. Sección de diseño

Con el propósito de establecer la metodología utilizada para el procedimiento de análisis y diseño de los diferentes elementos estructurales del edificio empleando el “Diseño por Capacidad”, la sección sombreada indicada en la Fig.8 es la que se diseñará. Como puede observarse en la perspectiva, las vigas de los niveles 1º; 5º y 10º de los pórticos Y4 y X1, y la línea de columna 3, común a ambos pórticos, en los niveles correspondientes, serán los elementos estructurales a diseñar. En la Fig.9 se indica la denominación de vigas y columnas de los pórticos Y4 y X1.

En las Figs.10, 11 y 12 se muestran para los pórticos Y4 y X1, los diagramas de los momentos de flexión y esfuerzos de corte en vigas y columnas obtenidos con el programa STAAD III, para el estado de cargas sísmicas (sismo izquierda) solamente. Se ilustran sólo los correspondientes a sismo izquierda, debido a la simetría de la estructura.

Por otro lado, se muestran además, para los diferentes estados de cargas puros y combinaciones de ellos, los diagramas de momentos de flexión para las vigas de los niveles 1º; 5º y 10º, correspondientes a los pórticos Y4 y X1. Debido a la simetría de la estructura, se ilustran sólo las combinaciones considerando sismo izquierda.

![](figuras/fig-p030-1.jpg)

*Descripción de la figura:* planta del edificio con los dos pórticos analizados marcados: el X1 (vigas V1 a V3, según X) y el Y4 (según Y). Al lado, «Detalle 1»: perspectiva del encuentro de ambos pórticos con los elementos a diseñar: vigas V101 a V103 y V148 a V153 del nivel 1, V501 y V548 del nivel 5, V1001 y V1048 del nivel 10, y columnas C3, C403 y C903.

**Fig. 8: ELEMENTOS ESTRUCTURALES A DISEÑAR**

![](figuras/fig-p031-1.jpg)

*Descripción de la figura:* denominación de los elementos. Pórtico Y4: columnas C3, C8, C14, C20, C26, C32 y C37 en el piso 1, con 100 más por cada piso; vigas V48 a V53 en la base, V148 a V153 en el nivel 1 y así hasta V1048 a V1053 en el nivel 10. Pórtico X1: columnas C1 a C4 en el piso 1, con 100 más por cada piso; vigas V1 a V3 en la base, V101 a V103 en el nivel 1 y así hasta V1001 a V1003 en el nivel 10. Los elementos a diseñar están resaltados.

**Fig. 9: DENOMINACIÓN DE VIGAS Y COLUMNAS**

![](figuras/fig-p032-1.jpg)

*Descripción de la figura:* diagrama de momentos y cortes de las vigas de medio pórtico Y4 (es simétrico respecto de la columna 20), con el sismo desde la izquierda. Los momentos del extremo izquierdo de cada viga son positivos (tracción abajo) y los del derecho, negativos. En la tabla, los valores absolutos: M en kNm y V en kN.

| Nivel | Viga 3–8: M izq. | Viga 3–8: M der. | Viga 3–8: V | Viga 8–14: M izq. | Viga 8–14: M der. | Viga 8–14: V | Viga 14–20: M izq. | Viga 14–20: M der. | Viga 14–20: V |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 29,4 | 29,3 | 13,0 | 44,1 | 44,1 | 19,6 | 44,5 | 44,1 | 13,6 |
| 9 | 67,6 | 68,5 | 30,2 | 85,4 | 86,7 | 38,2 | 75,3 | 75,5 | 23,2 |
| 8 | 107,4 | 109,5 | 48,2 | 128,9 | 131,4 | 57,8 | 107,1 | 107,6 | 33,0 |
| 7 | 212,0 | 214,0 | 94,7 | 244,6 | 248,8 | 109,6 | 199,2 | 200,1 | 61,4 |
| 6 | 249,2 | 250,1 | 111,0 | 277,8 | 281,0 | 124,2 | 219,5 | 220,2 | 67,6 |
| 5 | 273,0 | 274,4 | 121,6 | 301,5 | 304,9 | 134,8 | 234,6 | 235,5 | 72,3 |
| 4 | 401,7 | 403,4 | 178,9 | 446,8 | 456,1 | 200,6 | 352,6 | 354,3 | 108,8 |
| 3 | 423,2 | 424,5 | 188,4 | 463,8 | 474,4 | 208,5 | 361,2 | 362,6 | 111,4 |
| 2 | 448,9 | 450,6 | 199,9 | 485,0 | 496,4 | 218,1 | 371,7 | 373,4 | 114,6 |
| 1 | 467,8 | 470,5 | 208,5 | 498,8 | 510,7 | 224,3 | 375,2 | 376,9 | 115,7 |
| 0 | 535,6 | 539,2 | 238,8 | 617,2 | 701,4 | 293,0 | 571,0 | 583,8 | 177,7 |

**Fig. 10: MOMENTOS Y CORTES SÍSMICOS DE VIGAS A EJES DE COLUMNAS**

$$ \text{(Sismo izquierda: }\overrightarrow{E}_H\text{)} $$

![](figuras/fig-p033-1.jpg)

*Descripción de la figura:* diagrama de momentos y cortes de las columnas de medio pórtico Y4 (es simétrico respecto de la columna 20), con el sismo desde la izquierda. En la tabla, los valores absolutos de cada piso: momentos en el extremo superior y en el inferior, en kNm, y corte V, en kN.

| Piso | Columna 3: M sup. | Columna 3: V | Columna 3: M inf. | Columna 8: M sup. | Columna 8: V | Columna 8: M inf. | Columna 14: M sup. | Columna 14: V | Columna 14: M inf. | Columna 20: M sup. | Columna 20: V | Columna 20: M inf. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 54,3 | 24,8 | 20,2 | 153,3 | 64,4 | 40,0 | 169,6 | 66,5 | 29,8 | 177,7 | 69,2 | 29,9 |
| 9 | 104,1 | 57,7 | 69,0 | 242,1 | 128,2 | 142,5 | 279,1 | 137,2 | 132,5 | 273,1 | 132,0 | 123,0 |
| 8 | 128,2 | 80,6 | 113,7 | 293,1 | 185,2 | 262,4 | 321,8 | 201,2 | 281,8 | 308,2 | 191,6 | 266,6 |
| 7 | 201,0 | 113,9 | 152,1 | 416,1 | 235,8 | 314,9 | 401,8 | 221,3 | 284,2 | 367,7 | 200,2 | 252,9 |
| 6 | 217,6 | 131,7 | 190,7 | 466,2 | 279,4 | 399,8 | 479,2 | 281,0 | 391,8 | 445,2 | 258,1 | 354,9 |
| 5 | 214,2 | 150,0 | 250,7 | 452,0 | 319,3 | 537,7 | 430,8 | 304,0 | 511,7 | 391,4 | 277,8 | 469,9 |
| 4 | 271,9 | 165,7 | 258,2 | 565,8 | 345,2 | 538,9 | 562,5 | 334,4 | 507,6 | 497,5 | 295,4 | 447,8 |
| 3 | 292,1 | 178,0 | 277,6 | 613,8 | 372,9 | 579,4 | 602,2 | 356,7 | 539,2 | 542,1 | 317,7 | 474,4 |
| 2 | 306,2 | 190,4 | 303,0 | 634,1 | 391,8 | 619,5 | 613,4 | 374,2 | 584,1 | 544,5 | 331,0 | 514,6 |
| 1 | 304,5 | 186,8 | 536,3 | 637,2 | 398,4 | 1155,5 | 591,7 | 415,8 | 1279,6 | 513,4 | 375,0 | 1173,9 |

**Fig. 11: MOMENTOS Y CORTES SÍSMICOS DE COLUMNAS A EJES DE VIGAS**

$$ \text{(Sismo izquierda: }\overrightarrow{E}_H\text{)} $$

![](figuras/fig-p034-1.jpg)

*Descripción de la figura:* diagramas de momentos y cortes de las vigas (izquierda) y las columnas (derecha) de medio pórtico X1, que es simétrico, con el sismo desde la izquierda. En las tablas, los valores absolutos: M en kNm y V en kN.

**Vigas**

| Nivel | Viga 1–2: M izq. | Viga 1–2: M der. | Viga 1–2: V | Viga central: M | Viga central: V |
|---|---|---|---|---|---|
| 10 | 32,1 | 24,3 | 12,5 | 46,8 | 14,4 |
| 9 | 75,8 | 70,1 | 32,4 | 80,0 | 24,6 |
| 8 | 123,7 | 114,2 | 52,9 | 107,5 | 33,1 |
| 7 | 245,6 | 230,0 | 105,7 | 210,6 | 64,8 |
| 6 | 290,6 | 279,2 | 126,6 | 245,3 | 75,5 |
| 5 | 320,6 | 307,8 | 139,6 | 260,3 | 80,1 |
| 4 | 469,9 | 444,8 | 203,3 | 373,5 | 114,9 |
| 3 | 498,3 | 476,7 | 216,7 | 386,1 | 118,8 |
| 2 | 530,2 | 508,1 | 230,7 | 391,7 | 120,5 |
| 1 | 557,5 | 531,9 | 242,1 | 385,5 | 118,6 |
| 0 | 611,9 | 516,4 | 250,7 | 310,7 | 95,6 |

**Columnas**

| Piso | Columna 1: M sup. | Columna 1: V | Columna 1: M inf. | Columna 2: M sup. | Columna 2: V | Columna 2: M inf. |
|---|---|---|---|---|---|---|
| 10 | 45,9 | 16,8 | 4,6 | 109,2 | 56,8 | 61,3 |
| 9 | 101,1 | 50,2 | 49,6 | 163,3 | 95,6 | 123,5 |
| 8 | 122,3 | 78,6 | 113,4 | 205,4 | 133,0 | 193,6 |
| 7 | 186,3 | 103,0 | 133,1 | 362,3 | 210,9 | 291,5 |
| 6 | 220,7 | 130,0 | 182,4 | 369,1 | 227,7 | 336,7 |
| 5 | 207,7 | 150,7 | 259,6 | 377,9 | 263,0 | 440,0 |
| 4 | 274,9 | 167,3 | 260,4 | 505,6 | 307,9 | 479,8 |
| 3 | 305,8 | 185,3 | 287,2 | 516,9 | 317,8 | 500,0 |
| 2 | 314,9 | 192,9 | 302,3 | 538,3 | 336,1 | 537,2 |
| 1 | 330,5 | 210,0 | 614,6 | 519,9 | 296,9 | 816,2 |

**Fig. 12: MOMENTOS Y CORTES SÍSMICOS A EJES DE COLUMNAS Y VIGAS**

$$ \text{(Sismo izquierda: }\overrightarrow{E}_H\text{)} $$

![](figuras/fig-p035-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(1): Nivel 1 – Pórtico X1**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V101 | −22,6 | 9,8 | −15,5 |
| D (cargas permanentes) | V102 | −41,1 | 23,2 | −41,1 |
| D (cargas permanentes) | V103 | −15,5 | 9,8 | −31,6 [sic] |
| L (sobrecargas) | V101 | −6,7 | 3,4 | −5,4 |
| L (sobrecargas) | V102 | −15,4 | 9,6 | −15,4 |
| L (sobrecargas) | V103 | −5,4 | 3,4 | −6,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V101 | 557,5 | – | −531,9 |
| E⃗_H (sismo horizontal desde la izquierda) | V102 | −385,5 [sic] | – | −385,5 |
| E⃗_H (sismo horizontal desde la izquierda) | V103 | −531,9 [sic] | – | −557,5 |
| E_V ↓ (sismo vertical) | V101 | −4,8 | 2,1 | −3,3 |
| E_V ↓ (sismo vertical) | V102 | −8,6 | 4,9 | −8,6 |
| E_V ↓ (sismo vertical) | V103 | −3,3 | 2,1 | −4,8 |

*Nota de transcripción:* en la viga V103, el momento de D en el extremo derecho debería ser −22,6, por simetría con la V101: −31,6 es el valor de 1,4 D. Los momentos de E⃗_H en el extremo izquierdo de V102 y V103 están dibujados como positivos, pero escritos con signo menos.

![](figuras/fig-p036-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(2): Nivel 1 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V101 | −31,6 | 13,8 | −21,7 |
| 1,4 D | V102 | −57,5 | 32,6 | −57,5 |
| 1,4 D | V103 | −21,7 | 13,8 | −31,6 |
| 1,2 D + 1,6 L | V101 | −37,8 | 17,3 | −27,3 |
| 1,2 D + 1,6 L | V102 | −73,9 | 43,3 | −73,9 |
| 1,2 D + 1,6 L | V103 | −27,3 | 17,3 | −37,8 |
| 1,2 D + 0,5 L + E_V | V101 | −35,2 | 15,6 | −24,5 |
| 1,2 D + 0,5 L + E_V | V102 | −65,6 | 37,6 | −65,6 |
| 1,2 D + 0,5 L + E_V | V103 | −24,5 | 15,6 | −35,2 |
| 0,9 D − E_V | V101 | −15,6 | 6,8 | −10,7 |
| 0,9 D − E_V | V102 | −28,3 | 16,1 | −28,3 |
| 0,9 D − E_V | V103 | −10,7 | 6,8 | −15,6 |

![](figuras/fig-p037-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(3): Nivel 1 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V101 | 522,3 | −556,4 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V102 | 319,9 | −451,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V103 | 507,3 | −597,7 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V101 | 531,8 | −549,9 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V102 | 337,2 | −433,9 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V103 | 513,8 | −583,3 |
| 0,9 D + E⃗_H + E_V | V101 | 532,5 | −549,0 |
| 0,9 D + E⃗_H + E_V | V102 | 339,9 | −431,1 |
| 0,9 D + E⃗_H + E_V | V103 | 514,7 | −582,6 |
| 0,9 D + E⃗_H − E_V | V101 | 541,9 | −542,5 |
| 0,9 D + E⃗_H − E_V | V102 | 357,2 | −413,9 |
| 0,9 D + E⃗_H − E_V | V103 | 521,2 | −573,1 |

*Nota de transcripción:* en el extremo derecho de V103, para 1,2 D + 0,5 L + E⃗_H + E_V, el original dice −597,7; con los estados puros resulta −592,8.

![](figuras/fig-p038-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(1): Nivel 5 – Pórtico X1**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V501 | −27,9 | 8,2 | −3,6 |
| D (cargas permanentes) | V502 | −34,6 | 19,6 | −34,6 |
| D (cargas permanentes) | V503 | −3,6 | 8,2 | −27,9 |
| L (sobrecargas) | V501 | −9,4 | 3,5 | −2,6 |
| L (sobrecargas) | V502 | −15,5 | 9,5 | −15,5 |
| L (sobrecargas) | V503 | −2,6 | 3,5 | −9,4 |
| E⃗_H (sismo horizontal desde la izquierda) | V501 | 320,6 | – | −307,8 |
| E⃗_H (sismo horizontal desde la izquierda) | V502 | −260,3 [sic] | – | −260,3 |
| E⃗_H (sismo horizontal desde la izquierda) | V503 | −307,8 [sic] | – | −320,6 |
| E_V ↓ (sismo vertical) | V501 | −5,9 | 1,7 | −0,7 |
| E_V ↓ (sismo vertical) | V502 | −7,3 | 4,1 | −7,3 |
| E_V ↓ (sismo vertical) | V503 | −0,7 | 1,7 | −5,9 |

*Nota de transcripción:* los momentos de E⃗_H en el extremo izquierdo de V502 y V503 están dibujados como positivos, pero escritos con signo menos.

![](figuras/fig-p039-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(2): Nivel 5 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V501 | −39,1 | 11,5 | −5,0 |
| 1,4 D | V502 | −48,5 | 27,4 | −48,5 |
| 1,4 D | V503 | −5,0 | 11,5 | −39,1 |
| 1,2 D + 1,6 L | V501 | −48,6 | 15,5 | −8,5 |
| 1,2 D + 1,6 L | V502 | −66,3 | 38,6 | −66,3 |
| 1,2 D + 1,6 L | V503 | −8,5 | 15,5 | −48,6 |
| 1,2 D + 0,5 L + E_V | V501 | −44,1 | 13,4 | −6,3 |
| 1,2 D + 0,5 L + E_V | V502 | −56,6 | 32,3 | −56,6 |
| 1,2 D + 0,5 L + E_V | V503 | −6,3 | 13,4 | −44,1 |
| 0,9 D − E_V | V501 | −19,2 | 5,7 | −2,5 |
| 0,9 D − E_V | V502 | −23,9 | 13,5 | −23,9 |
| 0,9 D − E_V | V503 | −2,5 | 5,7 | −19,2 |

![](figuras/fig-p040-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(3): Nivel 5 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V501 | 276,5 | −314,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V502 | 203,7 | −316,9 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V503 | 301,43 | −364,7 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V501 | 288,3 | −312,6 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V502 | 218,3 | −302,3 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V503 | 302,9 | −352,9 |
| 0,9 D + E⃗_H + E_V | V501 | 289,6 | −311,8 |
| 0,9 D + E⃗_H + E_V | V502 | 221,9 | −298,7 |
| 0,9 D + E⃗_H + E_V | V503 | 303,8 | −351,6 |
| 0,9 D + E⃗_H − E_V | V501 | 301,3 | −310,2 |
| 0,9 D + E⃗_H − E_V | V502 | 236,4 | −284,2 |
| 0,9 D + E⃗_H − E_V | V503 | 305,3 | −339,9 |

![](figuras/fig-p041-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(1): Nivel 10 – Pórtico X1**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V1001 | −17,5 | 7,1 | −9,0 |
| D (cargas permanentes) | V1002 | −28,5 | 18,1 | −28,5 |
| D (cargas permanentes) | V1003 | −9,0 | 7,1 | −17,5 |
| L (sobrecargas) | V1001 | −6,6 | 3,4 | −5,6 |
| L (sobrecargas) | V1002 | −15,0 | 10,0 | −15,0 |
| L (sobrecargas) | V1003 | −5,6 | 3,4 | −6,6 |
| E⃗_H (sismo horizontal desde la izquierda) | V1001 | 32,1 | – | −24,3 |
| E⃗_H (sismo horizontal desde la izquierda) | V1002 | −46,8 [sic] | – | −46,8 |
| E⃗_H (sismo horizontal desde la izquierda) | V1003 | −24,3 [sic] | – | −32,1 |
| E_V ↓ (sismo vertical) | V1001 | −3,7 | 1,5 | −1,9 |
| E_V ↓ (sismo vertical) | V1002 | −6,0 | 3,8 | −6,0 |
| E_V ↓ (sismo vertical) | V1003 | −1,9 | 1,5 | −3,7 |

*Nota de transcripción:* los momentos de E⃗_H en el extremo izquierdo de V1002 y V1003 están dibujados como positivos, pero escritos con signo menos.

![](figuras/fig-p042-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(2): Nivel 10 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V1001 | −24,5 | 9,9 | −12,7 |
| 1,4 D | V1002 | −39,9 | 25,3 | −39,9 |
| 1,4 D | V1003 | −12,7 | 9,9 | −24,5 |
| 1,2 D + 1,6 L | V1001 | −31,6 | 13,9 | −19,8 |
| 1,2 D + 1,6 L | V1002 | −58,2 | 37,7 | −58,2 |
| 1,2 D + 1,6 L | V1003 | −19,8 | 13,9 | −31,6 |
| 1,2 D + 0,5 L + E_V | V1001 | −28,0 | 11,7 | −15,6 |
| 1,2 D + 0,5 L + E_V | V1002 | −47,7 | 30,5 | −47,7 |
| 1,2 D + 0,5 L + E_V | V1003 | −15,6 | 11,7 | −28,0 |
| 0,9 D − E_V | V1001 | −12,1 | 4,9 | −6,2 |
| 0,9 D − E_V | V1002 | −19,7 | 12,5 | −19,7 |
| 0,9 D − E_V | V1003 | −6,2 | 4,9 | −12,1 |

![](figuras/fig-p043-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(3): Nivel 10 – Pórtico X1**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V1001 | 4,2 | −39,9 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1002 | −0,9 | −94,4 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1003 | 8,8 | −60,1 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1001 | 11,5 | −36,1 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1002 | 11,0 | −82,5 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1003 | 12,6 | −52,8 |
| 0,9 D + E⃗_H + E_V | V1001 | 12,7 | −34,4 |
| 0,9 D + E⃗_H + E_V | V1002 | 15,1 | −78,4 |
| 0,9 D + E⃗_H + E_V | V1003 | 14,3 | −51,6 |
| 0,9 D + E⃗_H − E_V | V1001 | 20,1 | −30,6 |
| 0,9 D + E⃗_H − E_V | V1002 | 27,1 | −66,4 |
| 0,9 D + E⃗_H − E_V | V1003 | 18,1 | −44,2 |

![](figuras/fig-p044-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(1): Nivel 1 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V148 | −25,1 | 13,3 | −19,9 |
| D (cargas permanentes) | V149 | −22,2 | 12,3 | −24,9 |
| D (cargas permanentes) | V150 | −56,6 | 30,4 | −54,5 |
| D (cargas permanentes) | V151 | −54,5 | 30,4 | −56,6 |
| D (cargas permanentes) | V152 | −24,9 | 12,3 | −22,2 |
| D (cargas permanentes) | V153 | −19,9 | 13,3 | −25,1 |
| L (sobrecargas) | V148 | −12,2 | 7,4 | −10,6 |
| L (sobrecargas) | V149 | −11,6 | 7,0 | −12,6 |
| L (sobrecargas) | V150 | −33,7 | 19,9 | −33,5 |
| L (sobrecargas) | V151 | −33,5 | 19,9 | −33,7 |
| L (sobrecargas) | V152 | −12,6 | 7,0 | −11,6 |
| L (sobrecargas) | V153 | −10,6 | 7,4 | −12,2 |
| E⃗_H (sismo horizontal desde la izquierda) | V148 | 467,8 | – | −470,5 |
| E⃗_H (sismo horizontal desde la izquierda) | V149 | 498,8 | – | −510,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V150 | 375,1 | – | −376,9 |
| E⃗_H (sismo horizontal desde la izquierda) | V151 | 376,8 | – | −375,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V152 | 510,6 | – | −498,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V153 | 470,4 | – | −467,7 |
| E_V ↓ (sismo vertical) | V148 | −5,3 | 2,8 | −4,2 |
| E_V ↓ (sismo vertical) | V149 | −4,7 | 2,6 | −5,2 |
| E_V ↓ (sismo vertical) | V150 | −11,9 | 6,4 | −11,5 |
| E_V ↓ (sismo vertical) | V151 | −11,5 | 6,4 | −11,9 |
| E_V ↓ (sismo vertical) | V152 | −5,2 | 2,6 | −4,7 |
| E_V ↓ (sismo vertical) | V153 | −4,2 | 2,8 | −5,3 |

![](figuras/fig-p045-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(2): Nivel 1 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V148 | −35,1 | 18,7 | −27,9 |
| 1,4 D | V149 | −31,0 | 17,2 | −34,9 |
| 1,4 D | V150 | −79,2 | 42,6 | −76,3 |
| 1,4 D | V151 | −76,3 | 42,6 | −79,2 |
| 1,4 D | V152 | −34,9 | 17,2 | −31,0 |
| 1,4 D | V153 | −27,9 | 18,7 | −35,1 |
| 1,2 D + 1,6 L | V148 | −49,7 | 28,1 | −40,8 |
| 1,2 D + 1,6 L | V149 | −45,1 | 25,8 | −50,1 |
| 1,2 D + 1,6 L | V150 | −121,8 | 68,4 | −119,1 |
| 1,2 D + 1,6 L | V151 | −119,1 | 68,4 | −121,8 |
| 1,2 D + 1,6 L | V152 | −50,1 | 25,8 | −45,1 |
| 1,2 D + 1,6 L | V153 | −40,8 | 28,1 | −49,7 |
| 1,2 D + 0,5 L + E_V | V148 | −41,5 | 22,6 | −33,4 |
| 1,2 D + 0,5 L + E_V | V149 | −37,0 | 20,8 | −41,5 |
| 1,2 D + 0,5 L + E_V | V150 | −96,6 | 52,8 | −93,6 |
| 1,2 D + 0,5 L + E_V | V151 | −93,6 | 52,8 | −96,6 |
| 1,2 D + 0,5 L + E_V | V152 | −41,5 | 20,8 | −37,0 |
| 1,2 D + 0,5 L + E_V | V153 | −33,4 | 22,6 | −41,5 |
| 0,9 D − E_V | V148 | −17,3 | 9,2 | −13,7 |
| 0,9 D − E_V | V149 | −15,3 | 8,5 | −17,2 |
| 0,9 D − E_V | V150 | −39,0 | 21,0 | −37,6 |
| 0,9 D − E_V | V151 | −37,6 | 21,0 | −39,0 |
| 0,9 D − E_V | V152 | −17,2 | 8,5 | −15,3 |
| 0,9 D − E_V | V153 | −13,7 | 9,2 | −17,3 |

![](figuras/fig-p046-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 100(3): Nivel 1 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V148 | 426,3 | −503,9 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V149 | 461,7 | −552,2 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V150 | 278,5 | −470,5 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V151 | 283,2 | −471,7 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V152 | 469,2 | −535,7 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V153 | 437,1 | −509,2 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V148 | 436,8 | −495,5 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V149 | 471,0 | −541,7 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V150 | 302,3 | −447,6 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V151 | 306,1 | −448,0 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V152 | 479,7 | −526,4 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V153 | 445,4 | −498,7 |
| 0,9 D + E⃗_H + E_V | V148 | 439,9 | −492,6 |
| 0,9 D + E⃗_H + E_V | V149 | 474,2 | −538,4 |
| 0,9 D + E⃗_H + E_V | V150 | 312,3 | −437,4 |
| 0,9 D + E⃗_H + E_V | V151 | 316,3 | −437,9 |
| 0,9 D + E⃗_H + E_V | V152 | 483,0 | −523,3 |
| 0,9 D + E⃗_H + E_V | V153 | 448,3 | −495,6 |
| 0,9 D + E⃗_H − E_V | V148 | 450,4 | −484,2 |
| 0,9 D + E⃗_H − E_V | V149 | 483,5 | −527,9 |
| 0,9 D + E⃗_H − E_V | V150 | 336,1 | −414,5 |
| 0,9 D + E⃗_H − E_V | V151 | 339,2 | −414,1 |
| 0,9 D + E⃗_H − E_V | V152 | 493,4 | −514,0 |
| 0,9 D + E⃗_H − E_V | V153 | 456,7 | −485,0 |

![](figuras/fig-p047-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(1): Nivel 5 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V548 | −25,1 | 13,3 | −19,9 |
| D (cargas permanentes) | V549 | −22,2 | 12,3 | −24,9 |
| D (cargas permanentes) | V550 | −56,6 | 30,4 | −54,5 |
| D (cargas permanentes) | V551 | −54,5 | 30,4 | −56,6 |
| D (cargas permanentes) | V552 | −24,9 | 12,3 | −22,2 |
| D (cargas permanentes) | V553 | −19,9 | 13,3 | −25,1 |
| L (sobrecargas) | V548 | −12,2 | 7,4 | −10,6 |
| L (sobrecargas) | V549 | −11,6 | 7,0 | −12,6 |
| L (sobrecargas) | V550 | −33,7 | 19,9 | −33,5 |
| L (sobrecargas) | V551 | −33,5 | 19,9 | −33,7 |
| L (sobrecargas) | V552 | −12,6 | 7,0 | −11,6 |
| L (sobrecargas) | V553 | −10,6 | 7,4 | −12,2 |
| E⃗_H (sismo horizontal desde la izquierda) | V548 | 467,8 | – | −470,5 |
| E⃗_H (sismo horizontal desde la izquierda) | V549 | 498,8 | – | −510,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V550 | 375,1 | – | −376,9 |
| E⃗_H (sismo horizontal desde la izquierda) | V551 | 376,8 | – | −375,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V552 | 510,6 | – | −498,7 |
| E⃗_H (sismo horizontal desde la izquierda) | V553 | 470,4 | – | −467,7 |
| E_V ↓ (sismo vertical) | V548 | −5,3 | 2,8 | −4,2 |
| E_V ↓ (sismo vertical) | V549 | −4,7 | 2,6 | −5,2 |
| E_V ↓ (sismo vertical) | V550 | −11,9 | 6,4 | −11,5 |
| E_V ↓ (sismo vertical) | V551 | −11,5 | 6,4 | −11,9 |
| E_V ↓ (sismo vertical) | V552 | −5,2 | 2,6 | −4,7 |
| E_V ↓ (sismo vertical) | V553 | −4,2 | 2,8 | −5,3 |

*Nota de transcripción:* los cuatro diagramas repiten los valores del nivel 1. No son los que se usaron en las combinaciones con sismo del nivel 5; para E⃗_H, los valores del nivel 5 están en la Fig. 10.

![](figuras/fig-p048-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(2): Nivel 5 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V548 | −35,1 | 18,7 | −27,9 |
| 1,4 D | V549 | −31,0 | 17,2 | −34,9 |
| 1,4 D | V550 | −79,2 | 42,6 | −76,3 |
| 1,4 D | V551 | −76,3 | 42,6 | −79,2 |
| 1,4 D | V552 | −34,9 | 17,2 | 31,0 [sic] |
| 1,4 D | V553 | −27,9 | 18,7 | −35,1 |
| 1,2 D + 1,6 L | V548 | −49,7 | 28,1 | −40,8 |
| 1,2 D + 1,6 L | V549 | −45,1 | 25,8 | −50,1 |
| 1,2 D + 1,6 L | V550 | −121,8 | 68,4 | −119,1 |
| 1,2 D + 1,6 L | V551 | −119,1 | 68,4 | −121,8 |
| 1,2 D + 1,6 L | V552 | −50,1 | 25,8 | −45,1 |
| 1,2 D + 1,6 L | V553 | −40,8 | 28,1 | −49,7 |
| 1,2 D + 0,5 L + E_V | V548 | −41,5 | 22,6 | −33,4 |
| 1,2 D + 0,5 L + E_V | V549 | −37,0 | 20,8 | −41,5 |
| 1,2 D + 0,5 L + E_V | V550 | −96,6 | 52,8 | −93,6 |
| 1,2 D + 0,5 L + E_V | V551 | −93,6 | 52,8 | −96,6 |
| 1,2 D + 0,5 L + E_V | V552 | −41,5 | 20,8 | −37,0 |
| 1,2 D + 0,5 L + E_V | V553 | −33,4 | 22,6 | −41,5 |
| 0,9 D − E_V | V548 | −19,8 | 8,2 | −8,3 |
| 0,9 D − E_V | V549 | −14,2 | 7,7 | −14,8 |
| 0,9 D − E_V | V550 | −36,8 | 19,2 | −32,9 |
| 0,9 D − E_V | V551 | −32,9 | 19,2 | −36,8 |
| 0,9 D − E_V | V552 | −14,8 | 7,7 | −14,2 |
| 0,9 D − E_V | V553 | −8,3 | 8,2 | −19,8 |

*Nota de transcripción:* los estados 1,4 D; 1,2 D + 1,6 L y 1,2 D + 0,5 L + E_V repiten los valores del nivel 1; el estado 0,9 D − E_V tiene valores propios. En el extremo derecho de V552, para 1,4 D, falta el signo menos.

![](figuras/fig-p049-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 500(3): Nivel 5 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V548 | 225,1 | −295,4 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V549 | 266,5 | −341,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V550 | 142,0 | −319,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V551 | 151,9 | −327,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V552 | 268,7 | −336,5 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V553 | 253,3 | −320,8 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V548 | 237,1 | −290,4 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V549 | 275,0 | −332,0 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V550 | 164,4 | −299,1 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V551 | 171,9 | −304,7 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V552 | 277,7 | −327,8 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V553 | 258,4 | −308,8 |
| 0,9 D + E⃗_H + E_V | V548 | 241,2 | −287,7 |
| 0,9 D + E⃗_H + E_V | V549 | 278,7 | −328,7 |
| 0,9 D + E⃗_H + E_V | V550 | 175,3 | −288,4 |
| 0,9 D + E⃗_H + E_V | V551 | 182,6 | −293,8 |
| 0,9 D + E⃗_H + E_V | V552 | 281,0 | −324,2 |
| 0,9 D + E⃗_H + E_V | V553 | 261,0 | −304,8 |
| 0,9 D + E⃗_H − E_V | V548 | 253,2 | −282,7 |
| 0,9 D + E⃗_H − E_V | V549 | 287,3 | −319,7 |
| 0,9 D + E⃗_H − E_V | V550 | 197,8 | −268,4 |
| 0,9 D + E⃗_H − E_V | V551 | 202,6 | −271,4 |
| 0,9 D + E⃗_H − E_V | V552 | 290,0 | −315,6 |
| 0,9 D + E⃗_H − E_V | V553 | 266,1 | −292,7 |

![](figuras/fig-p050-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(1): Nivel 10 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados de cargas puros (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| D (cargas permanentes) | V1048 | −19,9 | 11,5 | −14,2 |
| D (cargas permanentes) | V1049 | −17,5 | 9,7 | −20,2 |
| D (cargas permanentes) | V1050 | −46,6 | 25,6 | −43,7 |
| D (cargas permanentes) | V1051 | −43,7 | 25,6 | −46,6 |
| D (cargas permanentes) | V1052 | −20,2 | 9,7 | −17,5 |
| D (cargas permanentes) | V1053 | −14,2 | 11,5 | −19,9 |
| L (sobrecargas) | V1048 | −11,8 | 7,9 | −10,4 |
| L (sobrecargas) | V1049 | −11,6 | 6,7 | −13,0 |
| L (sobrecargas) | V1050 | −33,5 | 20,1 | −33,4 |
| L (sobrecargas) | V1051 | −33,4 | 20,1 | −33,5 |
| L (sobrecargas) | V1052 | −13,0 | 6,7 | −11,6 |
| L (sobrecargas) | V1053 | −10,4 | 7,9 | −11,8 |
| E⃗_H (sismo horizontal desde la izquierda) | V1048 | 29,4 | – | −29,3 |
| E⃗_H (sismo horizontal desde la izquierda) | V1049 | 44,1 | – | −44,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V1050 | 44,5 | – | −44,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V1051 | 44,1 | – | −44,5 |
| E⃗_H (sismo horizontal desde la izquierda) | V1052 | 44,1 | – | −44,1 |
| E⃗_H (sismo horizontal desde la izquierda) | V1053 | 29,3 | – | −29,4 |
| E_V ↓ (sismo vertical) | V1048 | −4,2 | 2,4 | −3,0 |
| E_V ↓ (sismo vertical) | V1049 | −3,7 | 2,0 | −4,2 |
| E_V ↓ (sismo vertical) | V1050 | −9,8 | 5,4 | −9,2 |
| E_V ↓ (sismo vertical) | V1051 | −9,2 | 5,4 | −9,8 |
| E_V ↓ (sismo vertical) | V1052 | −4,2 | 2,0 | −3,7 |
| E_V ↓ (sismo vertical) | V1053 | −3,0 | 2,4 | −4,2 |

![](figuras/fig-p051-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(2): Nivel 10 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Tramo | Extremo derecho |
|---|---|---|---|---|
| 1,4 D | V1048 | −27,9 | 16,1 | −19,9 |
| 1,4 D | V1049 | −24,5 | 13,6 | −28,3 |
| 1,4 D | V1050 | −65,2 | 35,8 | −61,2 |
| 1,4 D | V1051 | −61,2 | 35,8 | −65,2 |
| 1,4 D | V1052 | −28,3 | 13,6 | −24,5 |
| 1,4 D | V1053 | −19,9 | 16,1 | −27,9 |
| 1,2 D + 1,6 L | V1048 | −42,7 | 26,5 | −33,6 |
| 1,2 D + 1,6 L | V1049 | −39,5 | 22,4 | −45,1 |
| 1,2 D + 1,6 L | V1050 | −109,6 | 62,9 | −105,9 |
| 1,2 D + 1,6 L | V1051 | −105,9 | 62,9 | −109,6 |
| 1,2 D + 1,6 L | V1052 | −45,1 | 22,4 | −39,5 |
| 1,2 D + 1,6 L | V1053 | −33,6 | 26,5 | −42,7 |
| 1,2 D + 0,5 L + E_V | V1048 | −34,0 | 20,2 | −25,2 |
| 1,2 D + 0,5 L + E_V | V1049 | −30,5 | 17,0 | −35,0 |
| 1,2 D + 0,5 L + E_V | V1050 | −82,5 | 46,1 | −78,3 |
| 1,2 D + 0,5 L + E_V | V1051 | −78,3 | 46,1 | −82,5 |
| 1,2 D + 0,5 L + E_V | V1052 | −35,0 | 17,0 | −30,5 |
| 1,2 D + 0,5 L + E_V | V1053 | −25,2 | 20,2 | −34,0 |
| 0,9 D − E_V | V1048 | −13,7 | 7,9 | −9,8 |
| 0,9 D − E_V | V1049 | −12,1 | 6,7 | −13,9 |
| 0,9 D − E_V | V1050 | −32,1 | 17,7 | −30,2 |
| 0,9 D − E_V | V1051 | −30,2 | 17,7 | −32,1 |
| 0,9 D − E_V | V1052 | −3,9 [sic] | 6,7 | −12,1 |
| 0,9 D − E_V | V1053 | −9,8 | 7,9 | −13,7 |

*Nota de transcripción:* en el extremo izquierdo de V1052, para 0,9 D − E_V, el original dice −3,9; por simetría con V1049 debería ser −13,9.

![](figuras/fig-p052-1.jpg)

*Descripción de la figura:* diagramas de los momentos de flexión de las vigas para cada estado de carga, con los valores que da la tabla.

**Vigas 1000(3): Nivel 10 – Pórtico Y4**

**Momentos de flexión [kNm]. Estados combinados de cargas permanentes, sobrecargas, sismo horizontal y sismo vertical (STAAD III)**

| Estado de carga | Viga | Extremo izquierdo | Extremo derecho |
|---|---|---|---|
| 1,2 D + 0,5 L + E⃗_H + E_V | V1048 | −4,6 | −54,6 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1049 | 13,0 | −79,1 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1050 | −38,0 | −122,4 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1051 | −34,3 | −126,9 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1052 | 9,1 | −74,6 |
| 1,2 D + 0,5 L + E⃗_H + E_V | V1053 | 4,1 | −63,4 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1048 | 3,8 | −48,6 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1049 | 21,0 | −70,6 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1050 | −18,4 | −104,1 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1051 | −15,9 | −107,4 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1052 | 17,6 | −67,2 |
| 1,2 D + 0,5 L + E⃗_H − E_V | V1053 | 10,1 | −55,0 |
| 0,9 D + E⃗_H + E_V | V1048 | 7,3 | −45,1 |
| 0,9 D + E⃗_H + E_V | V1049 | 24,7 | −66,5 |
| 0,9 D + E⃗_H + E_V | V1050 | −7,2 | −92,6 |
| 0,9 D + E⃗_H + E_V | V1051 | 4,5 [sic] | −96,2 |
| 0,9 D + E⃗_H + E_V | V1052 | 21,7 | −63,5 |
| 0,9 D + E⃗_H + E_V | V1053 | 13,6 | −51,5 |
| 0,9 D + E⃗_H − E_V | V1048 | 15,7 | −39,1 |
| 0,9 D + E⃗_H − E_V | V1049 | 32,0 | −58,0 |
| 0,9 D + E⃗_H − E_V | V1050 | 336,1 [sic] | −74,2 |
| 0,9 D + E⃗_H − E_V | V1051 | 13,9 | −76,6 |
| 0,9 D + E⃗_H − E_V | V1052 | 30,2 | −56,2 |
| 0,9 D + E⃗_H − E_V | V1053 | 19,5 | −43,2 |

*Nota de transcripción:* en el extremo izquierdo de V1049, para 1,2 D + 0,5 L + E⃗_H + E_V, el original dice 13,0; con los estados puros resulta 13,6. En el estado 0,9 D + E⃗_H + E_V, al valor 4,5 del extremo izquierdo de V1051 le falta el signo menos (está dibujado como negativo). En el estado 0,9 D + E⃗_H − E_V, el valor 336,1 del extremo izquierdo de V1050 es el del nivel 1; con los estados puros resulta 0,9 × (−46,6) + 44,5 + 9,8 = 12,4.

##### 1.2.2.b. Mecanismo de colapso

**[2.1.1., R.II.]**

De acuerdo con principios ampliamente aceptados, con sólo muy pocas excepciones, el mecanismo de colapso en estructuras de hormigón armado debe basarse en la flexión como fuente de disipación de energía. Por lo tanto, definitivamente deben suprimirse los mecanismos asociados con deformaciones inelásticas por corte, transferencia de esfuerzos por adherencia entre la armadura y el hormigón, e inestabilidad de los elementos. El diseñador, por lo tanto, deberá elegir la ubicación de las rótulas plásticas potenciales en vigas y columnas que posibiliten la formación de un mecanismo de colapso cinemáticamente admisible en el sistema estructural dado. El principio más importante en esta selección es que, para una ductilidad global dada, las ductilidades de curvatura asociadas en las rótulas plásticas permanezcan dentro de límites admisibles. Estas consideraciones se muestran en la Fig. A, donde se exhiben mecanismos de colapso deseables o aceptables, y aquellos que deben evitarse. Se ha supuesto el mismo desplazamiento último, Δ_u, para todos los sistemas. Se conocen y se han aceptado las innumerables ventajas de un mecanismo tipo “columna fuerte−viga débil” en pórticos de varios pisos. Cuando se provee a las columnas con suficiente resistencia, se puede evitar la formación de rótulas plásticas en todos los niveles ubicados por encima del 2°, como se muestra en la Fig. A. (a). Cuando las columnas se detallan adecuadamente para que en sus extremos se formen rótulas plásticas, puede también aceptarse el mecanismo de la Fig. A. (b). Debe sin embargo recalcarse, que no debe permitirse la posibilidad de formación simultánea de rótulas plásticas en capitel y base de todas las columnas de un mismo piso, mecanismo de colapso local conocido con el nombre de “piso blando”, tal como se muestra en la Fig. A. (c). Es evidente que, en este caso, las demandas de ductilidad de curvatura pueden llegar a ser excesivas.

El mecanismo de colapso mostrado en la Fig. A. (b), aunque puede aceptarse, requiere que los extremos de las columnas se confinen adecuadamente, de manera de conferirle a las secciones una capacidad de rotación plástica importante. Más aún, los empalmes por yuxtaposición de la armadura longitudinal, deben ubicarse en el centro medio. Se sabe que la capacidad de los empalmes por yuxtaposición se deteriora rápidamente bajo deformaciones cíclicas inelásticas, a menos que se provea una armadura transversal importante que provea la fuerza de cierre necesaria. Otra razón para evitar ubicar empalmes por yuxtaposición en zonas de formación potencial de rótulas plásticas, aunque estén adecuadamente detallados, es la drástica reducción de la longitud sobre la cual las barras pueden fluir.

Por lo tanto, para una rotación plástica dada, se desarrollarán en la armadura longitudinal deformaciones de tracción mayores. El fenómeno puede conducir a una concentración del daño en una longitud corta de la columna y quizás aún a una fractura prematura de las barras.

El sistema ilustrado en la Fig. A. (a) permite una reducción de la armadura transversal en los extremos de las columnas por encima del nivel 2 y la ubicación de los empalmes inmediatamente por encima de la cara superior de la losa. Esta concesión se justifica porque no se espera la formación de rótulas plásticas con demandas de ductilidad importantes en dichas columnas.

Cuando las columnas exteriores de un pórtico, que absorben las solicitaciones transmitidas por sólo una viga, se diseñan lo suficientemente resistentes como para asegurar que no se formará un mecanismo tipo “piso blando”, se acepta la formación simultánea de capitel y base de todas las columnas interiores si todas las zonas de formación potencial de las rótulas plásticas en estas columnas se detallan adecuadamente.

Se aceptarán pórticos con mecanismos tipo “piso blando” solamente cuando la ductilidad global asignada sea limitada. Más aún, para una ductilidad global supuesta, será necesario evaluar las demandas de ductilidad locales en los extremos de las columnas del “piso blando”, siendo posible que las mismas tengan que detallarse con los requerimientos exigidos para elementos con ductilidad completa, aunque la estructura en su conjunto responda y haya sido diseñada con ductilidad limitada. La estructura mostrada en la Fig. A. (e) es un ejemplo que ilustra la necesidad de evaluar las demandas de ductilidad locales en función de la ductilidad global asociada con el desplazamiento Δ_u.

Cuando se utilicen vigas de grandes luces, los requerimientos derivados de las cargas gravitatorias pueden ser más severos que los asociados con las demandas sísmicas. En estos casos, puede ser difícil o aun irracional diseñar las columnas interiores con resistencias mayores que las vigas. Como se muestra en la Fig. A. (f), la prevención de la formación de un “piso blando” se asigna a las columnas exteriores. Usualmente la ductilidad global de este tipo de estructuras debe ser limitada.

Cuando se eligen algunos de los mecanismos de colapso admisibles mostrados en la Fig. A., resulta evidente cuales son los elementos que deben permanecer elásticos de acuerdo con el diseño por capacidad. Todo lo que se necesita es evaluar la sobrerresistencia flexional de las rótulas plásticas seleccionadas, de acuerdo a cómo se las detalle y se construya. Las solicitaciones resultantes debidas al desarrollo de la ductilidad, conducen a las solicitaciones a utilizar para el diseño de los elementos o zonas que deben permanecer elásticas.

![](figuras/fig-p055-1.jpg)

*Descripción de la figura:* seis elevaciones de pórticos con los desplazamientos Δ_u y las rótulas plásticas (puntos negros).

- (a) Deseable: rótulas en los extremos de todas las vigas y en la base de las columnas.
- (b) Aceptable: rótulas en los extremos de las vigas, en la base y en algunos extremos de columnas de distintos pisos.
- (c) Debe evitarse: rótulas en los dos extremos de todas las columnas de un mismo piso («piso blando»).
- (d) Aceptable: rótulas en los extremos de las vigas junto a las columnas exteriores, en la columna interior en todos los pisos y en la base.
- (e) Aceptable: pórtico de pocos pisos con rótulas en los dos extremos de las columnas del piso inferior.
- (f) Aceptable con limitaciones: pórtico de vigas de grandes luces, con rótulas en los extremos de las columnas interiores (corte V_p en cada una) y, en las exteriores, en la base y en las vigas (corte V_e). Lleva escrita la condición:

$$ \mu \leq 12 \, \dfrac{\sum V_e}{\sum V_e + \sum V_p} \leq 6 $$

**Fig. A: Mecanismo de colapso en edificios aporticados de varios pisos**

El mecanismo de colapso adoptado para el ejemplo es el ilustrado en la Fig. B, es decir, un mecanismo deseable basado en la flexión como fuente de disipación de energía. En la medida que sea posible es conveniente adoptar este mecanismo ya que como se mencionó anteriormente la disipación de energía se concentra en los extremos de las vigas, disminuyendo la probabilidad de rótulas plásticas en columnas por encima del segundo nivel. Este mecanismo permite que todos los elementos estructurales (vigas), contribuyan a disipar la energía introducida por el terremoto, sin concentraciones puntuales en algunas partes de la construcción.

![](figuras/fig-p056-1.jpg)

*Descripción de la figura:* «Esquema mecanismo de pórticos dirección Y – Y» (siete columnas) y «Esquema mecanismo de pórticos dirección X – X» (cuatro columnas): en los diez niveles hay rótulas plásticas en los dos extremos de cada viga; en las columnas, solo en la base.

**Nota:** El mecanismo adoptado está basado en la flexión como fuente de disipación de energía.

**Fig. B: Mecanismo de colapso adoptado**

##### 1.2.2.c. Verificación de las dimensiones de vigas y columnas

**[2.2., R.II.]**

**[2.3., R.II.]** Es importante que se establezca alguna relación entre la altura, ancho y luz libre de los elementos, particularmente si se espera que el elemento exhiba una respuesta dúctil ante el terremoto de diseño. Si el elemento es demasiado esbelto, puede ocurrir el pandeo lateral del borde comprimido. Si el elemento es demasiado robusto (poco esbelto), puede ser difícil controlar la degradación de rigidez y resistencia que resulta de los efectos del corte.

##### 1.2.2.c.1. Vigas

**[2.2.1.1., R.II.]**

Las dimensiones de las vigas de los diferentes niveles se indican en la Fig. 3, y las longitudes de las mismas se obtienen de la Fig. 2, es decir:

**Niveles 1º a 4º**

$$ b_w = 400\ mm $$

$$ h_b = 800\ mm $$

$$ L_n = (6500 - 850) mm = 5650\ mm\ \text{ (long. más desfavorable)} $$

$$ \dfrac{L_n}{b_w} = \dfrac{5650\ mm}{400\ mm} = 14{,}1 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_b}{b_w^2} = \dfrac{(5650 \times 800) mm^2}{400^2\ mm^2} = 28{,}3 < 100\quad \text{verifica} $$

**Niveles 5º a 7º**

$$ b_w = 350\ mm $$

$$ h_b = 700\ mm $$

$$ L_n = (6500 - 800) mm = 5700\ mm\ \text{ (long. más desfavorable)} $$

$$ \dfrac{L_n}{b_w} = \dfrac{5700\ mm}{350\ mm} = 16{,}3 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_b}{b_w^2} = \dfrac{(5700 \times 700) mm^2}{350^2\ mm^2} = 32{,}6 < 100\quad \text{verifica} $$

**Niveles 8º a 10º**

$$ b_w = 300\ mm $$

$$ h_b = 600\ mm $$

$$ L_n = (6500 - 650) mm = 5850\ mm\ \text{ (long. más desfavorable)} $$

$$ \dfrac{L_n}{b_w} = \dfrac{5850\ mm}{300\ mm} = 19{,}5 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_b}{b_w^2} = \dfrac{(5850 \times 600) mm^2}{300^2\ mm^2} = 39{,}0 < 100\quad \text{verifica} $$

**[2.2.1.3., R.II.]** Por otro lado, para las vigas de los diferentes niveles se verifica que:

b_w > 200mm verifica

##### 1.2.2.c.2. Columnas

**[2.3.1.1., R.II.]**

Las dimensiones de las columnas de los diferentes niveles se indican en la Fig. 3, y las alturas de las mismas se obtienen de la Fig. 2, es decir:

**Nivel 1º**

**a) Columnas perimetrales**

$$ b_c = 750\ mm $$

$$ h_c = 750\ mm $$

$$ L_n = (4500 - 800) mm = 3700\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{3700\ mm}{750\ mm} = 4{,}9 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(3700 \times 750) mm^2}{750^2\ mm^2} = 4{,}9 < 100\quad \text{verifica} $$

**b) Columnas interiores**

$$ b_c = 850\ mm $$

$$ h_c = 850\ mm $$

$$ L_n = (4500 - 800) mm = 3700\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{3700\ mm}{850\ mm} = 4{,}4 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(3700 \times 850) mm^2}{850^2\ mm^2} = 4{,}4 < 100\quad \text{verifica} $$

**c) Columnas interiores centrales**

$$ b_c = 950\ mm $$

$$ h_c = 950\ mm $$

$$ L_n = (4500 - 800) mm = 3700\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{3700\ mm}{950\ mm} = 3{,}9 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(3700 \times 950) mm^2}{950^2\ mm^2} = 3{,}9 < 100\quad \text{verifica} $$

**Niveles 2º a 4º**

**a) Columnas perimetrales**

$$ b_c = 750\ mm $$

$$ h_c = 750\ mm $$

$$ L_n = (3200 - 800) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{750\ mm} = 3{,}2 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 750) mm^2}{750^2\ mm^2} = 3{,}2 < 100\quad \text{verifica} $$

**b) Columnas interiores**

$$ b_c = 850\ mm $$

$$ h_c = 850\ mm $$

$$ L_n = (3200 - 800) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{850\ mm} = 2{,}8 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 850) mm^2}{850^2\ mm^2} = 2{,}8 < 100\quad \text{verifica} $$

**c) Columnas interiores centrales**

$$ b_c = 950\ mm $$

$$ h_c = 950\ mm $$

$$ L_n = (3200 - 800) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{950\ mm} = 2{,}5 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 950) mm^2}{950^2\ mm^2} = 2{,}5 < 100\quad \text{verifica} $$

**Niveles 5º a 7º**

**a) Columnas perimetrales**

$$ b_c = 700\ mm $$

$$ h_c = 700\ mm $$

$$ L_n = (3100 - 700) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{700\ mm} = 3{,}4 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 700) mm^2}{700^2\ mm^2} = 3{,}4 < 100\quad \text{verifica} $$

**b) Columnas interiores**

$$ b_c = 800\ mm $$

$$ h_c = 800\ mm $$

$$ L_n = (3100 - 700) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{800\ mm} = 3{,}0 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 800) mm^2}{800^2\ mm^2} = 3{,}0 < 100\quad \text{verifica} $$

**c) Columnas interiores centrales**

$$ b_c = 850\ mm $$

$$ h_c = 850\ mm $$

$$ L_n = (3100 - 700) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{850\ mm} = 2{,}8 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 850) mm^2}{850^2\ mm^2} = 2{,}8 < 100\quad \text{verifica} $$

**Niveles 8º a 10º**

**a) Columnas perimetrales**

$$ b_c = 550\ mm $$

$$ h_c = 550\ mm $$

$$ L_n = (3000 - 600) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{550\ mm} = 4{,}4 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 550) mm^2}{550^2\ mm^2} = 4{,}4 < 100\quad \text{verifica} $$

**b) Columnas interiores**

$$ b_c = 650\ mm $$

$$ h_c = 650\ mm $$

$$ L_n = (3000 - 600) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{650\ mm} = 3{,}7 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 650) mm^2}{650^2\ mm^2} = 3{,}7 < 100\quad \text{verifica} $$

**c) Columnas interiores centrales**

$$ b_c = 700\ mm $$

$$ h_c = 700\ mm $$

$$ L_n = (3000 - 600) mm = 2400\ mm $$

$$ \dfrac{L_n}{b_c} = \dfrac{2400\ mm}{700\ mm} = 3{,}4 < 25\quad \text{verifica} $$

$$ \dfrac{L_n h_c}{b_c^2} = \dfrac{(2400 \times 700) mm^2}{700^2\ mm^2} = 3{,}4 < 100\quad \text{verifica} $$

**[2.3.1.3., R.II.]** Por otro lado, para las columnas de los distintos niveles se verifica que:

b_c = h_c > 200mm verifica
