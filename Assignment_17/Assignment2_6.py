# 6. Write a program which accepts one number and displays the below pattern.
# Input : 5

def display(num):
    for i in range(num, 0, -1):
        print(" * " * i)

def main():
    value = int(input("Enter  a number:"))
    display(value)

if __name__ == "__main__":
    main()