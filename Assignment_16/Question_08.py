# 8. Write a program which accept number from user and print that number of “*” on screen.
# Input : 5           Output : *   *   *   *   *

def Display(No):

    print(No * " * ")

def main():
    Num = int(input("Enter a Number:"))

    Display(Num)

if __name__ == "__main__":
    main()

