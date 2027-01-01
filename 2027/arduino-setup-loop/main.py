"""Simulates the Arduino setup()/loop() cycle with the classic LED blink."""
import time

led = False


def setup():
    print("pin 13 como salida")


def loop():
    global led
    led = not led
    estado = "ON" if led else "OFF"
    print(f"LED {estado}")
    time.sleep(0.5)


if __name__ == "__main__":
    setup()
    # A real board never stops; here we run 4 passes so the demo ends.
    for _ in range(4):
        loop()
