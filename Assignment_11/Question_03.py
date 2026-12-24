#  3. Write a program which accepts one number and prints sum of digits.

def sum(Element):
    No = 0

    for x in Element:
        No = No + x
    return No

def main():
    user = []
    size = int(input("Enter No of elements:"))
    print("Enter Numbers:")

    for i in range(size):
        N = int(input())
        user.append(N)

    Ans = sum(user)
    print("Sum of Number is:", Ans)

if __name__ == "__main__":
    main()