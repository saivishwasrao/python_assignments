### lambda function can not used here ###

def display(no1 ,no2 ,no3):
    if(no1 >no2 and no1 > no3):
        return no1
    elif(no2 > no1 and no2 > no3):
        return no2
    else:
        return no3


def main():
    a = int(input("Enter the first value:"))
    b= int(input("Enter the second value:"))
    c= int(input("Enter the third value :"))
    ans =display(a,b,c)
    print("Maximum value is :",ans)
     
    



if __name__ =="__main__":
    main()