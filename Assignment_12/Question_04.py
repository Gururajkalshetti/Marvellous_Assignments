# 4. Write a program which accepts one number and prints that many numbers starting from 1.

def check(No):
    Numbers = []
    result = 0
    for i in range(1, No + 1):
        Numbers.append(i)
    return Numbers

def main():
    value = int(input("Enter a number:"))

    Ans = check(value)
    print("order is:", *Ans)

if __name__ == "__main__":
    main()