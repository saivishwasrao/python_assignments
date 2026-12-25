def count (no):
    ab = no
    num = 0

    while no > 0:
        b = no % 10 
        num = num * 10 + b
        no = no // 10



    return num

def main():

    a = int(input("Enter the value :"))

   
    ans = count(a)

    if ans == a :
        print("It is palindrome", a)
    else:
        print("It is not palindrome",a)

    

    

if __name__ == "__main__":
    main()