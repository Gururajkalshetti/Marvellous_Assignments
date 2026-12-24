#3. Write a program which accepts one number and prints binary equivalent.

def binary(num, base=2):
    if num == 0:
        return "0"

    result = ""
    while num > 0:
        rem = num % base
        result = str(rem) + result
        num //= base

    return result


def main():
    input_num = int(input("Enter a number:"))
    Ans = binary(input_num)
    print("Binary equivalent is:", Ans)


if __name__ == "__main__":
    main()