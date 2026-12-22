#3. Write a program which accepts one number and prints factorial of that number.
#Input: 5
#Output: 120

def factorial(No1):
    factt = 1
    for i in range(1,No1 + 1,1):
        factt = factt * i
    return factt


def main():
    Value1 = int(input("Enter Number : "))

    Ans = factorial(Value1)

    print("factorial is : ",Ans)

if __name__ == "__main__":
    main()
