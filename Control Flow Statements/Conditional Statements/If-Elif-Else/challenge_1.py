# GOAL : 

# Validate the quality and Correctness of Email Values

# - Must not be empty
# - Must contain '.' and '@'
# - Must contain exactly one '@' symbol
# - Must end with '.com', '.org', or '.net'
# - Must not be longer than 254 characters
# - Must start and end with a letter or digit


email = input("Enter your email : ")
# Cleaning the string.
email = email.strip()
# Checking if the email is empty or not.
valid = True
if email == "":
    print("Email cannot be empty.")
    valid = False
# Checking if email contains '.' and '@' 
if '.' not in email:
    print("Email must contain '.'.")
    valid = False
# Checking if email contains '@'
if '@' not in email:
    print("Email must contain '@'.")
    valid = False
# Email must not contain more than 1 '@' symbol
if email.count("@") != 1:
    print("Email must not contain more than 1 '@' symbol.")
    valid = False
# Email must end with '.com', '.org', or '.net'
if not(email.endswith(".com") or email.endswith(".org") or email.endswith(".net")):
    print("Email provider isn't supported.")
    valid = False
# Must not be longer than 254 characters
if len(email) > 254:
    print("Email is longer than the max limit.")
    valid = False
# Email must start and end with a letter or digit.
if not(email[0].isalnum() and email[-1].isalnum()):
    print("Email is not alpha numeric.")
    valid = False
if valid:
    print("Email is valid.")