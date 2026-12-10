# Find the maximum

A minimal algorithm: keep the largest value seen so far while walking a non-empty list once. It does n-1 comparisons, so it runs in O(n) time and O(1) extra space for the loop state (the slice `numbers[1:]` makes a copy; use `itertools.islice` to avoid it).

Run: `python main.py`

## Resumen

Encuentra el número mayor de una lista recorriéndola una sola vez.

## Run

```bash
python main.py
```
