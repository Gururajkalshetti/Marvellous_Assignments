# 2. Write a program which accepts one number and displays the below pattern.
# Input : 5


def display(num):
    row = " * " * num
    for i in range(num):
        print(row)

def main():
    value = int(input("Enter  a number:"))
    display(value)

if __name__ == "__main__":
    main()
