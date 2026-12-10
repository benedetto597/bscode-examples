def find_max(numbers):
    largest = numbers[0]
    for n in numbers[1:]:
        if n > largest:
            largest = n
    return largest


if __name__ == "__main__":
    data = [3, 8, 2, 11, 5]
    print(f"Input: {data}")
    print(f"Largest: {find_max(data)}")
