# 1. Combinación y mayoración de acciones

> **Atención: edición 2005.** Estos ejemplos aplican el CIRSOC 201-**2005** (basado en ACI 318-02), reemplazado por el CIRSOC 201-25. Los números de artículo citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplos de Aplicación del CIRSOC 201-2005 (agosto 2005), páginas 1–6.*

### 1.1. Requerimientos básicos de resistencia

El CIRSOC 201-2005, artículo 9.1.1, requiere que las estructuras y los elementos estructurales deben verificar en cualquier sección la desigualdad:

Resistencia de diseño ≥ Resistencia requerida  
φ · S_n ≥ U  
donde  
U = Resistencia requerida. Se obtiene por combinación de los efectos de las cargas mayoradas. En general se la calcula a partir de combinaciones de solicitaciones calculadas para cargas mayoradas por lo que un mismo grupo de cargas puede dar lugar a diferentes resistencias requeridas.  
S_n = Resistencia nominal. Es la resistencia teórica obtenida para los valores especificados de resistencia de los materiales.  
φ = Factor de reducción de la resistencia. Se trata de un coeficiente que adopta diferentes valores (entre 0,90 y 0,65). El valor de φ tiene en consideración varias situaciones, entre ellas la ductilidad prevista para la rotura. A mayor ductilidad prevista, mayor valor de φ.

### 1.2. Resistencia requerida

#### 1.2.1. Resumen del Reglamento CIRSOC 201-2005

El CIRSOC 201-2005, artículo 9.2.1, exige, para estados que no incluyan la acción de sismos, el estudio de las siguientes combinaciones de efectos de cargas y/o acciones mayoradas:

- U = 1,4 · (D + F) (9-1)
- U = 1,2 · (D + F + T) + 1,6 · (L + H) + 0,5 · (L_r ó S ó R) (9-2)
- U = 1,2 · D + 1,6 · (L_r ó S ó R) + (f_1 · L ó 0,8 · W) (9-3)
- U = 1,2 · D + 1,6 · W + f_1 · L + 0,5 · (L_r ó S ó R) (9-4)
- U = 0,9 · D + 1,6 · W + 1,6 · H (9-6)

donde

D = Cargas permanentes o las solicitaciones producidas por ellas  
F = Cargas debidas al peso y presión de fluidos con densidades y presiones bien definidas y alturas máximas controlables o las solicitaciones producidas por ellas  
H = Cargas debidas al peso y presión lateral del suelo, del agua en el suelo u otros materiales o las solicitaciones producidas por ellas  
L = Sobrecargas o las solicitaciones producidas por ellas  
L_r = Sobrecargas en las cubiertas o las solicitaciones producidas por ellas  
R = Cargas provenientes de la lluvia o las solicitaciones producidas por ellas  
S = Cargas de nieve o las solicitaciones producidas por ellas

T = Solicitaciones de coacción y efectos provenientes de la contracción ó expansión resultante de las variaciones de temperatura, fluencia lenta de los materiales componentes, contracción, cambios de humedad y asentamientos diferenciales o sus combinaciones  
W = Cargas de viento o las solicitaciones producidas por ellas

- En las ecuaciones (9-3) y (9-4), el factor de carga f_1 se podrá reducir a 0,5 excepto en el caso de garages, playas de estacionamiento y para lugares de concentración de público donde la sobrecarga sea mayor a 5,0 kN/m^2, donde dicho factor de carga deberá ser igual a 1.
- En las ecuaciones (9-4) y (9-6) el factor de carga 1,6 que se aplica a W puede reemplazarse por 1,3 siempre que la carga de viento W no haya sido reducida por un factor de direccionalidad.
- En la ecuación (9-6) el factor de carga 1,6 que se aplica a H puede anularse si la acción estructural debida a H contrarresta o neutraliza la acción debida a W. Cuando la presión lateral del suelo contribuya a resistir las acciones estructurales debidas a otras fuerzas, ella no debe ser incluida en H sino en la resistencia de diseño.
- Los efectos de cargas con impacto deben ser incluidos en L (artículo 9.2.2).
- Las estimaciones de los asentamientos diferenciales, la fluencia lenta, la contracción por fraguado, la expansión de hormigones de contracción compensada y los cambios de temperatura, se deben fundamentar a través de una evaluación realista de la ocurrencia de tales efectos durante la vida útil de la estructura (artículo 9.2.3).
- Para estructuras ubicadas en zonas inundables deben incluirse las acciones provenientes de la acción de la inundación y las combinaciones de carga que correspondan (artículo 9.2.4).
- Para el dimensionamiento de las zonas de anclaje de elementos postesados se debe aplicar un factor de carga de 1,2 a la máxima fuerza del gato de tesado (artículo 9.2.5).

