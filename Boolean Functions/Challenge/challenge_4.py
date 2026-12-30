'''

# GOAL : 

Check if a username is a string, not a None,
and is longer than 5 characters.

'''

username = input("Enter your username : ")
print(isinstance(username, str) and bool(username) and len(username) > 5)