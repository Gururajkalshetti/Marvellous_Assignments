# 7. Write a lambda function which accepts one number and returns True if divisible by 5.

Check = lambda Num : (Num % 5 == 0)

def main():
    No = int(input("Enter a Number:"))

    print("Number is Divisible by 5:", Check(No))

if __name__ == "__main__":
    main()