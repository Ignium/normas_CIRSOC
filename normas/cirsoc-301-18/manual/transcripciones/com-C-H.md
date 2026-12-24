=== p417C1
**Tabla C-C.1.1. Comparación de requerimientos para métodos de análisis con especificaciones de métodos de análisis directo y de longitud efectiva**

| Requerimientos básicos para métodos de análisis de Sección C.1 | Efecto | Especificaciones método de análisis directo (MAD) | Especificaciones método de la longitud efectiva (MLE) |
|---|---|---|---|
| (1) Considerar todas las deformaciones. | | C.2.1(2) considera todas las deformaciones. | Igual a MAD (por referencia a C.2.1.). |
| (2) Considerar los efectos de segundo orden (P-δ y P-Δ) | | C.2.1 (3) considera los efectos de segundo orden (P-δ y P-Δ)** | Igual a MAD (por referencia a C.2.1.) |
| (3) Considerar las imperfecciones geométricas. Esto incluye imperfecciones en la ubicación de los nudos* (las que afectan la respuesta estructural) e imperfecciones en los miembros (las que afectan la respuesta estructural y la resistencia del miembro) | Efecto de las imperfecciones en la posición de los nudos en la respuesta estructural | C.2.2(a) Modelado directo, ó C.2.2(b) Cargas ficticias. | Igual a MAD, solo la segunda opción (por referencia a C.2.2(b)). |
| (3) Ídem | Efecto de las imperfecciones en los miembros en la respuesta estructural | Incluido en la reducción de rigidez especificada en C.2.3. | Ver nota MLE |
| (3) Ídem | Efecto de las imperfecciones en la resistencia de los miembros | Incluido en las expresiones de resistencia de los miembros con kL = L | Ver nota MLE |
| (4) Considerar las reducciones de rigidez debido a inelasticidad. Esto afecta la respuesta estructural y la resistencia del miembro | Efecto de la reducción de rigidez en la respuesta estructural | Incluido en la reducción de rigidez especificada en C.2.3. | Ver nota MLE |
| (4) Ídem | Efecto de la reducción de rigidez en la resistencia del miembro | Incluido en las expresiones de resistencia de los miembros con kL = L | Ver nota MLE |
| (5) Considerar incertidumbres en la resistencia y rigidez. Esto afecta la respuesta estructural y la resistencia | Efectos de las incertidumbres en resistencia/rigidez en la respuesta estructural | Incluido en la reducción de rigidez especificada en C.2.3. | Ver nota MLE |
| (5) Ídem | Efectos de las incertidumbres en resistencia/rigidez en la resistencia del miembro | Incluido en las expresiones de resistencia de los miembros con kL = L | Ver nota MLE |

Nota MLE (celda única del original para las siete últimas filas, salvo la primera de (3)): Todos estos efectos son considerados por el uso de kL para la verificación de la resistencia del miembro. El valor KL es obtenido de un análisis de pandeo por desplazamiento lateral. Notar que las únicas diferencias entre MAD y MLE son:

- MAD usa rigideces reducidas en el análisis; kL = L en la verificación de la resistencia del miembro.
- MLE usa rigidez nominal (sin reducir) en el análisis; kL para pandeo por desplazamiento lateral en la verificación de la resistencia de los miembros de pórticos.

\* En las estructuras típicas de edificios "las imperfecciones en la ubicación de los nudos" se refieren al desplome de las columnas.

\*\* Los efectos de segundo orden deben ser considerados ya sea con un análisis de segundo orden riguroso o por la amplificación de momentos de primer orden (con factores $B_1$ y $B_2$) especificados en el Apéndice 8.

=== p419C1
**Figura C-C.2.1. Efecto P-Δ y P-δ en vigas-columnas.**

{{IMG}}

*Descripción de la figura:* columna deformada con carga axil $P$ y fuerzas horizontales $H$. $\Delta$ es el desplazamiento relativo entre los nudos extremos y $\delta$ la separación entre la barra deformada y la cuerda que une los nudos. P-Δ: efecto de las cargas actuando en la geometría deformada de una viga-columna con los nudos desplazados. P-δ: efecto de las cargas actuando en la geometría deformada entre los nudos de una viga-columna.

=== p421C1
**Figura C-C.2.2. Problema de prueba, Caso 1.** y **Figura C-C.2.3. Problema de prueba, Caso 2.**

{{IMG}}

*Descripción de la figura:* Caso 1: columna W 14x48 biarticulada de 8,53 m, con el eje mayor en flexión, carga axil $P$ y carga distribuida $q = 2{,}92$ kN/m. Caso 2: columna W 14x48 de 8,53 m empotrada en la base y libre arriba, con el eje mayor en flexión, carga axil $P$ y fuerza horizontal $H = 4{,}45$ kN en el extremo.

Caso 1:

