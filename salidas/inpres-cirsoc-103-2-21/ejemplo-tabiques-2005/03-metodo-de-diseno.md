# 1.2. Método de diseño

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «P.I.» es la Parte I-1991 y «R.P.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Tabiques en Voladizo de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (mayo 2008), páginas 26–49.*

**[1.5., R.P.II.]**

Teniendo en cuenta la incertidumbre que se tiene en la determinación de la demanda de resistencia que generaría un terremoto destructivo en las estructuras, y considerando la débil estimación con la cual se están definiendo actualmente los límites reglamentarios actuales, es que se plantea aquí una estrategia de diseño que, dentro de ciertos límites, se independice de la demanda. La atención se centra entonces, en la capacidad que tienen las estructuras de disipar la energía sísmica mediante importantes incursiones en el campo inelástico, o deformaciones plásticas.

En el caso sísmico, centrarse fundamentalmente en la capacidad de las estructuras, significa crear estructuras que sean ampliamente tolerantes a las deformaciones impuestas, es decir, que tengan una capacidad de deformación muy superior a la máxima demanda esperada, que por cierto siempre es incierta.

Como corolario: la resistencia mínima especificada por los reglamentos actuales brinda sólo un parámetro razonable, con base en sismos históricos y registrados, y puede llegar a estar muy lejos de la demanda real.

El análisis estructural elástico, actualmente aceptado en la práctica profesional, tiene relativa importancia cuando se pretende estimar el comportamiento de estructuras con fuertes incursiones en el campo inelástico. Y aunque esto no significa que no puedan lograrse estructuras con respuesta satisfactoria ante sismos destructivos, debe ponerse énfasis en los procedimientos de diseño y detallado de las mismas.

El diseño por capacidad, es un procedimiento de diseño (no de análisis) determinístico, racional, y relativamente sencillo, desarrollado en Nueva Zelanda durante los últimos veinte años, que se ha difundido a otros países.

Las pautas básicas del diseño por capacidad son las siguientes:

- Se elige el mecanismo de colapso (definir zonas de formación potencial de rótulas plásticas), otorgando a éstos puntos una resistencia nominal tan cercana como se pueda a la resistencia requerida proveniente de las combinaciones de estados de cargas definidos en 1.3 (Cap.1; R.P.II.). Luego, estas zonas se detallan cuidadosamente para garantizar que la demanda de ductilidad estimada pueda desarrollarse. Esto se logra, principalmente, colocando armadura transversal poco espaciada y bien anclada.
- Los puntos elegidos como disipadores de energía (rótulas plásticas), se diseñan especialmente para inhibir los modos indeseables de deformación inelástica, como son los originados por fallas de corte, anclaje o inestabilidad. Asegurándose así, que la resistencia de estos modos sea mayor que la de la rótula plástica, cuando éstas desarrollan su sobrerresistencia flexional (capacidad).

- Así también, las zonas potencialmente frágiles, o aquellas componentes que no puedan tener una disipación estable de energía, se diseñan otorgándoseles mayor resistencia que a las rótulas plásticas. Se asegura de este modo que estas zonas se mantendrán esencialmente elásticas independientemente de la demanda sísmica. De este modo, el detallado de estos elementos puede ser el convencional especificado en el Reglamento CIRSOC 201.

#### 1.2.1. Rigidez

**[3.4., R.P.II.]**

Para obtener valores reales de deformaciones y solicitaciones en estructuras estáticamente indeterminadas, y para poder estimar el periodo de vibración, debe tenerse en cuenta el efecto de la degradación de rigidez debida al agrietamiento en los elementos.

Aunque los efectos de agrietamiento varían a lo largo del elemento de acuerdo con las características del diagrama de momentos, es válido adoptar valores promedio de las propiedades efectivas de las secciones.

**[3.4.1., R.P.II.]** Los valores recomendados para tabiques de Hormigón Armado, están en función del nivel de carga axial al que se encuentran sometidos, es decir:

