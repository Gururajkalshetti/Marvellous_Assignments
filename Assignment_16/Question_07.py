# 7. Write a program which contains one function that accept one number from user and returns true if number is divisible by 5 otherwise return false.
 
def Divisible(No):
    return No %5 == 0


def main():
    value = int(input("Enter a Number:"))

    print("Number is Divisible by 5:", Divisible(value))

if __name__ == "__main__":
    main()
