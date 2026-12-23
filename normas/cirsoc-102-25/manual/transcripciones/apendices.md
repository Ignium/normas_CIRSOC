=== p247C1
**Figura C AB.4.2-1. Velocidad básica de viento para condiciones de servicio**

{{IMG}}

*Descripción de la figura:* mapa de la República Argentina con curvas de igual velocidad básica, en m/s, para un intervalo medio de recurrencia de 50 años. Valores rotulados en las curvas: 36; 38; 40; 42; 44; 46; 48; 50; 52; 54; 56; 58; 60; 62; 64; 66. Lectura aproximada: el mínimo (36) está en el noroeste (zona de Salta y Jujuy); los valores crecen hacia el sur y el este, y el máximo (66) está en la costa patagónica central (zona de Comodoro Rivadavia). Hay un mínimo local (46) en la zona de Buenos Aires. Valores zonales rotulados fuera de las curvas: 45 en el noreste (Misiones) y 60 en Tierra del Fuego.

| Intervalo medio de recurrencia (años) | Factor de conversión |
|---|---|
| 500 | 1,23 |
| 200 | 1,14 |
| 100 | 1,07 |
| 50 | 1,00 |
| 25 | 0,93 |
| 10 | 0,84 |
| 5 | 0,78 |

Notas:

1. Los valores se refieren a velocidad de ráfaga de 3 segundos en m/s a 10 m sobre el terreno para Categoría de Exposición C y están asociadas con una probabilidad anual de 0,02.
2. Es aplicable la interpolación lineal entre contornos de velocidades del viento.
3. Islas y áreas costeras fuera del último contorno se deben usar este último contorno de velocidad del viento del área costera.
4. Los terrenos montañosos, quebradas, promontorios marinos y regiones especiales de viento se deben examinar para condiciones inusuales de viento.

=== p250R11
**Tabla C.2-1. Pasos para determinar cargas de viento sobre SPRFV de edificios de baja altura**

| Paso | Descripción |
|---|---|
| 1 | Establecer la categoría de riesgo del edificio, ver Tabla 1.14-1. |
| 2 | Determinar la velocidad básica de viento, $V$, para la categoría de riesgo aplicable, ver Figuras 1.5-1 A-D. |
| 3 | Determinar los parámetros de carga de viento:<br>• Factor de direccionalidad del viento, $K_d$, ver artículo 1.6 y Tabla 1.6-1.<br>• Categoría de exposición B, C o D, ver artículo 1.7.<br>• Factor topográfico, $K_{zt}$, ver artículo 1.8 y Figura 1.8-1.<br>• Factor de altitud, $K_e$, ver artículo 1.12 y Tabla 1.12-1.<br>• Clasificación de cerramientos, ver artículo 1.10.<br>• Coeficiente de presión interna, $(GC_{pi})$, ver artículo 1.11 y Tabla 1.11-1. |
| 4 | Determinar el coeficiente de exposición para la presión dinámica, $K_z$ o $K_h$, ver Tabla 1.13-1. |
| 5 | Determinar la presión dinámica, $q_z$, o $q_h$, de la expresión (1.13-1). |
| 6 | Determinar el coeficiente de presión externa, $(GC_{pf})$, para cada caso de carga usando el artículo C.3.2 para cubiertas a dos aguas y cubiertas planas.<br>**Nota para el usuario:** Ver la Figura C AC.3-3 para obtener lineamientos referidos a cubiertas a cuatro aguas. |
| 7 | Calcular la presión de viento, $p$, de la expresión (C.3-1). |

=== p251R1
$$ p = q_h\,[(GC_{pf}) - (GC_{pi})] \quad (\text{N/m}^2) \tag{C.3-1} $$

=== p256R1
$$ p_p = q_p\,(GC_{pn}) \quad (\text{N/m}^2) \tag{C.3-2} $$

=== p258R1
**Figura AC.3-1. Coeficientes de presión externa, $(GC_{pf})$. Sistema principal resistente a la fuerza del viento. $h \le 20$ m. Paredes y cubiertas a dos aguas. Edificios bajos cerrados, parcialmente cerrados y parcialmente abiertos**

