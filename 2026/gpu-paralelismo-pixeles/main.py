"""Why GPUs matter: independent per-pixel work splits across many cores."""
import math


def brighten(p, amount=50):
    """Brighten one pixel value, capped at 255."""
    return min(p + amount, 255)


def steps(pixels, cores):
    """Sequential rounds needed if each core handles one pixel per round."""
    return math.ceil(pixels / cores)


def brighten_image(image, amount=50):
    """Apply brighten to every pixel; no pixel depends on another."""
    return [[brighten(p, amount) for p in row] for row in image]


if __name__ == "__main__":
    image = [
        [10, 40, 80],
        [120, 200, 250],
    ]
    print("original: ", image)
    print("brightened:", brighten_image(image))

    pixels = 1_000_000  # roughly a 1000x1000 image
    for cores in (1, 8, 10_000):
        print(f"{cores:>6} cores -> {steps(pixels, cores):>9} steps")
