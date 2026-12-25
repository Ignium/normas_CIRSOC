# 3.4. Ejemplo 4. El edificio del ejemplo 3, ubicado sobre una escarpa

> **Atención: edición 2005.** Esta guía aplica el CIRSOC 102-**2005** (basado en ASCE 7-98), reemplazado por el CIRSOC 102-25. Los números de artículo, tabla, figura y expresión citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado las velocidades básicas, los factores y los coeficientes de presión: verificar cada uno en el Reglamento vigente antes de usarlo.

*Guía para el uso del CIRSOC 102-2005 (julio 2005), páginas 43–45.*

En este ejemplo, se determinarán las presiones dinámicas para el mismo edificio del Ejemplo 3, pero ubicado ahora sobre una escarpa. Las presiones de diseño para el SPRFV, y para los componentes y revestimientos se pueden determinar en forma análoga al Ejemplo 3, una vez que las presiones dinámicas q_z y q_h son conocidas.

Los datos disponibles son:

Ubicación: Ciudad de la Provincia de Buenos Aires.  
Topografía: Escarpa, como se muestra en Fig.3.8.  
Terreno: Suburbano.  
Dimensiones: 30 m x 60 m en planta.  
Altura de la cubierta: 47 m, con 1,0 m de parapeto adicional.  
Cubierta plana.  
Configuración Estructural: Pórticos de hormigón armado en ambas direcciones. Las losas de entrepisos y de cubierta se comportan como rígidas en su plano.  
Frecuencia natural fundamental mayor que 1 Hz.  
Revestimientos: Montantes para paneles vidriados de 3,3 m de luz entre losas, y espaciados 1,50 m.  
Los paneles de vidrio poseen 1,50 m de ancho y 1,65 m de altura (típicos).

**Exposición, clasificación del edificio y velocidad básica del viento:**

Como en el Ejemplo 3: Exposición B  
Categoría II  
V = 46 m/s

**Presiones dinámicas**

La expresión para la presión dinámica es:

q_z = 0,613 K_z K_{zt} K_d V^2 I (N/m^2)

Para este ejemplo, K_z se obtiene de la Tabla 5 y K_{zt} se determina usando la Figura 2, K_d = 0,85 se obtiene de la Tabla 6, I = 1,0 para la categoría II y V = 46 m/s.

![](figuras/fig-p044-1.jpg)

*Descripción de la figura:* escarpa de altura H = 24 m con el viento desde la izquierda, subiendo. El tramo desde la media altura (H/2) hasta la cresta mide L_h = 30 m en horizontal. El edificio, de 30 m de ancho y 48 m de altura, está en la parte alta, a x = 15 m de la cresta.

**Notas:**

1.- L_h se mide desde media altura hasta el tope de la pendiente.  
2.- La distancia x se toma hasta el frente del edificio como valor conservativo.

**Figura 3.8. Edificio de oficinas sobre una escarpa.**

**Determinación de K_{zt}**

El efecto topográfico de escarpa se aplica solamente cuando el terreno a barlovento está libre de obstáculos topográficos hasta una distancia igual a 100H ó 3000 m, la que sea menor. Para este ejemplo, se admite que no existen tales obstáculos en una distancia de 2400 m.

Para entrar en la Figura 2 de este Reglamento:

H = 24 m  
L_h = 30 m  
x = 15 m

Dado que H/L_h = 0,8 > 0,5 debe usarse, según Nota 2 de la Figura 2: H/L_h = 0,5, con lo cual resulta L_h = 2H = 48 m.

El edificio se ubica en una escarpa bidimensional.

Para exposición B de la Figura 2 K_1 =(0,75)(0,5)= 0,38

Para x/L_h = 0,31 de la Figura 2 K_2 =[1-0,31/4]= 0,92

K_3 = e^{–2,5 z/L_h} (valores en la Tabla de la Figura 2, para z)

K_{zt} = (1 + K_1 K_2 K_3)^2 (expresión 2 de este Reglamento)

q_z = 0,613 K_z K_{zt} 0,85 x 46^2 x 1,0

**Presiones dinámicas (N/m^2)**

| Altura (m) | K_z | z/L_h ⁽*⁾ | K_3 | K_{zt} | q_z (N/m^2) |
|---|---|---|---|---|---|
| 0-5 | 0,59 ⁽**⁾ | 0,05 | 0,89 | 1,72 | 1119 |
| 10 | 0,72 | 0,16 | 0,68 | 1,53 | 1215 |
| 15 | 0,81 | 0,26 | 0,53 | 1,41 | 1259 |
| 25 | 0,93 | 0,42 | 0,35 | 1,26 | 1292 |
| 35 | 1,03 | 0,63 | 0,20 | 1,15 | 1306 |
| h = 47 | K_h = 1,12 | 0,85 | 0,13 | 1,09 | 1346 |

**Notas:** ⁽*⁾ z se toma en la mitad de cada rango de altura, por cuanto no es conservativo adoptar la altura máxima de cada rango. Se debe notar que L_h = 2H = 48 m.

⁽**⁾ K_z = 0,59 para SPRFV, para C&R K_z = 0,72

**Efecto de escarpa**

Las presiones dinámicas q_z se comparan con los valores del Ejemplo 3 para verificar el efecto de escarpa. El incremento de las presiones dinámicas no se traduce directamente en un incremento de las presiones de diseño, este tema se aclara más adelante.

**Presiones dinámicas q_z (N/m^2)**

| Altura (m) | Terreno Homogéneo, Ejemplo 3 | Escarpa, Ejemplo 4 | Incremento (%) |
|---|---|---|---|
| 0-5 | 650 ⁽*⁾ | 1119 | 72 |
| 10 | 794 | 1215 | 53 |
| 15 | 893 | 1259 | 41 |
| 25 | 1025 | 1292 | 26 |
| 35 | 1136 | 1306 | 15 |
| 47 (cubierta) | 1235 | 1346 | 9 |

**Notas:** ⁽*⁾ Válido solo para SPRFV, para C&R el valor es 794.

Para el SPRFV, las presiones en la pared a barlovento se aumentan en los porcentajes que se muestran tabulados a las distintas alturas; sin embargo, las presiones en las paredes a sotavento, laterales y cubierta, y la presión interna aumentarán un 10 %, por cuanto éstas son controladas por la presión dinámica a la altura de cubierta q_h.

Para componentes y revestimientos las presiones negativas de diseño (actuando hacia afuera) también aumentarán solamente un 12 %.

> **Nota de transcripción:** la tabla anterior da para la altura de cubierta un incremento del 9 %, no del 10 % ni del 12 % que se mencionan en estos párrafos.
