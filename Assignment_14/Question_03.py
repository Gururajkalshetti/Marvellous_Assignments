# 3. Write a lambda function which accepts two numbers and returns maximum number.

Maximum = lambda No1, No2 : (No1 if No1 > No2 else No2 )

def main():
    value1 = int(input("Enter First Number:"))
    value2 = int(input("Enter second Number:"))

    print("Maximum Number is:", Maximum(value1, value2))
   
if __name__ == "__main__":
    main()