| Fuerza axil P (kN) | 0 | 667 | 1334 | 2001 |
|---|---|---|---|---|
| $M_{med}$ (kNm) | 26,6 (26,6) | 30,5 (30,4) | 35,7 (35,4) | 43,0 (42,4) |
| $\Delta_{med}$ (cm) | 0,513 (0,502) | 0,586 (0,571) | 0,684 (0,663) | 0,821 (0,791) |

Caso 2:

| Fuerza axil P (kN) | 0 | 445 | 667 | 890 |
|---|---|---|---|---|
| $M_{med}$ (kNm) | 38,0 (38,0) | 53,2 (53,1) | 68,1 (67,7) | 97,2 (96,2) |
| $\Delta_{med}$ (cm) | 2,31 (2,26) | 3,42 (3,39) | 4,51 (4,46) | 6,66 (6,54) |

El análisis incluye deformaciones axiles, de flexión y de corte. Los valores entre paréntesis excluyen la deformación por corte.

=== p423C1
**Figura C-C.2.4. Ejemplo de potenciales errores asociados con el uso de un elemento único por miembro en un análisis P-Δ.**

{{IMG}}

*Descripción de la figura:* columna empotrada en la base y libre arriba, de 4,57 m. Carga axil $P_u = 1960$ kN y fuerza horizontal $H = H_u + N_i = 6{,}45 + 0{,}002 \times 1960 = 10{,}37$ kN en el extremo. Perfil W10x60 (260x89,3), $F_y = 345$ MPa (50 ksi), eje mayor en flexión, totalmente arriostrado fuera del plano. Se incluyen deformaciones axiles, de flexión y de corte.

=== p428C1
**Figura C-C.2.5. Comparación de la interacción viga-columna en el plano por (a) Método de la Longitud Efectiva; (b) Método de Análisis Directo.**

{{IMG}}

*Descripción de la figura:* dos diagramas de fuerza axil $P$ y momento $M$ con la respuesta real y la de un análisis elástico de segundo orden. En (a) la curva de interacción de cálculo arranca en $P_{dkL}$, calculada con $kL$, y el análisis se hace sin fuerzas ficticias: el momento $M_u$ queda por debajo del real. En (b) arranca en $P_{dL}$, calculada con $L$, y se agregan fuerzas ficticias de $0{,}002\,W_i$ en cada piso: el momento $M_u$ se aproxima al real. En los dos casos la envolvente exterior va de $\phi P_y$ a $\phi M_p$.

=== p432C1
**Figura C-D.3.1. Retardo de corte.**

{{IMG}}

*Descripción de la figura:* ángulo traccionado con una fuerza $F$, unido por tres bulones en el ala 1, con longitud de unión $L$. $F_1$ se transmite directa por el ala 1 y $F_2$ por corte desde el ala 2.

=== p438C81
<< $4{,}71\sqrt{\dfrac{E}{F_y}}$ es el mismo que λ_c = 1,5 y que F_e = 0,444 F_y

=== p440C1
**Tabla C-E.4.1. Expresiones para determinar la resistencia de diseño de las columnas para pandeo torsional o flexotorsional**

{{IMG}}

| Tipos de sección, casos Sección E.4. | Expresiones aplicables en Sección E.4. |
|---|---|
| Doble ángulo en contacto continuo y Te - Caso (a) | E.4.2 |
| Todas las secciones de doble simetría y Z - Caso (b.1) | E.4.4 |
| Todas las secciones de simple simetría excepto doble ángulo en contacto continuo y Te - Caso (b.2) | E.4.5 |
| Secciones asimétricas - Caso (b.3) | E.4.6 |

*Descripción de la figura:* la tabla dibuja un ejemplo de cada sección con sus ejes: doble ángulo y Te; doble Te, cruz y Z; omega, doble Te de alas desiguales, canal y ángulo de alas iguales; ángulo de alas desiguales y doble Te asimétrica.

=== p445C1
**Figura C-E.7.1. Definición de $Q_s$ para elementos esbeltos no rigidizados.**

{{IMG}}

*Descripción de la figura:* $Q_s$ en función de $\dfrac{b}{t}\sqrt{\dfrac{F_y}{E}\,\dfrac{12(1-\mu^2)}{\pi^2 k}}$. Es constante hasta $\lambda_r$, sigue con una curva de transición inelástica y después con la curva de pandeo elástico de placa.

=== p445C81
<< curva muestra la relación entre el factor de reducción, Q_s y el parámetro $\dfrac{b}{t}\sqrt{\dfrac{F_y\,12(1-\mu^2)}{E\,\pi^2 k}}$

=== p445C82
<< el giro del ala se considera por el factor $k_c = 4/\sqrt{h_w/t_w}$ siendo h_w la altura del alma y t_w el >>

