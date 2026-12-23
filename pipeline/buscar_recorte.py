"""Uso: python pipeline/buscar_recorte.py <norma> "texto1" "texto2" ...
Busca cada texto en las líneas extraídas y recorta la zona del PDF (trabajo/debug/q<k>.png)."""
import json
import sys

import pymupdf

from comun import norma_de_argumentos

sys.stdout.reconfigure(encoding="utf-8")
N = norma_de_argumentos()
(N.trabajo / "debug").mkdir(exist_ok=True)
E = json.loads((N.trabajo / "extraccion.json").read_text(encoding="utf-8"))
doc = pymupdf.open(N.pdf)
for k, q in enumerate(sys.argv[1:]):
    hallado = False
    for p in E:
        for l in p["lineas"]:
            if q in l["t"]:
                page = doc[p["n"] - 1]
                x0 = 25 if l["col"] in "RU" else p["limite"] - 5
                x1 = p["limite"] + 5 if l["col"] == "R" else page.rect.width - 20
                if l["col"] == "U":
                    x1 = page.rect.width - 20
                rect = pymupdf.Rect(x0, l["y0"] - 30, x1, l["y1"] + 45)
                page.get_pixmap(dpi=120, clip=rect).save(N.trabajo / "debug" / f"q{k}.png")
                print(k, q, "-> pág", p["n"], l["col"], round(l["y0"]))
                hallado = True
                break
        if hallado:
            break
    if not hallado:
        print(k, q, "NO ENCONTRADO")
