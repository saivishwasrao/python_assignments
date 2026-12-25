def fact(no):
    num=0    

    for i in range(1,no +1):
        print(i)


def main():

    a = int(input("Enter the value :"))

  
    ans = fact(a)

    print(ans)

   


if __name__ == "__main__":
    main()