=== p446C81
$$ F_{cr} = \frac{\pi^2 E\,k}{12(1-\mu^2)\left(\dfrac{b}{t}\right)^2} $$

=== p446C1
**Figura C-E.7.2. Curva de variación de $Q_s$ para perfil laminado de ala ancha y $F_y = 345$ MPa.**

{{IMG}}

*Descripción de la figura:* $Q_s$ (0 a 1,0) en función de la esbeltez $b_f/2t_f$ (0 a 40). La curva de las expresiones (E.7.4) a (E.7.6) vale 1,0 hasta una esbeltez de alrededor de 12, baja en línea recta hasta cerca de 0,68 para 25 y sigue en curva hasta cerca de 0,22 para 43. La de pandeo elástico de placa pasa cerca, algo por debajo en el último tramo.

=== p447C81
<< compresión aplicada. La relación fue planteada como: $\dfrac{b_e}{b} = \dfrac{C}{1{,}9}\sqrt{\dfrac{F_{cr}}{F_y}}$

=== p447C1
$$ b_e = 1{,}9\,t\sqrt{\frac{E}{f}}\left[1 - 0{,}415\left(\frac{t}{b}\right)\sqrt{\frac{E}{f}}\right] \tag{C-E.7.1} $$

=== p450C1
$$ C_b = 1{,}75 + 1{,}05\left(\frac{M_1}{M_2}\right) + 0{,}3\left(\frac{M_1}{M_2}\right)^2 \tag{C-F.1.1} $$

=== p450C81
$$ C_b = \frac{12{,}5\,M_{max}}{2{,}5\,M_{max} + 3\,M_A + 4\,M_B + 3\,M_C} \ge 1{,}0 \tag{C-F.1.2} $$

=== p451C1
**Figura C-F.1.1. Coeficiente $C_b$ en vigas prismáticas para diagramas de momento lineales.**

{{IMG}}

*Descripción de la figura:* $C_b$ en función de $M_1/M_2$, de +1,0 a −1,0. Línea llena: $C_b = 1{,}75 + 1{,}05\,(M_1/M_2) + 0{,}3\,(M_1/M_2)^2 \le 2{,}3$. Línea de trazos: $C_b = \dfrac{12{,}5\,M_{máx}}{2{,}5\,M_{máx} + 3\,M_A + 4\,M_B + 3\,M_C}$. Las dos dan alrededor de 2,25 para +1,0 y 1,0 para −1,0. La de trazos es algo menor entre 0 y −1,0.

=== p451C81
$$ C_b = \left[\frac{12{,}5\,M_{máx}}{2{,}5\,M_{máx} + 3\,M_A + 4\,M_B + 3\,M_C}\right] R_m \le 3{,}0 \tag{C-F.1.3} $$

=== p451C2
Para flexión con doble curvatura:

$$ R_m = 0{,}5 + 2\left(\frac{I_{ytop}}{I_y}\right)^2 \tag{C-F.1.4} $$

siendo:

=== p452C81
$$ C_b = 3{,}0 - \frac{2}{3}\left(\frac{M_1}{M_o}\right) - \frac{8}{3}\left[\frac{M_{CL}}{(M_o + M_1)*}\right] \tag{C-F.1.5} $$

=== p453C1
**Figura C-F.1.2. Convención de signos de momentos para la expresión (C-F.1.5).**

{{IMG}}

*Descripción de la figura:* tramo de viga de longitud $L_b$ con el ala superior arriostrada en forma continua y carga hacia abajo. En los extremos actúan los momentos $M_0$ y $M_1$. El momento negativo se dibuja hacia arriba del eje y el positivo hacia abajo. $M_{CL}$ es el momento en el centro.

=== p453C2
**Figura C-F.1.3. Diagrama de momentos para el ejemplo de aplicación de la expresión (C-F.1.5).**

{{IMG}}

*Descripción de la figura:* la misma viga, de 610 cm, con diagrama lineal de momentos: −100 en el extremo de $M_0$, +50 en el centro y +200 en el extremo de $M_1$.

=== p453C81
$$ C_b = 3{,}0 - \frac{2}{3}\left(\frac{+200}{-100}\right) - \frac{8}{3}\left(\frac{+50}{-100}\right) = 5{,}67 $$

=== p454C1
**Figura C-F.1.4. Factores $C_b$ para cargas de succión en vigas con ala superior con arriostramiento continuo.**

{{IMG}}

| Caso | $C_b$ |
|---|---|
| A: Los momentos extremos son positivos o nulos | $2{,}0 - \dfrac{(M_0 + 0{,}6\,M_1)}{M_{CL}}$ |
| B: El momento en un extremo es negativo ($M_0$) | $\dfrac{(2\,M_1 - 2\,M_{CL} + 0{,}165\,M_0)}{0{,}5\,M_1 - M_{CL}}$ |
| C: Ambos momentos extremos son negativos | $2{,}0 - \dfrac{(M_0 + M_1)}{M_{CL}}\left[0{,}165 + \dfrac{1}{3}\,\dfrac{M_1}{M_0}\right]$ |

