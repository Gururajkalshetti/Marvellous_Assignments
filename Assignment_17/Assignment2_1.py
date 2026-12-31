# 1.  Create one module named as Arithmetic which contains 4 functions as Add() for addition, Sub() for subtraction, Mult() for multiplication and Div() for division. 
# All functions accept two parameters as number and perform the operation.
#  Write one python program which calls all the functions from Arithmetic module by accepting the parameters from user.

from Arithmetic_module import *

def main():
    value1 = int(input("Enter First Number:"))
    value2 = int(input("Enter Second Number:"))

    Ans = Add(value1, value2)
    print("Addition is:", Ans)

    Ans = Sub(value1, value2)
    print("Subtraction is:", Ans)

    Ans = Mul(value1, value2)
    print("Multiplication is:", Ans)

    Ans = Div(value1, value2)
    print("Division is:", Ans)

if __name__ == "__main__":
    main()
