import random


def is_sorted(a):
    for i in range(len(a) - 1):
        if a[i] > a[i + 1]:
            return False
    return True


def bogosort(a):
    while not is_sorted(a):
        random.shuffle(a)
    return a


if __name__ == "__main__":
    random.seed(7)
    data = [3, 1, 2, 5, 4]
    print("input :", data)
    print("sorted:", bogosort(list(data)))
