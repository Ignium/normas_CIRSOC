---
name: inpres-cirsoc-103-1-18
description: Reglamento Argentino para Construcciones Sismorresistentes INPRES-CIRSOC 103 Parte I, Construcciones en general, edición julio 2018, con sus Comentarios. Usar para calcular o verificar la acción sísmica sobre construcciones en Argentina. Por ejemplo, zona sísmica por departamento, clasificación del sitio, grupo de destino y factor de riesgo, espectro de diseño, C_a y C_v, corte basal, método estático, análisis modal espectral, período fundamental, factores R, C_d y Ω_0, distorsión de piso, regularidad en planta y altura, torsión accidental, efecto P-Delta, juntas sísmicas, combinaciones de carga con sismo, licuación de suelos, arriostramiento de fundaciones, componentes no estructurales o refuerzo de construcciones existentes. También para citar artículos, tablas o expresiones de la Parte I del INPRES-CIRSOC 103-2018. No incluye el detallado sismorresistente de cada material (Partes II a V).
---

# INPRES-CIRSOC 103 Parte I-2018 — Reglamento Argentino para Construcciones Sismorresistentes. Construcciones en general

Esta carpeta contiene el texto de la Parte I del Reglamento INPRES-CIRSOC 103, edición julio 2018, y de sus Comentarios, en Markdown. Hay un archivo por capítulo, con las tablas en Markdown, las ecuaciones en LaTeX y las figuras como imagen con su descripción.

## Cómo consultar

1. **Primero abrir `INDICE.md`.** Tiene la tabla de capítulos, el archivo de cada uno, un resumen y la lista de secciones.
2. Abrir solo el capítulo necesario en `capitulos/`. Para ir directo a un artículo, tabla o expresión, buscar su número, por ejemplo `### 6.2.3.`, `Tabla 5.1` o `\tag{6.11}`.
3. Para la zona sísmica de una localidad, buscar su departamento o partido en `capitulos/anexo-a-zonificacion-por-departamento.md`. Si dice «parte de», el departamento está repartido entre dos zonas: hay que ubicar el sitio en el mapa (Figura 2.1) o consultar el INPRES por coordenadas (art. 2.2).
4. Para símbolos usar `notacion.md`, que los agrupa por capítulo: el mismo símbolo puede cambiar de significado de un capítulo a otro. Para términos, `definiciones.md`.

## Orden habitual de un cálculo

| Paso | Dónde |
|---|---|
| Zona sísmica (0 a 4) | Anexo A y Figura 2.1 |
| Clasificación del sitio S_A a S_F y tipo espectral 1 a 3; licuación | Art. 2.3, Tabla 2.2; Anexo B |
| Grupo de destino A_o, A, B o C y factor de riesgo γ_r | Art. 2.4 |
| ¿Se exige el Reglamento completo? (zona 0) | Art. 2.5 |
| Regularidad en planta y en altura | Art. 2.6, Tablas 2.3 y 2.4 |
| Método de análisis admitido | Art. 2.7 y Tabla 2.5 |
| Espectro, C_a, C_v, T_1, T_2, T_3 | Art. 3.5, Tablas 3.1 y 3.2 |
| Peso sísmico (fracciones f_1 y f_2) | Art. 3.6, Tabla 3.3 |
| Factores R, C_d y Ω_0 | Capítulo 5, Tabla 5.1 y sus notas |
| Solicitaciones: verificación simplificada, método estático o métodos dinámicos | Capítulo 4, 6 o 7 |
| Distorsión de piso y sus límites | Art. 6.4, Tabla 6.4 |
| Torsión, P-Delta, piso débil, juntas | Capítulo 8 |
| Combinaciones de carga con sismo | Art. 3.7 |
| Diafragmas y fundaciones | Capítulo 9 |
| Componentes no estructurales, tanques, equipos, parapetos | Capítulo 10 |
| Ampliación, reforma o refuerzo de una construcción existente | Capítulo 11 |

## Reglas para responder

