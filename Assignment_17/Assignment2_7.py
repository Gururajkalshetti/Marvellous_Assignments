# Write a program which accept one number and display below pattern.
# Input : 5
# Output :
# 1  2  3  4  5
# 1  2  3  4  5
# 1  2  3  4  5
# 1  2  3  4  5
# 1  2  3  4  5

def display(Num):
    for _ in range(Num):  # Row
        for j in range(1, Num + 1):
            print(j , end=" ")
        print()

def main():
    value = int(input("Enter a Number:"))

    display(value)

if __name__ == "__main__":
    main()

