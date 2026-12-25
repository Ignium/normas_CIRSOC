# Apéndice 1. Proyecto por análisis inelástico

*Reglamento CIRSOC 301-2018 (julio 2018). Texto del Reglamento (vinculante) seguido, en bloques citados, del Comentario (no vinculante). Páginas del PDF original: 261–267; del PDF de Comentarios: 241–248.*

Este Apéndice contiene las especificaciones para el Proyecto de Estructuras por análisis global inelástico. En él se permite la consideración de redistribuciones de fuerzas y momentos flectores en miembros y uniones como resultado de fluencias localizadas.

Su contenido se organiza de la siguiente forma:

- 1.1. Especificaciones generales

- 1.2. Requerimientos de ductilidad

- 1.3. Requerimientos para el análisis estructural.

> **Comentario general del Apéndice 1.**
>
> El Apéndice 1 contiene especificaciones para realizar un análisis estructural inelástico y para el dimensionado de los elementos de sistemas estructurales de acero en los que se incluyen vigas continuas, pórticos a nudos desplazables (no arriostrados), pórticos arriostrados, y sistemas combinados.
>
> El Apéndice 1 contiene otras especificaciones además de las incluidas en el Reglamento CIRSOC 301-2005 para el análisis plástico, con el fin de permitir el uso de un rango más amplio de métodos de análisis inelástico, los que van desde el enfoque tradicional del proyecto por análisis plástico al más avanzado método de análisis no lineal mediante elementos finitos. Las especificaciones para la redistribución de momentos flectores en vigas continuas, permitida cuando se realiza solo un análisis elástico, se presentan en la Sección B.3.5 del Capítulo B.
>
> Las especificaciones de este Apéndice permiten el uso de métodos de análisis más sofisticados que los permitidos en el Capítulo C. También permiten el uso de análisis computacional (por ejemplo, elementos finitos) en reemplazo de las expresiones del Reglamento usadas para evaluar los estados límite últimos y contenidas en los Capítulos D al J. La aplicación de las especificaciones de este Apéndice requiere un completo conocimiento y compresión de las mismas, así como de las expresiones que ellas reemplazan. Es responsabilidad del Proyectista Estructural que utilice estas especificaciones, el verificar que el programa utilizado para dicho propósito, sea totalmente completo y seguro.

## 1.1. Especificaciones generales

• Las resistencias de diseño de la estructura, sus miembros componentes y sus uniones serán mayores o iguales que las resistencias requeridas determinadas por análisis estructural inelástico para la combinación crítica de las acciones mayoradas especificada en la Sección B.2.2..

Para el Proyecto de Estructuras sometidas a acciones sísmicas se deberán aplicar además las especificaciones del Reglamento INPRES-CIRSOC 103 - Parte I y del Reglamento INPRES-CIRSOC 103- Parte IV - Construcciones de Acero.

• El análisis global inelástico deberá tener en cuenta:

(1) Las deformaciones por flexión, por corte, y por fuerza axil de los miembros de la estructura, y toda otra deformación de otro componente o unión que pueda contribuir al desplazamiento de la estructura. (2) Los efectos de Segundo Orden (P-Δ y P-δ). (3) Las imperfecciones geométricas iniciales. (4) Las reducciones de rigidez por inelasticidad, incluyendo el efecto de las tensiones residuales y la fluencia parcial de las secciones transversales. (5) Incertidumbres en la resistencia y rigidez de la estructura, sus miembros y sus uniones.

• Los estados límite últimos (de resistencia) detectados por un análisis global inelástico que satisfaga todos los requisitos indicados más arriba, no están sometidos a las especificaciones del Reglamento cuando el análisis proporcione un nivel de confiabilidad similar o más elevado. Los estados límite últimos no detectados por el análisis inelástico serán evaluados con las especificaciones correspondientes de los Capítulos D, E, F, G, H y J.

• Las uniones deberán satisfacer las especificaciones de la Sección B.3.4..

• Los miembros y uniones sometidos a deformaciones inelásticas deben tener una ductilidad adecuada, que sea consistente con el comportamiento supuesto del sistema estructural. No se permite ninguna redistribución de fuerzas resultante de la rotura de un miembro o unión.

• Para dimensionar los miembros y uniones de una estructura se permite el uso de cualquier método que utilice un análisis global inelástico que satisfaga las especificaciones generales contenidas en esta Sección. Cualquier método de proyecto basado en un análisis inelástico que satisfaga los requerimientos de resistencia arriba enunciados, las especificaciones sobre ductilidad contenidas en la Sección 1.2., y las especificaciones sobre el análisis dadas en la Sección 1.3., satisface las especificaciones generales contenidas en esta Sección.

• Se deberá proveer un arriostramiento lateral en toda ubicación de una rótula plástica que ocurra bajo cualquier combinación de carga. La distancia máxima entre el arriostramiento y la ubicación teórica de la rótula, medida a lo largo del eje, será menor o igual a la mitad de la altura del miembro.

• No se deberá usar el análisis inelástico en estructuras sometidas a efectos de cargas cíclicas (fatiga).

