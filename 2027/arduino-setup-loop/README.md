# Arduino setup and loop, simulated in Python

Every Arduino sketch has two functions: `setup()` runs once when the board powers on, and `loop()` repeats forever. This script mimics that cycle with the classic blink: `setup()` prepares pin 13 and `loop()` toggles the LED every half second.

A real board loops endlessly; the simulation runs 4 passes so it finishes in about 2 seconds.

## Run

```
python main.py
```

No third-party packages required.

## Resumen

Simulación en Python del ciclo setup y loop de Arduino con el clásico parpadeo de un LED.

## Run

```bash
python main.py
```
