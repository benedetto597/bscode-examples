import string
from pathlib import Path

STOP = {"de", "en", "la", "el", "un", "una", "con",
        "y", "o", "si", "los", "las", "para", "por"}


def leer(ruta):
    txt = Path(ruta).read_text("utf-8")
    _, cab, cuerpo = txt.split("---", 2)
    meta = {}
    for l in cab.strip().splitlines():
        k, v = l.split(": ", 1)
        meta[k] = v
    return meta, cuerpo


def limpiar(texto):
    sin_signos = texto.lower().translate(
        str.maketrans("", "", string.punctuation))
    return " ".join(w for w in sin_signos.split() if w not in STOP)


def crear_indice(carpeta):
    # Only the one-line description of each skill goes into the index.
    indice = {}
    for ruta in sorted(Path(carpeta).glob("*/SKILL.md")):
        meta, _ = leer(ruta)
        indice[ruta] = limpiar(meta["description"])
    return indice


def elegir(indice, pedido):
    pide = set(pedido.lower().split())
    for ruta, desc in indice.items():
        if pide & set(desc.split()):
            return leer(ruta)[1]
    return None


if __name__ == "__main__":
    carpeta = Path(__file__).parent / "skills"
    indice = crear_indice(carpeta)
    total = sum(len(r.read_text("utf-8")) for r in indice)
    inicio = sum(len(d) for d in indice.values())
    print(f"Skills encontradas: {len(indice)}")
    print(f"Caracteres leidos al inicio: {inicio} de {total}")
    print()
    pedidos = [
        "haz un cubo 3d",
        "reporte de ventas en sql",
        "traduce este texto",
    ]
    for pedido in pedidos:
        cuerpo = elegir(indice, pedido)
        if cuerpo is None:
            print(f"{pedido!r} -> ninguna skill, no se carga nada")
        else:
            titulo = cuerpo.strip().splitlines()[0]
            print(f"{pedido!r} -> carga {titulo!r} ({len(cuerpo)} caracteres)")
