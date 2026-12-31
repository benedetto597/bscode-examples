# How AI works, in miniature

A tiny bigram language model in pure Python. It counts which word follows each word in a small text, turns the counts into probabilities and predicts the most frequent next word. Large models like ChatGPT also predict the next word, but with a neural network trained on far more text.

Run:

```
python main.py
```

Expected: after "el" the model sees gato 50%, perro 33%, sol 17%, and predicts "gato".

## Resumen

Un modelo de lenguaje mínimo en Python que cuenta qué palabra sigue a cada una y predice la más frecuente.

## Run

```bash
python main.py
```
