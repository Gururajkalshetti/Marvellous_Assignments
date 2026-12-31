# 3. Write a program which accepts N numbers from user and stores it into List. Return Minimum number from that List.
# Input : Number of elements : 4
# Input Elements : 13  5  45  7
# Output : 5

def Minimum(Num):
    mini_val = Num[0]
    for n in Num:
        if n < mini_val:
            mini_val = n
    return mini_val

def main():
    user = []
    size = int(input("Enter No. of elements:"))

    for i in range(size):
        No = int(input())
        user.append(No)
        print(user)

    print("Minimum Number is:", Minimum(user))

if __name__ == "__main__":
    main()