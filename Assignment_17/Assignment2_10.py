# 10. Write a program which accept number from user and return addition of digits in that number.
# Input : 5187934    Output : 37


def sum_digit(num):
    n = abs(num)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

def main():

    user = int(input("Enter the Numbers:"))
    print(sum_digit(user))

if __name__ == "__main__":
    main()