# 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.

CheckOdd = lambda Num : (Num %2 != 0)

def main():

    Data = []
    size = int(input("Enter Num of Elements:"))

    for i in range(size):
        No = int(input())
        Data.append(No)
        print(Data)

    FData = list(filter(CheckOdd, Data))
    print("Data After Filter:", FData)

if __name__ == "__main__":
    main()