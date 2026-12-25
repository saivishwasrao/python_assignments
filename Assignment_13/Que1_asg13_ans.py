def area(a,b):

    value = a * b
    return value
    
def main():
    leg = int(input("Enter length of rectangle :"))
    wid = int(input("Enter width of rectangle :"))

    ans = area(leg ,wid)
    print("Area of rectangle:",ans)


if __name__ =="__main__":
    main()