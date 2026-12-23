# Write a program which accept one number and print all the Odd numbers til that number. 

def Oddcheck(Num):
    Odd = []
    for i in range(1, Num + 1):
        if i % 2 != 0:
            Odd.append(i)
    return Odd
            
def main():
    value = int(input("Enter a Number:"))

    Ans = Oddcheck(value)
    print("Odd Numbers Are :", Ans)

if __name__ == "__main__":
    main()