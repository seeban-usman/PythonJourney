'''
GOAL :

# Allow access only if the user is logged in,
or they are a guest, but they must not be banned.

'''

is_logged_in = False
is_guest = True
is_banned = True
if not((is_logged_in or is_guest) and (not is_banned)):
    print("You are banned.")
else:
    print("You are logged in as a user/guest.")