# Math
password = "123abc"
print(len(password))

if len(password) > 24:
    print("Your password is too long.")
elif len(password) < 12:
    print("Your Password is too short")
else:
    print("Your password is of optimal length.")

text = """
Hi! My Name is Seeban.
My age is 15.
I'm learning python.
"""
print(text.count(" "))

