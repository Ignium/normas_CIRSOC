"""Huella de la región que corresponde a cada transcripción (manual/huellas.json).

Las transcripciones se asignan por identificador (p232R1 = página, columna y orden). Si cambia la detección
de regiones, ese orden puede correrse y la transcripción caer en otra región. La huella permite detectarlo.

Uso: python pipeline/huellas.py <norma>                    registra las transcripciones nuevas y avisa de cambios
     python pipeline/huellas.py <norma> --aceptar ID ...   da por buena la región actual, ya revisada
"""
import hashlib
import json
import re
import sys

from comun import norma_de_argumentos

TEXTO_MINIMO = 15  # con menos caracteres (figuras sin texto) también se compara la posición
TOLERANCIA = 10    # puntos


def huella(r):
    texto = re.sub(r"\s+", "", r["texto"])
    return {"tipo": r["tipo"], "texto": hashlib.sha1(texto.encode("utf-8")).hexdigest()[:12],
            "largo": len(texto), "caja": [round(r[k]) for k in ("x0", "y0", "x1", "y1")]}


def leer(N):
    f = N.manual / "huellas.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def comparar(N, regiones, transcripciones):
    """Avisos sobre transcripciones sin región, sin huella o cuya región cambió."""
    guardadas = leer(N)
    avisos = []
    for rid in sorted(transcripciones):
        if rid not in regiones:
            avisos.append(f"{rid}: la región ya no existe")
            continue
        if rid not in guardadas:
            avisos.append(f"{rid}: sin huella (ejecutar huellas.py)")
            continue
        a, b = guardadas[rid], huella(regiones[rid])
        if a["texto"] != b["texto"]:
            avisos.append(f"{rid}: cambió el texto de la región")
        elif b["largo"] < TEXTO_MINIMO and any(abs(x - y) > TOLERANCIA for x, y in zip(a["caja"], b["caja"])):
            avisos.append(f"{rid}: región con poco texto que cambió de lugar")
    return avisos


def main(N):
    from ensamblar import cargar_transcripciones
    regiones = {r["id"]: r for r in json.loads((N.trabajo / "regiones.json").read_text(encoding="utf-8"))}
    trans = cargar_transcripciones(N)
    guardadas = leer(N)
    aceptar = set(sys.argv[2:]) if sys.argv[1:2] == ["--aceptar"] else set()
    nuevas = [t for t in trans if t in regiones and (t not in guardadas or t in aceptar)]
    for t in nuevas:
        guardadas[t] = huella(regiones[t])
    guardadas = {k: guardadas[k] for k in sorted(guardadas) if k in trans}
    lineas = ",\n".join(f" {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in guardadas.items())
    (N.manual / "huellas.json").write_text("{\n" + lineas + "\n}\n", encoding="utf-8", newline="\n")
    avisos = comparar(N, regiones, trans)
    print("huellas registradas", len(nuevas), "· total", len(guardadas), "· avisos", len(avisos))
    print("\n".join("  " + a for a in avisos), end="\n" if avisos else "")
    return len(avisos)


if __name__ == "__main__":
    sys.exit(1 if main(norma_de_argumentos()) else 0)
