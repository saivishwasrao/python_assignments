max = lambda a,b :a if a>b else b
def main():
    a = int(input("Enter the first number:"))
    b = int(input("Enter the second number:"))
    ans = max(a,b)
    print("maximum number is  :",ans)



if __name__ =="__main__":
    main()