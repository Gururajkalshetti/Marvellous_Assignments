# 6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.

from functools import reduce

Minimum = lambda No1, No2 : min(No1, No2)

def main():
    Data = []
    size = int(input("EnterThe No. of elements:"))

    for i in range(size):
        num = int(input())
        Data.append(num)
        print(Data)

    RData = reduce(Minimum, Data)
    print("Data AFter Reduce:", RData)

if __name__ == "__main__":
    main()