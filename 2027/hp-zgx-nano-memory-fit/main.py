"""Estimate whether a model's weights fit in 128 GB of shared memory."""

BYTES = {"fp16": 2, "fp4": 0.5}


def gb_needed(b, fmt):
    """b = parameters in billions; returns GB for the weights only."""
    return b * BYTES[fmt]


def fits(b, fmt, mem=128):
    return gb_needed(b, fmt) <= mem


print(gb_needed(70, "fp4"))  # 35.0
print(fits(70, "fp16"))  # False


if __name__ == "__main__":
    print()
    print(f"{'params':>8} {'fmt':>5} {'GB':>7}  fits in 128 GB")
    for b in (8, 70, 200):
        for fmt in BYTES:
            gb = gb_needed(b, fmt)
            print(f"{b:>7}B {fmt:>5} {gb:>7.1f}  {fits(b, fmt)}")
    print("\nWeights only: KV cache and runtime need extra room.")