#### 1.2.2. Simplificaciones

En una cantidad muy grande de situaciones se verifica que no es necesario considerar acciones F, H, R, S y T (fluidos, suelos, lluvia, nieve, temperatura, ......) por lo que las ecuaciones anteriores se simplifican bastante. Del lado seguro, la simplificación puede ser aún mayor si se aceptan iguales factores de carga para L_r y para L adoptándose en cada caso el correspondiente al máximo de cada combinación (en un caso el máximo corresponde a L_r y en otros a L). Aplicando la totalidad de las simplificaciones anteriores se llega a la tabla siguiente:

| Cargas consideradas | Resistencia requerida | Ecuación original |
|---|---|---|
| Cargas permanentes (D) y Sobrecargas (L y L_r) | 1,4 · D | (9-1) |
| Cargas permanentes (D) y Sobrecargas (L y L_r) | 1,2 · D + 1,6 · L | (9-2) |
| Cargas permanentes (D), Sobrecargas (L y L_r) y Viento (W) | 1,2 · D + 1,6 · L + 0,8 · W | (9-3) |
| Cargas permanentes (D), Sobrecargas (L y L_r) y Viento (W) | 1,2 · D + 1,0 · L + 1,6 · W | (9-4) |
| Cargas permanentes (D), Sobrecargas (L y L_r) y Viento (W) | 0,9 · D + 1,6 · W | (9-6) |

### 1.3. Procedimientos para el cálculo de la resistencia requerida

#### 1.3.1. Cálculo de solicitaciones en vigas y losas armadas en una dirección mediante los coeficientes dados en 8.3.3 del CIRSOC 201-2005

Este método de cálculo aproximado de momentos utiliza una carga única w_u [kN/m] en cada tramo. Para obtener w_u se calculan tramo a tramo los valores de (9-1) y (9-2) y se adopta en cada caso el mayor.

#### 1.3.2. Cálculo de sistemas de losas mediante:

##### 1.3.2.1. Método directo

Para el cálculo del momento estático total de cada tramo (M_o) el método utiliza una carga única q_u [kN/m^2] en cada tramo (artículo 13.6.2.2). Para obtener q_u se calculan tramo a tramo los valores de (9-1) y (9-2) y se adopta en cada caso el mayor.

Para el cálculo del momento a transferir a las columnas intermedias las cargas permanentes de diseño (q_{Du}) se obtienen utilizando un factor de carga de 1,2 y las sobrecargas de diseño (q_{Lu}) se calculan aplicando un factor de carga de 1,6.

##### 1.3.2.2. Método del pórtico equivalente

Cuando la sobrecarga sea variable pero no supere ¾ de la carga permanente o bien cuando la naturaleza de la sobrecarga sea tal que todas las losas se carguen en forma simultánea, se permite suponer que los momentos máximos mayorados en todas las secciones se producen con la sobrecarga total mayorada actuando en todo el sistema de losas (artículo 13.7.6.2). En este caso se calcula q_u tramo a tramo como se ha comentado en el punto anterior.

En caso contrario se deberán calcular las cargas q_{Du} y q_{Lu} y aplicarlas según se indica en el artículo 13.7.6.3.

#### 1.3.3. Caso general

En un caso general que incluya incluso fuerzas horizontales, seguramente convendrá calcular las solicitaciones para cada una de las cargas sin mayorar y luego aplicar los factores de carga en el momento de hacer las superposiciones. En estos casos podrán existir diferentes arreglos de la sobrecarga de modo de producir los máximos efectos en las diferentes secciones críticas (p.e. máximos en tramos y en apoyos de vigas continuas). En otras palabras, en el caso más general no existirá un único estado correspondiente a la sobrecarga.

