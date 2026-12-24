---
name: cirsoc-301-18
description: Reglamento Argentino de Estructuras de Acero para Edificios CIRSOC 301, edición julio 2018 (basado en ANSI/AISC 360-10, LRFD), con sus Comentarios. Usar para diseñar, calcular o verificar estructuras de acero laminado o armado en Argentina. Por ejemplo, tracción, compresión y pandeo, flexión y pandeo lateral-torsional, corte, flexocompresión, torsión, clasificación de secciones, columnas armadas con celosías o presillas, uniones soldadas y abulonadas, bases de columna, método de análisis directo, longitud efectiva, efectos P-Δ, arriostramientos, fatiga, vigas carril, flechas, incendio o control de calidad. También para citar secciones, tablas o expresiones del CIRSOC 301-2018. Incluye los ejemplos oficiales resueltos de 2018 y una selección de los de 2005 (viga carril, nave con entrepiso y tablas auxiliares).
---

# CIRSOC 301-2018 — Reglamento Argentino de Estructuras de Acero para Edificios

Esta carpeta contiene el texto del Reglamento CIRSOC 301, edición julio 2018, y de sus Comentarios, en Markdown. Hay un archivo por capítulo, con las tablas en Markdown, las ecuaciones en LaTeX y las figuras como imagen con su descripción.

## Cómo consultar

1. **Primero abrir `INDICE.md`.** Tiene la tabla de capítulos, el archivo de cada uno, un resumen y la lista de secciones. No leer capítulos enteros a ciegas: el J supera los 230 kB, y el B y el F los 100 kB.
2. Abrir solo el capítulo necesario en `capitulos/`. Para ir directo a una sección, tabla o expresión, buscar su número, por ejemplo `## F.2.`, `### J.3.6.`, `Tabla B.4.1b` o `\tag{E.3.2}`.
3. Los capítulos se nombran con letras (A a N) y los **apéndices con números (1 a 8)**. «Sección 7.2.» es del Apéndice 7. Los apéndices son parte del Reglamento.
4. Para símbolos usar `notacion.md`; para términos, `definiciones.md`.
5. Para ver cómo se resuelve un caso, abrir `ejemplos-2018/INDICE.md`, que es de esta misma edición. Lo que allí no está puede estar en `ejemplos-2005/`: ver «Ejemplos de aplicación» más abajo.
6. Las secciones remiten unas a otras, por ejemplo el Capítulo E (compresión) a la Tabla B.4.1a (esbeltez local) y a E.7 (elementos esbeltos). Seguir esas referencias antes de responder.

## Qué capítulo usar

| Qué se calcula | Dónde |
|---|---|
| Combinaciones de acciones, clasificación de la sección (compacta, no compacta, esbelta), área neta | Capítulo B. Hace falta siempre |
| Solicitaciones requeridas y estabilidad de la estructura | Capítulo C (método de análisis directo). Alternativas: Apéndice 7 (longitud efectiva, primer orden) y Apéndice 8 (amplificación B_1 y B_2) |
| Barra traccionada | Capítulo D |
| Barra comprimida, columnas armadas con celosías, presillas o forros | Capítulo E |
| Viga: flexión | Capítulo F. Al comienzo indica qué sección (F.2 a F.12) corresponde a cada perfil |
| Viga: corte | Capítulo G |
| Flexión con fuerza axil, torsión | Capítulo H |
| Soldaduras, bulones, bloque de corte, bases, fuerzas concentradas en alas y almas | Capítulo J |
| Flechas, desplazamientos laterales, vibraciones | Capítulo L |
| Fatiga | Apéndice 3 |
| Rigidez y resistencia de los arriostramientos | Apéndice 6 |

## Unidades: leer antes de calcular

**Las expresiones no son homogéneas.** Las tensiones van en MPa, las longitudes en cm, las áreas en cm², las fuerzas en kN y los momentos en kNm. Por eso llevan factores como (10)⁻¹ o (10)⁻³: por ejemplo, $P_n = F_{cr}\,A_g\,(10^{-1})$ da kN con $F_{cr}$ en MPa y $A_g$ en cm².

- No quitar esos factores ni usar mm sin convertir la expresión.
- Respetar la unidad que indica cada definición: algunas expresiones usan otra (p. ej., mm para diámetros o espesores).
- Muchas expresiones ya tienen reemplazado E = 200 000 MPa. `capitulos/anexo-1-expresiones-en-funcion-de-E.md` las da en función de E, con el mismo número y un asterisco.

## Reglas para responder

