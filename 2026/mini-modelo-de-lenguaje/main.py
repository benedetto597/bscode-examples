words = "el gato come el pez".split()
model = {}
for a, b in zip(words, words[1:]):
    d = model.setdefault(a, {})
    d[b] = d.get(b, 0) + 1


def next_word(w):
    opts = model[w]
    return max(opts, key=opts.get)


if __name__ == "__main__":
    print("model:", model)
    for w in ("el", "gato", "come"):
        print(f"{w} -> {next_word(w)}")
