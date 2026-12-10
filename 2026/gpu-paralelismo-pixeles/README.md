# GPU parallelism with pixels

Shows why GPUs matter: brightening an image applies the same operation to every pixel, and no pixel depends on another. With 1 core, a 1,000,000-pixel image takes 1,000,000 steps; with 8 cores (a typical CPU), 125,000; with 10,000 cores (GPU-scale), only 100.

The step count is a simplified model (one pixel per core per step); real GPUs also depend on memory bandwidth and scheduling.

Run: `python main.py` (standard library only).

## Resumen

Simula cómo aclarar los píxeles de una imagen se reparte entre muchos núcleos y por qué una GPU necesita muchos menos pasos que una CPU.

## Run

```bash
python main.py
```
