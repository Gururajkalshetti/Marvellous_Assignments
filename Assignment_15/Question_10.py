# 10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

count = lambda Num : (Num %2 == 0)

def main():
    Data = []
    size = int(input("Enter No. of elements:"))

    for i in range(size):
        num = int(input())
        Data.append(num)
        print(Data)

    FData = list(filter(count, Data))
    print("Data After Filter:", len(FData))

if __name__ ==  "__main__":
    main()