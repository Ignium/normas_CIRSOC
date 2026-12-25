# 1.5 a 1.7. Armadura transversal y diseño al corte (tabique T1X)

> **Atención: edición 2005.** Este ejemplo aplica el INPRES-CIRSOC 103 Parte II-**2005**, reemplazado por la Parte II-2021, y toma la acción sísmica de la Parte I-**1991**, reemplazada por la de 2018. Las citas entre corchetes son los artículos anotados en el margen del original: «P.I.» es la Parte I-1991 y «R.P.II.», la Parte II-2005. Sus números pueden no coincidir con los vigentes. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplo de Diseño Sísmico de un Edificio Estructurado con Tabiques en Voladizo de Hormigón Armado, según el INPRES-CIRSOC 103 Parte II-2005 (mayo 2008), páginas 94–112.*

### 1.5. DISEÑO DE LA ARMADURA TRANSVERSAL

**[3.5.6., R.P.II.]**

A los efectos de presentar ordenadamente los pasos a seguir para la determinación de la armadura transversal a disponer en los tabiques según las prescripciones reglamentarias, se describe la secuencia teórica y posteriormente se determina para cada tabique la armadura transversal a disponer.

En tabiques sismorresistentes, la armadura transversal se dispone horizontalmente con el propósito de resistir los esfuerzos de corte, controlar las deformaciones de retracción, restringir el pandeo lateral de las barras en compresión y confinar el hormigón en zonas donde las deformaciones de compresión son grandes.

Deberán cumplirse los requerimientos de armadura mínima según lo especificado en el artículo 14.3.3 del Reglamento CIRSOC 201.

La cuantía mínima de la armadura horizontal debe ser:  
a) 0,002; para barras conformadas con d_b ≤ 16 mm y f_y ≥ 420 MPa

b) 0,0025; para barras conformadas con d_b > 16 mm  
c) 0,002; para malla de acero soldada de alambres lisos o conformados con d_b ≤ 16 mm

#### 1.5.1. Control del pandeo de las barras longitudinales

**[3.5.6.2. R.P.II.]**

Se intenta asegurar que la armadura longitudinal principal, usualmente dispuesta cerca de los bordes del tabique, tenga un apoyo lateral adecuado, teniendo en cuenta el efecto Baüschinger, que posibilite su incursión en compresión en el campo plástico.

Los requerimientos se extienden a aquellas zonas ubicadas horizontalmente o verticalmente, donde la armadura longitudinal pueda entrar en fluencia. En la mayoría de los tabiques, debe suponerse que cada barra vertical está sometida a fluencia alternativa en tracción y compresión. La extensión vertical de la fluencia potencial se define en el artículo 3.5.6.2. (a-i) del Reglamento. Se exceptúan de estos requerimientos, los tabiques que en la zona crítica de compresión flexional tengan una cuantía de la armadura vertical inferior a 2 / f_y. En estos casos no se espera que la armadura longitudinal entre en fluencia. Más aún, tampoco se espera que se pierda el recubrimiento.

En tabiques sismorresistentes con armadura en dos capas y con cuantía de armadura longitudinal mayor que (ρ_l > 2 / f_y) deberá proveerse armadura transversal para prevenir el pandeo de las barras longitudinales.

El área de una rama de estribos viene dada por:

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{6 d_b} $$

Deben considerarse los siguientes puntos en función de la zona en análisis:

a) – Zona de formación potencial de rótula plástica.

(i): Se asume que la altura de la zona potencial de rótula plástica medida desde la sección crítica, se extiende una longitud igual a la mayor entre L_w o 1/6 de la altura total del tabique (h_w/6).

(ii): La armadura transversal a disponer en la zona de formación potencial de rótula plástica, deberá cumplir con:

Cada barra longitudinal o conjunto de barras ubicadas en las proximidades de las caras del tabique sismorresistente, deberá estar restringida lateralmente por un codo a 90º de un estribo cerrado o por un gancho de al menos 135º de un estribo cerrado o de una rama. Se exceptúa de este requerimiento cualquier barra intermedia ubicada entre dos barras que disten entre sí no más de 200 mm, que cumplan el requerimiento anterior, y las barras que disten más de 75 mm de las barras próximas a las caras del tabique.

La separación de estribos a lo largo de las barras longitudinales, no deberá ser mayor que 6 veces el diámetro de la barra longitudinal (6 d_b) a ser restringida.

b) – Fuera de la zona de formación potencial de rótula plástica.

Fuera de la zona de formación potencial de rótula plástica definida anteriormente, la armadura transversal a disponer deberá cumplir:

(i): El diámetro del estribo no deberá ser menor que ¼ del diámetro de la barra longitudinal que restringe (d_b / 4).

(ii): La separación entre estribos no deberá ser mayor que 12 veces el diámetro de la barra longitudinal a ser restringida (12 d_b)

