# 1. Write a program which contains one lambda function which accepts one parameter and return power of two.
# Input : 4    Output : 16
# Input : 6    Output : 64

power = lambda Num : Num ** 2

def main():
    value = int(input("Enter a Number:"))

    print("Output is:", power(value))

if __name__ == "__main__":
    main()