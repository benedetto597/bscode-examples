"""Ray tracing cost vs. render-low-and-upscale (the core idea behind DLSS).

trace() stands in for an expensive per-pixel ray computation.
upscale() is a plain nearest-neighbor upscale; DLSS replaces this step
with a neural network that also uses previous frames and motion vectors.
"""
import time


def trace(x, y):
    return (x * 7 + y * 13) % 256


def render(w, h):
    return [[trace(x, y)
             for x in range(w)]
            for y in range(h)]


def upscale(img, k):
    out = []
    for row in img:
        big = [p for p in row
               for _ in range(k)]
        out += [big] * k
    return out


def main():
    t0 = time.perf_counter()
    native = render(1920, 1080)
    t_native = time.perf_counter() - t0

    t0 = time.perf_counter()
    low = render(960, 540)
    full = upscale(low, 2)
    t_low = time.perf_counter() - t0

    assert len(full) == len(native) == 1080
    assert len(full[0]) == len(native[0]) == 1920

    rays_native = 1920 * 1080
    rays_low = 960 * 540
    print(f"Native 1080p: {rays_native:,} rays in {t_native:.2f}s")
    print(f"540p + upscale: {rays_low:,} rays in {t_low:.2f}s")
    print(f"Ray reduction: {rays_native / rays_low:.0f}x")


if __name__ == "__main__":
    main()
