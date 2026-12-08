# Ray tracing to DLSS: render less, upscale

Ray tracing costs at least one ray per pixel. DLSS renders at a lower resolution and reconstructs the full-resolution frame with a neural network.

This example simulates the idea in pure Python: `render` calls `trace` once per pixel, and `upscale` enlarges the image with nearest-neighbor scaling (a simple stand-in for the AI step). Halving width and height cuts the ray count by 4x.

Run: `python main.py` (Python 3.8+, no dependencies).

## Resumen

Compara el costo de trazar un rayo por píxel a resolución nativa contra renderizar a la mitad y escalar, la idea base de DLSS.

## Run

```bash
python main.py
```
