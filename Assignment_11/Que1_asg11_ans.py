def prime(no):
    
    count = 0

    for i in range(1, no + 1):
        if no % i == 0:
            count = count + 1

    if count == 2:
        return ("Prime number")
    else:
        return("Not prime")


def main():
    num = int(input("Enter the number :"))

    ans =prime(num)
    print (ans)


if __name__ =="__main__":
    main()