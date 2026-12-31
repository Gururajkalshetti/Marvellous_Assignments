# 1. Write a program which accepts N numbers from user and stores it into List. Return addition of all elements from that List.
# Input : Number of elements : 6
# Input Elements : 13  5  45  7  4  56
# Output : 130

def Addition(user):
    total = 0
    for num in user:
        total += num
    return total

def main():
    value = []
    size = int(input("Enter the no. of elements:"))
    print("enter numbers")

    for i in range(size):
        num = int(input())
        value.append(num)
        print(value)
    print("Total is:", Addition(value))

if __name__ == "__main__":
    main()

