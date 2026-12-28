# 9. Write a lambda function which accepts two numbers and returns multiplication.

Multiplication = lambda No1, No2 : (No1 * No2)

def main():
    value1 = int(input("Enter First Number:"))
    value2 = int(input("Enter Second Number:"))

    print("Multiplication is:", Multiplication(value1, value2))

if __name__ == "__main__":
    main()