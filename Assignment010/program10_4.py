# 4. Write a program which accepts one number and prints all even numbers till that
# number.
# Input: 10
# Output: 2 4 6 8 10

def even(No1):
    for i in range(1,No1 + 1,1):
        if(i % 2 == 0):
            print(i)
        
            
    

def main():
    Value1 = int(input("Enter Number : "))

    even(Value1)



if __name__ == "__main__":
    main()