> **Comentario C 1.1.** Especificaciones generales. Las exigencias planteadas para los métodos de análisis inelástico son equivalentes a las exigencias generales incluidas en el Capítulo C y se discuten con mayor detalle en la Sección C-C.1 de los Comentarios al Capítulo C.
>
> Varios niveles de métodos de análisis inelástico están actualmente disponibles para el Proyectista Estructural (Ziemian, 2010; Chen y Toma, 1994). Su propósito es considerar las potenciales redistribuciones de las fuerzas y momentos en los miembros y uniones resultantes de la fluencia localizada al acercarse el sistema estructural a su estado límite de resistencia. En los niveles más elevados, los métodos tienen la posibilidad de modelar formas complejas de comportamiento no lineal y de detectar inestabilidades en los miembros y/o en los pórticos, antes de la formación del mecanismo plástico. Muchas de las expresiones incorporadas en el Reglamento y utilizadas para el proyecto y dimensionado de miembros solicitados a compresión, flexión o sus efectos combinados, fueron desarrolladas empleando refinados métodos de análisis inelástico conjuntamente con resultados experimentales y criterios de ingeniería (Yura y otros, 1978; Kanchanalai y Lu, 1979; Bjorhovde, 1988; Ziemian, 2010).
>
> Además las investigaciones realizadas en los últimos veinte años han producido significativos avances en los procedimientos para la aplicación directa en el Proyecto, de métodos de análisis inelástico de segundo orden (Ziemian y otros, 1992; White y Chen, 1993; Liew y otros, 1993; Ziemian y Miller, 1997; Chen y Kim, 1997). Por ello, ha habido un continuado incremento de la inclusión de disposiciones para el análisis inelástico en los programas comerciales de proyecto de estructuras de acero, pero es de hacer notar que los niveles de los mismos varían ampliamente. El uso de cualquier programa de análisis exige de una acabada comprensión por parte del usuario de los aspectos del comportamiento estructural que simula, de la calidad del método y si las disposiciones del programa sobre ductilidad y análisis son equivalentes a las especificadas en las Secciones 1.2. y 1.3. Existen numerosos estudios disponibles para verificar la confiabilidad de los programas de métodos de análisis inelástico (Kanchanlai, 1997; El-Zanaty y otros, 1980; White y Chen, 1993; Surovek-Maleck y White, 2003; Marínez- García y Ziemian, 2006; Ziemian, 2010).
>
> Con los antecedentes citados, el objetivo de este Apéndice es permitir ciertos niveles de análisis inelástico que puedan ser empleados en reemplazo de las expresiones de Proyecto contenidas en este Reglamento como una base para la aceptación de la seguridad requerida de resistencia de un miembro o sistema estructural. En todos los casos debe ser considerado el comportamiento para todos los estados límites de resistencia tratados por las especificaciones del Reglamento. Por ejemplo, la Sección E.3. proporciona expresiones que definen la resistencia nominal a compresión para pandeo flexional de miembros sin elementos esbeltos. Las resistencias determinadas por esas expresiones consideran numerosos factores: deformación inicial del miembro comprimido, tensiones residuales debidas al proceso de fabricación, y reducción de la rigidez flexional debida a los efectos de segundo orden y a la fluencia parcial de la sección transversal. Si todos estos factores son incorporados directamente en el análisis inelástico, y se puede asegurar un nivel de confiabilidad igual o superior, entonces las expresiones específicas de resistencia de la Sección E.3. no necesitan ser evaluadas. En otras palabras, el método de análisis inelástico indicará el estado límite de pandeo flexional y en consecuencia podrá ser evaluado el proyecto del miembro o sistema. Por otra parte, suponiendo que el mismo método de análisis inelástico no sea capaz de modelar el pandeo flexo-torsional, entonces se deberá evaluar el miembro con las especificaciones de la Sección E.4. Otros ejemplos de estados límite no detectados por el método de análisis inelástico pueden ser, entre otros, la resistencia a pandeo lateral-torsional de miembros flexados, la resistencia de uniones, la resistencia a pandeo por corte o a fluencia por corte.
>
> En la Sección 1.1. del Apéndice 1 del Reglamento (Especificaciones generales), en los factores a tener en cuenta por el análisis inelástico se señala en el punto (5) del segundo párrafo: “incertidumbres en la resistencia y rigidez de la estructura, sus miembros y sus uniones”. Las exigencias de confiabilidad en los miembros y uniones son satisfechas por los factores de carga y de resistencia utilizados en el Reglamento, los que han sido determinados probabilísticamente.
>
> La confiabilidad de las consideraciones sobre la estructura en conjunto son, actualmente (2010), un ejercicio definido para cada proyecto y aún no se han desarrollado métodos integrales para determinar la confiabilidad global de estructuras de edificios de acero. Una introducción al tema se puede encontrar en distintos textos como, por ejemplo, Ang y Tang (1984), Thoft-Christensen y Murotsu (1986) y Nowak y Collins (2000), como también en numerosas publicaciones, por ejemplo Buonopane y Schafer (2006).
>
> El análisis inelástico debe ser realizado para los niveles de carga últimos con las combinaciones de acciones mayoradas especificadas en la Sección B.2.2.
>
> Según la Sección B.3.7., la verificación para condiciones de servicio deberá ser realizada con las especificaciones del Capítulo L. Para satisfacer dichas especificaciones conjuntamente con un proyecto basado en un análisis inelástico se deberá considerar el grado de fluencia permitido en el acero para las cargas de servicio.
>
> De particular consideración serán:
>
> (a) las deformaciones permanentes que puedan ocurrir debido a la fluencia del acero;
>
> (b) la disminución de rigidez debida a la fluencia y si esta es modelada por el método de análisis inelástico empleado.
>
> Para el Proyecto por análisis inelástico de estructuras sometidas a acciones sísmicas se deberán aplicar las especificaciones del Reglamento INPRES-CIRSOC 103 Partes I y IV y sólo serán aplicables las especificaciones generales de la Sección 1.1 del Apéndice 1 del Reglamento.
>
> Las uniones adyacentes a rótulas plásticas deberán ser proyectadas con la suficiente resistencia y ductilidad para soportar las fuerzas, momentos y deformaciones requeridas resultantes del análisis. Para cumplir dicha exigencia será necesario que las especificaciones aplicables de la Sección B.3.4. y del Capítulo J sean cumplidas estrictamente. Esas especificaciones para el proyecto de uniones han sido desarrolladas a partir de la teoría plástica y verificadas por numerosos ensayos (ASCE, 1971; y otros libros y publicaciones).
>
> Por ello las uniones que satisfagan dichas especificaciones estarán calificadas para ser usadas en estructuras proyectadas por análisis global inelástico.
>
> Se podrá utilizar cualquier método basado en un análisis inelástico y que satisfaga las especificaciones generales de este Capítulo. Ello incluye el análisis por elementos finitos no lineales (Crisfield,1991; Bathe,1995) basado en elementos continuos, usado para proyectar un único elemento estructural tal como una unión, o el uso del análisis inelástico de segundo orden para pórticos (McGuire y otros, 2000; Clarke y otros, 1992) para el Proyecto de sistemas estructurales formados por vigas, columnas y uniones.
>
> Las Secciones 1.2. y 1.3. del Apéndice 1 del Reglamento, definen en conjunto, especificaciones que se pueden utilizar para satisfacer las exigencias de ductilidad y para el análisis contenidas en la Sección 1.1. de este apéndice.
>
> Esas especificaciones proporcionan las bases para el método de análisis inelástico de segundo orden para pórticos. Sin embargo, ellas no impiden otros enfoques que cumplan con los requerimientos de la Sección 1.1. del Apéndice 1 del Reglamento.
>
> Se ha agregado a lo requerido en la especificación base AISC – 2010, algunas especificaciones contenidas en el Reglamento CIRSOC 301-2005 referidas a la necesidad de arriostramientos y a la prohibición de usar el Análisis Inelástico en estructuras sometidas a cargas cíclicas.