| Nivel de esfuerzo axial | I_e | A_e |
|---|---|---|
| P_u / (f'_c A_g) = 0,20 | 0,45 I_g | 0,80 A_g |
| P_u / (f'_c A_g) = 0,00 | 0,25 I_g | 0,50 A_g |
| P_u / (f'_c A_g) = −0,20 | 0,15 I_g | 0,30 A_g |

Por ello, se deberá establecer primero el estado de cargas actuante en cada tabique, para posteriormente poder definir sus valores efectivos de momento de inercia I_e y área A_e, como porcentaje de los momentos de inercia I_g y del área A_g, de la sección neta..

La tabla siguiente muestra los valores de carga axial obtenidos con el programa ETABS 8.1.3 para las líneas de tabiques 1X y 5Y:

| Nivel | Tabique | Carga | P |
|---|---|---|---|
| 10 | TX1 | COMB2 | -224,44 |
| 9 | TX1 | COMB2 | -443,01 |
| 8 | TX1 | COMB2 | -665,47 |
| 7 | TX1 | COMB2 | -915,66 |
| 6 | TX1 | COMB2 | -1190,3 |
| 5 | TX1 | COMB2 | -1464,94 |
| 4 | TX1 | COMB2 | -1745,38 |
| 3 | TX1 | COMB2 | -2014,39 |
| 2 | TX1 | COMB2 | -2347,64 |
| 1 | TX1 | COMB2 | -2780,83 |
| 10 | TY5 | COMB2 | -610,88 |
| 9 | TY5 | COMB2 | -1210,26 |
| 8 | TY5 | COMB2 | -1814,1 |
| 7 | TY5 | COMB2 | -2405,91 |
| 6 | TY5 | COMB2 | -3060,17 |
| 5 | TY5 | COMB2 | -3714,43 |
| 4 | TY5 | COMB2 | -4375,33 |
| 3 | TY5 | COMB2 | -4940,6 |
| 2 | TY5 | COMB2 | -5653,46 |
| 1 | TY5 | COMB2 | -6480,9 |

*Nota de transcripción:* el encabezado del original dice solo «P», sin unidad.

**Carga axial máxima en tabiques**

Para los tres niveles de análisis y las dos líneas de tabiques a diseñar, los niveles de carga axial resultan:

- Nivel 1: Tabique (T1X)

$$ \dfrac{P_u}{f'_c \times A_g} = \dfrac{2780{,}8\ KN}{25000\ KN/m^2 \times (0{,}40\ m \times 7{,}0\ m)} = 0{,}025 $$

*Nota de transcripción:* la cuenta da 0,040, que es el valor que el propio ejemplo usa en el punto 1.3.2. b (P_u\* = 0.04); el original dice aquí 0,025.

- Nivel 1: Tabique (T5Y)

$$ \dfrac{P_u}{f'_c \times A_g} = \dfrac{6480{,}9\ KN}{25000\ KN/m^2 \times (0{,}40\ m \times 8{,}0\ m)} = 0{,}081 $$

- Nivel 4: Tabique (T1X)

$$ \dfrac{P_u}{f'_c \times A_g} = \dfrac{1745{.}4\ KN}{25000\ KN/m^2 \times (0{,}30\ m \times 7{,}0\ m)} = 0{,}033 $$

- Nivel 4: Tabique (T5Y)

$$ \dfrac{P_u}{f'_c \times A_g} = \dfrac{4375{,}3\ KN}{25000\ KN/m^2 \times (0{,}30\ m \times 8{.}0\ m)} = 0{.}073 $$

- Nivel 8: Tabique (T1X)

$$ \dfrac{P_u}{f'_c \times A_g} = \dfrac{665{,}5\ KN}{25000\ KN/m^2 \times (0{,}20\ m \times 7{.}0\ m)} = 0{.}02 $$

- Nivel 8: Tabique (T5Y)

$$ \dfrac{P_u}{f'_c \times A_g} = \dfrac{1814{,}1\ KN}{25000\ KN/m^2 \times (0{,}20\ m \times 8{.}0\ m)} = 0{.}045 $$

Considerando que los valores obtenidos se encuentran entre los primeros dos niveles de carga axial establecidos por el Reglamento, se realiza una interpolación lineal entre dichos parámetros, y finalmente se adopta para todos los tabiques de la estructura la siguiente reducción de áreas y momentos de inercia por agrietamiento:

| Nivel de esfuerzo axial (real) | I_e | A_e |
|---|---|---|
| P_u / (f'_c A_g) = 0,20 | 0,45 I_g | 0,80 A_g |
| **P_u / (f'_c A_g) = 0,07** | **0,32 I_g** | **0,60 A_g** |
| P_u / (f'_c A_g) = 0,00 | 0,25 I_g | 0,50 A_g |

Por otro lado, podría obtenerse una mayor precisión diferenciando los valores de I_e y A_e de los tabiques de los pisos superiores respecto de los inferiores, aunque se considera desde el punto de vista práctico suficiente, con la interpolación lineal antes descripta.

#### 1.2.2. Análisis estructural

**[1.3., R.P.II.]**

**[1.3.1., R.P.II.]** Además de lo establecido en los artículos 11.2 (P.I.) y 11.4 (P.I.), el Reglamento (1.3.1 R.P.II.), establece que deberá adoptarse para el diseño la combinación más desfavorable de esfuerzos que resulte de las siguientes alternativas:  
1,2D ± 1,0E + f_1L + f_2S

0,9D ± 1,0E

donde:

D: Cargas permanentes debidas al peso de los elementos estructurales y de los elementos (no estructurales) que actúan en forma permanente sobre la estructura;

E: Efecto provocado por la componente horizontal y vertical de la acción sísmica;

L: Sobrecarga debida a los equipos móviles y al destino del edificio;

S: Carga de nieve.

**[1.3.2., R.P.II.]** Por otro lado, establece que los efectos provocados por la acción sísmica se determinarán como se indica a continuación:

E = E_H ± E_V

siendo:

E_H: Componente horizontal del efecto sísmico según lo especifica el Capítulo 14 de la Parte I “Construcciones en general”, con los valores de ductilidad global especificados en el Reglamento, Parte II;

E_V: Componente vertical del efecto sísmico determinada según la expresión:

E_V = 0,20 b D γ_d

**[1.3.3., R.P.II.]** Adicionalmente, la estructura debe verificarse con las combinaciones de estados de cargas correspondientes, que no incluyan la acción sísmica según lo establece el artículo 9.2 del Reglamento CIRSOC 201.

Para este ejemplo, las combinaciones de estados de cargas que no consideran la acción sísmica son:  
1.4D  
1.2D + 1.6L

Para realizar un análisis estructural tridimensional al edificio en estudio, se modeló la estructura mediante el programa ETABS 8.1.3 no lineal.

Considerando la forma en que el programa asume los distintos tipos de cargas, se definieron 6 estados de cargas puros, es decir:

ESTADO I: Cargas permanentes "D", donde el programa calcula automáticamente el peso propio (exclusivamente) de todos los elementos que conforman la estructura, según su densidad y sección.

ESTADO II: Cargas superpuertas [sic] “SD”, con esta denominación se carga todo el peso muerto restante que formará parte de las cargas permanentes actuantes en la estructura (contra pisos, pisos, paneles, cielorrasos, etc.)

ESTADO III: Sobrecargas “L”

ESTADO IV: Sismo horizontal “EH: s/X X”

ESTADO V: Sismo horizontal “EH: s/Y Y”

ESTADO VI: Sismo vertical “EV: s/Z Z”

Se realizan las siguientes combinaciones de estados de cargas:

1) 1.4D (Combo 1)

2) 1.2D + 1.6L (Combo 2)

3) 1.2D + 0.5L + E_V

4) 0.9D − E_V

5) 1.2D + 0.5L + E_V + E_H (Combo 3x-4x; Combo 5y-6y)

6) 1.2D + 0.5L − E_V + E_H

7) 0.9D + E_V + E_H (Combo 7x-10x; Combo 8y-9y)

8) 0.9D − E_V + E_H

9) 1.2D + 0.5L + E_V − E_H

10) 1.2D + 0.5L − E_V − E_H

11) 0.9D + E_V − E_H

12) 0.9D − E_V − E_H

