# 3. Write a program which accepts one number and prints factorial of that number.

def square(X):
    Result = 0
    Result = X * X
    return Result

def main():
    value = int(input("Enter a Number:"))
    Ans = square(value)
    print("Square of Number is:",Ans)

if __name__ == "__main__":
    main()
