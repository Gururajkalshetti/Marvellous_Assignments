# 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

product = lambda No1, No2 : (No1 * No2)

def main():

    Data = []
    size = int(input("Enter Num. of Elements:"))

    for i in range(size):
        num = int(input())
        Data.append(num)
        print(Data)

    RData = reduce(product, Data)
    print("Data After Reduce:", RData)

if __name__ == "__main__":
    main()
