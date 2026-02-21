num1=input("enter first number: ")
num2=input("enter second number: ")
def verify_number(user_input):
    try:
        # Converting to float handles:
        # Positive (5), Negative (-5), Zero (0), and Decimals (5.5)
        val = float(user_input)
        return True
    except ValueError:
        return False
if(verify_number(num1) and verify_number(num2)):
    if(float(num2)>0):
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
