# 1. Write a lambda function which accepts one number and returns square of that number.

Square = lambda Num : (Num ** 2)

def main():
    Num = int(input("Enter a Number:"))

    print("Square of The Number is:", Square(Num))

if __name__ == "__main__":
    main()