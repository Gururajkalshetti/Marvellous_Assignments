# 1. Write a program which accepts one character and checks whether it is vowel or consonant.

def check(character):
    result = ["a", "e", "i", "o", "u"]

    if character in result:
       return "Vowel"
    return "Consonant"   

def main():
    variable = input("enter a charcter:").lower()

    Ans = check(variable)
    print("Character is:", Ans)

if __name__ == "__main__":
    main()