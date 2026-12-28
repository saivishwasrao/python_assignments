
def main():
    data =[1,2,3,4,5]
    
    values =list(map(lambda no : no *no,data))


    print("List of numbers:",data)

    print("Square :",values)
    

if __name__ == "__main__":
    main()