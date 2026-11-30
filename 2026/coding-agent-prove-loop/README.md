# Coding agent prove loop

A minimal verify-and-fix loop. `prove` runs a check command, and only reports success when the exit code is 0. On failure it passes the real output to a `fix` callback and retries.

The demo creates a buggy `add` function in a temp directory, lets the loop detect the failing assertion, patch the bug, and prove the result.

Run: `python main.py`

## Resumen

Un ciclo mínimo que ejecuta pruebas, lee el error real, corrige y solo declara éxito cuando el código de salida es cero.

## Run

```bash
python main.py
```
