# 2. Write a program which accepts one number and prints sum of first N natural numbers.
# Input: 5
# Output: 15

def Sum(No1):
    i = 0
    Summ = 0
    for i in range(1,No1 + 1,1):
        Summ = Summ + i
    
    return Summ
        


def main():
    Value1 = int(input("Enter first number : "))

    

    Ans = Sum(Value1)

    print("Sum is : ",Ans)



    
    

if __name__ == "__main__":
    main()