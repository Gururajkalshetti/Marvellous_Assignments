# 1. Write a program which accepts one number and checks whether it is prime or not.

def check(No):
    result = 0
    
    for i in range(1,No + 1):
        if No % i == 0:
            result += 1

    if result == 2:
        return "Prime Number"
    return "Composite Number"

def main():
    value = int(input("Enter a Number:"))

    Ans = check(value)
    print("Answer is:", Ans)

if __name__ == "__main__":
    main()