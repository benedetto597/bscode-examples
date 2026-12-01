def bubble_sort(a):
  n = len(a)
  for i in range(n - 1):
    for j in range(n - 1 - i):
      if a[j] > a[j + 1]:
        a[j], a[j+1] = a[j+1], a[j]
  return a


if __name__ == "__main__":
  data = [5, 2, 4, 1]
  print("antes:", data)
  print("despues:", bubble_sort(list(data)))