De todos los estados analizados, según las dos direcciones, los que resultaron más desfavorables fueron:

Direcciones X – X e Y – Y (sismo izquierda)  
(1) 1.2D + 0.5L + E_V + E_H  
(2) 0.9D − E_V + E_H

Direcciones X – X e Y – Y (sismo derecha)  
(3) 1.2D + 0.5L + E_V − E_H  
(4) 0.9D − E_V − E_H

##### 1.2.2. a. Sección de diseño

El propósito de este trabajo es establecer la metodología utilizada para el procedimiento de análisis y diseño de los diferentes elementos estructurales del edificio, empleando el “Diseño por Capacidad”.  
Cabe aclarar que uno de los objetivos es demostrar la mayor simplicidad y rapidez que se logra en el diseño de estructuras con tabiques, con respecto de las aporticadas.  
En este ejemplo, los pórticos han sido definidos de manera tal que trabajan exclusivamente a cargas gravitatorias (vigas débiles y columnas con rigideces muy pequeñas en relación a los tabiques), es por ello que no se extenderá el diseño a dichos elementos.  
Para ejemplificar la aplicación del método de diseño por capacidad, se eligieron dos líneas de tabiques que son las indicadas en la figura 5.

![](figuras/fig-p032-1.jpg)

*Descripción de la figura:* la planta de estructura de la figura 3, con los dos tabiques elegidos para el diseño resaltados: T1x (borde inferior izquierdo, 7,0 m) y T5y (eje interior derecho, sector inferior, 8,0 m).

Fig. 5: ELEMENTOS ESTRUCTURALES A DISEÑAR

En las próximas figuras se muestran, para los elementos elegidos, los diagramas de momento flector y esfuerzos de corte obtenidos mediante el programa ETABS 8.1.3., donde se ilustran sólo los correspondientes a sismo izquierda, debido a la simetría de la estructura.

**Fig. 6: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T1X”**  
**Sismo Izquierda (E_H)**

![](figuras/fig-p033-1.jpg)

*Descripción de la figura:* diagrama de momentos a lo largo de la altura del tabique (L_w = 7,0 m), con los valores siguientes:

| Nivel | Momento [KNm] |
|---|---|
| N10 | −167,75 |
| N9 | 1297,55 |
| N8 | 3656,92 |
| N7 | 7070,96 |
| N6 | 10542,38 |
| N5 | 15262,32 |
| N4 | 20625,74 |
| N3 | 26705,0 |
| N2 | 30619,14 |
| N1 | 36878,56 |
| Base | 46475,32 |

**Fig. 7: ESFUERZOS DE CORTE [KN], EN TABIQUE “T1X”**  
**Sismo Izquierda (E_H)**

![](figuras/fig-p033-2.jpg)

*Descripción de la figura:* diagrama escalonado de esfuerzos de corte por piso:

| Piso | Esfuerzo de corte [KN] |
|---|---|
| V10 | 488,43 |
| V9 | 941,75 |
| V8 | 1344,88 |
| V7 | 1726,91 |
| V6 | 2082,76 |
| V5 | 2382,71 |
| V4 | 2622,04 |
| V3 | 2817,47 |
| V2 | 2984,07 |
| V1 | 3065,94 |

**Fig. 8: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T1X”**  
**Estado de Cargas Permanentes (D + SD) – COMBVERT**

![](figuras/fig-p034-1.jpg)

*Descripción de la figura:* momentos en los dos tabiques enfrentados (L_w = 7,0 m); los del tabique de la derecha tienen los mismos valores con signo negativo.

| Nivel | Momento, tabique de la izquierda [KNm] |
|---|---|
| N10 | 6,63 |
| N9 | 6,15 |
| N8 | 3,21 |
| N7 | 3,91 |
| N6 | 2,81 |
| N5 | 2,44 |
| N4 | 2,62 |
| N3 | 2,98 |
| N2 | 2,64 |
| N1 | 2,95 |

**Fig. 9: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T1X”**  
**Estado de Sobrecargas de Servicio (L) – LIVE**

![](figuras/fig-p034-2.jpg)

*Descripción de la figura:* momentos en los dos tabiques enfrentados (L_w = 7,0 m); los del tabique de la derecha tienen los mismos valores con signo negativo.

| Nivel | Momento, tabique de la izquierda [KNm] |
|---|---|
| N10 | 6,63 |
| N9 | 6,15 |
| N8 | 3,21 |
| N7 | 3,91 |
| N6 | 2,81 |
| N5 | 2,44 |
| N4 | 2,62 |
| N3 | 2,98 |
| N2 | 2,64 |
| N1 | 2,95 |

