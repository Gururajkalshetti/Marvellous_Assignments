# 3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Addition(No1, No2):
    result = 0
    result = No1 + No2
    return result

def Substraction(No1, No2):
    result = 0
    result = No1 - No2
    return result

def Multiplication(No1, No2):
    result = 0
    result = No1 * No2
    return result

def Division(No1, No2):
    result = 0
    result = No1 / No2
    return result

def main():
    value_1 = int(input("Enter first Number:"))
    value_2 = int(input("Enter second Number:"))

    Ans = Addition(value_1, value_2)
    print("Addition is:", Ans)

    Ans = Substraction(value_1, value_2)
    print("Substraction is:", Ans)

    Ans = Multiplication(value_1, value_2)
    print("Multiplication is:", Ans)

    Ans = Division(value_1, value_2)
    print("Division is:", Ans)

if __name__ == "__main__":
    main()