#### 1.5.2. Confinamiento de la zona comprimida

**[3.5.6.3. R.P.II.]**

Se requiere confinar al hormigón comprimido, usualmente en la base del tabique, sólo si se espera una deformación de compresión que sea excesiva. Por lo tanto, estos requerimientos son dependientes de la profundidad crítica del eje neutro c_c. El factor de sobrerresistencia flexional φ_w^{o} reconoce que cuando se ha provisto resistencia flexional en exceso, la demanda de ductilidad de curvatura es probable que se reduzca y por lo tanto puede aceptarse una profundidad mayor del eje neutro. Un caso similar se produce cuando se tiene una reducida capacidad de ductilidad. En la mayoría de los tabiques la profundidad del eje neutro será menor que la crítica y por lo tanto no se requerirá ningún confinamiento.

La armadura transversal de confinamiento debe distribuirse en una longitud de la parte comprimida de la sección del tabique definida por la ecuación:

c' = c − 0,70c_c ≥ 0,50c

Cuando se requiera confinamiento, al menos la mitad de la zona de compresión debe confinarse. En el Reglamento (figura 3.5. (a)) se ilustra la definición de las zonas de un tabique donde se requiere armadura transversal para confinar el hormigón comprimido y otras zonas donde debe asegurarse la estabilidad de las barras verticales.

Con cualquiera de los métodos de análisis utilizados, se puede definir la profundidad del eje neutro “c”, el cual debe ser comparado con el valor crítico dado por:

$$ c_{crit} = \dfrac{0{,}30 \phi_w^o}{\mu}\, L_w $$

donde:  
L_w: Longitud total del tabique,  
μ: Ductilidad global de la estructura y siendo

φ_w^{o}: Factor de sobrerresistencia flexional en tabiques, el cual se determina mediante la siguiente expresión:

$$ \phi_w^o = \dfrac{M_w^o}{M_E^w} = \dfrac{\lambda_o M_n^{w}}{M_E^w} $$

(i) Cuando el eje neutro obtenido del análisis sea mayor al crítico (c > c_{crit}), la extensión horizontal de la zona a confinar deberá tener una longitud dada por:

c' = c − 0,70c_c ≥ 0,50c

(ii) Deberá disponerse armadura transversal para confinamiento en cada una de las dos direcciones ortogonales de la sección a confinar, tal que:

