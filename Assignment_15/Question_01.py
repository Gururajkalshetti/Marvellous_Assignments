# 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

square = lambda Num : (Num ** 2)

def main():

    Data = []
    size = int(input("Enter the elements:"))

    for i in range(size):
        Num = int(input())
        Data.append(Num)
        print(Data)

    MData = list(map(square, Data))
    print("Data After Map:", MData)

if __name__ == "__main__":
    main()