## 1.2. Requerimientos de ductilidad

Los miembros y uniones con elementos sometidos a la tensión de fluencia deberán ser dimensionados de manera que toda deformación inelástica requerida en ellos sea menor o igual a su capacidad de deformación inelástica. En vez de asegurar explícitamente el cumplimiento de lo anterior, podrá considerarse que los miembros de acero donde se ubiquen rótulas plásticas deberán satisfacer las siguientes especificaciones:

> **Comentario C 1.2.** Requerimientos de ductilidad. Dado que un análisis inelástico determinará la redistribución de fuerzas internas a partir de la fluencia de los componentes estructurales, tales como miembros y uniones, es imprescindible que esos componentes tengan una adecuada ductilidad y puedan mantener su resistencia de diseño mientras se acomodan a las demandas de deformación plástica.
>
> Los factores que afectan la capacidad de deformación plástica de los componentes estructurales incluyen las propiedades del material, la esbeltez de los elementos de las secciones transversales de los miembros y la longitud lateralmente no arriostrada de los miembros.
>
> Existen dos métodos generales para asegurar una adecuada ductilidad:
>
> (1) limitar los factores anteriormente nombrados. (2) realizar una comparación directa de las reales demandas de deformación inelástica con los valores predefinidos de la capacidad de deformación inelástica de los elementos.
>
> El primer método es proporcionado por lo especificado en la Sección 1.2. Esencialmente separa exigencias de esbeltez para el pandeo local, de exigencias de longitud lateralmente arriostrada para el pandeo lateral-torsional. Son similares a las exigencias contenidas en el Reglamento CIRSOC 301-2005 para poder realizar el análisis global plástico.
>
> Ejemplos del segundo método se pueden encontrar en Galambos (1968b), Kato (1990), Gioncu y Petcu (1997), FEMA-350 (FEMA, 2000), ASCE 41-06 (ASCE, 2006) y Ziemian (2010).

### 1.2.1. Material

El acero de miembros de la estructura donde se ubiquen rótulas plásticas deberá cumplir:

