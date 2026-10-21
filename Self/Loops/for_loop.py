def prime_numbers(n: int) -> None:
    for number in range(2, n):
        for num in range(2, number):
            if number % num == 0:
                print(f"{number} is equal to {number // num} * {num}")
                break
        else:
            print(f"{number} is a prime number")


if __name__ == "__main__":
    print(prime_numbers(10))