# Digitalización de reglamentos CIRSOC

Convierte los PDF oficiales de los reglamentos CIRSOC e INPRES-CIRSOC a Markdown y los publica como skills de Claude. `catalogo.yaml` lista las normas, su vigencia, los enlaces oficiales y el estado de cada una.

## Carpetas

| Carpeta | Contenido | En git |
|---|---|---|
| `pipeline/` | Código común. Sin datos de ninguna norma | sí |
| `normas/<id>/norma.yaml` | Páginas, numeración y textos propios de la norma | sí |
| `normas/<id>/manual/` | Todo lo hecho a mano: ver abajo | sí |
| `normas/<id>/*.pdf`, `complementos/` | PDF oficiales (`descargar.py`) | no |
| `normas/<id>/trabajo/` | Intermedios regenerables | no |
| `normas/formatos.yaml` | Páginas y formato de cada PDF (generado) | sí |
| `salidas/<id>/` | Resultado: los `.md` y las imágenes. La 201-25 tiene además su propio repo git adentro | sí |

## Reglas

- **Nunca editar `salidas/` ni `.claude/skills/`**: se regeneran. Corregir en `manual/`:
  - `ajustes.json`: límites y tipo de una región, o eliminarla;
  - `transcripciones/*.md`: tablas, figuras y ecuaciones;
  - `correcciones.json`: fórmulas dañadas dentro del texto corrido;
  - `excepciones.yaml`: hallazgos de `verificar.py` revisados contra el PDF, con su motivo;
  - `SKILL.md`, `README.md`, `fuente.md`: se copian tal cual a la salida.
- **Después de tocar `pipeline/`**, ejecutar `comprobar.py` en todas las normas publicadas: tiene que dar IDÉNTICO. Con `--completo` si cambió `extraer.py` o la parte de `comun.py` que normaliza caracteres.
- Lo que sea particular de una norma va en `norma.yaml`, no en el código.
- **No completar nada de memoria** (ACI, AISC, ediciones anteriores). Lo que no se lee en el PDF se marca, no se adivina. Los errores del original se conservan y se señalan con «[sic]» o «Nota de transcripción».
- `salidas/` se sube al repo principal junto con la norma. Los PDF no se suben: el repo es público.
- En el repo propio de la 201-25 (`salidas/cirsoc-201-25/.git`) no hacer commit ni push sin que el usuario lo pida.
- Si `salidas/<id>/` tiene su propio `.git`, la primera vez se agrega con `git -C salidas/<id> ls-files | sed 's#^#salidas/<id>/#' | git update-index --add --stdin`; después alcanza con `git add`.

## Digitalizar una norma

Desde la raíz, con `PYTHONUTF8=1 .venv/Scripts/python pipeline/<paso>.py <id>`:

1. `descargar.py`: baja los PDF y releva el formato. Leer la `nota` de la norma en el catálogo.
2. Crear `norma.yaml` a partir del de `cirsoc-201-25`, o del de `cirsoc-301-18` si el Reglamento y los Comentarios vienen en dos PDF de una columna. Revisar rangos de páginas, numeración de artículos, tablas, figuras y ecuaciones, y anexos.
3. `extraer.py` (minutos) y `segmentar.py` (segundos). Mirar páginas de muestra con `recortar.py <id> --debug <págs>` (quedan en `trabajo/debug/`) y corregir `norma.yaml` o `ajustes.json` hasta que las regiones sean correctas. **Hacerlo antes de transcribir**: después, los identificadores no deberían moverse.
4. `recortar.py`: guarda cada tabla, figura y ecuación en `trabajo/regiones/<región>.png`.
5. Transcribir mirando cada imagen, en `manual/transcripciones/`. Hacer primero un capítulo y revisarlo con el usuario.
   En los libros con `formulas_dibujadas`, `borrador.py` arma un primer borrador de las fórmulas; siempre hay que corregirlo mirando la imagen.
