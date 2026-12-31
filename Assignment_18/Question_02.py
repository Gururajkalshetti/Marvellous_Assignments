# 2. Write a program which accepts N numbers from user and stores it into List. Return Maximum number from that List.
# Input : Number of elements : 7
# Input Elements : 13  5  45  7  4  56  34
# Output : 56

def Maximum(Num):
    max_value = Num[0]
    for n in Num:
        if n > max_value:
            max_value = n
    return max_value

def main():
    user = []
    size = int(input("Enter No. of Elements:"))

    for i in range(size):
        no = int(input())
        user.append(no)
        print(user)

    print("Maximum Number is :", Maximum(user))

if __name__ == "__main__":
    main()
        