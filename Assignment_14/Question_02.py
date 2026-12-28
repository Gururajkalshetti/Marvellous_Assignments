# 2. Write a lambda function which accepts one number and returns cube of that number.

Cube = lambda N0 : (N0 ** 3)

def main():
    Num = int(input("Enter a Number:"))

    print("Cube of the Number is:", Cube(Num))

if __name__ == "__main__":
    main()