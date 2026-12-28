from functools import reduce

def main():
    data=[1,2,3,4,5,6,7,8,9]
    
    values =reduce(lambda no1,no2 : no1 * no2,data)

    print("Numbers :",data)

    print("Product of all:",values)


    
if __name__ =="__main__":
    main()