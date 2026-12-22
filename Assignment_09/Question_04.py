def cube(X):
    Result = 0
    Result = X * X * X
    return Result

def main():
    value = int(input("Enter a number:"))

    Ans = cube(value)
    print("Cube of number is:", Ans)

if __name__ == "__main__":
    main()