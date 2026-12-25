def fact(no):
    num = []

    for i in range (1, no + 1):
        
        if (no % i  == 0):
            num.append(i)

    return num

            

def main():

    a = int(input("Enter the value :"))
    ans = fact(a)

    print(ans)

if __name__ == "__main__":
    main()
