'''

# GOAL : 

Check if a user's email is not empty,
contains'@', and ends with '.com'.

'''

email = input("Enter your email : ")

print(bool(email) and "@" in email and email.endswith(".com"))