A pesar de que en la ecuación (9-6) los efectos de las acciones laterales están precedidos de un signo más, el espíritu de la ecuación es minorar los efectos de las cargas permanentes y utilizar los valores de W que se opongan a los de las cargas permanentes.

En aquellos casos en que el peso y o la presión del terreno (p.e. el empuje activo) tengan un efecto favorable debe considerarse incluso si su propia existencia puede asegurarse y, en caso de que esto no fuera posible, deberá utilizarse un valor conservador y aún nulo de dicho efecto.

## Combinación y mayoración de acciones – ejemplos

#### Ejemplo 1.I

**Enunciado:** Calcular la resistencia requerida en la sección de encuentro del fuste del tanque elevado de la figura con la base de fundación para:

![](figuras/fig-p005-1.jpg)

*Descripción de la figura:* tanque elevado visto de frente. Cuba en la parte superior, con fondo en forma de tronco de cono; fuste vertical de sección constante y base de fundación ensanchada. No tiene cotas.

Peso hormigón cuba + fuste = 2500 kN ⇒ P_D = 2500 kN

Peso agua = 1800 kN ⇒ P_F = 1800 kN

Sobrecarga sobre tapa = 20 kN ⇒ P_{Lr} = 20 kN

Fuerza horizontal por viento = 49,2 kN ⇒ V_W = 49,2 kN

Momento por viento = 698,4 kNm ⇒ M_W = 698,4 kNm

**Resolución:**

| Combinación | Ecuación | Axial [kN] | Momento [kNm] | Corte [kN] |
|---|---|---|---|---|
| U = 1,4 · (D + F) | (9-1) | 6020,00 | 0,00 | 0,00 |
| U = 1,2 · (D + F) + 0,5 · L_r | (9-2) | 5170,00 | 0,00 | 0,00 |
| U = 1,2 · D + 1,6 · L_r + 0,8 · W | (9-3) | 3032,00 | 558,72 | 39,36 |
| U = 1,2 · D + 1,6 · W + 0,5 · L_r | (9-4) | 3010,00 | 1117,44 | 78,72 |
| U = 0,9 · D + 1,6 · W | (9-6) | 2250,00 | 1117,44 | 78,72 |

#### Ejemplo 1.II

**Enunciado:** Calcular la carga uniforme total mayorada q_u [kN/m^2], a utilizar en el cálculo de la losa de la figura, para cada uno de los tres casos que se proponen en el siguiente cuadro.

![](figuras/fig-p006-1.jpg)

*Descripción de la figura:* planta de una losa cuadrada con vigas en los cuatro bordes y una columna en cada esquina. No tiene cotas.

| Carga | Caso 1 | Caso 2 | Caso 3 |
|---|---|---|---|
| D [kN/m^2] | 4,30 | 4,30 | 4,30 |
| L [kN/m^2] | 2,00 | 5,20 | 0,00 |
| L_r [kN/m^2] | 0,00 | 0,00 | 1,00 |

**Resolución:**

Valores de q_u [kN/m^2]. En negrita, los que el original recuadra (el mayor de cada caso):

| Combinación | Ecuación | Caso 1 (f_1 = 0,5) | Caso 2 (f_1 = 1) | Caso 3 (f_1 = 0,5) |
|---|---|---|---|---|
| U = 1,4 · D | (9-1) | 6,02 | 6,02 | 6,02 |
| U = 1,2 · D + 1,6 · L + 0,5 · L_r | (9-2) | **8,36** | **13,48** | 5,66 |
| U = 1,2 · D + 1,6 · L_r + f_1 · L | (9-3) | 6,16 | 10,36 | **6,76** |
| U = 1,2 · D + f_1 · L + 0,5 · L_r | (9-4) | Decide siempre (9-2) | Decide siempre (9-2) | Decide siempre (9-2) |
| U = 0,9 · D | (9-6) | Decide siempre (9-1) | Decide siempre (9-1) | Decide siempre (9-1) |
