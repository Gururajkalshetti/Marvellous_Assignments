# 3. Write a program which accepts one number from user and returns its factorial.
# Input : 5    Output : 120

def factorial(value):
    result = 1
    for i in range(1, value + 1):
        result *= i
    return result

def main():
    value = int(input("Enter a Number:"))

    print("Factorial of Number is:", factorial(value))

if __name__ == "__main__":
    main()