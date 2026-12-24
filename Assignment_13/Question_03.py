# 3. Write a program which accepts one number and checks whether it is perfect number or not.

def is_perfect(n):
    if n <= 1:
        return False

    total = 0
    for i in range(1, n // 2 + 1):
        if n % i == 0:
            total += i

    return total == n


def main():
    value = int(input("Enter a number: "))
    if is_perfect(value):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


if __name__ == "__main__":
    main()