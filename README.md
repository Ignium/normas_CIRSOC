# Reglamentos CIRSOC en Markdown

Los reglamentos argentinos de estructuras **CIRSOC** e **INPRES-CIRSOC**, pasados de PDF a archivos de texto (Markdown) para poder buscarlos, citarlos y consultarlos con asistentes de inteligencia artificial.

> **Esta transcripción no es oficial y no reemplaza al reglamento publicado.** Es automatizada y revisada, hecha para consulta. Ante cualquier diferencia prevalece el documento del [INTI-CIRSOC](https://www.inti.gob.ar/areas/servicios-industriales/construcciones-e-infraestructura/cirsoc/reglamentos). Para un proyecto, verificar los valores en el PDF oficial.

## Normas disponibles

<!-- normas -->
| Norma | Tema | Índice | PDF oficial |
|---|---|---|---|
| **CIRSOC 101-25** Reglamento Argentino de Cargas Permanentes y Sobrecargas Mínimas de Diseño para Edificios y Otras Estructuras | pesos propios, cargas permanentes y sobrecargas de uso | [INDICE.md](salidas/cirsoc-101-25/INDICE.md) | [reglamento](https://www.inti.gob.ar/assets/uploads/files/cirsoc/02-Reglamento-tramite-de-aprobacion/Reglamento-CIRSOC-101-25.pdf) |
| **CIRSOC 102-25** Reglamento Argentino de Acción del Viento sobre las Construcciones | cargas de viento sobre edificios y otras estructuras, componentes y revestimientos | [INDICE.md](salidas/cirsoc-102-25/INDICE.md) | [reglamento](https://icomunicacion.inti.gob.ar/2025/cirsoc/Reglamento-CIRSOC-102-25.pdf) |
| **CIRSOC 201-25** Reglamento Argentino de Estructuras de Hormigón | hormigón armado, pretensado y simple: diseño, cálculo, detallado y durabilidad | [INDICE.md](salidas/cirsoc-201-25/INDICE.md) | [reglamento](https://icomunicacion.inti.gob.ar/2025/cirsoc/Reglamento_CIRSOC_201-25.pdf) |
| **CIRSOC 301-2018** Reglamento Argentino de Estructuras de Acero para Edificios | estructuras de acero laminado y armado para edificios: barras, uniones y estabilidad | [INDICE.md](salidas/cirsoc-301-18/INDICE.md) | [reglamento](https://www.inti.gob.ar/assets/uploads/files/cirsoc/08-reglamentos-3ra-generacion/area300/08_Area300-1A-301-Reglamento-CIRSOC-301-18-APROBADO.pdf), [comentarios](https://www.inti.gob.ar/assets/uploads/files/cirsoc/08-reglamentos-3ra-generacion/area300/08-Area300-1B-301-Comentarios-CIRSOC-301-18-APROBADO.pdf) |
| **INPRES-CIRSOC 103 Parte I-2018** Reglamento Argentino para Construcciones Sismorresistentes. Construcciones en general | acción sísmica, zonificación, espectros y análisis sísmico de edificios | [INDICE.md](salidas/inpres-cirsoc-103-1-18/INDICE.md) | [reglamento](https://www.inti.gob.ar/assets/uploads/files/cirsoc/06-reglamentos-2da-generacion/area100/06_Area100_INPRES-CIRSOC-103-Parte-1-Reglamento-2018.pdf), [comentarios](https://www.inti.gob.ar/assets/uploads/files/cirsoc/06-reglamentos-2da-generacion/area100/06_Area100_INPRES-CIRSOC-103-Parte%20I-2018-Comentarios.pdf) |
| **INPRES-CIRSOC 103 Parte II-2021** Reglamento Argentino para Construcciones Sismorresistentes. Construcciones de hormigón armado | proyecto sismorresistente de hormigón armado: pórticos, tabiques, nudos y capacidad | [INDICE.md](salidas/inpres-cirsoc-103-2-21/INDICE.md) | [reglamento](https://www.inti.gob.ar/assets/uploads/files/cirsoc/06-reglamentos-2da-generacion/area100/06_Area100_06-Reglamento-IC-103-Parte-II-2021_APROBADO.pdf) |
<!-- /normas -->

Cada carpeta contiene el Reglamento con su Comentario, un archivo por capítulo, las tablas completas, las ecuaciones en LaTeX y las figuras como imagen con su descripción. La 102, la 201 y la 301 incluyen además ejemplos resueltos o guías oficiales. Algunos son de ediciones anteriores, y en ese caso lo avisan al comienzo.

Para saber qué norma corresponde a cada tema, incluidas las que todavía no están transcriptas, ver [`salidas/cirsoc/SKILL.md`](salidas/cirsoc/SKILL.md).

## Cómo usarlo

### Leerlo en GitHub

Abrir el `INDICE.md` de la norma en la tabla de arriba: tiene el resumen y las secciones de cada capítulo.

### Con Claude Code

Cada carpeta de `salidas/` es una *skill*: Claude la usa solo cuando la consulta lo requiere y cita el artículo exacto. Hay que copiar las que se quieran a la carpeta de skills del usuario. Conviene incluir `cirsoc`, que indica qué norma consultar.

En Mac, Linux o Git Bash:

```bash
git clone https://github.com/Ignium/normas_CIRSOC.git
mkdir -p ~/.claude/skills
cp -r normas_CIRSOC/salidas/cirsoc* ~/.claude/skills/
```

En Windows (PowerShell):

```powershell
git clone https://github.com/Ignium/normas_CIRSOC.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force normas_CIRSOC\salidas\cirsoc* "$HOME\.claude\skills\"
```

Después se pregunta normalmente, por ejemplo: «¿Qué sobrecarga lleva un aula según CIRSOC?».

### Con claude.ai

1. Descargar el repositorio con *Code → Download ZIP* y descomprimirlo.
2. Comprimir en un zip la carpeta de la norma, por ejemplo `salidas/cirsoc-101-25`.
3. Subir ese zip como skill en la configuración de claude.ai.

### Con otros asistentes (ChatGPT, Gemini, Cursor, etc.)

- **Si puede leer enlaces**, darle el del índice de la norma: `https://raw.githubusercontent.com/Ignium/normas_CIRSOC/main/salidas/cirsoc-101-25/INDICE.md`. Los capítulos están en la misma carpeta, en `capitulos/`.
- **Si trabaja con archivos**, clonar el repositorio y abrir la carpeta de la norma, o adjuntarle el capítulo que haga falta.

Conviene pedirle que lea primero el `SKILL.md` de la norma, que explica cómo consultarla y citarla.

## Cómo leer los archivos

- **El texto del Reglamento es obligatorio; el Comentario no.** El Comentario va en un bloque citado: `> **Comentario C n.n.n.** …`.
- «[sic]» y «Nota de transcripción» marcan errores o inconsistencias del documento original. No son texto del Reglamento.
- `fuente.md`, en cada norma, indica la edición, la resolución que la aprueba y qué partes no se incluyeron.
- Una edición nueva puede no regir en todas las jurisdicciones. Confirmarlo con el organismo local.

## Qué hay en el repositorio

| Carpeta | Contenido |
|---|---|
| `salidas/` | Los reglamentos listos para usar |
| `catalogo.yaml` | Todas las normas, su vigencia, el estado y los enlaces oficiales |
| `normas/`, `pipeline/` | Configuración, transcripciones revisadas y código con que se generan las salidas |
| `CLAUDE.md` | Procedimiento de trabajo para digitalizar una norma |

Los PDF originales no están incluidos: se descargan del INTI con los enlaces de la tabla. Los reglamentos son obra del INTI-CIRSOC y del INPRES, que conservan todos los derechos.