*Nota de transcripción:* el original repite en esta figura los valores de la figura 8 (cargas permanentes). No son compatibles con los de la combinación 1,2 D + 1,6 L de la figura 11.

**Fig. 10: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T1X”**  
**Estado de Cargas (1,4 D) – COMB 1**

![](figuras/fig-p035-1.jpg)

*Descripción de la figura:* momentos en los dos tabiques enfrentados (L_w = 7,0 m); los del tabique de la derecha tienen los mismos valores con signo negativo.

| Nivel | Momento, tabique de la izquierda [KNm] |
|---|---|
| N10 | 9,28 |
| N9 | 8,61 |
| N8 | 4,49 |
| N7 | 5,47 |
| N6 | 3,93 |
| N5 | 3,42 |
| N4 | 3,67 |
| N3 | 4,17 |
| N2 | 3,70 |
| N1 | 4,13 |

**Fig. 11: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T1X”**  
**Estado de Cargas (1,2 D + 1,6 L) – COMB 2**

![](figuras/fig-p035-2.jpg)

*Descripción de la figura:* momentos en los dos tabiques enfrentados (L_w = 7,0 m); los del tabique de la derecha tienen los mismos valores con signo cambiado.

| Nivel | Momento por debajo del nivel [KNm] | Momento por encima del nivel [KNm] |
|---|---|---|
| N10 | 17,66 | – |
| N9 | 21,79 | −14,16 |
| N8 | 19,63 | −14,95 |
| N7 | 24,41 | −10,23 |
| N6 | 19,78 | −16,15 |
| N5 | 18,35 | −16,48 |
| N4 | 19,04 | −14,89 |
| N3 | 21,85 | −11,85 |
| N2 | 19,66 | −13,85 |
| N1 | 21,01 | −8,83 |

**Fig. 12: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T1X”**  
**Estado de Cargas (1,2 D + 0,5 L + E_H) – COMB 3**

![](figuras/fig-p036-1.jpg)

*Descripción de la figura:* diagrama de momentos a lo largo de la altura del tabique (L_w = 7,0 m), con los valores siguientes:

| Nivel | Momento [KNm] |
|---|---|
| N10 | −136,53 |
| N9 | 1117,65 |
| N8 | 3116,71 |
| N7 | 6003,49 |
| N6 | 8954,25 |
| N5 | 12955,61 |
| N4 | 17497,66 |
| N3 | 22629,43 |
| N2 | 25944,60 |
| N1 | 31231,71 |
| Base | 39254,02 |

**Fig. 13: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T1X”**  
**Estado de Cargas (0,9 D + E_H) – COMB 7**

![](figuras/fig-p036-2.jpg)

*Descripción de la figura:* diagrama de momentos a lo largo de la altura del tabique (L_w = 7,0 m), con los valores siguientes:

| Nivel | Momento [KNm] |
|---|---|
| N10 | −141,12 |
| N9 | 1120,17 |
| N8 | 3119,16 |
| N7 | 6004,42 |
| N6 | 8957,16 |
| N5 | 12958,61 |
| N4 | 17499,99 |
| N3 | 22631,05 |
| N2 | 25947,01 |
| N1 | 31232,62 |
| Base | 39251,10 |

**Fig. 14: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T5Y”**  
**Sismo Izquierda (E_H)**

![](figuras/fig-p037-1.jpg)

*Descripción de la figura:* diagrama de momentos a lo largo de la altura del tabique (L_w = 8,0 m), con los valores siguientes:

| Nivel | Momento [KNm] |
|---|---|
| N10 | −131,21 |
| N9 | 1041,15 |
| N8 | 2786,02 |
| N7 | 5518,74 |
| N6 | 8371,21 |
| N5 | 12183,26 |
| N4 | 16516,91 |
| N3 | 21441,64 |
| N2 | 24806,46 |
| N1 | …9908,10 |
| Base | …1,55 |

*Nota de transcripción:* los valores del nivel 1 y de la base están cortados en el borde izquierdo de la figura del original: solo se leen las últimas cifras.

**Fig. 15: ESFUERZOS DE CORTE [KN], EN TABIQUE “T5Y”**  
**Sismo Izquierda (E_H)**

![](figuras/fig-p037-2.jpg)

*Descripción de la figura:* diagrama escalonado de esfuerzos de corte por piso:

| Piso | Esfuerzo de corte [KN] |
|---|---|
| V10 | 384,79 |
| V9 | 735,08 |
| V8 | 1050,53 |
| V7 | 1349,16 |
| V6 | 1625,16 |
| V5 | 1860,09 |
| V4 | 2050,59 |
| V3 | 2206,69 |
| V2 | 2330,16 |
| V1 | 2401,0 |

**Fig. 16: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T5Y”**  
**Estado de Cargas Permanentes (D + SD) – COMBVERT**

![](figuras/fig-p038-1.jpg)

*Descripción de la figura:* momentos en el tabique (L_w = 8,0 m), dibujados a la izquierda de los dos tabiques enfrentados:

| Nivel | Momento por debajo del nivel [KNm] | Momento por encima del nivel [KNm] |
|---|---|---|
| N10 | −367,29 | – |
| N9 | −207,60 | 99,11 |
| N8 | −185,92 | 106,38 |
| N7 | −208,15 | 89,15 |
| N6 | −164,89 | 132,93 |
| N5 | −153,83 | 136,93 |
| N4 | −157,49 | 127,93 |
| N3 | −180,96 | 103,78 |
| N2 | −166,98 | 116,88 |
| N1 | −182,75 | 77,24 |

