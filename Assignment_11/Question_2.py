def main():
    Data = []
    size = int(input("Enter No of Elements:"))
    print("Enter Numbers:")

    for i in range(size):
        N = int(input())
        Data.append(N)

    print("Length of Data:", len(Data))
        
if __name__ == "__main__":
    main()