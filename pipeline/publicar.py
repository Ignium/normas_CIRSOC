"""Instala la skill de una norma en .claude/skills/ y arma su zip para claude.ai (salidas/<norma>.zip).
También regenera, según el catálogo, la skill `cirsoc` (salidas/cirsoc/), que indica qué norma consultar,
y la tabla de normas del README.md de la raíz.

Uso: python pipeline/publicar.py <norma>
     python pipeline/publicar.py --indice      solo la skill `cirsoc` y la tabla del README

Solo publica si comprobar.py y verificar.py no encuentran nada. No hace commit ni push del repo de la norma.
"""
import re
import shutil
import sys
import zipfile

import yaml

import comprobar
import verificar
from comun import RAIZ, Norma, catalogo

INSTALADAS = RAIZ / ".claude" / "skills"
NO_VAN = {"README.md", ".git", ".gitignore", ".gitattributes"}  # sirven al repositorio, no a la skill
VIGENCIA = {"vigente": "", "recomendacion": " (recomendación o guía)"}


def archivos_skill(carpeta):
    return [f for f in sorted(carpeta.rglob("*"))
            if f.is_file() and f.relative_to(carpeta).parts[0] not in NO_VAN]


def revisar_encabezado(skill_md, nombre):
    """El encabezado de SKILL.md tiene que ser válido o Claude no carga la skill."""
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", skill_md.read_text(encoding="utf-8"), re.S)
    datos = yaml.safe_load(m.group(1)) if m else {}
    if datos.get("name") != nombre:
        return f"SKILL.md: name debe ser {nombre}"
    if not 0 < len(datos.get("description") or "") <= 1024:
        return "SKILL.md: description debe tener entre 1 y 1024 caracteres"
    return None


def instalar(origen, nombre):
    """Reemplaza la copia instalada; la nueva se arma aparte para no dejarla a medias."""
    INSTALADAS.mkdir(parents=True, exist_ok=True)
    nueva, destino = INSTALADAS / f".{nombre}.nueva", INSTALADAS / nombre
    if nueva.exists():
        shutil.rmtree(nueva)
    for f in archivos_skill(origen):
        d = nueva / f.relative_to(origen)
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, d)
    if destino.exists():
        shutil.rmtree(destino)
    nueva.rename(destino)


def empaquetar(origen, nombre):
    destino = RAIZ / "salidas" / f"{nombre}.zip"
    parcial = destino.with_suffix(".parcial")
    with zipfile.ZipFile(parcial, "w", zipfile.ZIP_DEFLATED) as z:
        for f in archivos_skill(origen):
            z.write(f, f"{nombre}/{f.relative_to(origen).as_posix()}")
    parcial.replace(destino)
    return destino


def tabla_readme(listas):
    """Actualiza la tabla de normas del README.md de la raíz, entre las marcas <!-- normas --> y <!-- /normas -->."""
    filas = ["| Norma | Tema | Índice | PDF oficial |", "|---|---|---|---|"]
    for n in sorted(listas, key=lambda n: n["cita"]):
        pdf = [d for d in n["documentos"] if d["tipo"] in ("reglamento", "comentarios")]
        enlaces = ", ".join(f"[{d['tipo']}]({d['url']})" for d in pdf)
        filas.append(f"| **{n['cita']}** {n['titulo']} | {n['uso']} | [INDICE.md](salidas/{n['id']}/INDICE.md) | {enlaces} |")
    readme = RAIZ / "README.md"
    texto = readme.read_text(encoding="utf-8")
    nuevo, cambios = re.subn(r"(<!-- normas -->\n).*?(<!-- /normas -->)",
                             lambda m: m[1] + "\n".join(filas) + "\n" + m[2], texto, flags=re.S)
    if cambios != 1:
        sys.exit("README.md: faltan las marcas <!-- normas --> y <!-- /normas -->")
    readme.write_text(nuevo, encoding="utf-8", newline="\n")


