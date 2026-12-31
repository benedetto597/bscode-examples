# Free AI runs locally

A tiny bigram word model that shows the idea behind open source AI: the trained "weights" (here, which word follows which) live in your machine's memory, and generation happens locally with no network and no per-request cost.

- `entrenar(texto)` builds the weights from a text.
- `generar(pesos, inicio, n)` produces words using only those weights.

Standard library only, Python 3.10+.

```
python main.py
```

## Resumen

Un modelo de palabras diminuto que se entrena y genera texto en tu máquina, sin red, como una IA open source local.

## Run

```bash
python main.py
```
