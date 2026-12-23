# 5. Write a program which accepts one number and prints all odd numbers till that number.

def div(num):
    Result = 0
    if (num %3 == 0 and num %5 == 0):
        print("Num is divisible by 3 & 5")
    else:
        print("Num is Not Divisible by 3 & 5")

def main():
    value = int(input("Enter a num:"))
    Ans = div(value)

if __name__ == "__main__":
    main()