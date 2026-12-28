# 2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.


EvenCheck = lambda Num : (Num %2 == 0)

def main():

    Data = [23,14,98,61,37,44]
    #size = int(input("Enter No. of Elements:"))
    print(Data)

   
    FData = list(filter(EvenCheck, Data))
    print("Data After Filter:", FData)

if __name__ == "__main__":
    main()

