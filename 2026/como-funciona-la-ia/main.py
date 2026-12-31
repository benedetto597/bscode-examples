from collections import defaultdict
from collections import Counter

TEXTO = (
    "el gato duerme . el gato come . el gato juega . "
    "el perro ladra . el perro corre . el sol sale ."
)


def entrenar(texto):
    p = texto.lower().split()
    modelo = defaultdict(Counter)
    for a, b in zip(p, p[1:]):
        modelo[a][b] += 1
    return modelo


def predecir(modelo, palabra):
    sig = modelo[palabra]
    return sig.most_common(1)[0][0]


def probabilidades(modelo, palabra):
    sig = modelo[palabra]
    total = sum(sig.values())
    return {w: c / total for w, c in sig.most_common()}


def generar(modelo, inicio, n=4):
    frase = [inicio]
    for _ in range(n):
        if not modelo.get(frase[-1]):
            break
        frase.append(predecir(modelo, frase[-1]))
    return " ".join(frase)


if __name__ == "__main__":
    modelo = entrenar(TEXTO)
    print("Que sigue a 'el':")
    for palabra, prob in probabilidades(modelo, "el").items():
        print(f"  {palabra:<6} {prob:.0%}")
    print("Prediccion:", predecir(modelo, "el"))
    print("Generado:", generar(modelo, "el"))
