from functools import reduce

def main():
    data=[10,20,30,45,67,96,90,78]
    
    values =reduce(lambda no1,no2 : no1 if no1 > no2 else no2,data)

    print("Numbers :",data)

    print("Maximum number :",values)


    
if __name__ =="__main__":
    main()