*Descripción de la figura:* viga de longitud $L_b$ con succión sobre el ala superior arriostrada, rotación restringida en los extremos y el diagrama de momentos de cada caso, con $M_0$, $M_1$ y $M_{CL}$.

=== p456C1
**Figura C-F.2-1. Momento nominal en función de la longitud lateralmente no arriostrada y del diagrama de momento.**

{{IMG}}

*Descripción de la figura:* $M_n$ en función de la longitud no arriostrada. Para $C_b = 1{,}0$ (resistencia básica): $M_p$ hasta $L_p$ (F.2.5a), con el límite para diseño plástico $L_{pd}$ (A.1.6 [sic]); recta de pandeo lateral-torsional inelástico (F.2.2) hasta $M_r$ en $L_r$ (F.2.6a); y curva de pandeo elástico (F.2.4a). La línea de trazos es la resistencia básica multiplicada por $C_b$, limitada a $M_p$.

*Nota de transcripción:* en este Reglamento la expresión de $L_{pd}$ para diseño plástico es la (1.6) del Apéndice 1.

=== p457C1
$$ M_{cr} = C_1\,\frac{\pi^2\,E\,I_y}{(k\,L)^2}\left\{\left[\left(\frac{k}{k_w}\right)^2\frac{C_w}{I_y} + \frac{(k\,L)^2\,G\,J}{\pi^2\,E\,I_y} + (C_2\,y_g)^2\right]^{0{,}5} - C_2\,y_g\right\}(10)^{-3} \tag{C-F.2.1} $$

=== p458C1
**Tabla C-F.1.1. Coeficientes $C_1$ y $C_2$. $k = 1$**

| Diagrama de carga (viga simplemente apoyada) | Diagrama de momentos | $C_1$ | $C_2$ |
|---|---|---|---|
| Carga uniformemente distribuida | Parabólico | 1,132 | 0,459 |
| Carga concentrada en el centro | Triangular | 1,365 | 0,553 |
| Dos cargas concentradas en los cuartos de la luz | Trapecial | 1,046 | 0,43 |

=== p458C2
$$ F_{cr} = \frac{C_b\,\pi^2\,E}{\left(\dfrac{L_b}{r_{ts}}\right)^2}\sqrt{1 + 0{,}078\,\frac{c\,J}{S_x\,h_o}\left(\frac{L_b}{r_{ts}}\right)^2} \tag{C-F.2.2} $$

=== p458C81
$c = 1{,}0$ ; $r_{ts} = \dfrac{\sqrt{I_y C_w}}{S_x}$ ; $h_o = d - t_f$ ; $\dfrac{2G}{\pi^2 E} = 0{,}078$.

*Nota de transcripción:* $\sqrt{I_y C_w}/S_x$ tiene unidades de longitud al cuadrado (cm²), así que corresponde a $r_{ts}^2$; el original escribe $r_{ts}$, sin exponente.

=== p459C1
**Figura C-F.3.1. Resistencia nominal a flexión en función de la esbeltez del ala comprimida**

{{IMG}}

*Descripción de la figura:* momento nominal en función de la esbeltez del ala $\lambda_f$. Ala compacta hasta $\lambda_{pf}$, con valor constante; ala no compacta entre $\lambda_{pf}$ y $\lambda_{rf}$, con variación lineal; ala esbelta desde $\lambda_{rf}$, con curva de pandeo elástico. En el eje vertical el original rotula, de arriba hacia abajo, $M_n$, $M_p$ y $M_r$; por la expresión (F.3.1), las dos primeras ordenadas corresponden a $M_p$ y a $0{,}7\,F_y S_x$.

=== p460C1
**Figura C-F.4.1. Distribución de tensiones elásticas y plásticas.**

{{IMG}}

*Descripción de la figura:* sección doble Te de alas desiguales, con áreas $A_c$ (ala comprimida), $A_w$ (alma) y $A_t$ (ala traccionada), $A = A_c + A_t + A_w$, y distancia $y$ del borde comprimido al eje baricéntrico. Distribución elástica de tensiones: $h_c = 2\,(y - t_{fc})$, con $t_{fc} \le y \le (d - t_{fc})$. Distribución plástica, con el eje neutro plástico: $h_p = (A - 2A_c)/t_w$, con $2A_c \le A \le (A_w + 2A_c)$.

*Nota de transcripción:* el original rotula las dos distribuciones como «elástica»; la segunda, con tensión uniforme $F_y$, es la plástica.

