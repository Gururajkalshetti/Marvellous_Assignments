# 2. Write a program which accepts one number and prints its factors.

def factor(Num):
    value = []
    No = 1
    for i in range(1, Num + 1):
        if Num % i == 0:
            value.append(i)
    return value      

def main():
    Number = int(input("Enter a Number:"))

    Ans = factor(Number)
    print("Answer is:", Ans)

if __name__ == "__main__":
    main()