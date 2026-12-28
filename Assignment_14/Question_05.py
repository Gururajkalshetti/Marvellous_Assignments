# 5. Write a lambda function which accepts one number and returns True if number is even otherwise False.

Even = lambda Num : (Num % 2 == 0)

def main():
    No = int(input("Enter a Number:"))

    print("Number is Even :", Even(No))

if __name__ == "__main__":
    main()

