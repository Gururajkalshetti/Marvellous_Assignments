# 5. Write a program which accepts N numbers from user and stores it into List. Returns addition of all prime numbers from that List.
# Main python file accepts N numbers from user and passes each number to ChkPrime() function which is part of our user-defined module named as MarvellousNum.
# Name of the function from main python file should be ListPrime().
# Input : Number of elements : 11
# Input Elements : 13  5  45  7  4  56  10  34  2  5  8
# Output : 54 (13 + 5 + 7 + 2 + 5)


from MarvellousNum import ChkPrime


def ListPrime(value):
    total = 0
    for num in value:
        if ChkPrime(num):
            total += num
    return total

def main():
    user = []
    size = int(input("Enter No. of Elements:"))

    for i in range(size):
        No = int(input())
        user.append(No)
        print(user)

    print("Total of primr is :", ListPrime(user))

if __name__ == "__main__":
    main()