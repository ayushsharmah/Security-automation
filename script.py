def add(a,b):
    return a+b
def subtract (a,b):
    return a-b
def multiply (a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "cannot divide by zero"
    return a/b

def calculator ():
  while True:
    print(" **********THIS IS A SIMPLE CALCULATOR*********** ")
    print("operations + - * /")
    print("enter quit to cancel the program")
    num1=input(" ~~~~Enter the first number: ")
    if num1==("quit"):
        break

    try:
        num1= float(num1)
        operator=input("enter the operator: ")
        num2=float(input("enter the second number: "))
        if operator== "+":
            print("results:" ,add(num1,num2))
        elif operator=="-":
            print("results:",subtract(num1,num2))
        elif operator=="*":
            print("results:",multiply(num1,num2))
        elif operator=="/":
            print("results:",divide(num1,num2))
        else:
            print("invalid operator")
    except ValueError:
      print("thats not a number")


calculator()





