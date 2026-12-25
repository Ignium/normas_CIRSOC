# Ejemplo 7. Unión soldada sometida a corte y flexión

> Ejemplos oficiales de la **misma edición** que el Reglamento (2018). Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde el Reglamento. En las citas, las expresiones se escriben con guion («Ec. (D.2-1)») y en el Reglamento con punto: (D.2.1).

*Ejemplos de Aplicación del CIRSOC 301-2018 (julio 2018), páginas 33–34.*

**EJEMPLO N°7**

Unión soldada sometida a corte y flexión.  
Aplicación Capítulos C y J.

**Enunciado**

Verificar la unión del perfil ángulo 102x102x9.5 mm soldado al ala del PNI 200. El perfil ángulo está solicitado a una carga P_u = 55 kN ubicada a una distancia e =50 mm del borde externo del ala del PNI (ver Figura Ej.7-1). Los perfiles tienen acero de F_y = 235 MPa y F_u= 370 MPa. El tipo de soldadura es de filete con electrodo de tensión F_{EXX}=480 MPa.

![](figuras/fig-p033-1.jpg)

*Descripción de la figura:* ángulo L 101,6×101,6×9,5 soldado al ala (11,3 mm de espesor) de un PNI 200 con dos filetes verticales de lado 7,5 mm y 100 mm de largo, uno en cada borde del ángulo. La carga $P_u$ actúa a la distancia $e$ del borde externo del ala. Planta y vistas A-A y B-B.

**Figura Ej. 7-1**

De acuerdo a la Sección C.2.1 se determinan las solicitaciones requeridas para la unión soldada.

El momento M_u = P_u. e = 55 x 5 x 10^{-2} = 2,75 kNm.  
y el corte V_u = P_u = 55 kN.

De acuerdo a la Figura Ej.7-1 el espesor del ala del PNI es t_p = 1,13 cm y el espesor del ala del ángulo es t_a = 0,95 cm. Por lo tanto, de acuerdo a tabla J.2-4 el lado mínimo de la soldadura de filete es d_{min} = 5 mm.  
El lado máximo es de acuerdo a Sección J.2.2(b): d_{max}= 9,5 – 2 = 7,5 mm  
Se supone un lado unitario d = 1cm.

De acuerdo a Sección J.2.2(a) el área efectiva de la soldadura (A_w) es igual a la longitud efectiva (L_s) del filete por el espesor efectivo de garganta (e_g). Entonces:

A_{we} = e_g. L_s, con e_g = 0,707. d = 0,707 x 1 = 0,707 cm, y L_s = 10 cm.  
A_{we} = 0,707 x 10 x 2 = 14,4 cm^2.

*Nota de transcripción:* la cuenta da 14,14 cm².


El Momento Resistente elástico de la soldadura (S_w) es:

$$ S_{w} = \dfrac{0{,}707 \times (10)^{2}}{6} \times 2 = 23{,}57 \text{ cm}^{3} $$

De acuerdo a Sección J.1.1., utilizando el Análisis Elástico Lineal se determinan las tensiones en la soldadura:

$$ f_{V} = 1{,}5 \cdot \dfrac{V_{u} \cdot 10}{A_{w}} = 1{,}5 \times \dfrac{55 \times 10}{14{,}14} = 58{,}35 \text{ MPa.} $$

$$ f_{M} = \dfrac{M_{u}}{S_{w}} = \dfrac{2{,}75 \times 10^{3}}{23{,}57} = 116{,}67 \text{ MPa.} $$

La tensión combinada resulta

$$ f = \sqrt{f_{V}^{2} + f_{M}^{2}} = \sqrt{58{,}35^{2} + 116{,}67^{2}} = 130{,}45 \text{ MPa} \qquad \text{para un cordón de } d = 1 \text{ cm} $$

De acuerdo a Sección J.2.4. la Resistencia de Diseño de la soldadura es:

R_d = φ. F_{nw}. A_{we}. 0,1 (Ej.7-1)

El tipo de soldadura utilizada es (Sección J.2)de filete con fuerza de corte en el área efectiva. El factor de resistencia (φ) y la resistencia nominal(F_{nw}) se obtiene de la Tabla J.2-5:

φ = 0,60 y F_{nw} = 0,60. F_{EXX}

Para F_{EXX} = 480 MPa, F_{nw}= 0,60 x 480 = 288 MPa

La Resistencia de Diseño para 1 cm^2 resulta: R_d = 0,60 x 288 x 0,1 = 17,3 kN/cm^2

El lado de filete necesario (d_{nec}) es:

$$ \dfrac{f}{R_{d}} \cdot 10^{-1} = \dfrac{130{,}45}{17{,}3} \times 10^{-1} = 0{,}75 \text{ cm} $$

Se adopta d = 7,5 mm

5 mm < d =7,5 mm = 7,5 mm (Verifica dimensiones mínimas y máximas)
