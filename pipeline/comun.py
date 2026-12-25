"""Utilidades compartidas: configuración de cada norma y normalización de caracteres.

Todos los scripts reciben la norma como primer argumento: python pipeline/<paso>.py cirsoc-201-25
Los datos propios de cada norma están en normas/<norma>/norma.yaml, nunca en el código.
"""
import re
import sys
import unicodedata
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent


class Norma:
    """Rutas y reglas de una norma. `trabajo` y `salida` se pueden redirigir (los usa comprobar.py)."""

    def __init__(self, id_norma, trabajo=None, salida=None):
        self.carpeta = RAIZ / "normas" / id_norma
        config = self.carpeta / "norma.yaml"
        if not config.exists():
            disponibles = sorted(p.parent.name for p in (RAIZ / "normas").glob("*/norma.yaml"))
            sys.exit(f"No existe {config}. Normas configuradas: {', '.join(disponibles) or 'ninguna'}")
        self.id = id_norma
        self.cfg = yaml.safe_load(config.read_text(encoding="utf-8"))
        self.es_libro = self.cfg.get("tipo") == "libro"  # ejemplos y manuales: ver libro.py
        self.cita = self.cfg["cita"]
        self.edicion = self.cfg["edicion"]
        self.pdf = self.carpeta / "original.pdf"
        self.manual = self.carpeta / "manual"
        self.trabajo = Path(trabajo) if trabajo else self.carpeta / "trabajo"
        self.salida = Path(salida) if salida else RAIZ / "salidas" / id_norma
        if self.cfg.get("pdfs"):
            self.pdf = self.trabajo / "unido.pdf"
        self.secciones = self.cfg.get("secciones", [])
        # capítulos A, B… y apéndices 1, 2… (CIRSOC 301); lo habitual es al revés
        self.capitulos_con_letra = self.cfg.get("numeracion", {}).get("capitulos_con_letra", False)
        self.anexos = [s for s in self.secciones if s["tipo"] == "anexo"]
        self.maqueta = self.cfg["maqueta"]
        self.re_sello = re.compile(self.cfg["sello"]) if self.cfg.get("sello") else None
        if self.es_libro:
            return
        num = self.cfg["numeracion"]
        self.re_art_r = re.compile(num["articulo"])
        # los artículos siempre tienen título en negrita; si solo el número va en negrita, es un índice de secciones
        self.articulos_con_titulo = num.get("articulos_con_titulo", False)
        self.re_art_c = re.compile(num["articulo_comentario"])
        abre, cierra = (r"\[", r"\]") if num.get("ecuacion_corchetes") else (r"\(", r"\)")
        self.re_ecuacion = re.compile(abre + "(" + num["ecuacion"] + ")" + cierra + r"\s*$")
        # opcional: ecuaciones numeradas sin paréntesis ("C 1.5-1")
        sin_par = num.get("ecuacion_sin_parentesis")
        self.re_ecuacion_sin = re.compile(r"\s(" + sin_par + r")\s*$") if sin_par else None
        # si antes del número dice esto, el renglón cita la ecuación y no la define
        self.re_cita_ecuacion = re.compile(num.get("cita_ecuacion", r"(ecuaci[oó]n|art[ií]culo|Ec\.)\s*$"), re.I)
        self.re_capitulo = re.compile(num.get("capitulo", r"^CAP[ÍI]TULO\s+(\d+)\.?\s*(.*)$"))
        # opcional: «COMENTARIOS AL CAPÍTULO B» abre los comentarios generales del capítulo
        self.re_capitulo_c = re.compile(num["capitulo_comentario"]) if num.get("capitulo_comentario") else None
        self.re_parte = re.compile(num["parte"]) if num.get("parte") else None  # "PARTE 1: ..." dentro de un capítulo
        self.re_titulo_figura = re.compile(r"^(Tabla|Figura)\s*" + num["titulo_figura"] + num.get("tras_titulo_figura", ""))
        self.nombre_figura = num["nombre_figura"]
        self.nombre_apendice = num.get("nombre_apendice", "Apéndice")  # o «Anexo»

    def complementos(self):
        """Libros de ejemplos y manuales de la norma, cada uno con su propio norma.yaml."""
        return [f"{self.id}/{f.parent.name}" for f in sorted(self.carpeta.glob("*/norma.yaml"))]

    def es_apendice(self, num):
        """¿El capítulo `num` es un apéndice? Sale de si va con letra o con número."""
        return str(num).isdigit() == self.capitulos_con_letra

    def seccion_de(self, pagina):
        for s in self.secciones:
            if s["desde"] <= pagina <= s["hasta"]:
                return s
        return {"nombre": "?", "tipo": "omitir"}

    def numero_ecuacion(self, t):
        """(número, texto anterior) si el renglón termina con un número de ecuación; None si no."""
        m = self.re_ecuacion.search(t) or (self.re_ecuacion_sin and self.re_ecuacion_sin.search(t))
        # «[2.2 - 10]» y «[2.2 –10]» se escriben 2.2-10
        return (re.sub(r"(?<=\w)\s*[-–]\s*(?=\d)", "-", m.group(1)), t[: m.start()]) if m else None

    def lamina(self, pagina):
        """Datos de la lámina si la página es una sola figura o tabla con sus notas (`laminas` en norma.yaml)."""
        return next((x for x in self.cfg.get("laminas", []) if x["desde"] <= pagina <= x["hasta"]), None)

    def con_contenido(self, pagina):
        """La sección de la página si hay que procesarla; None si se omite."""
        s = self.seccion_de(pagina)
        return s if s["tipo"] != "omitir" and pagina >= s.get("contenido_desde", s["desde"]) else None


