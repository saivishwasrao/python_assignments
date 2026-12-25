def fact(no):
    num = 0
    
    for i in range(1,no):
        if( no % i == 0  ):
            num = num + i
    return num
               

def main():
    a = int(input("Enter the value :"))

    ans = fact(a)

    if (ans == a):
        print("It is a perfect number.")
    else:
        print("It is not perfect number.") 

if __name__ =="__main__":
    main()