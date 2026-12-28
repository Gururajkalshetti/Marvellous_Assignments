# 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

Divisible = lambda Num : (Num %3 == 0 and Num %5 == 0)

def main():
    Data = []
    size = int(input("Enter No. Of Elements:"))

    for i in range(size):
        No = int(input())
        Data.append(No)
        print(Data)

    FData = list(filter(Divisible, Data))
    print("Data After Filter:", FData)

if __name__ == "__main__":
    main()