def clave_numero(num):
    """Clave para ordenar numeraciones con letras: 2.10 va después de 2.9, y B.1 después de los capítulos.
    También admite incisos numerados como artículos: J.2.2(a) va después de J.2.2."""
    return tuple((0, int(x)) if x.isdigit() else (1, x) for x in re.findall(r"\d+|[A-Z]|(?<=\()[a-z]", num))


def catalogo():
    return yaml.safe_load((RAIZ / "catalogo.yaml").read_text(encoding="utf-8"))


def norma_de_argumentos():
    """Norma indicada como primer argumento; la quita de sys.argv."""
    if len(sys.argv) < 2:
        sys.exit(f"Uso: python pipeline/{Path(sys.argv[0]).name} <norma>   (p. ej. cirsoc-201-25)")
    return Norma(sys.argv.pop(1))


# Codificación Adobe Symbol -> Unicode (glifos llegan como U+F0xx)
_SYMBOL = {
    0x20: " ", 0x21: "!", 0x22: "∀", 0x23: "#", 0x24: "∃", 0x25: "%", 0x26: "&", 0x27: "∋",
    0x28: "(", 0x29: ")", 0x2A: "∗", 0x2B: "+", 0x2C: ",", 0x2D: "−", 0x2E: ".", 0x2F: "/",
    0x3A: ":", 0x3B: ";", 0x3C: "<", 0x3D: "=", 0x3E: ">", 0x3F: "?", 0x40: "≅",
    0x41: "Α", 0x42: "Β", 0x43: "Χ", 0x44: "Δ", 0x45: "Ε", 0x46: "Φ", 0x47: "Γ", 0x48: "Η",
    0x49: "Ι", 0x4A: "ϑ", 0x4B: "Κ", 0x4C: "Λ", 0x4D: "Μ", 0x4E: "Ν", 0x4F: "Ο", 0x50: "Π",
    0x51: "Θ", 0x52: "Ρ", 0x53: "Σ", 0x54: "Τ", 0x55: "Υ", 0x56: "ς", 0x57: "Ω", 0x58: "Ξ",
    0x59: "Ψ", 0x5A: "Ζ", 0x5B: "[", 0x5C: "∴", 0x5D: "]", 0x5E: "⊥", 0x5F: "_", 0x60: "‾",
    0x61: "α", 0x62: "β", 0x63: "χ", 0x64: "δ", 0x65: "ε", 0x66: "φ", 0x67: "γ", 0x68: "η",
    0x69: "ι", 0x6A: "ϕ", 0x6B: "κ", 0x6C: "λ", 0x6D: "μ", 0x6E: "ν", 0x6F: "ο", 0x70: "π",
    0x71: "θ", 0x72: "ρ", 0x73: "σ", 0x74: "τ", 0x75: "υ", 0x76: "ϖ", 0x77: "ω", 0x78: "ξ",
    0x79: "ψ", 0x7A: "ζ", 0x7B: "{", 0x7C: "|", 0x7D: "}", 0x7E: "∼",
    0xA1: "ϒ", 0xA2: "′", 0xA3: "≤", 0xA4: "/", 0xA5: "∞", 0xA6: "ƒ", 0xA7: "♣", 0xA8: "♦",
    0xA9: "♥", 0xAA: "♠", 0xAB: "↔", 0xAC: "←", 0xAD: "↑", 0xAE: "→", 0xAF: "↓", 0xB0: "°",
    0xB1: "±", 0xB2: "″", 0xB3: "≥", 0xB4: "×", 0xB5: "∝", 0xB6: "∂", 0xB7: "•", 0xB8: "÷",
    0xB9: "≠", 0xBA: "≡", 0xBB: "≈", 0xBC: "…", 0xBD: "|", 0xBE: "—", 0xBF: "↵", 0xC0: "ℵ",
    0xC4: "⊗", 0xC5: "⊕", 0xC6: "∅", 0xC7: "∩", 0xC8: "∪", 0xC9: "⊃", 0xCA: "⊇", 0xCB: "⊄",
    0xCC: "⊂", 0xCD: "⊆", 0xCE: "∈", 0xCF: "∉", 0xD0: "∠", 0xD1: "∇", 0xD5: "∏", 0xD6: "√",
    0xD7: "⋅", 0xD8: "¬", 0xD9: "∧", 0xDA: "∨", 0xDB: "⇔", 0xDC: "⇐", 0xDD: "⇑", 0xDE: "⇒",
    0xDF: "⇓", 0xE0: "◊", 0xE1: "〈", 0xE5: "∑", 0xF1: "〉", 0xF2: "∫",
}
for _d in range(10):
    _SYMBOL[0x30 + _d] = str(_d)


def normalizar_caracter(c, fuente):
    o = ord(c)
    if "Symbol" in fuente:
        if 0xF020 <= o <= 0xF0FF:
            return _SYMBOL.get(o - 0xF000, "")
        if o < 0x100 and o in _SYMBOL:
            return _SYMBOL[o]
        return c
    if "MT Extra" in fuente and 0xF000 <= o <= 0xF0FF:
        return {0x6C: "ℓ", 0x20: " "}.get(o - 0xF000, "")
    if "Wingdings" in fuente and 0xF000 <= o <= 0xF0FF:
        return "□" if (o - 0xF000) in (0x71, 0x72, 0x6F, 0x6E, 0xA8) else "•"
    if 0xF000 <= o <= 0xF0FF:
        return "•"
    # letras matemáticas (𝒇, 𝑽 ...) -> letra base
    if 0x1D400 <= o <= 0x1D7FF:
        return unicodedata.normalize("NFKC", c)
    return c


def normalizar_texto(t, fuente=""):
    return "".join(normalizar_caracter(c, fuente) for c in t)