def skill_indice():
    """Skill `cirsoc`: qué norma rige cada tema y cuáles se pueden consultar con su propia skill."""
    c = catalogo()
    listas = [n for n in c["normas"] if n["estado"] == "publicada"]
    otras = [n for n in c["normas"] if n["estado"] != "publicada"]
    fila = lambda n, *mas: "| " + " | ".join([n["cita"] + VIGENCIA[n["vigencia"]], n["titulo"], n["uso"], *mas]) + " |"
    citas = {n["id"]: n["cita"] for n in c["normas"]}
    texto = f"""---
name: cirsoc
description: Guía para saber qué reglamento CIRSOC o INPRES-CIRSOC (Argentina) corresponde a cada tema estructural y qué edición es la vigente. Usar cuando se pregunta qué norma argentina aplica a cargas, viento, nieve, sismo, hormigón, acero, aluminio, madera, mampostería, geotecnia o puentes, si una edición sigue vigente, o cuando un reglamento CIRSOC remite a otro. No contiene el texto de los reglamentos.
---

# Qué reglamento CIRSOC consultar

## Con texto completo disponible

Para estas normas, usar su propia skill: tiene el texto y permite citar el artículo exacto.

| Norma | Título | Tema | Skill |
|---|---|---|---|
{chr(10).join(fila(n, f"`{n['id']}`") for n in listas)}

## Sin texto disponible

De estas normas solo se conocen los datos de la tabla. Se puede indicar cuál corresponde, pero **no citar artículos, valores ni fórmulas de memoria**: hay que remitir al texto oficial en la [página del INTI-CIRSOC]({c['pagina_oficial']}).

| Norma | Título | Tema |
|---|---|---|
{chr(10).join(fila(n) for n in otras)}

## Ediciones anteriores

| Edición anterior | Edición nueva |
|---|---|
{chr(10).join(f"| {r['cita']} | {citas[r['por']]} |" for r in c['reemplazadas'])}

La vigencia depende de la jurisdicción: las resoluciones nacionales rigen para la obra pública nacional e invitan a provincias y municipios a adherir. Quien no adhirió a la edición nueva puede seguir aplicando la anterior. Si importa para la respuesta, pedir que se confirme con el organismo local.

## Notas

{chr(10).join(f"- **{n['cita']}:** {n['nota']}" for n in otras if n.get('nota'))}
"""
    destino = RAIZ / "salidas" / "cirsoc"
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "SKILL.md").write_text(texto, encoding="utf-8", newline="\n")
    instalar(destino, "cirsoc")
    empaquetar(destino, "cirsoc")
    tabla_readme(listas)
    print(f"skill cirsoc: {len(listas)} normas con texto, {len(otras)} sin texto")
    return revisar_encabezado(destino / "SKILL.md", "cirsoc")


def main(id_norma):
    N = Norma(id_norma)
    problema = revisar_encabezado(N.salida / "SKILL.md", N.id)
    for X in [N] + [Norma(c) for c in N.complementos()]:
        if not problema and comprobar.main(X):
            problema = f"la salida de {X.id} no coincide con lo que genera el pipeline"
        if not problema and verificar.main(X):
            problema = f"hay hallazgos sin revisar: ver {X.trabajo / 'verificacion.md'}"
    if problema:
        print(f"NO SE PUBLICÓ {N.id}: {problema}")
        return 1
    instalar(N.salida, N.id)
    print("instalada en", INSTALADAS / N.id)
    print("paquete", empaquetar(N.salida, N.id))
    estado = next((n["estado"] for n in catalogo()["normas"] if n["id"] == N.id), None)
    if estado != "publicada":
        print(f"FALTA: poner `estado: publicada` en catalogo.yaml y ejecutar publicar.py --indice (ahora: {estado})")
    problema = skill_indice()
    if problema:
        print(problema)
    return 1 if problema else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit((1 if skill_indice() else 0) if sys.argv[1] == "--indice" else main(sys.argv[1]))
