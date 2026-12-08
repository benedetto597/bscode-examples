"""Static types in Python: annotate, then let a checker (ty) catch bugs early."""


def total(p: list[float]) -> float:
    return sum(p)


if __name__ == "__main__":
    print(total([10.5, 4.5]))  # 15.0

    # A static checker like ty flags this line without running it.
    # At runtime, Python only fails when the line executes:
    try:
        print(total(["10", "4"]))  # type: ignore[arg-type]
    except TypeError as exc:
        print(f"Runtime error (ty would catch it earlier): {exc}")
