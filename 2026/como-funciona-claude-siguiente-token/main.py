"""Toy next-word predictor: the same loop an LLM runs, at minimal scale."""
import random
from collections import defaultdict


def entrenar(texto):
    modelo = defaultdict(list)
    ps = texto.split()
    for a, b in zip(ps, ps[1:]):
        modelo[a].append(b)
    return modelo


def generar(modelo, inicio, n=8):
    salida = [inicio]
    for _ in range(n):
        ops = modelo.get(salida[-1])
        if not ops: break
        sig = random.choice(ops)
        salida.append(sig)
    return " ".join(salida)


if __name__ == "__main__":
    random.seed(42)
    corpus = (
        "el modelo lee el texto y el modelo predice la siguiente palabra "
        "y luego el modelo agrega la palabra al texto y repite el ciclo"
    )
    modelo = entrenar(corpus)

    # Probabilidades del siguiente token despues de 'el'
    opciones = modelo["el"]
    print("Despues de 'el':")
    for palabra in sorted(set(opciones)):
        p = opciones.count(palabra) / len(opciones)
        print(f"  {palabra:<8} {p:.2f}")

    print()
    for i in range(3):
        print(f"Generacion {i + 1}:", generar(modelo, "el"))
