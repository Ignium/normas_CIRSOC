"""Paso 3: recorta cada región (tabla, figura, ecuación) como PNG para transcribirla con visión.
Uso: python pipeline/recortar.py <norma> [--debug pag1 pag2 ...]"""
import json
import sys

import pymupdf

from comun import norma_de_argumentos

PAD = 5


def main(N):
    regs = json.loads((N.trabajo / "regiones.json").read_text(encoding="utf-8"))
    doc = pymupdf.open(N.pdf)
    if len(sys.argv) > 1 and sys.argv[1] == "--debug":
        out = N.trabajo / "debug"; out.mkdir(exist_ok=True)
        colores = {"tabla": (0, 0, 1), "figura": (0, 0.6, 0), "ecuacion": (1, 0, 0), "ecuacion-simple": (1, 0.6, 0)}
        for n in map(int, sys.argv[2:]):
            page = doc[n - 1]
            for r in regs:
                if r["pag"] == n:
                    page.draw_rect(pymupdf.Rect(r["x0"], r["y0"], r["x1"], r["y1"]), color=colores[r["tipo"]], width=1.5)
                    page.insert_text((r["x0"] + 2, r["y0"] + 8), r["id"] + " " + r["tipo"], fontsize=6, color=colores[r["tipo"]])
            page.get_pixmap(dpi=75).save(out / f"p{n:03d}.png")
        return
    out = N.trabajo / "regiones"; out.mkdir(exist_ok=True)
    for r in regs:
        if r["tipo"] == "ecuacion-simple":
            continue
        page = doc[r["pag"] - 1]
        rect = pymupdf.Rect(r["x0"] - PAD, r["y0"] - PAD, r["x1"] + PAD, r["y1"] + PAD) & page.rect
        dpi = 170 if r["tipo"] != "figura" else 150
        page.get_pixmap(dpi=dpi, clip=rect).save(out / f"{r['id']}.png")
    print("recortes:", sum(1 for r in regs if r["tipo"] != "ecuacion-simple"))


if __name__ == "__main__":
    main(norma_de_argumentos())
