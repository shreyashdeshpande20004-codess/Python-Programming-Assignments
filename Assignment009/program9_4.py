# 4. Write a program which accepts one number and prints cube of that number.

def Cube(No):

    No = No * No * No
    return No
    



def main():
    
    Value = int(input("Enter Number : "))

    Ans = Cube(Value)

    print("Cube of No : ",Ans)

if __name__ == "__main__":
    main()