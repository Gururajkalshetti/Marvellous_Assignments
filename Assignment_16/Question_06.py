# 6. Write a program which accept number from user and check whether that number is positive or negative or zero.
#Input : 11          Output : Positive Number
# Input : -8          Output : Negative Number
# Input : 0           Output : Zero

def Check(No):

    if (No > 0):
        print("Positive")
    elif (No == 0):
        print("Zero")
    else:
        print("Negative")

def main():
    value = int(input("Enter a Number :"))

    Check(value)

if __name__ == "__main__":
    main()