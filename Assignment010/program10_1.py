# 1. Write a program which accepts one number and prints multiplication table of that
#number.
#Input: 4
#Output:
# 4 8 12 16 20 24 28 32 36 40

def mult(No1):
    for i in range(1,11,1):
        print(No1 * i)


def main():
    Value1 = int(input("Enter first number : "))

    print("Table of ",Value1)

    mult(Value1)

    
    

if __name__ == "__main__":
    main()