# 5. Write a program which accepts one number and checks whether it is divisible by 3 and 5


# Input: 15
# Output: Divisible by 3 and 5

def Divisible(No1):
    if((No1 % 3 == 0) and (No1 % 5 == 0 )):
        return True
    else:
        return False
        


def main():

    Value1 = int(input("Enter first number : "))
    

    Ans = Divisible(Value1)

    if(Ans == True):
        print("Number is Divisible by 3 and 5")
    else:
        print("Number is not divisible by 3 and 5")

    

   

if __name__ == "__main__":
    main()