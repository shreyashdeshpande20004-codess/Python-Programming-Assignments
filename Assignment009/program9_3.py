#3. Write a program which accepts one number and prints square of that number.
#Input: 5
#Output: 25

def Square(No):

    No = No * No
    return No
    



def main():
    
    Value = int(input("Enter Number : "))

    Ans = Square(Value)

    print("Square of No : ",Ans)

if __name__ == "__main__":
    main()