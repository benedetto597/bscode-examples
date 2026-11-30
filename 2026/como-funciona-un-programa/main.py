def suma(nums):
    total = 0
    for n in nums:
        total += n
    return total


if __name__ == "__main__":
    valores = [2, 5, 3, 4]
    total = 0
    for n in valores:
        total += n
        print(f"suma parcial: {total}")
    print(f"resultado: {suma(valores)}")
