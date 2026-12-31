# 4. Write a program which accepts N numbers from user and stores it into List. Accepts one another number from user and returns frequency of that number from List.
# Input : Number of elements : 11
# Input Elements : 13  5  45  7  4  56  5  34  2  5  65
# Element to search : 5
# Output : 3

def check(Num, target):
    count = 0
    for no in Num:
        if no == target:
            count += 1
    return count

def main():
    user = []
    size = int(input("Enter no. of elements:"))

    for i in range(size):
        No = int(input())
        user.append(No)
        print(user)

    target = int(input("Element to search:"))

    print("Output is :", check(user, target))

if __name__ == "__main__":
    main()
          