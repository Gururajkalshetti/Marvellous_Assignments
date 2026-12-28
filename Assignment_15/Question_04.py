# 4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Addition = lambda A, B : (A+B)

def main():

    Data = []
    size = int(input("Enter No. of Elements:"))

    for i in range(size):
        No = int(input())
        Data.append(No)
        print(Data)

    RData = reduce(Addition, Data)
    print("Data After Reduce:", RData)

if __name__ == "__main__":
    main()


