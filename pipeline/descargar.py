"""Descarga los PDF oficiales del catálogo a normas/<id>/ y releva su formato en normas/formatos.yaml.

Uso: python pipeline/descargar.py <id> [<id> ...]   normas indicadas
     python pipeline/descargar.py --todas
No vuelve a descargar lo que ya existe.
"""
import re
import sys
import urllib.request
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import pymupdf
import yaml

from comun import RAIZ, catalogo

FORMATOS = RAIZ / "normas" / "formatos.yaml"
PALABRAS = re.compile(r"\b(de|la|el|en|los|que|para|del|las|por)\b", re.I)


def bajar(url, destino):
    """Descarga a un archivo temporal y lo renombra solo si está completo y es un PDF."""
    if destino.exists():
        return None
    destino.parent.mkdir(parents=True, exist_ok=True)
    parcial = destino.with_suffix(".parcial")
    try:
        pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(pedido, timeout=120) as r:
            datos = r.read()
            esperado = r.headers.get("Content-Length")
        if not datos.startswith(b"%PDF"):
            return f"{destino.parent.name}/{destino.name}: la respuesta no es un PDF ({url})"
        if esperado and int(esperado) != len(datos):
            return f"{destino.name}: descarga incompleta"
        parcial.write_bytes(datos)
        parcial.replace(destino)
    except Exception as e:  # noqa
        return f"{destino.name}: {e} ({url})"
    return None


def relevar(ruta):
    """Datos que deciden cómo procesar el PDF."""
    doc = pymupdf.open(ruta)
    total = len(doc)
    escaneadas = ilegibles = dos_columnas = 0
    tam = Counter()
    for p in doc:
        t = p.get_text()
        letras = sum(c.isalpha() for c in t)
        tam[f"{round(p.rect.width)}x{round(p.rect.height)}"] += 1
        if letras < 50:
            area = max((abs(pymupdf.Rect(i["bbox"]) & p.rect) for i in p.get_image_info()), default=0)
            escaneadas += area > 0.5 * abs(p.rect)
        elif letras > 600 and len(PALABRAS.findall(t)) < letras / 150:
            ilegibles += 1  # hay texto, pero casi sin palabras comunes: codificación dañada, tablas u otro idioma
        dos_columnas += bool(re.search(r"^\s*COMENTARIOS?\s*$", t, re.M) and re.search(r"^\s*REGLAMENTO\s*$", t, re.M))
    formato = ("escaneado" if escaneadas > 0.5 * total else
               "texto-dudoso" if ilegibles > 0.3 * total else
               "dos-columnas" if dos_columnas > 0.4 * total else "una-columna")
    return {"formato": formato, "paginas": total, "escaneadas": escaneadas, "texto_dudoso": ilegibles,
            "tamano": tam.most_common(1)[0][0], "marcadores": len(doc.get_toc()),
            "productor": (doc.metadata.get("producer") or "")[:60]}


def main(ids):
    normas = [n for n in catalogo()["normas"] if ids is None or n["id"] in ids]
    if ids and (faltan := set(ids) - {n["id"] for n in normas}):
        sys.exit(f"No están en catalogo.yaml: {', '.join(sorted(faltan))}")
    docs = [(d["url"], RAIZ / "normas" / n["id"] / d["archivo"]) for n in normas for d in n["documentos"]]
    with ThreadPoolExecutor(4) as grupo:
        errores = [e for e in grupo.map(lambda d: bajar(*d), docs) if e]
    formatos = yaml.safe_load(FORMATOS.read_text(encoding="utf-8")) if FORMATOS.exists() else {}
    nuevos = [r for _, r in docs if r.exists() and r.relative_to(RAIZ / "normas").as_posix() not in formatos]
    with ProcessPoolExecutor(3) as grupo:
        for r, datos in zip(nuevos, grupo.map(relevar, nuevos)):
            formatos[r.relative_to(RAIZ / "normas").as_posix()] = datos
    FORMATOS.write_text("# Generado por pipeline/descargar.py\n" +
                        yaml.safe_dump(dict(sorted(formatos.items())), allow_unicode=True, sort_keys=False, width=200),
                        encoding="utf-8", newline="\n")
    print("documentos", len(docs), "· relevados ahora", len(nuevos), "· errores", len(errores))
    print("\n".join("  " + e for e in errores), end="\n" if errores else "")
    return len(errores)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(1 if main(None if "--todas" in sys.argv else sys.argv[1:]) else 0)
