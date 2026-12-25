def fact(no1,no2):
    sum =(no1 + no2)
    
    sub = (no1 - no2)
    
    mul= ( no1 * no2)

    div = (no1 / no2)

    return sum,sub , mul, div
    

            

def main():

    a = int(input("Enter the first value :"))
    b= int(input("Enter the second value:"))
    ans = fact(a , b)

    print("Addition is :",ans[0])
    print("Subtraction is :",ans[1])
    print("Multiplication is :",ans[2])
    print("Division is :",ans[3])


if __name__ == "__main__":
    main()