=== p461C1
$$ \lambda = \frac{h_c}{t_w} \;;\quad S_{xc} = \frac{I_x}{y} \;;\quad S_{xt} = \frac{I_x}{d - y} \;;\quad M_{yc} = F_y\,S_{xc}\,(10)^{-3} \;;\quad M_{yt} = F_y\,S_{xt}\,(10)^{-3} \tag{C-F.4.1} $$

=== p461C2
$$ \lambda_{pw} = \frac{\dfrac{h_p}{h_c}\sqrt{\dfrac{E}{F_y}}}{\left[\dfrac{0{,}54\,M_p}{M_y} - 0{,}09\right]^2} \le 5{,}70\sqrt{\frac{E}{F_y}} \tag{C-F.4.2a} $$

$$ \lambda_{rw} = 5{,}70\sqrt{\frac{E}{F_y}} \tag{C-F.4.2b} $$

*Nota de transcripción:* en (C-F.4.2a) la relación es $h_p/h_c$; en el caso 17 de la Tabla B.4.1b del Reglamento es $h_c/h_p$.

=== p461C3
$$ M_n = C_b\,\frac{\pi^2\,E\,I_y\,(10)^{-3}}{L_b^2}\left\{\frac{\beta_x}{2} + \sqrt{\left(\frac{\beta_x}{2}\right)^2 + \frac{C_w}{I_y}\left[1 + 0{,}039\,\frac{J}{C_w}\,L_b^2\right]}\right\} \tag{C-F.4.3} $$

=== p462C1
$$ L_r = \frac{1{,}38\,E\sqrt{I_y\,J}}{S_{xc}\,F_L}\sqrt{\frac{2{,}6\,\beta_x\,F_L\,S_{xc}}{E\,J} + 1 + \sqrt{\left[\frac{2{,}6\,\beta_x\,F_L\,S_{xc}}{E\,J}\right]^2 + \frac{27\,C_w}{I_y}\left(\frac{F_L\,S_{xc}}{E\,J}\right)^2}} \tag{C-F.4.4} $$

=== p462C81
El coeficiente de monosimetría es $\beta_x = 0{,}9\,h\,\alpha\left(\dfrac{I_{yc}}{I_{yt}} - 1\right)$

=== p462C82
El módulo de alabeo es $C_w = h^2 I_{yc}\,\alpha$ siendo $\alpha = \dfrac{1}{\dfrac{I_{yc}}{I_{yt}} + 1}$

=== p462C83
La viga será de alma esbelta si se verifica que: $\lambda_w = h_c/t_w > \lambda_r = 5{,}70\sqrt{E/F_y}$

=== p465C1
$$ F_{cr} = \frac{\pi^2 E\,k}{12(1-\mu^2)(b/t)^2} \tag{C-F.9.1} $$

=== p465C2
**Figura C-F.9.1. Coeficientes de abolladura para compresión uniforme y compresión linealmente variable.**

{{IMG}}

*Descripción de la figura:* placa de altura $b$ y espesor $t$ con un borde fijo y el opuesto libre. Con compresión uniforme $F_{cr}$, $k = 1{,}33$. Con compresión que crece linealmente desde el borde fijo hasta $F_{cr}$ en el borde libre, $k = 1{,}61$.

=== p466C1
$$ \bar{\lambda} = \frac{b}{t}\sqrt{\frac{F_y}{E}}\sqrt{\frac{12(1-\mu^2)}{\pi^2 k}} \tag{C-F.9.2} $$

=== p466C2
**Figura C-F.9.2. Esquema general de las tensiones críticas de pandeo en placas.**

{{IMG}}

*Descripción de la figura:* $F_{cr}/F_y$ en función de $\dfrac{b}{t}\sqrt{\dfrac{F_y}{E}}\sqrt{\dfrac{12(1-\mu^2)}{\pi^2}}\,\dfrac{1}{\sqrt{k}}$. Tramo de fluencia hasta (0,7 ; 1,0) o hasta (1,0 ; 1,0), rectas de trazos hasta (1,24 ; 0,65) y curva de pandeo elástico, que llega a alrededor de 0,25 para 2,0.

=== p467C1
**Figura C-F.9.3. Pandeo local del alma de una sección te comprimida por flexión.**

{{IMG}}

*Descripción de la figura:* $F_{cr}/F_y$ en función de $\dfrac{d}{t_w}\sqrt{\dfrac{F_y}{E}}$. Vale 1,0 hasta 0,84. Entre 0,84 y 1,03, $F_{cr} = F_y\left[2{,}545 - 1{,}839\,\dfrac{d}{t_w}\sqrt{\dfrac{F_y}{E}}\right]$. Desde 1,03, $F_{cr} = 0{,}69\,F_y \Big/ \left[\dfrac{d}{t_w}\sqrt{\dfrac{F_y}{E}}\right]^2$.

