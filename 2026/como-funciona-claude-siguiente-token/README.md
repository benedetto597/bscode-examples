# How does Claude work? Next-token prediction in miniature

A language model like Claude generates text one token at a time: it computes probabilities for the next token, picks one, appends it and repeats.

This example reproduces that loop at a tiny scale with a word-level bigram model:

- `entrenar(texto)` records which word follows which (repeated entries act as frequencies).
- `generar(modelo, inicio, n)` picks the next word at random, weighted by those frequencies, and repeats.

Real models use transformers over subword tokens and billions of parameters, but the generation loop is the same idea.

No dependencies. Run:

```
python main.py
```

## Resumen

Un predictor de la siguiente palabra en Python puro que reproduce, a escala mínima, el ciclo con el que un modelo como Claude genera texto.

## Run

```bash
python main.py
```
