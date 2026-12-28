# 10. Write a lambda function which accepts three numbers and returns largest number.

Largest = lambda No1, No2, No3 : max(No1, No2, No3)

def main():
    value1 = int(input("Enter first number:"))
    value2 = int(input("Enter second number:"))
    value3 = int(input("Enter third number:"))

    print("Largest Number is:", Largest(value1,value2,value3))

if __name__ == "__main__":
    main()