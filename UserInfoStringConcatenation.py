firstName=input("enter first name: ")
lastName=input("enter last name: ")
age=input("enter age: ")

def verify_number(user_input):
    try:
        # Converting to float handles:
        # Positive (5), Negative (-5), Zero (0), and Decimals (5.5)
        val = float(user_input)
        return True
    except ValueError:
        return False
    
if(verify_number(age)):
    if(float(age)>0):
        age=int(age)
        print(f"Full name: {firstName} {lastName}. \n You will be {age+1} next year ")
    else:
        print("age should be an integer and greater than 0")
else:
    print("invalid age input")