**Fig. 17: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T5Y”**  
**Estado de Sobrecargas de Servicio (L) – LIVE**

![](figuras/fig-p038-2.jpg)

*Descripción de la figura:* momentos en el tabique (L_w = 8,0 m), dibujados a la izquierda de los dos tabiques enfrentados:

| Nivel | Momento por debajo del nivel [KNm] | Momento por encima del nivel [KNm] |
|---|---|---|
| N10 | −125,19 | – |
| N9 | −93,85 | 74,13 |
| N8 | −95,69 | 68,57 |
| N7 | −110,84 | 53,84 |
| N6 | −92,59 | 76,21 |
| N5 | −87,27 | 79,36 |
| N4 | −89,60 | 72,11 |
| N3 | −102,97 | 59,19 |
| N2 | −95,01 | 66,65 |
| N1 | −103,98 | 44,13 |

**Fig. 18: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T5Y”**  
**Estado de Cargas (1,4 D) – COMB 1**

![](figuras/fig-p039-1.jpg)

*Descripción de la figura:* momentos en el tabique (L_w = 8,0 m), dibujados a la izquierda de los dos tabiques enfrentados:

| Nivel | Momento por debajo del nivel [KNm] | Momento por encima del nivel [KNm] |
|---|---|---|
| N10 | −514,20 | – |
| N9 | −290,64 | 138,78 |
| N8 | −260,29 | 148,94 |
| N7 | −280,21 | 124,82 |
| N6 | −230,84 | 185,96 |
| N5 | −215,36 | 191,52 |
| N4 | −220,49 | 179,0 |
| N3 | −253,34 | 145,22 |
| N2 | −233,77 | 163,56 |
| N1 | −255,84 | 108,14 |

**Fig. 19: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T5Y”**  
**Estado de Cargas (1,2 D + 1,6 L) – COMB 2**

![](figuras/fig-p039-2.jpg)

*Descripción de la figura:* momentos en el tabique (L_w = 8,0 m), dibujados a la izquierda de los dos tabiques enfrentados:

| Nivel | Momento por debajo del nivel [KNm] | Momento por encima del nivel [KNm] |
|---|---|---|
| N10 | −641,04 | – |
| N9 | −399,28 | 237,53 |
| N8 | −376,20 | 237,36 |
| N7 | −415,57 | 192,87 |
| N6 | −346,01 | 282,13 |
| N5 | −324,22 | 289,83 |
| N4 | −332,34 | 270,41 |
| N3 | −381,91 | 219,18 |
| N2 | −352,39 | 246,93 |
| N1 | −385,66 | 163,29 |

**Fig. 20: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T5Y”**  
**Estado de Cargas (1,2 D + 0,5 L + E_H) – COMB 5**

![](figuras/fig-p040-1.jpg)

*Descripción de la figura:* diagrama de momentos a lo largo de la altura del tabique (L_w = 8,0 m), con los valores siguientes:

| Nivel | Momento [KNm] |
|---|---|
| N10 | −867,18 |
| N9 | 1036,80 |
| N8 | 3090,87 |
| N7 | 5925,05 |
| N6 | 8979,85 |
| N5 | 12980,74 |
| N4 | 17508,85 |
| N3 | 22630,0 |
| N2 | 26175,21 |
| N1 | 31459,72 |
| Base | 39449,96 |

**Fig. 21: MOMENTOS DE FLEXIÓN [KNm], EN TABIQUE “T5Y”**  
**Estado de Cargas (0,9 D + E_H) – COMB 8**

![](figuras/fig-p040-2.jpg)

*Descripción de la figura:* diagrama de momentos a lo largo de la altura del tabique (L_w = 8,0 m), con los valores siguientes:

| Nivel | Momento [KNm] |
|---|---|
| N10 | −694,40 |
| N9 | 1020,01 |
| N8 | 3024,07 |
| N7 | 5871,53 |
| N6 | 8901,66 |
| N5 | 12900,52 |
| N4 | 17433,43 |
| N3 | 22569,29 |
| N2 | 26106,84 |
| N1 | 31414,49 |
| Base | 39468,61 |

##### 1.2.2. b. Mecanismo de colapso

**[2.1.1., R.P.II.]**

Para la aplicación del método de diseño por capacidad es fundamental definir un mecanismo de colapso adecuado de la estructura sismorresistente del edificio. El diseñador deberá elegir a priori, la ubicación de los puntos de potencial formación de rótulas plásticas de manera que conduzca a la formación de un mecanismo de colapso cinemáticamente posible del sistema estructural dado.

Según principios ampliamente analizados y aceptados en la actualidad, el mecanismo de colapso en estructuras de hormigón armado debe basarse en la flexión como fuente de disipación de energía. Es por ello que deben evitarse definitivamente los mecanismos asociados con deformaciones inelásticas por corte, falta de adherencia entre la armadura y el hormigón e inestabilidad de elementos.

El principio fundamental para definir dichos puntos es que, para una ductilidad global dada, las demandas de ductilidad de curvatura asociadas en las rótulas plásticas, se mantengan dentro de límites admisibles.

En la figura 22, se muestran distintos mecanismos de colapso posibles en tabiques. Debe diferenciarse aquellos que son deseables o aceptables (a) y los que deben evitarse (b), (c), (d).

![](figuras/fig-p041-2.jpg)

*Descripción de la figura:* cuatro esquemas de un tabique empotrado en la base con una fuerza horizontal en el extremo superior: a) Flexión; b) Corte (Tracción diagonal); c) Corte por deslizamiento en una rótula plástica; d) Corte por deslizamiento en la base.

