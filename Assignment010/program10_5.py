# 5.Write a program which accepts one number and prints all odd numbers till that number.

def odd(No1):
    for i in range(1, No1+1 , 1):
        if(i % 2 != 0):
            print(i)

def main():
    Value1 = int(input("Enter first number : "))

    odd(Value1)

if __name__ == "__main__":
    main()