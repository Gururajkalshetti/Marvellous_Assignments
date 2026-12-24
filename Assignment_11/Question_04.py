# 4. Write a program which accepts one number and prints reverse of that number.

def reverse(Num):
    order = []
    for x in range(len(Num) -1, -1, -1):
        order.append(Num[x])
    return order

def main():
    user = []
    size = int(input("Enter No of elements:"))
    print("Enter Numbers:")
    
    for i in range(size):
        N = int(input())
        user.append(N)

    Ans = reverse(user)
    print("Reverse order is:", Ans)

if __name__ == "__main__":
    main()