- **Citar siempre la fuente exacta**: sección (p. ej. «Sección E.3.»), tabla («Tabla J.3.2») o expresión («expresión (F.2.2)»).
- **Distinguir lo obligatorio de lo orientativo.** El texto del Reglamento es vinculante. Los bloques citados `> **Comentario C x.y.z.** …` son los Comentarios: explican y recomiendan, pero no son obligatorios. Decirlo explícitamente cuando se usen.
- **No inventar valores.** Usar solo los que figuran en el texto. Si algo no está en el Reglamento, decirlo. No completar con valores de AISC 360 u otras normas sin aclarar que no provienen del CIRSOC 301-2018.
- **Edición:** se trata de la edición **2018**, que reemplaza al CIRSOC 301-2005. Cambiaron la numeración, varias fórmulas y el método de análisis de estabilidad: no mezclarlas.
- Si el resultado depende de varios estados límite (p. ej. fluencia, rotura y bloque de corte), enumerarlos todos con su sección e indicar cuál gobierna.

## Viento, sismo y otros reglamentos

- **Viento.** Esta edición mayora W con 1,5 (Sección B.2.2.) y remite al CIRSOC 102-**2005**. Si las cargas de viento se calculan con el **CIRSOC 102-25**, no combinarlas con ese factor: el 102-25 manda usar las combinaciones de su Apéndice B, con 1,0W, en lugar de las de los reglamentos de materiales editados antes de 2020 (102-25, arts. B.3.1 y B.3.2 y Comentario C B.3).
- **Cargas permanentes, sobrecargas y nieve:** el texto remite al CIRSOC 101-2005 y al 104-2005. Verificar qué edición rige.
- **Sismo:** se aplican además el INPRES-CIRSOC 103 Partes I y IV (Sección A.2.).
- **Fuera de alcance** (Sección A.2.):
  - tubos con costura, tubos cuadrados o rectangulares y uniones directas de tubos: CIRSOC 302;
  - perfiles abiertos de chapa conformada en frío: CIRSOC 303;
  - estructuras livianas con barras de sección circular maciza: CIRSOC 308;
  - puentes, tensoestructuras, construcciones hidráulicas, torres especiales y temperaturas menores que −20 ºC o mayores que 100 ºC.
- **Capítulos sin desarrollar:** el I (secciones compuestas acero-hormigón) remite a ANSI/AISC 360-2010 y el K (conexiones de tubulares) al CIRSOC 302-2005. No hay requisitos propios que citar.
- **Pórticos con alma de altura variable:** Recomendación CIRSOC 301-1, que no está incluida.

## Ejemplos de aplicación

**`ejemplos-2018/`** contiene los 19 ejemplos oficiales de esta edición. Muestran el procedimiento, pero no son texto reglamentario: citar el requisito desde `capitulos/`. Escriben las expresiones con guion, «(D.2-1)»; en el Reglamento es (D.2.1).

**`ejemplos-2005/`** contiene lo que la colección de 2018 no trae: la viga carril de puente grúa (ejemplo 17), una nave industrial completa con entrepiso (ejemplo 19) y las tablas auxiliares. **Es de la edición 2005:**

- **No citar sus artículos, fórmulas ni coeficientes como si fueran del CIRSOC 301-2018.** La numeración es otra y pueden haber cambiado los valores.
- Las tablas auxiliares dan tensiones y resistencias calculadas con las fórmulas y los límites de 2005. No usarlas para un proyecto sin rehacer el valor con el Reglamento vigente.
- El ejemplo 19 usa 1,3 como factor de viento.
- Decir qué se tomó del ejemplo y qué del Reglamento vigente.

## Convenciones del texto

- Los títulos aparecen como encabezados `##`/`###` con su número.
- En el texto corrido, los subíndices se escriben con `_`: `F_{cr}`, `L_b`, `φ_bM_n`. Las expresiones numeradas están en LaTeX con `\tag{número}`.
- Las tablas se transcribieron completas, repitiendo el valor de las celdas combinadas. Sus notas aparecen debajo como ⁽ᵃ⁾, ⁽¹⁾…
- Las figuras están en `figuras/` y cada una lleva una descripción textual (*Descripción de la figura*). Los valores leídos de un gráfico están marcados como aproximados.
- «[sic]» y «Nota de transcripción» marcan inconsistencias del documento original. No son texto del Reglamento.

## Archivos

| Archivo | Contenido |
|---|---|
| `INDICE.md` | Capítulos, archivos, resúmenes y secciones |
| `capitulos/cap-X-*.md` | Capítulos A a N (Reglamento + Comentarios) |
| `capitulos/apendice-N-*.md` | Apéndices 1 a 8 (Reglamento + Comentarios) |
| `capitulos/anexo-1-expresiones-en-funcion-de-E.md` | Expresiones en función del módulo de elasticidad |
| `capitulos/simbologia.md`, `capitulos/glosario.md` | Simbología y Glosario, como en el original |
| `notacion.md` | Símbolos, para buscar |
| `definiciones.md` | Definiciones, para buscar |
| `fuente.md` | Datos de la edición, alcance y advertencias |
| `figuras/` | Figuras del Reglamento y de los Comentarios |
| `ejemplos-2018/INDICE.md` | Ejemplos resueltos de la edición 2018 |
| `ejemplos-2005/INDICE.md` | Selección de ejemplos y tablas auxiliares de la edición 2005 |