{{IMG}}

*Descripción de la figura:* dos perspectivas de un edificio bajo con cubierta a dos aguas, con las superficies numeradas a partir de la esquina de barlovento. Superficies 1 (pared lateral de barlovento), 2 y 3 (faldones de barlovento y de sotavento) y 4 (pared lateral de sotavento); en el Caso 2, además, 5 (pared de hastial de barlovento) y 6 (pared de hastial de sotavento). Las superficies con E (1E, 2E, 3E, 4E) son la franja de ancho $2a$ junto a la esquina de barlovento; 5E y 6E son las franjas de ancho $a$ de las paredes de hastial. El rango de direcciones del viento va, en el Caso 1, de la perpendicular a la pared 1 hasta la diagonal hacia la esquina de barlovento; en el Caso 2, de la perpendicular a la pared de hastial 5 (paralela a la cumbrera) hasta la misma diagonal.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. **Excepción:** Para edificios con $0° \le \theta \le 7°$ y una menor dimensión horizontal superior a 90 m, la dimensión $a$ debe ser limitada a un máximo de $0{,}8h$.
- $h$ = altura media de la cubierta, en metros, excepto para $\theta \le 10°$, en que se deberá usar la altura del alero.
- $\theta$ = ángulo del plano de la cubierta con la horizontal, en grados.

**CASO 1.** Columnas: superficie del edificio.

| Ángulo de la cubierta $\theta$ en grados | 1 | 2 | 3 | 4 | 1E | 2E | 3E | 4E |
|---|---|---|---|---|---|---|---|---|
| 0 – 5 | 0,40 | -0,69 | -0,37 | -0,29 | 0,61 | -1,07 | -0,53 | -0,43 |
| 20 | 0,53 | -0,69 | -0,48 | -0,43 | 0,80 | -1,07 | -0,69 | -0,64 |
| 30 – 45 | 0,56 | 0,21 | -0,43 | -0,37 | 0,69 | 0,27 | -0,53 | -0,48 |
| 90 | 0,56 | 0,56 | -0,37 | -0,37 | 0,69 | 0,69 | -0,48 | -0,48 |

**CASO 2.** Columnas: superficie del edificio.

| Ángulo de la cubierta $\theta$ en grados | 1 | 2 | 3 | 4 | 5 | 6 | 1E | 2E | 3E | 4E | 5E | 6E |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 – 90 | -0,45 | -0,69 | -0,37 | -0,45 | 0,40 | -0,29 | -0,48 | -1,07 | -0,53 | -0,48 | 0,61 | -0,43 |

Notas:

1. Los signos más y menos significan presiones que actúan hacia y desde las superficies, respectivamente.
2. Para valores de $\theta$ distintos a los mostrados, se permite la interpolación lineal.

=== p259R1
**Figura AC.3-2. Coeficientes de presión externa, $(GC_{pf})$. Casos de carga torsional para el sistema principal resistente a la fuerza del viento. $h \le 20$ m. Paredes y cubiertas a dos aguas. Edificios bajos cerrados, parcialmente cerrados y parcialmente abiertos**

{{IMG}}

*Descripción de la figura:* las mismas perspectivas de la Figura AC.3-1, para los casos torsionales. Caso 3: la mitad del edificio alejada de la esquina de barlovento, en la longitud $L$ (a partir de $0{,}5L$), lleva las superficies 1T, 2T, 3T y 4T; el resto conserva las superficies 1 a 4 y 1E a 4E, estas últimas de ancho $2a$. Caso 4: la mitad de cada pared de hastial alejada de la esquina de barlovento, en el ancho $B$ (a partir de $0{,}5B$), lleva las superficies 5T (barlovento) y 6T (sotavento); 5E y 6E tienen ancho $a$, y 1E a 4E, ancho $2a$.

Notación:

