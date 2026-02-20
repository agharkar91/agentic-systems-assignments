firstName=input("enter first name: ")
lastName=input("enter last name: ")
age=input("enter age: ")
if(age.isdigit()):
    age=int(age)
    if(age>0):
        print(f"Full name: {firstName} {lastName}. \n You will be {age+1} next year ")
    else:
        print("age should be an integer and greater than 0")
else:
    print("invalid age input")