- **Citar siempre la fuente exacta**: artículo («art. 6.2.3»), tabla («Tabla 5.1») o expresión («expresión [6.11]»). El original numera las expresiones entre corchetes. La Tabla 2.6 está en el Anexo B.
- **Distinguir lo obligatorio de lo orientativo.** El texto del Reglamento es vinculante. Los bloques citados `> **Comentario C x.y.z.** …` y `capitulos/comentarios-anexo-cap-09-fundaciones.md` son Comentarios: explican y recomiendan, pero no son obligatorios. Decirlo explícitamente cuando se usen.
- **No inventar valores.** Usar solo los que figuran en el texto. Si algo no está, decirlo. No completar con ASCE 7, NEHRP u otras normas sin aclarar que no provienen del INPRES-CIRSOC 103.
- **Edición:** es la edición **2018**. No mezclarla con la de 1991: cambiaron los espectros, la clasificación del suelo y los factores de reducción.
- Si el resultado depende de varios requisitos (p. ej., C de [6.3] o [6.4] y sus mínimos [6.5] y [6.6]), enumerarlos todos e indicar cuál gobierna.
- **Partes II a V.** Los valores de R de la Tabla 5.1 suponen cumplir el detallado de la Parte que corresponda a cada material: II hormigón armado, III mampostería, IV acero. Esas Partes no están en esta carpeta; no dar de memoria sus requisitos.

## Puntos a tener en cuenta

- **Aceleración por zona.** La leyenda del mapa (Figura 2.1) da 0,10 g y 0,18 g para las zonas 1 y 2; la Tabla 3.1 da a_s = 0,08 y 0,15. Para calcular se usa la Tabla 3.1.
- **Zona 0.** Las Tablas 3.1 y 3.2 no dan C_a, C_v ni T_3 para la zona 0, aunque el art. 2.5.2 pide aplicar todo el Reglamento a las construcciones del grupo A_o. Señalar el faltante; no asignar valores propios.
- **Método estático.** La Tabla C 2.1 del Comentario no coincide en todo con la Tabla 2.5. Vale la Tabla 2.5.
- **Desplazamientos por respuesta en el tiempo.** La expresión [7.7] divide por R desplazamientos que el art. 7.3.4 describe ya reducidos por R; [6.17] y [7.3] no lo hacen. Advertirlo a quien la use.
- **Combinaciones.** El art. 3.7.1 da las combinaciones con sismo. Las que no incluyen sismo son las del reglamento de cada material (art. 3.7.3). Sismo y viento no se consideran simultáneos (art. 3.7.4).

## Convenciones del texto

- Los títulos aparecen como encabezados `##`/`###` con su número.
- En el texto corrido, los subíndices se escriben con `_`: `C_a`, `d_{ubk}`, `Δ_{sk}`. Las expresiones numeradas están en LaTeX con `\tag{número}`.
- Las tablas se transcribieron completas, repitiendo el valor de las celdas combinadas.
- Las figuras están en `figuras/` y cada una lleva una descripción textual (*Descripción de la figura*).
- «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.

## Archivos

| Archivo | Contenido |
|---|---|
| `INDICE.md` | Capítulos, archivos, resúmenes y secciones |
| `capitulos/cap-NN-*.md` | Capítulos 1 a 11 (Reglamento + Comentarios) |
| `capitulos/anexo-a-zonificacion-por-departamento.md` | Anexo A: zona sísmica de cada departamento |
| `capitulos/anexo-B-evaluacion-del-riesgo-de-licuacion-de-suelos.md` | Anexo B: licuación de suelos (Reglamento + Comentarios) |
| `capitulos/comentarios-anexo-cap-09-fundaciones.md` | Anexo a los Comentarios del Capítulo 9: capacidad de carga, pilotes y arriostramientos. No vinculante |
| `notacion.md` | Símbolos de cada capítulo |
| `definiciones.md` | Glosario (art. 1.5) |
| `fuente.md` | Datos de la edición, alcance y advertencias |
| `figuras/` | Figuras del Reglamento y de los Comentarios |