- $a$ = 10 % de la menor dimensión horizontal o $0{,}4h$, lo que sea menor, pero no menos del 4 % de la menor dimensión horizontal o 1 m. **Excepción:** Para edificios con $0° \le \theta \le 7°$ y una menor dimensión horizontal superior a 90 m, la dimensión $a$ debe ser limitada a un máximo de $0{,}8h$.
- $h$ = altura media de la cubierta, en metros, excepto para $\theta \le 10°$, en que se deberá usar la altura del alero.
- $\theta$ = ángulo del plano de la cubierta con la horizontal, en grados.

**CASO 3.** Columnas: superficie del edificio.

| Ángulo de la cubierta $\theta$ en grados | 1T | 2T | 3T | 4T |
|---|---|---|---|---|
| 0 – 5 | 0,10 | -0,17 | -0,09 | -0,07 |
| 20 | 0,13 | -0,17 | -0,12 | -0,11 |
| 30 – 45 | 0,14 | 0,05 | -0,11 | -0,09 |
| 90 | 0,14 | 0,14 | -0,09 | -0,09 |

**CASO 4.** Columnas: superficie del edificio.

| Ángulo de la cubierta $\theta$ en grados | 5T | 6T |
|---|---|---|
| 0 – 90 | 0,10 | -0,07 |

Notas:

1. Los signos más y menos significan presiones que actúan hacia y desde las superficies, respectivamente.
2. Para valores de $\theta$ distintos a los mostrados, se permite la interpolación lineal.

=== p260C1
**Figura C AC.3-1. Ilustración de la aplicación de carga en la Figura AC.3-1**

{{IMG}}

*Descripción de la figura:* ocho perspectivas de un edificio a dos aguas, cuatro para el «CASO 1. ESCENARIOS BÁSICOS» y cuatro para el «CASO 2. ESCENARIOS BÁSICOS». En cada una, una esquina distinta es la de barlovento y las superficies se numeran a partir de ella: 1 a 4 y 1E a 4E en el Caso 1; en el Caso 2, además, 5 y 5E en la pared de hastial de barlovento y 6 y 6E en la de sotavento. Se indican el rango de direcciones del viento y los lados de barlovento y sotavento.

=== p261C1
**Figura C AC.3-2. Cargas de Viento No-Estacionarias sobre edificios bajos para una dirección del viento determinada**

{{IMG}}

*Descripción de la figura:* arriba, un edificio bajo con sensores de presión en la cubierta y las paredes, la carga local en correas y en pórticos y la presión instantánea típica en un punto, en función del tiempo; el viento varía en azimut. Al centro, un pórtico con las presiones instantáneas, que se combinan por «simulación por computadora de líneas de influencia estructurales». Abajo, los resultados en función del tiempo: momento flexor instantáneo (máximo $M_{MAX}$), fuerza horizontal instantánea o corte (máximo $V_{MAX}$) y fuerza de levantamiento instantánea (máximo $T_{MAX}$).

=== p262C1
**Figura C AC.3-3. Aplicación de cargas para edificios bajos con techo a cuatro aguas**

{{IMG}}

*Descripción de la figura:* dos perspectivas de un edificio con techo a cuatro aguas. En el Caso de Carga 1, superficies 1 (pared de barlovento), 2 (faldón de barlovento), 3 (faldón de sotavento) y 4 (pared de sotavento), con las superficies 1E a 4E en la franja de ancho $2a$ junto a la esquina de barlovento; los faldones de los extremos se dividen en una parte 2 y una parte 3. En el Caso de Carga 2 se agregan las paredes de los extremos: 5 y 5E (barlovento) y 6 y 6E (sotavento), con 5E y 6E de ancho $a$.

Notas:

1. Adaptar la carga que se muestra en la Figura AC.3-1 para edificios con techo a cuatro aguas como se muestra. Para una pendiente de techo a cuatro aguas determinada, use los coeficientes de techo de la tabla del Caso 1 para el Caso de carga 1 y el Caso de carga 2.
2. El corte horizontal total no debe ser menor que el determinado despreciando las fuerzas del viento en las superficies del techo.
