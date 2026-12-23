# Write a program which accept one number and print sun of All the first Natural Numbers 



def summation(element):
    N = 0

    for x in element:
        N = N + x
    return N
    
def main():
    sum = []
    size = int(input("Enter no of Elements:"))
    print("Enter num of elements")

    for i in range(size):
        No = int(input())

        sum.append(No)

    Ans = summation(sum)
    print("Answer is:",Ans)

if __name__ == "__main__":
    main()