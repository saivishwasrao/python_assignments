def area(b,PI=3.14):

    value = PI * b * b
    return value
    

def main():
    leg = int(input("Enter radius of circule :"))
    

    ans = area( leg)
    print("Area of circule :",ans)


if __name__ =="__main__":
    main()