# Static types in Python with ty

TypeScript and Rust catch type errors before code runs. Python can do the same with type hints plus a static checker.

`main.py` defines `total(p: list[float]) -> float` and calls it once correctly and once with strings. Running it shows the error only appears at runtime.

## Run

```
python main.py
```

## Optional: check types before running

If you have uv installed, run Astral's ty (a type checker written in Rust; requires network to download):

```
uvx ty check main.py
```

Remove the `# type: ignore` comment to see ty report the bad call.

## Resumen

Una función con anotaciones de tipo en Python que muestra el error que ty detecta antes de ejecutar y que Python solo descubre en tiempo de ejecución.

## Run

```bash
python main.py
```
