# Write a program which accept one number and print all the Even numbers till that number.

def evencheck(num):
    even = []
    for i in range(1, num + 1):
        if i % 2 == 0:
            even.append(i)
    return even

def main():
    value = int(input("Enter a num")) 

    Ans = evencheck(value)
    print("Answer is:", Ans)

if __name__ == "__main__":
    main()



    