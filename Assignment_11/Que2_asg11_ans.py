def count (no):

    num = 0

    while no > 0:
        no = no // 10

        num = num + 1

    return num

def main():

    a = int(input("Enter the value :"))

    ans = count(a)

    print (ans)

if __name__ == "__main__":
    main()
    
    
