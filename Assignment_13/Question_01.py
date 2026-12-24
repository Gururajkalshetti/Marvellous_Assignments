# 1. Write a program which accepts length and width of rectangle and prints area.

def area(size1, size2):
    result = 0
    result = size1 * size2
    return result

def main():
    length = int(input("enter the length:"))
    width = int(input("enter the width:"))

    Ans = area(length, width)
    print("Area of Rectangle is:", Ans)

if __name__ == "__main__":
    main()