F_y ≤ 450 MPa F_u / F_y ≥ 1,25 ε_u / ε_y ≥ 20

siendo:

F_u la tensión de rotura especificada del acero, en MPa.

F_y la tensión de fluencia mínima especificada del acero, en MPa.

ε_u la deformación específica correspondiente a F_u (%).

ε_y la deformación específica correspondiente a F_y (%).

> **Comentario C 1.2.1.** Material. La extensa investigación sobre el comportamiento plástico e inelástico de vigas continuas, pórticos a nudos desplazables y uniones ha demostrado ampliamente la idoneidad del acero con niveles de tensión de fluencia menores o iguales que los 450 MPa y con una prolongada zona de fluencia (ASCE, 1971).

### 1.2.2. Sección transversal del miembro. Relación ancho-espesor de elementos comprimidos

La sección transversal de aquellos miembros donde se ubiquen rótulas plásticas deberá verificar lo siguiente:

(1) ser de doble simetría (2) la relación ancho-espesor de sus elementos comprimidos deberá ser menor o igual que λ_{pp}. Ello supone una capacidad de rotación inelástica de 7 veces la rotación elástica.

La relación ancho-espesor λ_{pp} será:

(a) Alas comprimidas de perfiles doble Te laminados y armados, y alas salientes de secciones armadas de doble simetría

$$ \lambda = b/t \le \lambda_{pp} \qquad \lambda_{pp} = 0{,}30\sqrt{\frac{E}{F_y}} \tag{1.1} $$

siendo:

b y t el ancho y el espesor del ala según los Casos 11 y 12, Tabla B.4.1b, en cm.

(b) Almas de secciones doble Te laminadas y armadas, de cajón armadas de doble simetría y de tubos RHS sin costura sometidas a flexión y compresión:

λ = h/t_w ≤ λ_{pp}

(b.1) Para $P_u/\phi_c P_y \le 0{,}125$

$$ \lambda_{pp} = 3{,}06\sqrt{\frac{E}{F_y}}\left(1 - \frac{1{,}54\,P_u}{\phi_c P_y}\right) \tag{1.2} $$

(b.2) Para $P_u/\phi_c P_y > 0{,}125$

$$ \lambda_{pp} = 4{,}78\sqrt{\frac{E}{F_y}}\left(0{,}64 - \frac{P_u}{\phi_c P_y}\right) \ge 1{,}49\sqrt{\frac{E}{F_y}} \tag{1.3} $$

siendo:

h y t_w la altura y espesor del alma según los Casos 16, 20 y 21, Tabla B.4.1b., en cm.

P_u la resistencia requerida a compresión axil, en kN.

P_y la resistencia axil a fluencia = F_y A_g (10)^{-1}, en kN.

φ_c el factor de resistencia a compresión axil.

(c) Alas comprimidas de secciones cajón soldadas y de tubos RHS sin costura, platabandas y placas diafragmas entre líneas de pasadores o cordones de soldadura:

$$ \lambda = b/t \le \lambda_{pp} \qquad \lambda_{pp} = 0{,}939\sqrt{\frac{E}{F_y}} \tag{1.4} $$

siendo:

b y t el ancho y el espesor del ala según los Casos 18, 19 y 22, Tabla B.4.1b, en cm.

(d) Tubos circulares en flexión

$$ \lambda = D/t \le \lambda_{pp} \qquad \lambda_{pp} = 0{,}045\,E/F_y \tag{1.5} $$

siendo:

D y t el diámetro y el espesor de pared del tubo, Caso 23, Tabla B.4.1b., en cm.

(e) En aquellos miembros donde la sección transversal sea variable a lo largo de su longitud, se deberá satisfacer el siguiente criterio adicional:

(e.1) En las adyacencias a la ubicación de la rótula plástica, no se deberá reducir la altura y el espesor del alma en una distancia por lo menos de 2d desde la posición de la rótula plástica, medida a lo largo de la viga, siendo d la altura del alma en la ubicación de la rótula. (e.2) En las adyacencias a la posición de la rótula plástica, la relación ancho/espesor del ala comprimida debe ser menor o igual a λ_{pp} hasta una distancia a lo largo del miembro no menor al mayor de los valores siguientes:

- 2d, con d como se definió en el ítem (e.1.).

- el punto donde el momento flector toma el valor de 0,80 del momento plástico en la sección de la rótula. (e.3) En cualquier otra sección del miembro la relación ancho/espesor del ala comprimida deberá ser menor o igual que λ_p, y la relación ancho/espesor del alma deberá ser menor o igual que λ_p.

