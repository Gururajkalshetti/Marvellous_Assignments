# 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

Greater = lambda Num : (len(Num) > 5)

def main():

    Data = []
    Size = int(input("Enter Names of Strings:"))

    for i in range(Size):
        No = input()
        Data.append(No)
        print(Data)

    FData = list(filter(Greater, Data))
    print("Data After Filter:", FData)

if __name__ == "__main__":
    main()