=== p467C81
$$ \bar{\lambda} = 0{,}7 = \frac{b}{t}\sqrt{\frac{F_y}{E}}\sqrt{\frac{12(1-\mu^2)}{\pi^2 k}} \rightarrow \frac{b}{t} = \frac{d}{t_w} = 0{,}84\sqrt{\frac{E}{F_y}} $$

=== p467C82
$$ F_{cr} = \frac{0{,}69\,E}{\left(\dfrac{d}{t_w}\right)^2} = \frac{0{,}69 \times 200000}{\left(\dfrac{d}{t_w}\right)^2} = \frac{138\,000}{\left(\dfrac{d}{t_w}\right)^2} $$

=== p469C1
**Figura C-F.10.1. Límites para pandeo lateral-torsional de una viga de ángulo simple.**

{{IMG}}

*Descripción de la figura:* $M_n/M_y$ en función de $M_y/M_{ob}$. Plastificación total: 1,50 hasta $M_y/M_{ob} = 0{,}13$. Zona inelástica, expresión (F.10.3): pasa por 1,0 para 0,67 y llega a 0,75 para 1,0. Zona elástica, expresión (F.10.2), desde 1,0.

=== p470C1
**Figura C-F.10.2. Flexión alrededor de un eje geométrico de ángulo de alas iguales lateralmente no arriostrado.**

{{IMG}}

*Descripción de la figura:* ángulo de alas iguales con carga de flexión paralela a un ala. El eje neutro queda inclinado respecto del eje geométrico $x$. La sección se desplaza en vertical $\delta_v = 1{,}56\,\delta$ y en horizontal $\delta_h = 0{,}94\,\delta$, siendo $\delta$ la deformación calculada utilizando el momento de inercia respecto al eje geométrico.

=== p471C1
$$ M_{cr} = \frac{2{,}33 \cdot E \cdot b^4 \cdot t}{(1 + 3\cos^2\theta)(k \cdot L)^2}\left[\sqrt{\operatorname{sen}^2\theta + \frac{0{,}156\,(1 + 3\cos^2\theta)(k \cdot L)^2\,t^2}{b^4}} + \operatorname{sen}\theta\right] \tag{C-F.5.1} $$

*Nota de transcripción:* el número (C-F.5.1) es el del original; el texto del Comentario la cita también como (C-F.10.1).

=== p471C2
**Figura C-F.10.3. Angulo de alas iguales en caso general de flexión.**

{{IMG}}

*Descripción de la figura:* ángulo de alas iguales $b$ y espesor $t$, con el centro de corte, el centro de gravedad y los ejes principales mayor ($W$) y menor ($Z$). El momento $M_{cr}$ forma con el eje $W$ el ángulo $+\theta$.

=== p473C1
**Figura C-F.10.4. Ángulos de alas desiguales en flexión.**

{{IMG}}

*Descripción de la figura:* ángulo de alas desiguales con sus ejes principales $W$ y $Z$, el centro de corte y el momento $M_{ob}$ alrededor de $W$. En (a), con el centro de corte en la zona comprimida, corresponde $+\beta_w$; en (b), con el momento en sentido contrario, $-\beta_w$. Caso especial: para alas iguales, $\beta_w = 0$.

**Tabla C-F.5.1. Valores de $\beta_w$ para ángulos**

| Tamaño del Ángulo (cm) | $\beta_w$ (cm)* |
|---|---|
| 22,86 x 10,16 | 16,61 |
| 20,32 x 15,24 | 8,41 |
| 20,32 x 10,16 | 13,92 |
| 17,78 x 10,16 | 11,10 |
| 15,24 x 10,16 | 7,98 |
| 15,24 x 8,89 | 9,37 |
| 12,7 x 8,89 | 6,10 |
| 12,7 x 7,62 | 7,59 |
| 10,16 x 8,89 | 2,21 |
| 10,16 x 7,62 | 4,19 |
| 8,89 x 7,62 | 2,21 |
| 8,89 x 6,35 | 4,11 |
| 7,62 x 6,35 | 2,18 |
| 7,62 x 5,08 | 3,96 |
| 6,35 x 5,08 | 2,16 |
| Alas iguales | 0,00 |

\* $\beta_w$ tiene un valor negativo o positivo dependiendo de la dirección de la flexión (ver la Figura C-F.10.4.)

=== p478C1
**Figura C-G.2.1. (Variación de $C_v$ en función de la relación de esbeltez del alma para E = 200 000 MPa).**

{{IMG}}

*Descripción de la figura:* $C_v = \tau_{cr}/\tau_y$ en función de $h/t_w$. Zona plástica, $C_v = 1$ hasta $\lambda_p = 492\sqrt{k_v/F_{yw}}$; con el otro valor rotulado, $1100\,[1/F_{yw}]^{1/2}$. Zona inelástica hasta $\lambda_r = 613\sqrt{k_v/F_{yw}}$ o $1371\,[1/F_{yw}]^{1/2}$, donde $C_v = 0{,}8$: $C_v = \dfrac{495}{(h/t_w)}\sqrt{\dfrac{k_v}{F_{yw}}}$ [sic]. Zona elástica hasta $h/t_w = 260$, con $\tau_{cre} = 13{,}4$ MPa: $C_v = \dfrac{30200}{(h/t_w)^2}\,k_v$ [sic].

