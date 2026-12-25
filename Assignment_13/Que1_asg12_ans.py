def display(value):

    num = "aeiouAEIOU"

    if value in num:
        print("It is vowel") 
    else:
        print("It is consonant")

    return value
    


def main():

    a = str(input("Enter the character :"))
    ans = display(a)
    print(type(a))

if __name__ == "__main__":
    main()
