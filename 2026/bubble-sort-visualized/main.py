def swap(a, i, j):
    a[i], a[j] = a[j], a[i]

def bubble_sort(values):
    data = list(values)
    n = len(data)
    for end in range(n - 1, 0, -1):
        for i in range(end):
            if data[i] > data[i + 1]:
                swap(data, i, i + 1)
    return data


if __name__ == "__main__":
    numbers = [5, 2, 8, 1]
    result = bubble_sort(numbers)
    print("input: ", numbers)
    print("output:", result)
    assert result == sorted(numbers)
