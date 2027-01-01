# 5. Write a program which contains filter(), map() and reduce() in it. Python application which contains one list of numbers. 
# List contains the numbers which are accepted from user. Filter should filter out all prime numbers. Map function will multiply each number by 2.
#  Reduce will return Maximum number from that numbers. (You can also use normal functions instead of lambda functions).  
#  Input List = [2, 70 , 11, 10, 17, 23, 31, 77]
# List after filter = [2, 11, 17, 23, 31]
# List after map = [4, 22, 34, 46, 62]
# Output of reduce = 62

from functools import reduce

def PrimeNum(Num):
    if Num <= 1:
        return False

    divisior = 2
    while divisior * divisior <= Num:
        if Num % divisior == 0:
            return False
        divisior += 1
    return True

def Multi(Num):
    return Num * 2

def Maxi(A, B):
    return A if A > B else B
    
    
def main():
    Data = []
    size = int(input("Enter Number Of Elements:"))

    for i in range(size):
        No = int(input())
        Data.append(No)
        print(Data)

    FData = list(filter(PrimeNum, Data))
    print("List After Filter:", FData)

    MData = list(map(Multi, FData))
    print("List After Map:", MData)

    RData = reduce(Maxi, MData)
    print("List After Reduce:", RData)

if __name__ == "__main__":
    main()





