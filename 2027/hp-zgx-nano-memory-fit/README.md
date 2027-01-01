# HP ZGX Nano: does my model fit?

A rough estimate of the memory a model's weights need: parameters (in billions) times bytes per parameter (2 for FP16, 0.5 for FP4), compared with the 128 GB of memory that the CPU and GPU share.

It counts weights only; the KV cache and the runtime need extra memory.

```
python main.py
```

No dependencies. Python 3.8+.

## Resumen

Calcula cuántos GB ocupan los pesos de un modelo y si caben en 128 GB de memoria compartida.

## Run

```bash
python main.py
```
