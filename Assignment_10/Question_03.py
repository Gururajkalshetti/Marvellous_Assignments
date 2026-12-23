# Write a program which accept one number and print the factorial of the Number.

def factorial(value):
    result = 1
    for i in range(1,value + 1):
        result *= i
    return result

def main():
    No = int(input("Enter a Num:"))

    Ans = factorial(No)
    print("Answer is:", Ans)

if __name__ == "__main__":
    main()