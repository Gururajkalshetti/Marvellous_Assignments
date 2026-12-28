# 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

from functools import reduce

Maximum = lambda No1, No2 : max(No1, No2)

def main():
    Data = []
    size = int(input("Enter No. of Elements: "))

    for i in range(size):
        No = int(input())
        Data.append(No)
        print(Data)

    RData = reduce(Maximum, Data)
    print("Data After Reduce:", RData)

if __name__ == "__main__":
    main() 