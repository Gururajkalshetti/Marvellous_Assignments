# 2. Write a program which contains one lambda function which accepts two parameters and return its multiplication.
# Input : 4  3    Output : 12
# Input : 6  3    Output : 18

mul = lambda No1, No2 : (No1 * No2)

def main():
    value1 = int(input("Enter First Number:"))
    value2 = int(input("Enter Second Number:"))

    print("Multiplication is:", mul(value1, value2))

if __name__ == "__main__":
    main()
