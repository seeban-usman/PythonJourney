marks = float(input("Enter your marks : "))
project_submitted = True
if marks >= 90:
    if project_submitted:
        print("Your Grade is A+: ")
    else:
        print("Your Grade is : A")
    # OR 
    # if project_submitted and marks >=90:
    #   print("Your Grade is : A+")
elif marks >= 80:
    print("Your Grade is : B")
elif marks >= 70:
    print("Your Grade is : C")
elif marks >= 60 or project_submitted:
    print("Your Grade is : D")
elif marks >= 50:
    print("Your Grade is : E")
else:
    print("Your Grade is : F")