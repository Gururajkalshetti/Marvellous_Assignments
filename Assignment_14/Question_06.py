# 6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.

Odd = lambda Num : (Num % 2 != 0)

def main():
    No = int(input("Enter a Number:"))

    print("Number is Odd :", Odd(No))

if __name__ == "__main__":
    main()