**Fig. 22: MECANISMOS DE FALLA PARA TABIQUES EN VOLADIZO**

Debe destacarse que para tabiques en voladizo, el diseño debe ser tal que se logre desarrollar la rótula por flexión en la base del mismo, impidiendo todos los modos de falla frágil como lo son los de corte, adherencia e inestabilidad global del tabique.

La ubicación preferencial de dicha rótula (en la parte inferior del tabique), se debe a que para una misma ductilidad global, la demanda de ductilidad local asociada debe ser la mínima posible.

A medida que la zona de formación potencial de rótulas plásticas se encuentra por encima de la base del tabique, la demanda de ductilidad local antes mencionada, irá creciendo.

Por ello, si se diseñara la armadura longitudinal siguiendo los diagramas de momentos elásticos, ya sea el de la carga lateral equivalente o de algún otro método de análisis elástico, la probabilidad de que la rótula se desarrolle en cualquier zona a lo largo de la altura del tabique sería la misma.

Entonces, puede comenzar a plantearse la idea de reforzar la armadura de la zona superior (sobre resistencia) en relación con la de base.

Otra de las fallas que debe tenerse en cuenta, en el diseño de la armadura, es la que se suele denominar “con predominio de corte”, que es en realidad la falla ocasionada por “tracción diagonal”. En este caso se debe tener en cuenta que, para tabiques esbeltos, si se admite que se produce una falla a 45º por tracción diagonal, la armadura efectiva para controlar dicho efecto es la horizontal, que trabaja cosiendo la grieta.

La armadura vertical, hace las veces de “pasador”, y para que dicha resistencia se movilice se necesitan importantes deformaciones, por lo que esta última resistencia debe ser despreciada y en la zona de potencial formación de rótulas plásticas, todo el corte debe ser absorbido por armadura horizontal; salvo la pequeña parte del corte que es capaz de absorber el hormigón del tabique.

El otro tipo de falla (figura A.c), es el de corte por deslizamiento en la zona plastificada, que es la misma idea de corte por deslizamiento en rótulas de vigas. Este tipo de falla no es de importancia en tabiques esbeltos.

El último tipo de falla es el de “corte por deslizamiento en las juntas constructivas”, que puede producirse en cualquier nivel del tabique.

En este tipo de falla, la fuente de resistencia al corte, si no hubiera armadura especial, es la armadura vertical pasante, que tiene dos efectos, fricción por corte y efecto de pasador.

Cuando se superan estas últimas dos resistencias desarrolladas por la armadura vertical, al igual que ocurre en las zonas de corte por deslizamiento en rótulas plásticas reversibles, se debe colocar como única alternativa, armadura diagonal.

**El mecanismo de colapso elegido para el edificio en estudio es el (a), que es el recomendable para tabiques esbeltos, en voladizo.**

En este caso se deberán realizar los empalmes por yuxtaposición de la armadura longitudinal, en la zona de formación potencial de rótulas plásticas, ya que la capacidad de dichos puntos (empalmes), se deteriora rápidamente bajo deformaciones cíclicas inelásticas, a menos que se disponga de armadura transversal importante que provea la fuerza de cierre necesaria. Además, aún estando esta zona adecuadamente detallada, la presencia de empalmes reduce drásticamente la longitud sobre la cual las barras pueden fluir.

Por lo tanto, para una rotación plástica dada, se desarrollarán en la armadura longitudinal, deformaciones de tracción mayores. Este fenómeno puede conducir a una concentración del daño en una longitud corta del tabique y quizá a una fractura prematura de las barras.

![](figuras/fig-p043-1.jpg)

*Descripción de la figura:* elevación del edificio según X-X con las fuerzas F1 a F10. Los dos tabiques (sombreados) se deforman por flexión, con las rótulas plásticas marcadas con puntos en sus bordes inferiores, en la base.

**Esquema mecanismo tabiques en dirección X-X**

![](figuras/fig-p043-2.jpg)

*Descripción de la figura:* elevación del edificio según Y-Y con las fuerzas F1 a F10. Los dos tabiques (sombreados) se deforman por flexión, con las rótulas plásticas marcadas con puntos en sus bordes inferiores, en la base.

**Esquema mecanismo tabiques en dirección Y-Y**  
**Fig. 23: MECANISMO DE COLAPSO ADOPTADO**

**Modelación del mecanismo de colapso**

Si bien la zona potencial de formación de rótulas plásticas, de acuerdo al mecanismo de colapso adoptado, está definida en la zona inferior del tabique; es claro que la rótula por flexión (deseable) comenzará a desarrollarse en uno de los extremos del tabique, y a medida que las cargas se incrementen, la rotulación irá avanzando hacia la zona central de la base del tabique.

La representación de dicha situación dista de ser sencilla, ya que el programa ETABS 8.1.3 no posee herramientas que permitan representar rótulas en elementos tipo área, como son los tabiques.

De todos modos, se ha aplicado una representación equivalente que aproxima con buena precisión dicho efecto:

- Se modelarán los bordes del tabique (horizontal y vertical), como elementos línea (vigas y columnas), con una sección tal que no incremente las características de resistencia o rigidez previstas para el tabique original.
- En los elementos verticales (columnas), se modelarán rótulas flexionales en su base; y en la viga inferior, se modelarán cinco rótulas distribuidas en su longitud, para intentar representar el efecto que antes se mencionó.

