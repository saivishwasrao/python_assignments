def main():
    a = int(input("Enter the value :"))

    if (a >= 75 and a<=100):
        print("Distinction!")
    elif(a >= 60 and a < 75 ):
        print("First class")
    elif(a >= 50 and a < 60):
        print("Second class")
    else:
        print("Fail")

if __name__ =="__main__":
    main()