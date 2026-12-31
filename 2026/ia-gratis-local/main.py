import random
from collections import defaultdict


def entrenar(texto):
    """Aprende que palabra sigue a cada palabra: estos son los 'pesos'."""
    pesos = defaultdict(list)
    pal = texto.split()
    for a, b in zip(pal, pal[1:]):
        pesos[a].append(b)
    return pesos


def generar(pesos, inicio, n=5):
    """Genera hasta n palabras usando solo los pesos en memoria."""
    out = [inicio]
    for _ in range(n):
        sig = pesos.get(out[-1])
        if not sig:
            break
        out.append(random.choice(sig))
    return " ".join(out)


if __name__ == "__main__":
    random.seed(7)
    corpus = (
        "el modelo corre en tu maquina "
        "el modelo responde sin internet "
        "tu maquina paga la electricidad "
        "el codigo esta en github"
    )
    pesos = entrenar(corpus)
    print("Pesos aprendidos:", len(pesos), "palabras")
    for inicio in ["el", "tu", "modelo"]:
        print(inicio, "->", generar(pesos, inicio, n=6))
