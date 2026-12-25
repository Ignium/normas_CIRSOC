# 8. Tirantes no pretensados

> **Atención: edición 2005.** Estos ejemplos aplican el CIRSOC 201-**2005** (basado en ACI 318-02), reemplazado por el CIRSOC 201-25. Los números de artículo citados son los de 2005 y no coinciden con los de 2025. También pueden haber cambiado fórmulas, coeficientes y límites: verificar cada uno en el Reglamento vigente antes de usarlo.

*Ejemplos de Aplicación del CIRSOC 201-2005 (agosto 2005), páginas 131–134.*

**Introducción**

El CIRSOC 201-2005 no contempla en forma explícita este tipo de elementos por lo que algunas expresiones han debido ser deducidas y otras tomadas de publicaciones del American Concrete Institute (ACI) que es el organismo redactor del Código ACI 318-05 que se tomó como base para el CIRSOC 201-2005.

### 8.1. Condición resistente

P_u ≤ φ · P_n = 0,90 · A_{st} · f_y (CIRSOC 201-2005, artículo 9.1.1)  
donde  
P_u = Solicitación calculada para cargas mayoradas  
φ = Coeficiente de reducción de resistencia igual a 0,90 para rotura dúctil  
P_n = Resistencia nominal (resistencia a rotura) = A_{st} · f_y  
A_{st} = Área total de armaduras  
f_y = Tensión de fluencia especificada para las armaduras

### 8.2. Carga de fisuración

P_{cr} = f'_t · A_{ch}  
donde  
f'_t = Resistencia a tracción por tracción del hormigón = f'_c^{1/2} / 3(\*)  
A_{ch} = Sección homogeneizada no fisurada: A_{ch} = A_c + n · A_{st} = A_c · (1 + n · ρ)  
A_c = Área de la sección de hormigón  
n = E_s / E_c  
E_s = Módulo de elasticidad del acero no teso = 200000 MPa  
E_c = 4700 · f'_c^{1/2} [MPa]

### 8.3. Condición de ductilidad

La condición se obtiene planteando que el acero sea capaz de resistir al menos una carga igual a 1,2 veces la carga de fisuración:

P_u = 1,2 · P_{cr} ≤ φ · P_n = 0,90 · A_{st} · f_y

Se trata de una generalización del criterio utilizado explícitamente en flexión en elementos pretensados.

(\*) El CIRSOC 201-2005 no indica valores para f'_t en forma explícita. Existen sí referencias indirectas al tratar los temas de corte y torsión. Este es el caso de 11.4.3.2 donde se indica que la fisuración por tensión principal diagonal principal de tracción se produce para una tensión igual a f'c^{1/2} / 3. Este mismo valor es citado en “Cracking of Concrete Members in Direct Tension, ACI Comité 224, ACI Journal, January-February 1986” como resistencia a tracción por tracción, por lo que se propone su adopción para el cálculo de la carga de fisuración de un tirante.

Como se trata de cuantías muy bajas se introduce la simplificación: A_{ch} ≈ A_c con lo que resulta:

A_{s mín} ≈ A_c · f'_c^{1/2} / (2 · f_y); ρ_{mín} = A_{s mín} / A_c = f'_c^{1/2} / (2 · f_y)

| f'_c [MPa] | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|
| ρ_{mín} [%] | 0,53 | 0,60 | 0,65 | 0,70 | 0,75 | 0,80 | 0,84 | 0,92 |

### 8.4. Deformaciones

El CIRSOC 201-2005 no propone expresiones para el cálculo de deformaciones en este tipo de elementos. Las expresiones que siguen han sido extraídas del artículo “Cracking in Direct Tension” publicado por el ACI Committee 224 en el Journal of the American Concrete Institute, January-February 1986 / N.º 1. Proceedings V.83

ε_m = deformación específica media del tirante = P / (E_c · A_e)

A_e = A_{ch} · (P_{cr} / P)^3 + A_{cr} · [1 – (P_{cr} / P)^3] ≤ A_g

donde  
A_e = Área efectiva de la sección. Se trata de un área media ficticia que varía desde la sección homogeneizada no fisurada cuando la carga es muy pequeña hasta A_{cr} para valores grandes de P.  
A_{cr} = n · A_{st}

∆L = Alargamiento del tirante = ε_m · L  
L = Longitud inicial del tirante

### 8.5. Predicción del ancho de fisuras

El CIRSOC 201-2005 no propone expresiones para el cálculo del ancho de fisuras. Si en algún caso fuera necesario este tipo de cálculo podrá utilizarse la expresión de Gegerly y Lutz que se transcribe a continuación. Dicha expresión figura en numerosos documentos del American Concrete Institute.

w = abertura de fisura en [mm] = (h – x) · f_s · (d_c · A)^{1/3} / [90000 · (d – x)]  
donde

$$ \left. \begin{aligned} h &= \text{altura total de la sección} \\ d &= \text{altura útil de la sección} \\ x &= \text{profundidad del eje neutro en flexión} \end{aligned} \right\} \quad \begin{aligned} &\text{Por tratarse de un caso de tracción se adopta:} \\ &(h - x) / (d - x) = 1 \end{aligned} $$