NOTA: Debe notarse, que para lograr un comportamiento adecuado a lo que se pretende, la modelación de la estructura se ha realizado “liberando” los extremos de todas las vigas interiores del edificio (Moment releases). De este modo, las vigas toman cargas gravitatorias, sin tener resistencia alguna ante solicitaciones sísmicas, dejando que los tabiques absorban la totalidad de dichas cargas.

##### 1.2.2. c. Verificación de las dimensiones de los tabiques

**[3.3., R.P.II.]**

Es importante establecer la relación entre las dimensiones de los tabiques sismorresistentes, para evitar efectos no deseados, como son el pandeo lateral (fuera del plano del tabique), en la zona de potencial formación de rótulas plásticas, que se da cuando el espesor del mismo es insuficiente.

En la Parte II anterior (edición 1991), las previsiones relativas al pandeo prematuro del tabique fuera del plano, estaban basadas en conceptos del pandeo Euleriano. Investigaciones recientes, teóricas y experimentales, realizadas en Nueva Zelanda, indican que el pandeo potencial fuera del plano en la zona de rótula plástica aparece después que la zona de borde crítica se ha visto sometida a grandes deformaciones inelásticas de tracción.

Cuando se revierten las acciones sísmicas, las amplias grietas formadas previamente deben cerrase antes de que se restablezca la rigidez flexional de la sección, necesaria para la estabilidad.

Como consecuencia del cierre irregular de las grietas, se ha observado en este estado, pandeo fuera del plano.

El Reglamento (R.P.II.); Capítulo 3, especifica las limitaciones dimensionales a considerar para tabiques en voladizo, como se detallan a continuación:

Los parámetros principales que afectan la inestabilidad del tabique bajo tales circunstancias son:

(a) Las deformaciones máximas de la armadura traccionada, medidas por la ductilidad de curvatura.

(b) El espesor del tabique en la zona de borde crítica.

(c) La disposición de la armadura vertical (en una o dos capas)

(d) La cantidad de armadura vertical en la zona de borde. A medida que la cuantía ρ_l aumenta, se demora el cierre de las grietas formadas previamente.

(e) La probable longitud de pandeo.

Aunque la relación entre estos parámetros es relativamente simple, las expresiones derivadas de principios fundamentales no conducen a una fácil aplicación para el diseño de rutina.

Por ello, las expresiones que figuran en las prescripciones, contienen una serie de simplificaciones que permiten incorporarlas en el proceso de diseño sin pérdida sensible de exactitud.

**[C3.3.1., R.P.II.]** Para prevenir el pandeo lateral, el espesor de la zona de borde de la sección del tabique, no puede ser menor que b_{cr} dado por la ecuación (3-3, R.P.II.), la que es aplicable sólo a tabiques con altura superior a 2 pisos.

Las demandas de ductilidad de curvatura, y por lo tanto, las máximas deformaciones de tracción, se estiman con la ductilidad global de la estructura, y la relación de aspecto A_r = h_w / L_w del tabique. El parámetro ξ dado por la ecuación (3-4, R.P.II.), mide el efecto que tiene la cantidad de armadura vertical traccionada en la zona de borde de la sección transversal del tabique, en restringir el cierre de las grietas cuando el momento se revierte.

En la mayoría de los casos, para tabiques sismorresistentes rectangulares, los requerimientos de corte controlarán el espesor del tabique, y no serán necesarios elementos de borde.

Cuando la longitud de pandeo, que se supone igual a la longitud teórica de la rótula plástica se acerca o supera la altura no soportada del tabique en el primer piso, la limitación dada por la ecuación (3-3, R.P.II.) se vuelve muy severa. En tales casos, que se encuentran cuando la longitud del tabique relativa a la altura del primer piso es grande, se supone que la longitud de pandeo es igual al 80% de la altura libre no soportada del tabique. Esto se tiene en cuenta en la ecuación (3-5, R.P.II.).

**[3.3.4., R.P.II.]** Con la verificación de la ecuación (3-7, R.P.II.) se asegura que la relación entre el espesor del tabique y la altura libre en zonas de formación potencial de rótula plástica, sea al menos 1/20 y 1/16 para ductilidades comprendidas entre 2 y 6 respectivamente.

**[3.3.1., R.P.II.]** Cuando se utilicen dos capas de armaduras ubicadas cerca de las caras del tabique, el espesor (b) de los elementos de borde de la sección del tabique, deberá extenderse al menos la altura total del primer piso y no deberá ser menor que el siguiente valor:

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} $$

donde:

