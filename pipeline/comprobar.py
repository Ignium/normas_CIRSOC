"""Control de regresión: regenera una norma en una carpeta temporal y la compara con salidas/<norma>.
No modifica nada del proyecto. Ejecutar para cada norma terminada después de cambiar algo en pipeline/.

Uso: python pipeline/comprobar.py <norma>              desde la extracción guardada (segundos)
     python pipeline/comprobar.py <norma> --completo   repite también la extracción del PDF (minutos)
Incluye los complementos de la norma (ejemplos y manuales).
"""
import shutil
import sys
import tempfile
from pathlib import Path

import ensamblar
import extraer
import extras
import segmentar
from comun import Norma, norma_de_argumentos


def contenido(f):
    """Bytes del archivo; en los de texto no cuenta el tipo de fin de línea."""
    datos = f.read_bytes()
    return datos.replace(b"\r\n", b"\n") if f.suffix in (".md", ".json") else datos


def archivos(carpeta, omitir=()):
    """Archivos de la salida, sin los de sus complementos (se comprueban aparte)."""
    return {f.relative_to(carpeta).as_posix(): f for f in carpeta.rglob("*")
            if f.is_file() and ".git" not in f.relative_to(carpeta).parts
            and f.relative_to(carpeta).parts[0] not in omitir}


def main(N, completo=False):
    with tempfile.TemporaryDirectory(prefix="comprobar-") as tmp:
        T = Norma(N.id, trabajo=Path(tmp) / "trabajo", salida=Path(tmp) / "salida")
        T.trabajo.mkdir()
        T.salida.mkdir()
        diferencias = []
        if completo:
            extraer.main(T)
            if contenido(T.trabajo / "extraccion.json") != contenido(N.trabajo / "extraccion.json"):
                diferencias.append("extraccion.json (intermedio): distinto")
        else:
            T.pdf = N.pdf
            shutil.copyfile(N.trabajo / "extraccion.json", T.trabajo / "extraccion.json")
        segmentar.main(T)
        errores = ensamblar.main(T)
        extras.main(T)
        complementos = {c.split("/")[-1] for c in N.complementos()}
        nuevo, actual = archivos(T.salida), archivos(N.salida, complementos)
        for nombre in sorted(nuevo.keys() | actual.keys()):
            if nombre not in nuevo:
                diferencias.append(f"{nombre}: ya no se genera")
            elif nombre not in actual:
                diferencias.append(f"{nombre}: nuevo")
            elif contenido(nuevo[nombre]) != contenido(actual[nombre]):
                diferencias.append(f"{nombre}: distinto")
        print("-" * 60)
        if diferencias or errores:
            print(f"{N.id}: {len(diferencias)} diferencias, {errores} errores de ensamblado")
            print("\n".join("  " + d for d in diferencias))
            return 1
        print(f"{N.id}: IDÉNTICO ({len(nuevo)} archivos)")
        return 0


if __name__ == "__main__":
    norma = norma_de_argumentos()
    completo = "--completo" in sys.argv[1:]
    sys.exit(max([main(norma, completo)] + [main(Norma(c), completo) for c in norma.complementos()]))
