def main():
    data =[1,2,3,14,15,20,18,30,60]
    
    values =list(filter(lambda no : no % 3 == 0 and no % 5 == 0,data))


    print("List of numbers :",data)

    print("Number which divisible by 3 and 5 :",values)
    

if __name__ == "__main__":
    main()