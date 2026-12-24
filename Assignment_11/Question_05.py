# 5. Write a program which accepts one number and checks whether it is palindrome or not.

def palimdrome(Element):
    if Element < 0:
        return "Not Palindrome"

    original = Element
    Rev = 0

    while Element > 0:
        digit = Element % 10
        Rev = Rev * 10 + digit
        Element //= 10

    if original == Rev:
        return "Palindrome"
    return "Not Palindrome"


def main():
    value = int(input("Enter a num:"))
    Ans = palimdrome(value)
    print("Palimdrome_is :", Ans)


if __name__ == "__main__":
    main()