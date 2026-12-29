# 9. Write a program which display first 10 even numbers on screen.
#Output :    2   4   6   8   10   12   14   16   18   20

def Even(No):
    return No % 2 == 0

def main():
    Num =  []
    
    for i in range(1, 21):
        if Even(i):
            Num.append(i)
    print("output is :", Num)

if __name__ =="__main__":
    main()