def ChkGreater(No1, No2):
    Result = 0
    if(No1 > No2):
        return No1
    else:
        return No2
      
def main():
    value1 = int(input("Enter First Number:"))
    value2 = int(input("Enter second Number:"))

    Ans = ChkGreater(value1, value2)
    print("Greater Number is:", Ans)

if __name__ == "__main__":
    main()