*Nota de transcripción:* los coeficientes 495 y 30200 no coinciden con los de las expresiones (G.2.4)* y (G.2.5)* del Anexo 1: $C_v = \dfrac{492\sqrt{k_v/F_{yw}}}{(h/t_w)}$ y $C_v = \dfrac{302\,000\,k_v}{(h/t_w)^2\,F_{yw}}$. Los dos valores de $\lambda_p$ están rotulados «con rigidiz.»; el segundo es el que resulta de $k_v = 5$, sin rigidizadores. Usar las expresiones del Capítulo G.

=== p478C81
Para almas con $(h/t_w) \le 1{,}10\sqrt{E\,k_v/F_{yw}}$ la resistencia nominal al corte, V_n, se basa en la >>

=== p479C81
Cuando $(h/t_w) > 1{,}10\sqrt{E\,k_v/F_{yw}}$, la resistencia al corte del alma estará determinada por el >>

=== p479C82
$(h/t_w) = (1{,}10/0{,}8)\sqrt{E\,k_v/F_{yw}}$ o sea $(h/t_w) = 1{,}37\sqrt{E\,k_v/F_{yw}}$

=== p479C1
$$ \tau_{cre} = \frac{\pi^2 \cdot E \cdot k_v}{12(1-\mu^2)(h/t_w)^2} \tag{C-G.2.1} $$

=== p479C2
$$ \tau_{cr} = \sqrt{\tau_p \cdot \tau_{cre}} \tag{C-G.2.2} $$

=== p479C3
$$ k_v = \begin{cases} 4{,}00 + \dfrac{5{,}34}{(a/h)^2} & \text{para } (a/h) \le 1 \\[2ex] 5{,}34 + \dfrac{4{,}00}{(a/h)^2} & \text{para } (a/h) > 1 \end{cases} \tag{C-G.2.3} $$

=== p480C1
$$ k_v = 5 + \frac{5}{(a/h)^2} \tag{C-G.2.4} $$

=== p482C81
$$ f_v = 1{,}5\,\frac{V_b}{b \cdot t} \cdot (10) \tag{C-G.4.1} $$

=== p482C82
$$ f_v = \frac{V_b \cdot Q}{I \cdot t} \cdot (10) $$

=== p483C1
**Figura C-G.4.1. Tensiones tangenciales debidas a torsión.**

{{IMG}}

*Descripción de la figura:* tensiones tangenciales en un perfil ángulo con carga $P$ de excentricidad $e$, $M_T = P \cdot e$: (a) torsión pura, (b) alabeo en el plano, (c) alabeo transversal en dirección del espesor.

=== p483C81
$$ f_v = \frac{V_b}{b \cdot t} \cdot (10) $$

=== p483C2
$$ f_v = \frac{M_t \cdot t}{J} \cdot (10^3) = 3\,\frac{M_t}{A \cdot t} \cdot (10^3) \tag{C-G.4.2} $$

=== p485C81
$$ 1{,}1\sqrt{\frac{k_v E}{F_y}} = 1{,}1\sqrt{\frac{1{,}2 \times 200000}{355}} = 28{,}6 $$

=== p488C1
**Figura C-H.1.1. Expresiones de interacción para vigas-columnas.**

{{IMG}}

*Descripción de la figura:* diagrama bilineal de $P$ y $M$. Para fuerza axil mayor o igual que $0{,}2\,\phi P_n$: $\dfrac{P_u}{\phi P_n} + \dfrac{8}{9} \cdot \dfrac{M_u}{\phi M_n} = 1$. Para fuerza axil menor: $\dfrac{1}{2}\left[\dfrac{P_u}{\phi P_n}\right] + \dfrac{M_u}{\phi M_n} = 1$. El quiebre está en $0{,}2\,\phi P_n$ y $0{,}9\,\phi_b M_n$ (el original rotula $0{,}9\,\phi_B M_u$ [sic]).

=== p489C1
$$ \left(\frac{M_u}{C_b\,\phi_b\,M_{nx(C_b=1)}}\right)^2 \le \left(1 - \frac{P_u}{\phi_c P_{ny}}\right)\left(1 - \frac{P_u}{\phi_c P_{ez}}\right) \tag{C-H.1.1} $$

