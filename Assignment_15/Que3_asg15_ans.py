
def main():
    data =[1,2,3,4,5,6,7,8,9,10]
    
    values =list(filter(lambda no : no % 2 != 0,data))


    print("List of numbers:",data)

    print("Odd numbers :",values)
    

if __name__ == "__main__":
    main()