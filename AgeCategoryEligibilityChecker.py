userName=input("enter user name: ")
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
        print(f"Hello {userName} ")
        age=int(age)
        if(age>=60):
            print("You are a senior citizen.")
        elif(age>=18 and age<=59):
            print("You are an Adult.")
        elif(age>=13 and age<=17):
            print("You are a Teenager.")
        else:
            print("You are a child.")
        if(age>=18):
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote.")
    else:
        print("age should be a greater than 0")
else:
    print("Invalid age input")