def count (no):

    num = 0

    while no > 0:
        b = no % 10 
        num = num * 10 + b
        no = no // 10
      

    return num

def main():

    a = int(input("Enter the value :"))

    ans = count(a)

    print (ans)

if __name__ == "__main__":
    main()