# 5. Write a program which accepts marks and displays grade.

def student(marks):
    result = 0

    if marks >= 75:
        print("Distination")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("second class")
    else:
        print("Fail")

def main():
    user = int(input("enter students marks:"))

    Ans = student(user)

if __name__ == "__main__":
    main()