6. `huellas.py`: registra a qué región corresponde cada transcripción. Si avisa que una cambió, revisarla y aceptarla con `--aceptar <región>`.
7. Escribir `SKILL.md`, `README.md` y `fuente.md` en `manual/`.
8. `ensamblar.py` y `extras.py`: generan la salida.
9. `verificar.py`: el detalle queda en `trabajo/verificacion.md`. Resolver cada hallazgo mirando el PDF, corrigiendo o aceptándolo en `excepciones.yaml`.
10. Comparar con el PDF todas las tablas y ecuaciones obligatorias. `verificar.py` solo controla que los números estén, no que estén en la celda correcta ni que sobren (un exponente agregado no lo detecta), y no controla las figuras.
11. `publicar.py`: instala la skill y arma el zip, solo si los controles dan limpio. Actualizar `estado` en `catalogo.yaml` y ejecutar `publicar.py --indice`, que regenera la skill `cirsoc` y la tabla de normas de `README.md`.

`buscar_recorte.py <id> "texto"` recorta la zona del PDF donde aparece un texto.

## Formato de las transcripciones

- Cada una empieza con `=== p232R1` (página, columna y orden; R Reglamento, C Comentario, U una columna).
- Título en negrita: `**Tabla 9.3.1.1. Altura mínima de vigas**`. Tablas en Markdown, completas, repitiendo el valor de las celdas combinadas. Notas como ⁽¹⁾.
- Ecuaciones en LaTeX con su número: `$$ … \tag{22.5.5.1.3} $$`. Coma decimal como `0{,}17`.
- Figuras: título, `{{IMG}}` y `*Descripción de la figura:* …`. Si la figura contiene valores obligatorios (curvas, mapas), transcribirlos como tabla y marcar como aproximados los leídos de un gráfico.
- `(vacía)` si la región no tiene contenido propio.

## Complementos

Los ejemplos y manuales oficiales se digitalizan junto con su norma. Si `edicion_usada` no coincide con la edición de la norma, el archivo tiene que abrir con un aviso visible: las fórmulas y los valores pueden haber cambiado.

Cada uno tiene su carpeta `normas/<id>/<complemento>/` con su `norma.yaml` (`tipo: libro`) y su `manual/`, y se publica dentro de la skill de la norma, en `salidas/<id>/<complemento>/`. Modelo: `cirsoc-201-25/ejemplos-2005`. Los pasos son los mismos, con ese identificador (`pipeline/<paso>.py cirsoc-201-25/ejemplos-2005`); el código propio está en `libro.py`. Diferencias:

- `capitulos` lista los capítulos; solo se ensamblan y controlan los que tienen `listo: true`. El aviso de edición sale de `aviso`.
- `reemplazos` corrige restos sistemáticos de la extracción (expresiones regulares sobre el texto armado) y `fuente_ele` indica la fuente que dibuja la ℓ.
- En `ajustes.json`, `orden` fija la altura a la que va una región en el texto, y `sin_texto` evita que una figura se quede con renglones del párrafo de al lado.
- Por capítulo, `hasta` corta en una página (para digitalizar solo una parte del PDF) y `pagina_impresa` da la diferencia con la numeración impresa. Ver `cirsoc-301-18/ejemplos-2005`.
- `formulas_dibujadas: true`: las fórmulas usan trazos en vez de texto para fracciones y raíces. `devolver_texto: true`: los renglones que quedan fuera de una figura achicada o eliminada vuelven al texto; sin esa clave se pierden.
- Si el original anota en el margen los artículos aplicados, `maqueta.citas` da el borde derecho de ese margen y las pone como `**[artículo]**` al comienzo del párrafo. `ordenar_tramos: true` ordena los subíndices que el PDF escribe antes que su letra, e `indice: {nivel: 4}` lleva el índice hasta las secciones `####`. Ver `inpres-cirsoc-103-2-21/ejemplo-tabiques-2005`.
- `numeracion: {superindices: oceT}` indica qué letras usa el original como superíndice (`V^o`, `M^c`), para que `verificar.py` no las tome por restos. Si el PDF viene en partes, `pdfs` las une. Ver `inpres-cirsoc-103-2-21/ejemplo-porticos-2005`.
- En una transcripción, `<<` al comienzo la une con el párrafo anterior y `>>` al final, con el siguiente.
- El texto y las cuentas de un renglón se extraen solos. Se transcriben figuras, tablas y fórmulas con raíces o fracciones.
- Verificar los números de cada tabla rehaciendo el cálculo del ejemplo cuando se pueda: detecta valores en la celda equivocada.
- `comprobar.py`, `verificar.py` y `publicar.py` de la norma incluyen sus complementos.
## Entorno

`.venv` con Python y `requirements.txt`. En la consola de Windows hace falta `PYTHONUTF8=1`.