$$ \xi = 0{.}30 - \dfrac{\rho_l f_y}{2{.}50 f'_c} > 0{.}10 $$

donde:

ρ_l: cuantía de la armadura vertical del elemento de borde solamente  
k_{cr} = 1,0

**[3.3.3., R.P.II.]** Cuando b_{cr}, calculado según 3.3.1. (R.P.II.), sea mayor que el espesor del alma b_w, se deberá proveer un elemento de borde con área A_{wb} tal que:

$$ b_{cr}^2 \leq A_{wb} \geq \dfrac{b_{cr} L_w}{10} $$

**[3.3.4., R.P.II.]** La relación entre el espesor del tabique sismorresistente en los bordes extremos y la altura libre del piso, deberá satisfacer la condición siguiente:

$$ \dfrac{b}{L_n} \geq 0{.}04 \left(1 + \dfrac{\mu}{10}\right) \leq \dfrac{b_1}{L_n} $$

$$ b \geq b_w \qquad\qquad b_1 = \dfrac{b_{cr} L_w}{10b} $$

$$ b \geq b_{cr} \qquad\qquad b_1 = \dfrac{b_{cr}^2}{b} $$

$$ b \geq 0{.}04 \left(1 + \dfrac{\mu}{10}\right) L_n \qquad\qquad b_1 \geq 0{.}04 \left(1 + \dfrac{\mu}{10}\right) L_n $$

![](figuras/fig-p047-5.jpg)

*Descripción de la figura:* sección horizontal de un tabique de longitud L_w y espesor de alma b_w con elementos de borde de área A_{wb} en los dos extremos. El de la izquierda, centrado con el alma, tiene espesor b y longitud b_1; el de la derecha, un ala que sobresale del alma, tiene las dos dimensiones rotuladas b.

**Dimensiones mínimas de los elementos de borde en las zonas de
formación potencial de rótulas plásticas**

Para el ejemplo, se han adoptado tres espesores de tabiques que se reducen a medida que ascendemos en el edificio. Es necesario definir si existe la necesidad de cabezales.

Los valores de los espesores adoptados para los diferentes niveles son:  
Del piso 1 al piso 3 = 0,40 m  
Del piso 4 al piso 7 = 0,30 m  
Del piso 8 al piso 10 = 0,20 m

**[3.3.1., R.P.II.]** Por otro lado, a los fines de la determinación del espesor crítico (b_{cr}), es necesario adoptar los siguiente valores de ξ = 0.2 y k_{cr} = 1 (recomendados en la práctica), ya que aún no se cuenta con valores definidos de cuantía para las distintas secciones del tabique.

“El valor del espesor crítico (b_{cr}) deberá verificarse una vez determinada la armadura real a proveer en el tabique.”

La relación de aspecto de los tabiques, en el nivel de base resulta:

Tabiques según X – X:

$$ A_r = \dfrac{32{.}5\ m}{7\ m} = 4{.}64 $$

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} \qquad 0{.}37\ m = \dfrac{1 (4 + 2)(4{.}64 + 2)\, 7}{1700 \sqrt{0{.}2}} $$

Tabiques según Y – Y:

$$ A_r = \dfrac{32{.}5\ m}{8\ m} = 4{.}06 $$

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} \qquad 0{.}38\ m = \dfrac{1 (4 + 2)(4{.}06 + 2)\, 8}{1700 \sqrt{0{.}2}} $$

b_w > b_{cr} → No necesita cabezales.

Se evalúan a continuación, las reducciones de espesores planteadas en altura:

La relación de aspecto de los tabiques, en el Nivel 4 (primera reducción) es:

Tabiques según X – X:

$$ A_r = \dfrac{21{.}6\ m}{7\ m} = 3{.}08 $$

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} \qquad 0{.}28\ m = \dfrac{1 (4 + 2)(3{.}08 + 2)\, 7}{1700 \sqrt{0{.}2}} $$

Tabiques según Y – Y:

$$ A_r = \dfrac{21{.}6\ m}{8\ m} = 2{.}7 $$

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} \qquad 0{.}297\ m = \dfrac{1 (4 + 2)(2{.}7 + 2)\, 8}{1700 \sqrt{0{.}2}} $$

b_w > b_{cr} → No necesita cabezales.

La relación de aspecto de los tabiques, en el Nivel 8 (segunda reducción) es:

Tabiques según X – X:

$$ A_r = \dfrac{9{.}1\ m}{7\ m} = 1{.}3 $$

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} \qquad 0{.}18\ m = \dfrac{1 (4 + 2)(1{.}3 + 2)\, 7}{1700 \sqrt{0{.}2}} $$

Tabiques según Y – Y:

$$ A_r = \dfrac{9{.}1\ m}{8\ m} = 1{.}14 $$

$$ b_{cr} = \dfrac{k_{cr} (\mu + 2)(A_r + 2) L_w}{1700 \sqrt{\xi}} \qquad 0{.}198\ m = \dfrac{1 (4 + 2)(1{.}14 + 2)\, 8}{1700 \sqrt{0{.}2}} $$

b_w > b_{cr} → No necesita cabezales.

Verificación de relación entre el espesor del tabique sismorresistente en los bordes extremos y la altura libre del piso (Planta Baja – Nivel 1):

$$ \dfrac{b}{L_n} \geq 0{.}04 \left(1 + \dfrac{\mu}{10}\right) \leq \dfrac{b_1}{L_n} \qquad \dfrac{400}{4500} = 0{.}089 \geq 0{.}04 \left(1 + \dfrac{4}{10}\right) = 0{.}056 \quad \text{(Verifica)} $$

donde:

b: Espesor de los elementos de borde del tabique, en este caso b = b_w

L_n: Altura libre entre pisos.

b_1: Espesor del elemento de borde, medido según la longitud del tabique (en este caso, no corresponde)

Verificación de relación entre el espesor del tabique sismorresistente en los bordes extremos y la altura libre del piso (Nivel 4):

$$ \dfrac{b}{L_n} \geq 0{.}04 \left(1 + \dfrac{\mu}{10}\right) \leq \dfrac{b_1}{L_n} \qquad \dfrac{300}{3200} = 0{.}094 \geq 0{.}04 \left(1 + \dfrac{4}{10}\right) = 0{.}056 \quad \text{(Verifica)} $$

**[3.3.4., R.P.II.]** Verificación de relación entre el espesor del tabique sismorresistente en los bordes extremos y la altura libre del piso (Nivel 8):

$$ \dfrac{b}{L_n} \geq 0{.}04 \left(1 + \dfrac{\mu}{10}\right) \leq \dfrac{b_1}{L_n} \qquad \dfrac{200}{3100} = 0{.}065 \geq 0{.}04 \left(1 + \dfrac{4}{10}\right) = 0{.}056 \quad \text{(Verifica)} $$