=== p490C1
**Figura C-H.1.2. Comparación entre expresiones de interacción bilineal (expresión (H.1-1) con pandeo fuera del plano), parabólico (expresión (H.1-2) con pandeo fuera del plano) y de interacción bilineal (expresión H.1-1) con pandeo en el plano –caso de un perfil W27x84, $F_y$ = 345 MPa, $L_b$ = 3,05 m, $C_b$ = 1,67).**

{{IMG}}

*Descripción de la figura:* curvas de $P_u/P_y$ en función de $M_u/M_p$. Expresión H.1.1 en el plano: de 0,9 en el eje vertical a 0,9 en el horizontal, con quiebre cerca de (0,84 ; 0,2). Expresión H.1.1 fuera del plano: de 0,7 a 0,9, con quiebre cerca de (0,78 ; 0,18). Expresión H.1.2 fuera del plano: de 0,7 a alrededor de 0,38 para $M_u/M_p = 1{,}0$. Valores leídos del gráfico, aproximados.

=== p490C81
<< modificó la curva con el término $\sqrt{1 + \dfrac{P_d}{P_{ey}}}$ (permitido en la Especificación AISC 2010; no >>

=== p491C1
**Figura C-H.1.3. Viga columna sometida a fuerza axil de compresión y tracción (valor negativo) (Perfil W16x26 (AISC); $F_y$ = 345 MPa ; L = 3,05 m ; $C_b$ = 1,0).**

{{IMG}}

*Descripción de la figura:* diagrama de $\phi P_n$ (compresión positiva, tracción negativa) y $\phi M_n$. Línea llena: resistencia en el plano, expresión (H.1.1), entre $\phi P_{nx}$, $\phi M_p$ y $\phi P_y$ en tracción. Línea de trazos largos: resistencia fuera del plano, expresión (H.1.1), desde $\phi P_{ny}$. Línea de trazos cortos: resistencia fuera del plano, expresiones (H.1.2) y (C-H.1.1): pasa por $\phi M_n$, crece con tracción moderada y termina sobre la línea llena.

=== p491C81
La expresión lineal $\left[\dfrac{f_{ua}}{F_{da}} + \dfrac{f_{ubw}}{F_{dw}} + \dfrac{f_{ubz}}{F_{dz}}\right] \le 1$ provee una forma simple y conservadora para >>

=== p492C81
$$ \left[\frac{f_{ua}}{F_{da}} + \frac{f_{ux}}{F_{dx}}\right] \le 1{,}0 $$

=== p493C1
$$ C = \frac{\pi\,(D^4 - D_i^4)}{32\,(D/2)} \cong 0{,}20\,\frac{[D^4 - (D - 2t)^4]}{D} \cong \frac{\pi\,t\,(D - t)^2}{2} \tag{C-H.3.1} $$

=== p494C81
$$ F_{cr} = \frac{K_t\,E}{(D/t)^{1{,}5}} \tag{C-H.3.2} $$

=== p494C1
$$ F_{cr} = \frac{1{,}23\,E}{(L/D)^{0{,}5}\,(D/t)^{1{,}25}} \tag{C-H.3.3} $$

=== p494C2
**Figura C-H.3.1. Tensión crítica de torsión, $F_{cr}$, para tubos circulares.**

{{IMG}}

*Descripción de la figura:* $F_{cr}$ en ksi en función de $D/t$ (50 a 300), con curvas para $L/D$ = 10, 20, 40 y tubo largo (de trazos) y los límites de fluencia por corte $0{,}6\,F_y$ para $F_y$ = 50 ksi (30 ksi) y 36 ksi (22 ksi). Para $D/t$ = 300, $F_{cr}$ es alrededor de 8,7; 6,2; 4,3 y 3 ksi. Valores leídos del gráfico, aproximados.

=== p495C1
$$ \left(\frac{f}{F_{cr}}\right)^2 + \left(\frac{f_v}{F_{crv}}\right)^2 \le 1 \tag{C-H.3.4} $$

=== p495C2
$$ \left(\frac{f}{F_{cr}}\right) + \left(\frac{f_v}{F_{crv}}\right)^2 \le 1 \tag{C-H.3.5} $$

=== p495C81
$$ \left(\frac{P_u}{P_d} + \frac{M_{ux}}{M_{dx}}\right) + \left(\frac{V_u}{V_d} + \frac{T_u}{T_d}\right)^2 \le 1{,}0 \tag{C-H.3.6} $$

=== p496C1
**Figura C-H.3.2. Interacción de tensiones normales y tangenciales.**

{{IMG}}

*Descripción de la figura:* curvas de $f_v/F_{vcr}$ en función de $f/F_{cr}$, entre 1,0 y 1,0: la exterior es $\left[\dfrac{f}{F_{cr}}\right]^2 + \left[\dfrac{f_v}{F_{vcr}}\right]^2 \le 1$ y la interior $\left[\dfrac{f}{F_{cr}}\right] + \left[\dfrac{f_v}{F_{vcr}}\right]^2 \le 1$.
