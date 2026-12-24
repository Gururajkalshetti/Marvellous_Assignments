# 2. Write a program which accepts radius of circle and prints area of circle.

def circle(radius, Pi = 3.14):
    Area = Pi * radius * radius
    return Area

def main():
    input_radius = int(input("Enter the radius of circle:"))

    Ans = circle(input_radius)
    print("Area of Circle is:", Ans)

if __name__ == "__main__":
    main()
