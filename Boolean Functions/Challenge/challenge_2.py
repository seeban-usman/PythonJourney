'''

# GOAL : 

Check if a password is at least 8 characters
long and does not contain spaces.

'''

password = input("Enter a password : ")


print((len(password) >= 8) and (" " not in password))