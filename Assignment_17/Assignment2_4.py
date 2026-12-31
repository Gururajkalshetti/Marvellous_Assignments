# 4. Write a program which accepts one number from user and returns addition of its factors.
# Input : 12    Output : 16    (1+2+3+4+6)

def Add(value):
    result = 0
    for i in range(1, value):
        if value % i == 0:
            result += i
    return result

def main():
    value = int(input("Enter a Number:"))

    print("Factor of a number is", Add(value))

if __name__ == "__main__":
    main()