$$ A_{sh} = \left(\dfrac{\mu}{40} + 0{,}10\right) s_h h''\, \dfrac{A_g^*}{A_c^*}\, \dfrac{f_c'}{f_{yh}} \left(\dfrac{c}{L_W} - 0{,}07\right) $$

(iii) La separación de estribos a lo largo de las barras longitudinales no deberá ser mayor que 6 veces el diámetro de la barra longitudinal (6 d_b) que restringe, ½ del espesor de la pared en la zona confinada o 150 mm.

### 1.6. DISEÑO AL CORTE

**[3.6. R.P.II.]**

El diseño por capacidad aplicado a estructuras constituidas por tabiques sismorresistentes de hormigón armado, se relaciona principalmente con la estimación de los máximos esfuerzos de corte que podrían generarse cuando el mecanismo de colapso elegido esté desarrollando la sobrerresistencia flexional.

La rótula plástica potencial se ubicaría en la base del tabique. Los esfuerzos de corte inducidos durante la respuesta dinámica de tabiques en voladizo pueden ser considerablemente mayores que los valores obtenidos de la aplicación de las fuerzas sísmicas horizontales, aún cuando se escalen al que correspondería al desarrollo de la sobrerresistencia flexional en la rótula plástica en la base. Esfuerzos de corte mayores se generan debido a los modos superiores de vibración en la altura del tabique por encima de la rótula plástica en la base, zona que se intenta permanezca elástica.

#### 1.6.1. Esfuerzo de corte de diseño

**[3.6.1. R.P.II.]**

El esfuerzo de corte de diseño V_{ui} en el nivel i para tabiques sismorresistentes en voladizo, deberá evaluarse según la siguiente expresión:

$$ V_{ui} = \omega_v \phi_w^o V_{Ei} \leq \mu \dfrac{V_{Ei}}{\phi} $$

donde:

φ_w^{o}: Factor de sobrerresistencia flexional, ya definido

V_{Ei}: Esfuerzo de corte generado por las fuerzas sísmicas horizontales solamente, en el nivel i [KN]

μ: Ductilidad global de la estructura

φ: Factor de reducción de resistencia

ω_v: Factor de amplificación dinámica, que deberá tomarse como.  
(a) Cuando se utilicen análisis estáticos:

$$ \text{(i) para edificios de hasta 6 pisos:} \quad \omega_v = 0{,}90 + \dfrac{n}{10} $$

$$ \text{(ii) para edificios con más de 6 pisos:} \quad \omega_v = 1{,}30 + \dfrac{n}{30} \leq 1{,}80 $$

(b) Cuando se utilizan análisis dinámicos: ω_v = 1

#### 1.6.2. Resistencia al corte

**[3.6.2., R.P.II.]**

##### 1.6.2. a. Tensión nominal de corte

**[3.6.2.1., R.P.II.]**

Para evitar evaluar la altura útil d en secciones transversales de tabiques, se acepta suponer: d = 0,80 L_w

Los ensayos demuestran que el aplastamiento del hormigón del alma en la zona de rótula plástica, en la base de tabiques en voladizo, puede ocurrir después de sólo unos pocos ciclos de carga reversible con ductilidades de desplazamiento de 4 o más. El aplastamiento prematuro del hormigón del alma puede esperarse cuando, debido a grandes demandas de ductilidad de curvatura en la zona de rótula plástica, el hormigón que soporta tensiones de compresión diagonal, también está sometido a grandes deformaciones transversales de tracción. Para prevenir el aplastamiento del hormigón del alma, la siguiente ecuación hace depender a la máxima tensión de corte total de la demanda de ductilidad, y de la resistencia flexional en exceso provista medida por el factor de sobrerresistencia flexional φ_w^{o}

La tensión nominal total de corte v_n en un tabique sismorresistente deberá calcularse como:

$$ v_n = \dfrac{V_n}{0{,}80 b_w L_w} = \dfrac{V_u}{\phi} \left(\dfrac{1}{0{,}80 b_w L_w}\right) $$

donde:

φ: Deberá tomarse = 1

V_n: Esfuerzo de corte nominal

b_w y L_w: Ancho y longitud del tabique, respectivamente

En la zona de formación potencial de rótula plástica, la tensión nominal de corte antes definida, no deberá superar el valor:

$$ v_n = \left(\dfrac{\phi_w^o}{\mu} + 0{,}15\right) \sqrt{f'_c} $$

donde:

f'_c: Resistencia especificada a la compresión del hormigón en MPa

En las secciones del tabique donde no se espere la formación de rótulas plásticas, la tensión nominal de corte no deberá superar el mayor de los siguientes valores.

- 0,20f'_c

- $1{,}10 \sqrt{f'_c}$

- 9 MPa

##### 1.6.2. b. Contribución del hormigón a la resistencia al corte

**[3.6.2.4., R.P.II.]**

La contribución del hormigón en la resistencia al corte en la zona de formación potencial de rótula plástica para tabiques sismorresistentes, v_c puede admitirse aun para cargas de compresión muy pequeñas, lo que se encuentra comprobado por ensayos.

A causa de la distribución de la armadura vertical en todo el ancho del tabique, se espera un mejor control de las grietas diagonales que en el caso de vigas.

Fuera de la zona de formación potencial de rótula plástica, la contribución del hormigón viene dada por las siguientes ecuaciones:

(a) En tabiques sismorresistentes sometidos a una carga de compresión (P_u), la contribución del hormigón a la resistencia al corte (v_c) en la zona de formación potencial de rótula plástica, no deberá ser mayor que:

$$ v_c = 0{,}60 \sqrt{\dfrac{P_u}{A_g}} $$

Cuando la carga axial (P_u) sea de tracción, deberá tomarse (v_c) = 0

En las secciones de tabiques sismorresistentes donde no se espere la formación de rótula plástica, la contribución del hormigón a la resistencia al corte deberá tomarse como el menor de los valores calculados como:

$$ v_c = 0{,}27 \sqrt{f'_c} + \dfrac{P_u}{4 A_g} $$

$$ v_c = 0{,}05 \sqrt{f'_c} + \dfrac{L_w \left(0{,}10 \sqrt{f'_c} + 0{,}20 \dfrac{P_u}{A_g}\right)}{\dfrac{M_u}{V_u} - \dfrac{L_w}{2}} $$

donde:

P_u: Deberá tomarse negativo cuando sea de tracción;

Si $\left(\dfrac{M_u}{V_u} - \dfrac{L_w}{2}\right)$ es negativo o cero, no podrá aplicarse la ecuación anterior.

(b) En las secciones ubicadas entre la base del tabique y la menor distancia entre L_w/2 o h_w/2, la contribución del hormigón (v_c) deberá ser la calculada a la distancia L_w/2 o h_w/2, según corresponda.

#### 1.6.3. Diseño de la armadura de corte

**[3.6.2.5., R.P.II.]**

##### 1.6.3. a. Armadura horizontal

(i) La sección de armadura horizontal de corte deberá calcularse como:

$$ A_{vh} = \dfrac{(v_n - v_c) b_w s_h}{f_y} \geq \dfrac{0{,}70 b_w s_h}{f_y} $$

(ii) La separación de la armadura horizontal de corte (s_h) no deberá ser mayor que:

- L_w / 5
- 3b_w
- 450 mm

(iii) La armadura horizontal deberá estar adecuadamente anclada en los extremos del tabique sismorresistente o en los elementos de borde por medio de ganchos o de acuerdo con lo especificado en (2.2.9.10. R.P.II.): “Los estribos deberán estar anclados al menos por un gancho de 135º. Alternativamente los extremos del estribo podrán soldarse para que desarrollen la resistencia de rotura de la barra”.

##### 1.6.3. b. Armadura vertical

- Se deberá disponer una armadura vertical de corte no menor que:

$$ A_{vv} = \dfrac{0{,}70\, b_w\, s_v}{f_y} $$

- La separación de la armadura vertical de corte (s_v) no deberá ser mayor que ninguno de los siguientes valores:
- L_w / 3
- 3b_w
- 450 mm

- Cuando sea apropiado considerar la transferencia del corte a través de un plano dado, tal como en el caso de una grieta existente o potencial, o la interfaz entre dos hormigones colados en tiempos diferentes, el área de armadura requerida (A_{vf}) perpendicular al plano de corte deberá calcularse como:

$$ A_{vf} = \dfrac{(V_u - \phi \mu_f P_u)}{\phi \mu_f f_y} $$

donde:

El coeficiente de fricción (μ_f) deberá tomarse según lo especificado en el Reglamento CIRSOC 201.

La armadura necesaria (A_{vf}), no deberá sumarse a la armadura vertical provista para la resistencia flexional.

### 1.7. DETERMINACIÓN DE LA ARMADURA TRANSVERSAL (Tabique T1X)

**[3.5.6., R.P.II.]**

Siguiendo la secuencia que se indica en el punto anterior, se procede a continuación a determinar la sección de armadura transversal a disponer en todos los niveles del tabique (T1X)

#### 1.7.1. Control del pandeo de las barras longitudinales

**[3.5.6.2., R.P.II.]**

El tabique ha sido diseñado, en toda la altura, con dos capas de armadura longitudinal, cuya cuantía total en cada uno de los sectores que se han definido son:

- Nivel 1: ρ_l = 0,0186 > 2/f_y = 0,00476

- Nivel 4: ρ_l = 0,0220 > 2/f_y = 0,00476

- Nivel 5: ρ_l = 0,0177 > 2/f_y = 0,00476

- Nivel 7: ρ_l = 0,0081 > 2/f_y = 0,00476

- Nivel 8: ρ_l = 0,0099 > 2/f_y = 0,00476

- Nivel 9: ρ_l = 0,0060 > 2/f_y = 0,00476

Considerando que la cuantía de armadura longitudinal provista en los distintos niveles del tabique resulta (ρ_l > 2/f_y) se deberá proveer armadura transversal para prevenir el pandeo de las barras longitudinales en toda la altura del tabique.

El área de una rama de estribos viene dada por:

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{6 d_b} $$

**Armadura transversal a disponer en las distintas zonas del tabique**

**A – Zona de formación potencial de rótula plástica.**

(i) En este caso, la altura de dicha zona es de (L_w = 7 m).

(ii) Se dispondrá la armadura transversal de la siguiente manera:

$$ A_{te} = \dfrac{491\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{150\ mm}{6 \times 25\ mm} = 30{,}7\ mm^2 $$

**Estribos para controlar el pandeo de las barras longitudinales:** φ8 c/150 mm

Como la separación entre las barras longitudinales es uniforme e igual a 135 mm; se colocarán estribos cerrados (φ = 8 mm) tomando cada una de las barras longitudinales en toda la longitud del tabique. (Ver esquema de armado)

La separación de estribos a lo largo de las barras longitudinales, será de (6 d_b = 150 mm).

**B – Fuera de la zona de formación potencial de rótula plástica**

A partir de los 7 metros de altura, la armadura transversal a disponer en el tabique (T1X) será:

(i) El diámetro del estribo en cada zona del tabique será: d_{te} = (d_b/4)

Para: d_b = 25 mm ⇒ d_{te} > 6,25 mm (φ = 8 mm)

Para: d_b = 20 mm ⇒ d_{te} > 5,00 mm (φ = 6 mm)

Para: d_b = 16 mm ⇒ d_{te} > 4,00 mm (φ = 6 mm)

Para: d_b = 12 mm ⇒ d_{te} > 3,00 mm (φ = 6 mm)

(ii): La separación entre estribos será: s_h < 12 d_b

Para: d_b = 25 mm ⇒ s_h < 300 mm

Para: d_b = 20 mm ⇒ s_h < 240 mm

Para: d_b = 16 mm ⇒ s_h < 192 mm

Para: d_b = 12 mm ⇒ s_h < 144 mm

Para: d_b = 10 mm ⇒ s_h < 120 mm

Para barras de d_b = 25 mm y separación vertical s_h = 200 mm:

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s_h}{6 d_b} \qquad A_{te} = \dfrac{491\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{200\ mm}{6 \times 25\ mm} = 40{,}9\ mm^2 $$

**Estribos para controlar el pandeo de las barras longitudinales:** φ8 c/200 mm

Para barras de d_b = 20 mm y separación vertical s_h = 200 mm:

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{6 d_b} \qquad A_{te} = \dfrac{314\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{200\ mm}{6 \times 20\ mm} = 32{,}7\ mm^2 $$

**Estribos para controlar el pandeo de las barras longitudinales:** φ8 c/200 mm

Para barras (d_b = 16 mm) - Separación vertical: s_h = 180 mm

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{6 d_b} \qquad A_{te} = \dfrac{200\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{180\ mm}{6 \times 16\ mm} = 23{,}4\ mm^2 $$

**Estribos para controlar el pandeo de las barras longitudinales:** φ6 c/180 mm

Para barras (d_b = 12 mm) - Separación vertical: s_h = 140 mm

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{6 d_b} \qquad A_{te} = \dfrac{113\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{140\ mm}{6 \times 12\ mm} = 13{,}7\ mm^2 $$

**Estribos para controlar el pandeo de las barras longitudinales:** φ6 c/140 mm

Para barras (d_b = 10 mm) - Separación vertical: s_h = 120mm

$$ A_{te} = \dfrac{\sum A_b}{16}\, \dfrac{f_y}{f_{yt}}\, \dfrac{s}{6 d_b} \qquad A_{te} = \dfrac{78{,}5\ mm^2}{16}\, \dfrac{420\ MPa}{420\ MPa}\, \dfrac{120\ mm}{6 \times 10\ mm} = 9{,}81\ mm^2 $$

**Estribos para controlar el pandeo de las barras longitudinales:** φ6 c/120 mm

#### 1.7.2. Confinamiento de la zona comprimida

**[3.5.6.3., R.P.II.]**

(i) Con cualquiera de los métodos de análisis utilizados, se puede definir la profundidad del eje neutro “c”, el cual debe ser comparado con el valor crítico dado por:

$$ c_{crit} = \dfrac{0{,}30 \phi_w^o}{\mu}\, L_w; \qquad c_{crit} = \dfrac{0{,}30 \times 1{,}63}{4} \times 7\ m = 0{,}856\ m $$

siendo:

$$ \phi_w^o = \dfrac{M_w^o}{M_E^w} = \dfrac{\lambda_o M_n^{w}}{M_E^w} $$

(ii) En este caso, como el eje neutro obtenido del análisis es mayor al crítico (c > c_{crit}), la extensión horizontal de la zona a confinar deberá tener una longitud dada por:

c' = c − 0.70c_c ≥ 0.50c

c' = 1424 mm − 0,70 × 856 mm = 825 mm > 0,50 × 1424 mm = 712 mm

(iii) Deberá disponerse armadura transversal para confinamiento en cada una de las dos direcciones ortogonales de la sección a confinar, tal que:

$$ A_{sh} = \left(\dfrac{\mu}{40} + 0{,}10\right) s_h h''\, \dfrac{A_g^*}{A_c^*}\, \dfrac{f_c'}{f_{yh}} \left(\dfrac{c}{L_W} - 0{,}07\right) $$

$$ A_{sh} = \left(\dfrac{4}{40} + 0{,}10\right) 120\ mm \times 825\ mm\, \dfrac{330000\ mm^2}{222650\ mm^2} \times \dfrac{25\ MPa}{420\ MPa} \left(\dfrac{1424\ mm}{7000\ mm} - 0{,}07\right) = 233\ mm^2 $$

(iv) La separación de estribos a lo largo de las barras longitudinales no deberá ser mayor que 6 veces el diámetro de la barra longitudinal (6 d_b) que restringe, ½ del espesor de la pared en la zona confinada o 150 mm.

**Estribos para confinamiento de la zona comprimida en la base:** φ10 c/120 mm

#### 1.7.3. DISEÑO AL CORTE

**[3.6., R.P.II.]**

##### 1.7.3. a. Esfuerzo de corte de diseño

**[3.6.1., R.P.II.]**

El esfuerzo de corte de diseño en el nivel “i” para tabiques sismorresistentes en voladizo, deberá evaluarse según la siguiente expresión:

$$ V_{ui} = \omega_v \phi_w^o V_{Ei} \leq \mu \dfrac{V_{Ei}}{\phi} $$

donde:

φ_w^{o} = 1,63: Factor de sobrerresistencia flexional (ver página 81)

ω_v: Factor de amplificación dinámica, que deberá tomarse como:

(a) Cuando se utilicen análisis estáticos:

Para el edificio de 10 pisos (n = 10):

$$ \omega_v = 1{,}30 + \dfrac{10}{30} = 1{,}63 \leq 1{,}80 $$

(b) Cuando se utilizan análisis dinámicos:

Para todos los casos: ω_v = 1

En la siguiente planilla se presentan los valores de corte máximo generado por las fuerzas laterales solamente, actuante sobre el tabique (T1X), obtenidos mediante el programa ETABS 8.1.3.

| Nivel | Estado de Cargas | Ubicación | Corte V_x [KN] |
|---|---|---|---|
| Nivel 10 | FX2 | Capitel | 556,06 |
| Nivel 10 | FX2 | Base | 556,06 |
| Nivel 9 | FX2 | Capitel | 1084,4 |
| Nivel 9 | FX2 | Base | 1084,4 |
| Nivel 8 | FX2 | Capitel | 1553,35 |
| Nivel 8 | FX2 | Base | 1553,35 |
| Nivel 7 | FX2 | Capitel | 1985,88 |
| Nivel 7 | FX2 | Base | 1985,88 |
| Nivel 6 | FX2 | Capitel | 2397,41 |
| Nivel 6 | FX2 | Base | 2397,41 |
| Nivel 5 | FX2 | Capitel | 2747,77 |
| Nivel 5 | FX2 | Base | 2747,77 |
| Nivel 4 | FX2 | Capitel | 3030,03 |
| Nivel 4 | FX2 | Base | 3030,03 |
| Nivel 3 | FX2 | Capitel | 3249,78 |
| Nivel 3 | FX2 | Base | 3249,78 |
| Nivel 2 | FX2 | Capitel | 3442,34 |
| Nivel 2 | FX2 | Base | 3442,34 |
| Nivel 1 | FX2 | Capitel | 3575,7 |
| Nivel 1 | FX2 | Base | 3575,7 |

**Esfuerzo de corte máximo por nivel generado por las fuerzas laterales solamente – TABIQUE (T1X)**

A continuación se determinan los valores del corte de diseño y corte de comparación según lo establecido en el artículo 3.6.1.1. (INPRES- CIRSOC 103, Parte II).

| Piso | Corte de diseño V_{ui} [KN] | Corte de comparación μ V_{ei}/φ |
|---|---|---|
| 10 | 1459,27 | 2224,24 |
| 9 | 2845,79 | 4337,6 |
| 8 | 4076,46 | 6213,4 |
| 7 | 5211,54 | 7943,52 |
| 6 | 6291,52 | 9589,64 |
| 5 | 7210,97 | 10991,08 |
| 4 | 7951,71 | 12120,12 |
| 3 | 8528,40 | 12999,12 |
| 2 | 9033,73 | 13769,36 |
| 1 | 9383,71 | 14302,8 |

**Esfuerzo de corte de diseño y esfuerzo de corte de comparación para todos los niveles del TABIQUE (T1X)**

##### 1.7.3. b. Resistencia al corte

**[3.6.2., R.P.II.]**

##### 1.7.3. b.1. Tensión nominal de corte

**[3.6.2.1., R.P.II.]**

La tensión nominal total de corte en el tabique se calcula como:

$$ v_n = \dfrac{V_n}{0{,}80 b_w L_w} = \dfrac{V_u}{\phi} \left(\dfrac{1}{0{,}80 b_w L_w}\right) $$

donde:

V_u = 3575,7KN − Corte último (Ver tabla en página 106)

φ: Deberá tomarse igual a 1

$$ v_n = \dfrac{3575700\ N}{1} \left(\dfrac{1}{0{,}80 \times 400\ mm \times 7000\ mm}\right) = 1{,}60\ MPa $$

(i) En la zona de formación potencial de rótula plástica, la tensión nominal de corte antes definida no supera el valor:

$$ v_n = \left(\dfrac{\phi_w^o}{\mu} + 0{,}15\right) \sqrt{f'_c} $$

$$ v_n = \left(\dfrac{1{,}63}{4} + 0{,}15\right) \sqrt{25} = 2{,}79\ MPa $$

(ii) En las secciones del tabique donde no se espere la formación de rótulas plásticas, se verifica que la tensión nominal de corte no supere el mayor de los siguientes valores.

- 0,20f'_c = 5,0 MPa

- $1{,}10 \sqrt{f'_c} = 5{,}5\ MPa$

- 9,0 MPa

Para los niveles 4 y 8 del tabique (T1X), los valores de la tensión nominal de corte v_n resultan:

**Nivel 4:**

$$ v_n = \dfrac{3030000\ N}{1} \left(\dfrac{1}{0{,}80 \times 300\ mm \times 7000\ mm}\right) = 1{,}80\ MPa $$

**Nivel 8:**

$$ v_n = \dfrac{1553350\ N}{1} \left(\dfrac{1}{0{,}80 \times 200\ mm \times 7000\ mm}\right) = 1{,}39\ MPa $$

Se observa que tanto en la zona de formación potencial de rótulas plásticas como en los niveles superiores (fuera de la zona de formación potencial de rótulas plásticas), se cumplen las prescripciones reglamentarias en cuanto al límite superior de la tensión nominal de corte.

##### 1.7.3. b.2. Contribución del hormigón a la resistencia al corte

**[3.6.2.4., R.P.II.]**

(i) En tabiques sismorresistentes sometidos a una carga de compresión P_u, la contribución del hormigón a la resistencia al corte v_c en la zona de formación potencial de rótula plástica, no deberá ser mayor que:

$$ v_c = 0{,}60 \sqrt{\dfrac{P_u}{A_g}} = 0{,}60 \sqrt{\dfrac{1790620\ N}{400\ mm \times 7000\ mm}} = 0{,}48\ MPa $$

En este caso la carga axial P_u es de compresión

(ii) En las secciones del tabique donde no se espere la formación de rótula plástica, la contribución del hormigón a la resistencia al corte se tomará como el menor de los siguientes valores:

**Nivel 4:** P_u = 1093200N

$$ v_c = 0{,}27 \sqrt{f'_c} + \dfrac{P_u}{4 A_g} = 0{,}27 \times 5\ MPa + \dfrac{1093200\ N}{4 \times 300\ mm \times 7000\ mm} = 1{,}48\ MPa $$

$$ v_c = 0{,}05 \sqrt{f'_c} + \dfrac{L_w \left(0{,}10 \sqrt{f'_c} + 0{,}20 \dfrac{P_u}{A_g}\right)}{\dfrac{M_u}{V_u} - \dfrac{L_w}{2}} $$

donde  
P_u, en este caso, se toma positivo por ser de compresión;

$$ v_c = 0{,}05 \times 5\ MPa + \dfrac{7000\ mm \left(0{,}10 \times 5\ MPa + 0{,}20 \dfrac{1093200\ N}{300\ mm \times 7000\ mm}\right)}{\dfrac{30784500000\ Nmm}{3029000\ N} - \dfrac{7000\ mm}{2}} = 0{,}885\ MPa $$

**Nivel 8:** P_u = 401490N

$$ v_c = 0{,}27 \sqrt{f'_c} + \dfrac{P_u}{4 A_g} = 0{,}27 \times 5\ MPa + \dfrac{401490\ N}{4 \times 200\ mm \times 7000\ mm} = 1{,}42\ MPa $$

$$ v_c = 0{,}05 \sqrt{f'_c} + \dfrac{L_w \left(0{,}10 \sqrt{f'_c} + 0{,}20 \dfrac{P_u}{A_g}\right)}{\dfrac{M_u}{V_u} - \dfrac{L_w}{2}} $$

donde

P_u, en este caso, se toma positivo por ser de compresión;

$$ v_c = 0{,}05 \times 5\ MPa + \dfrac{7000\ mm \left(0{,}10 \times 5\ MPa + 0{,}20 \dfrac{401490\ N}{200\ mm \times 7000\ mm}\right)}{\dfrac{814440000\ Nmm}{1552350\ N} - \dfrac{7000\ mm}{2}} = \text{No es aplicable} $$

*Nota de transcripción:* al momento del original le falta un cero: según las solicitaciones del nivel 8, M_u = 8144,4 KNm = 8144400000 Nmm. Con ese valor el denominador es positivo (1746 mm) y la ecuación da 2,48 MPa, por lo que v_c = 1,42 MPa sigue siendo el menor de los dos valores.

Esta ecuación no es aplicable ya que el denominador del segundo término resulta negativo.

(iii) En las secciones ubicadas entre la base del tabique y la menor distancia entre:

L_w / 2 = 3500mm

h_w / 2 = 16250mm

La contribución del hormigón será la calculada a la distancia L_w / 2 (zona de formación potencial de rótula plástica)

##### 1.7.3. c. Diseño de la armadura de corte

**[3.6.2.5., R.P.II.]**

**(a) Armadura horizontal**

La sección de armadura horizontal de corte se calculará en cada una de las zonas previamente definidas en el tabique, como:

$$ A_{vh} = \dfrac{(v_n - v_c) b_w s_h}{f_y} \geq \dfrac{0{,}70 b_w s_h}{f_y} $$

(i) En la zona de formación potencial de rótula plástica:

$$ A_{vh} = \dfrac{(2{,}79\ MPa - 0{,}48\ MPa) \times 400\ mm \times 100\ mm}{420\ MPa} = 220\ mm^2 $$

$$ A_{vh} = 220\ mm^2 \geq \dfrac{0{,}70 \times 400\ mm \times 100\ mm}{420\ MPa} = 66{,}7\ mm^2 $$

Estribos para absorber el corte en la base: 2 φ12 c/100 mm

(ii) En las secciones del tabique donde no se espere la formación de rótulas plásticas, se verificó que la tensión nominal de corte no superara el menor de los siguientes valores.

- 0,20f'_c = 5,0MPa

- $1{,}10 \sqrt{f'_c} = 5{,}5\ MPa$

- 9,0 MPa

La separación de la armadura horizontal de corte s_h será la menor de:

- $\dfrac{L_w}{5} = \dfrac{7000\ mm}{5} = 1400\ mm$

- 3b_w = 3 × 400 mm = 1200 mm

- 450 mm

Nivel 4:

$$ A_{vh} = \dfrac{(1{,}80\ MPa - 0{,}885\ MPa) \times 300\ mm \times 150\ mm}{420\ MPa} = 98{,}0\ mm^2 $$

**Estribos para absorber el corte:** 2φ8 c/150 mm

**Nivel 8:**

$$ A_{vh} = \dfrac{(1{,}39\ MPa - 1{,}42\ MPa) \times 200\ mm \times 150\ mm}{420\ MPa} = -2{,}14\ mm^2 $$

$$ A_{vh} = 2{,}14\ mm^2 < \dfrac{0{,}70 \times 200\ mm \times 150\ mm}{420\ MPa} = 50\ mm^2 $$

**Estribos para absorber el corte:** 2φ6 c/150 mm

La armadura horizontal estará anclada en los extremos del tabique sismorresistente o en los elementos de borde por medio de ganchos.

**(b) Armadura vertical**

Se dispondrá una armadura vertical de corte no menor que:

(i) En la zona de potencial formación de rótulas plásticas (Z. P. R. P.) resulta:

$$ A_{vv} = \dfrac{0{,}70 b_w s_v}{f_y} = \dfrac{0{,}70 \times 400\ mm \times 450\ mm}{420\ MPa} = 300\ mm^2 $$

**Armadura vertical de corte:** φ20 c/450 mm  
(Esta armadura se cubre con la armadura dispuesta para flexión, ver página 83)

(ii) Fuera de la zona de potencial formación de rótulas plásticas resulta:

**Nivel 4:**

$$ A_{vv} = \dfrac{0{,}70 b_w s_v}{f_y} = \dfrac{0{,}70 \times 300\ mm \times 300\ mm}{420\ MPa} = 150\ mm^2 $$

**Armadura vertical para absorber corte:** φ16 c/300 mm  
(Esta armadura se cubre con la armadura dispuesta para flexión, ver página 83)

**Nivel 8:**

$$ A_{vv} = \dfrac{0{,}70 b_w s_v}{f_y} = \dfrac{0{,}70 \times 300\ mm \times 157\ mm}{420\ MPa} = 78{,}5\ mm^2 $$

*Nota de transcripción:* el original calcula el nivel 8 con b_w = 300 mm, aunque el espesor en ese nivel es de 200 mm; con 200 mm resultan 52,3 mm^2.

**Armadura vertical para absorber corte:** φ10 c/157 mm  
(Esta armadura se cubre con la armadura dispuesta para flexión, ver página 84)

La separación de la armadura vertical de corte s_v no será mayor que ninguno de los siguientes valores:

- $\dfrac{L_w}{3} = \dfrac{7000\ mm}{3} = 2333\ mm$

- 3b_w = 3 × 400 mm = 1200 mm

- 450 mm

![](figuras/fig-p112-4.jpg)

*Descripción de la figura:* cinco secciones horizontales del extremo del tabique T1X, con tres tipos de armadura transversal: armadura transversal (estribos) para controlar el pandeo de las barras longitudinales, armadura horizontal de corte (A_{vh}) y, solo en la base, estribos para confinamiento de la zona comprimida.

| Desde nivel | Hasta nivel | Espesor | Armadura longitudinal A_{sl} | Separación de barras | Estribos (pandeo) | A_{vh} (corte) | En zona de empalmes se colocará |
|---|---|---|---|---|---|---|---|
| +29,5 m | +32,5 m | 0,20 m | 26 φ16 + 28 φ12 | 270 mm | φ6 c/140 mm | 2 φ6 c/150 mm | – |
| +25,1 m | +29,5 m | 0,20 m | 54 φ20 | 270 mm | φ8 c/200 mm | 2 φ8 c/150 mm | 1 φ8 c/120 mm |
| +12,6 m | +25,1 m | 0,30 m | 84 φ20 + 22 φ25; 32 φ20 + 74 φ25 | 135 mm | φ8 c/200 mm | 2 φ8 c/150 mm | 1 φ10 c/150 mm |
| +7,0 m | +12,6 m | 0,40 m | 106 φ25 | 135 mm | φ8 c/200 mm | 2 φ12 c/150 mm | 1 φ10 c/150 mm |
| +0,0 | +7,0 m | 0,40 m | 106 φ25 | 135 mm | φ8 c/150 mm | 2 φ12 c/100 mm | 1 φ10 c/150 mm |

En el tramo inferior se agregan estribos de confinamiento φ10 c/120 mm en la zona comprimida, de 825 mm de longitud.

**Fig. 28: ESQUEMA DE VARIACIÓN DE ARMADURA TRANSVERSAL (T1X)**