> **Comentario C 1.2.2.** Sección transversal del miembro. Relación ancho-espesor de elementos comprimidos. El proyecto inelástico requiere que hasta el nivel máximo de la curva carga-deformación de la estructura, los momentos en las secciones donde se ubican las rótulas plásticas se mantengan iguales al momento plástico de la sección, el que debe ser reducido cuando exista carga axil. Ello implica que la sección del miembro debe tener la suficiente capacidad de rotación inelástica para permitir la redistribución de momentos en todo el sistema. Las secciones designadas como compactas en la Sección B.4. tienen una capacidad de rotación de aproximadamente R_{cap} = 3 (ver la Figura C-1.1.) y son adecuadas para desarrollar rótulas plásticas.
>
> La relación ancho-espesor designada como λ_p en la Tabla B.4.1b para los elementos comprimidos de la sección transversal, es la relación de esbeltez máxima para que se pueda desarrollar esa capacidad de rotación. En estructuras de edificios y para que se puedan desarrollar todas las rótulas plásticas necesarias, las relaciones límites deberán ser menores y son las que se incluyen en este Apéndice 1 en las expresiones (1.1) a (1.5) del Reglamento designadas por λ_{pp}. Estas expresiones son las mismas incluidas en el Reglamento CIRSOC 301-2005 en la Tabla B.5.1 para el caso de flexión y flexión acompañada de compresión cuando se realiza un análisis plástico.
>
> **Figura C-1.1. Definición de capacidad de rotación**
>
> ![](../figuras/fig-C-1.1.jpg)
>
> *Descripción de la figura:* momento $M$ en función de la rotación $\theta$ en el apoyo de una viga simplemente apoyada con carga $P$ y rótula plástica bajo la carga, con longitud no arriostrada $L_p \le L_{pd}$. La capacidad de rotación $R_{cap}\,\theta_p$ se mide desde $\theta_p$, rotación elástica para $M_p$, hasta el punto en que la curva vuelve a bajar a $M_p$.
>
> Limitar la relación de esbeltez en los elementos comprimidos de la sección transversal para asegurar ductilidad en la ubicación de las rótulas plásticas, solo es permitido para las secciones doblemente simétricas. Para ángulos, secciones te, ángulos dobles y en general secciones de simple simetría no se permite el uso de la fijación de límites para la relación de esbeltez cuando se realiza el Proyecto por análisis inelástico. Ello porque la capacidad de rotación inelástica en zonas donde el momento produce compresión en elementos salientes (alas o almas), no es en general suficiente para desarrollar una rótula plástica.

### 1.2.3. Longitud lateralmente no arriostrada

En segmentos de miembros prismáticos que contengan rótulas plásticas asociadas al mecanismo de falla la longitud lateralmente no arriostrada L_b debe ser menor o igual que L_{pd}.

Para miembros sometidos solo a flexión, o a flexión y tracción axil, L_b será tomada como la distancia entre puntos arriostrados contra el desplazamiento lateral del ala comprimida o entre los puntos arriostrados para prevenir el giro de la sección transversal.

Para miembros sometidos a flexión y compresión axil, L_b se tomará como la distancia entre puntos arriostrados contra los desplazamientos laterales en la dirección normal del eje débil y contra el giro de la sección transversal.

(a) para miembros de sección doble Te de doble simetría cargados en el plano del alma y flexados alrededor del eje fuerte:

