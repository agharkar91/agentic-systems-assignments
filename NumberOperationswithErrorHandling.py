num1=input("enter first number: ")
num2=input("enter second number: ")
if(num1.isdigit() and num2.isdigit()):
    if(int(num2)>0):
        x=int(num1)
        y=int(num2)
        product=x*y
        division=x/y
        print(f"product of {num1} and {num2} is {product}")
        print(f"division of {num1} and {num2} is {division}")
    else:
        print("second number should be non-zero")
else:
    print("enter integers as input.")