f_s = tensión de la armadura en las fisuras bajo cargas de servicio [MPa]  
d_c = distancia desde el eje de la barra a la superficie exterior del hormigón [mm]  
A = área de hormigón cobaricéntrica con las armaduras [mm^2]

En forma aproximada, y del lado seguro, puede adoptarse este área como el área de hormigón del tirante dividido el número de barras.

## Tirantes no pretensados – ejemplos

#### Ejemplo 8.I

**Enunciado:** Proyectar un tirante para las siguientes condiciones

**Materiales:**

- Hormigón: H–20 (f'_c = 20 MPa)
- Acero: ADN 420 (f_y = 420 MPa)

**Sección transversal:**

- A definir

**Estribos:**

- Recubrimiento = 0,03 m
- Diámetro: 6 mm

**Armadura longitudinal:**

- A definir

**Solicitación:**

- P_D = 550 kN; P_L = 300 kN

**Resolución:**

$$ P_u = \text{máximo entre} \begin{cases} 1{,}4 \cdot P_D = 1{,}4 \cdot 550 \text{ kN} = 770 \text{ kN} \\ 1{,}2 \cdot P_D + 1{,}6 \cdot P_L = 1{,}2 \cdot 550 \text{ kN} + 1{,}6 \cdot 300 \text{ kN} = 1140 \text{ kN} \end{cases} $$

⇒ P_u = 1140 kN

P_n = P_u / φ = 1140 kN / 0,90 = 1266,67 kN

De la condición de rotura:

A_{st} = P_n / f_y = [1266,67 kN / 420 MPa] · (1000 MN mm^2 / (kN m^2)) = 3016 mm^2

Se adopta: A_{st} = 4 d_b25 + 4 d_b20 = 3220 mm^2  
A_c = 0,25 m · 0,25 m = 0,0625 m^2 (62500 mm^2)  
ρ = A_{st} / A_c = 0,0515 > ρ_{mín} = f'_c^{1/2} / (2 · f_y) = 0,0053

#### Ejemplo 8.II

**Enunciado:** Calcular el alargamiento del tirante anterior para una condición frecuente de carga consistente en la carga permanente más el 50% de la sobrecarga máxima y considerando una longitud inicial de 6 metros.

**Resolución:**

A_e = A_{ch} · (P_{cr} / P)^3 + A_{cr} · [1 – (P_{cr} / P)^3] ≤ A_g  
donde  
A_{ch} = A_c + n · A_{st} = 0,0625 m^2 + 0,03065 m^2 = 0,09315 m^2

n = E_s / E_c = 9,52  
E_s = módulo de elasticidad del acero no teso = 200000 MPa  
E_c = 4700 · f'_c^{1/2} = 21019 MPa  
A_{cr} = n · A_{st} = 30654 mm^2 (0,03065 m^2)

P = 550 kN + 0,50 · 300 kN = 700 kN

f'_t = f'_c^{1/2} / 3 = 1,49 MPa = 1491 kN/m^2

P_{cr} = A_{ch} · f'_t = 138,87 kN

(P_{cr} / P)^3 = 0,00781

A_e = A_{ch} · (P_{cr} / P)^3 + A_{cr} · [1 – (P_{cr} / P)^3] = 0,000728 m^2 + 0,030415 m^2 =  
A_e = 0,031143 m^2 (31143 mm^2)

ε_m = P / (E_c · A_e) = [700 kN / (21019 MPa · 0,031143 m^2)] · (0,001 MN/kN) =  
ε_m = 0,00107

∆L = Alargamiento del tirante = ε_m · L = 0,0064 m = 6,4 mm

#### Ejemplo 8.III

**Enunciado:** Calcular el ancho de fisuras esperable en el tirante del Ejemplo 8.I para una condición frecuente de carga consistente en la carga permanente más el 50% de la sobrecarga máxima.

**Resolución:**

w = abertura de fisura en [mm] = f_s · (d_c · A)^{1/3} / 90000

donde

![](figuras/fig-p134-1.jpg)

*Descripción de la figura:* sección cuadrada del tirante con 8 barras (4 en las esquinas y 4 en el centro de cada cara, de menor diámetro) y un estribo cerrado. La distancia desde la cara exterior hasta el eje de la barra de esquina es 55,4 mm.

f_s = P / A_{st} =  
f_s = [700 kN / 3220 mm^2] · (1000 MN mm^2 / (kN m^2)) =  
f_s = 217,39 MPa

d_c = gráficamente = 55,4 mm  
A = 62500 mm^2 / 8 = 7812,5 mm^2

w = 217,39 MPa · (55,4 mm · 7812,5 mm)^{1/3} / 90000  
w = 0,18 mm

Si por cualquier motivo hubiera que limitar el ancho de fisuras a un valor menor que el anterior puede recurrirse a:

a) Refinar el cálculo  
b) Aumentar la sección de acero de modo de bajar el valor de f_s  
c) Disminuir la sección de hormigón  
d) Disminuir el diámetro nominal de la armadura
