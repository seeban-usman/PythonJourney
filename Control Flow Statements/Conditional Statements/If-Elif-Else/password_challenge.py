# GOAL :

# VALIDATE THE QUALITY AND CORRECTNESS OF PASSWORDS.

# REQUIREMENTS : 
#  - Must not be empty
#  - Must be atleast 8 Characters Long.
#  - Must contain 1 uppercase and lowercase character.
#  - Must not be same as email
#  - Must not contain any spaces
#  - Must start and end with letter or digit

email = input("Enter your email : ")
password = input("Enter your password : ")
password = password.strip()
valid_pass = True

if password == "":
    print("Password cannot be empty.")
    valid_pass = False
if not(len(password) >= 8):
    print("Password must be atleast 8 characters or longer.")
    valid_pass = False
if password == password.lower() or password == password.upper():
    print("Password must contain atleast 1 uppercase or lowercase character.")
    valid_pass = False
if password == email:
    print("Password cannot be same as email.")
    valid_pass = False
if (' ' in password) >= 1:
    print("Password cannot contain spaces.")
    valid_pass = False
if not(password[0].isalnum() and password[-1].isalnum()):
    print("Password must start and end with a digit or letter.")
    valid_pass = False
if valid_pass:
    print("Password is valid.")