$$ L_{pd} = \left[0{,}12 + 0{,}076\left(\frac{M'_1}{M_2}\right)\right]\left(\frac{E}{F_y}\right) r_y \tag{1.6} $$

siendo:

r_y el radio de giro de la sección transversal respecto del eje principal de menor inercia (eje débil), en cm.

(1) Cuando la magnitud del momento flector en cualquier punto dentro de la longitud no arriostrada sea mayor que M_2

$$ M'_1/M_2 = 1 \tag{1.7a} $$

(2) Cuando M_{mid} ≤ (M_1 + M_2) / 2

$$ M'_1 = M_1 \tag{1.7b} $$

(3) Cuando M_{mid} > (M_1 + M_2) /2

$$ M'_1 = 2\,M_{mid} - M_2 < M_2 \tag{1.7c} $$

siendo:

M_1 el menor momento en el extremo de la longitud no arriostrada, en kNm.

M_2 el mayor momento en el extremo de la longitud no arriostrada, en kNm. M_2 será tomado como positivo en todos los casos.

M_{mid} el momento en la mitad de la longitud no arriostrada, en kNm.

M'_1 el momento efectivo en el extremo opuesto a M_2, en kNm.

Los momentos M_1 y M_{mid} son tomados individualmente como positivos cuando ellos causan compresión en el mismo ala que M_2. En caso contrario se tomarán como negativos.

(b) Para miembros de sección rectangular maciza y de sección cajón simétrica flexada alrededor del eje fuerte:

$$ L_{pd} = \left[0{,}17 - 0{,}10\left(\frac{M'_1}{M_2}\right)\right]\left(\frac{E}{F_y}\right) r_y \ge 0{,}10\left(\frac{E}{F_y}\right) r_y \tag{1.8} $$

*Nota de transcripción:* el signo del segundo término es negativo aquí y positivo en las expresiones (1.6) y (F.13.9), también en el Anexo 1. Cuidar la convención de signos de la relación de momentos al usarlas.

• Para todos los tipos de miembros sometidos a compresión axil y que contengan rótulas plásticas, las longitudes no arriostradas para la flexión alrededor del eje fuerte y para la flexión alrededor del eje débil, deberán ser menores o iguales que $4{,}71\,r_x\sqrt{E/F_y}$ y $4{,}71\,r_y\sqrt{E/F_y}$ respectivamente.

• No hay límite para L_b en segmentos de miembros que contengan rótulas plásticas en los casos siguientes:

(1) Miembros con sección transversal circular o cuadrada sometidos solo a flexión o a la combinación de flexión y tracción.

(2) Miembros solicitados solo a flexión alrededor de su eje débil o a la combinación de flexión alrededor del eje débil y tracción.

(3) Miembros solicitados solo a tracción.

> **Comentario C 1.2.3.** Longitud lateralmente no arriostrada. La ductilidad de miembros estructurales que contengan rótulas plásticas puede ser significativamente reducida por la posibilidad de que se produzca el pandeo lateral-torsional inelástico. Para que tengan una adecuada capacidad de rotación, tales miembros pueden necesitar tener una longitud no arriostrada menor que la necesaria de acuerdo con la teoría elástica. Las expresiones (1.6) y (1.8) del Apéndice 1 del Reglamento definen la máxima longitud lateralmente no arriostrada que se puede tener adyacente a una rótula plástica para barras flexadas alrededor del eje fuerte, de sección doble Te y de sección rectangular maciza y de sección cajón respectivamente. Con esa longitud se busca que la capacidad de rotación R_{cap} sea mayor o igual que 3 tal como se muestra en la Figura C-1.1.
>
> Las expresiones (1.6) y (1.8) han sido modificadas con respecto a las contenidas en el Reglamento CIRSOC 301-2005 para considerar los diagramas de momento no lineales y para situaciones en que las rótulas plásticas no se desarrollen en las secciones arriostradas de mayor momento, ubicadas en los extremos del miembro. En estas expresiones el momento M_2 es el mayor momento en los extremos de la longitud lateralmente no arriostrada y debe ser tomado como positivo en todos los casos. El momento M'_1 es el momento en el extremo opuesto a M_2 de la longitud no arriostrada, correspondiente a un diagrama de momento de variación lineal equivalente que le permite tener la misma capacidad de rotación. El diagrama lineal de momento equivalente se define de la siguiente manera (ver la Figura C-1.2).
>
> **Figura C-1.2. Diagramas lineales de momentos equivalentes para calcular $M'_1$**
>
> ![](../figuras/fig-C-1.2.jpg)
>
> *Descripción de la figura:* (a) $M_{máx}$ ocurre dentro de $L_b$: $M'_1/M_2 = +1{,}0$. (b) $M_{mid} \le (M_1 + M_2)/2$: $M'_1 = M_1$. (c) $M_{mid} > (M_1 + M_2)/2$: $M'_1 = 2\,M_{mid} - M_2 < M_2$ (el original rotula «< 2» [sic]). Cada caso se dibuja con curvatura simple y con curvatura doble, con el diagrama real en línea llena y el lineal equivalente en línea de trazo y punto.
>
> (a) Para casos en que el valor del momento flector máximo, M_{máx}, en cualquier sección ubicada dentro de la longitud no arriostrada sea mayor que M_2, el diagrama de momento equivalente será tomado como un diagrama de momento uniforme con un valor igual a M_{máx} (ver la Figura C-1.2(a)). Por ello resultará:
>
> M'_1 = M_2 y (M'_1 / M_2) = +1,0.
>
> (b) Para casos en que el diagrama de momentos real tenga una variación lineal, o cuando una variación lineal entre M_2 y el momento real M_1 de como resultado en el punto medio de la longitud no arriostrada un momento mayor o igual que M_{mid}, se tomará M'_1 = M_1 (momento real en extremo opuesto a M_2) (ver la Figura C-1.2(b)).
>
> (c) Para todos los otros casos en que la variación del diagrama de momentos a lo largo de la longitud no arriostrada sea no lineal y cuando una variación lineal entre M_2 y M_1 de como resultado en el punto medio de la longitud no arriostrada un momento menor que M_{mid}, se tomará M'_1 como el momento en el extremo opuesto a M_2 definido por una línea recta que une M_2 y el momento real M_{mid} en el medio de la longitud no arriostrada (ver la Figura C-1.2(c)).
>
> Los momentos M_1 y M_{mid} son tomados individualmente como positivos cuando producen compresión en la misma ala que M_2 y negativos en caso contrario.
>
> Para los casos en que el pandeo lateral-torsional no puede ocurrir, tales como en miembros con secciones transversales cuadradas o circulares o miembros con secciones doblemente simétricas flexados alrededor del eje débil o sometidos a una tracción suficiente, la ductilidad del miembro no será un factor que incide en la longitud lateralmente no arriostrada.

### 1.2.4. Resistencia de diseño a compresión axil

Para asegurar una adecuada ductilidad en miembros comprimidos que contengan rótulas plásticas la resistencia de diseño a compresión axil P_d (kN) deberá ser:

P_d ≤ 0,75 F_y A_g (10)^{-1}

siendo:

F_y la tensión de fluencia mínima especificada del acero, en MPa.

A_g la sección bruta del miembro, en cm^2.

> **Comentario C 1.2.4.** Resistencia de diseño a compresión axil. Se limita la resistencia de diseño a compresión axil de un miembro a 0,75 F_yA_g o sea aproximadamente el 85% de la resistencia de diseño a fluencia φ_cF_yA_g. Esta limitación se adopta por precaución ante la insuficiencia de investigaciones que aseguren que permanece una suficiente capacidad de rotación inelástica en miembros solicitados a altos niveles de carga axil.

## 1.3. Requerimientos para el análisis estructural

El análisis estructural deberá satisfacer las especificaciones generales dadas en la Sección 1.1. Dichas especificaciones se consideran cumplidas si se realiza un análisis inelástico de segundo orden que cumpla las especificaciones de esta Sección.

Como excepción, para vigas continuas no sometidas a compresión axil, se permite realizar un análisis inelástico de primer orden (análisis plástico tradicional), sin necesidad de cumplir lo especificado en las Secciones 1.3.2. y 1.3.3..

> **Comentario C 1.3.** Requerimientos para el análisis estructural. En todos los sistemas estructurales con miembros sometidos a cargas axiles, las expresiones de equilibrio deben ser formuladas en la geometría de la estructura deformada.
>
> El uso de métodos de análisis inelástico de segundo orden para determinar los efectos de las cargas en miembros y uniones se discute en Guide to Stability Design Criteria for Metal Structures (Ziemian, 2010). Libros de texto (por ejemplo, Chen y Lui (1991); Chen y Sohal (1995) y McGuire y otros (2000) presentan enfoques básicos para el análisis inelástico, así como ejemplos de aplicación y programas de computación para un estudio detallado del tema.
>
> Las vigas continúas adecuadamente arriostradas y no solicitadas por cargas axiles pueden ser proyectadas por análisis inelástico de primer orden (análisis plástico tradicional). El análisis plástico de primer orden es tratado en ASCE (1971), en libros de Proyecto de estructuras de acero [ej.: Salmon y Johnson (2008)], en libros dedicados enteramente al Proyecto por Análisis Plástico [ej.: Beedle(1958); Horne y Morris (1982); Bruneau y otros (1998) y Wong (2009)]. Herramientas para el análisis plástico de vigas continuas están disponibles en los textos citados y en otros, proporcionando formas simples de calcular las cargas del mecanismo plástico. Se deben utilizar las combinaciones de carga para estados límite últimos y por lo tanto en la aplicación de los métodos se deberá reducir el momento plástico por el factor de resistencia a flexión 0,9.

### 1.3.1. Propiedades de los materiales y criterio de consideración de la fluencia

La tensión de fluencia mínima especificada F_y y la rigidez de todos los miembros de acero y sus uniones, serán reducidos para el análisis por el factor 0,90, con la excepción indicada en la Sección 1.3.3..

La influencia de la fuerza axil, del momento flector alrededor del eje fuerte y del momento flector alrededor del eje débil deberán ser incluidos en la determinación de la respuesta inelástica.

La resistencia plástica de la sección transversal de los miembros deberá ser representada en el análisis. Ello puede realizarse con un criterio de fluencia elástico-perfectamente plástico expresado en términos de fuerza axil, momento flector alrededor del eje fuerte y momento flector alrededor del eje débil, o mediante un modelo explícito de la curva de respuesta tensión-deformación del material como elástico-perfectamente plástico.

> **Comentario C 1.3.1.** Propiedades de los materiales y criterio de consideración de la fluencia. En esta Sección se incluyen métodos aceptados para considerar las incertidumbres en la resistencia y rigidez de los sistemas estructurales, sus miembros y uniones. La reducción en la tensión de fluencia del acero y en la rigidez de los miembros es equivalente a la reducción de resistencia de los miembros dada por los factores de resistencia usados en el proyecto por análisis elástico.
>
> En particular, el factor 0,9 corresponde al factor de resistencia utilizado para flexión en el Capítulo F, y resulta apropiado cuando el sistema estructural esté formado por un solo miembro y cuando la resistencia del sistema estructural dependa críticamente de la resistencia de un solo miembro. Para sistemas donde esto no ocurre el uso de tales factores es conservador.
>
> La reducción de rigidez llevará a mayores deformaciones y por ende a mayores efectos de segundo orden.
>
> El comportamiento inelástico de la mayoría de los miembros estructurales será principalmente el resultado de tensiones normales paralelas al eje longitudinal del miembro que alcanzan la tensión de fluencia del acero. Por ello las tensiones normales producidas por la fuerza axil y los momentos flectores alrededor del eje fuerte y del eje débil deben ser considerados para definir la resistencia plástica de la sección transversal del miembro (Chen y Atsun, 1976).
>
> Este Reglamento no permite la modelación del endurecimiento por deformación que produce resistencias mayores que la resistencia plástica de la sección transversal.

### 1.3.2. Imperfecciones geométricas iniciales

El análisis deberá incluir la consideración de las imperfecciones geométricas iniciales. Ello podrá ser realizado ya sea con el modelado explícito de las imperfecciones como se especifica en la Sección C.2.2a o por la aplicación de cargas ficticias como se especifica en la Sección C.2.2b..

> **Comentario C 1.3.2.** Imperfecciones geométricas iniciales. Las imperfecciones geométricas iniciales pueden afectar el comportamiento no lineal de un sistema estructural, por lo que resulta necesario que aquellas sean incluidas en el análisis de segundo orden. La discusión de cómo se puede modelar un pórtico a nudos desplazables con desplome inicial se puede ver en el Comentario a la Sección C.2.2. Se puede consultar información adicional en ECCS (1984), Bridge y Bizzanelli (1997), Bridge (1998) y Ziemian (2010).
>
> La falta de rectitud o alabeo de los miembros se debe incluir en el análisis en aquellas situaciones en que ellas pueden tener un efecto significativo en el comportamiento inelástico del sistema estructural.
>
> La importancia de esos efectos depende de:
>
> (1) la intensidad relativa de las fuerzas y momentos actuantes en el miembro; (2) si los momentos producen simple o doble curvatura en el miembro; (3) la esbeltez del miembro.
>
> En todos los casos las imperfecciones geométricas iniciales deberán ser modeladas de la manera en que produzcan potencialmente el máximo efecto desestabilizador.

### 1.3.3. Efectos de las tensiones residuales y de la fluencia parcial

El análisis deberá incluir los efectos de las tensiones residuales y de la fluencia parcial. Ello podrá realizarse mediante el modelado explícito de dichos efectos en el análisis o por la reducción de la rigidez de todos los componentes de la estructura tal como se especifica en la Sección C.2.3..

Si se aplican las especificaciones de la Sección C.2.3. entonces:

(1) El factor de reducción de la rigidez de 0,9 especificado en la Sección 1.3.1. será reemplazado por un factor de 0,8 aplicado al módulo de elasticidad longitudinal E, tal como se especifica en la Sección C.2.3., y

(2) El criterio de fluencia elástico-perfectamente plástico expresado en términos de fuerza axil, momento flector alrededor del eje fuerte y momento flector alrededor del eje débil deberá satisfacer el estado límite de resistencia de la sección transversal definido por las expresiones (H.1.1a) y (H.1.1b) del Capítulo H, usando P_d = 0,9 P_y, M_{dx} = 0,9 M_{px} y M_{dy} = 0,9 M_{py}.

> **Comentario C 1.3.3.** Efecto de las tensiones residuales y de la fluencia parcial. Dependiendo de la relación entre el módulo plástico Z y el módulo elástico S de la sección transversal, la fluencia parcial que ocurre antes de la formación de la rótula plástica, puede reducir significativamente la rigidez a flexión del miembro. Este es el caso de la flexión de una sección doble Te alrededor del eje débil. Cualquier cambio en la rigidez a flexión puede producir una redistribución de fuerzas y un aumento en los efectos de segundo orden, por lo que dicha circunstancia deberán ser considerada en el análisis inelástico.
>
> El impacto de la fluencia parcial es aumentado por la presencia de tensiones residuales debidas al enfriamiento no uniforme de la sección transversal durante el proceso de manufactura y fabricación. Dado que el valor y la distribución de esas tensiones dependen del proceso de producción y de la geometría de la sección, no es posible especificar un patrón ideal único para su utilización en todos los niveles de análisis inelástico. La distribución y el valor de las tensiones residuales de secciones laminadas doblemente simétricas puede consultarse en la literatura técnica [ej: ECCS (1984) y Ziemian (2010)]. En la mayoría de los casos la máxima tensión residual en compresión oscila entre el 30% y el 50% de la tensión de fluencia.
>
> Los efectos de la fluencia parcial y de las tensiones residuales pueden ser incluidos directamente en el Análisis Inelástico a través de una distribución de la plasticidad o mediante métodos basados en la modificación de la rótula plástica. Un ejemplo de este último caso es proporcionado por Ziemian y McGuire (2002) y Ziemian y otros (2008) en el que la rigidez a flexión del miembro es reducida en función de las intensidades de la fuerza axil y de los momentos flectores alrededor del eje fuerte y del eje débil. El Reglamento, en la Sección C.2.3. permite una estrategia similar, analizada en el respectivo Comentario. Si no se incluye el efecto de las tensiones residuales en el análisis inelástico y se utilizan las especificaciones de la Sección C.2.3., se debe cambiar el factor de reducción de rigidez de 0,9 especificado en la Sección 1.3.1. del Apéndice 1 (el cual considera las incertidumbres de resistencia y rigidez) por un factor igual a 0,8. Ello porque las expresiones dadas en la Sección C.2.3. suponen que el análisis no considera la fluencia parcial.
>
> Para evitar los casos en que la aplicación de la Sección C.2.3. pueda resultar no conservadora, se requiere adicionalmente que el criterio de fluencia de la rótula plástica usado en el análisis inelástico sea verificado con las expresiones de interacción (H.1.1a) y (H.1.1b). Esta verificación de resistencia de la sección transversal no será realizada cuando los efectos de las tensiones residuales y de la fluencia parcial son consideradas en el análisis inelástico.
