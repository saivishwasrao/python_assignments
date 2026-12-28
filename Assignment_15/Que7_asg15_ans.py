def main():
    data =["Hello","Jay","Ganesh"]
    
    values =list(filter(lambda no : len(no) > 5,data))


    print("String of data :",data)

    print("Length of string which is gerater than 5 :",values)
    

if __name__ == "__main__":
    main()