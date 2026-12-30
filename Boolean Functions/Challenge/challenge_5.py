'''

# GOAL : 

Check if the user is either an admin or a mod,
and either they're not banned or they've verified their email.


'''

is_admin = bool(input("Are you an admin (0/1) : "))
is_mod = bool(input("Are you a mod (0/1) : "))
is_banned = bool(input("Are you banned (0/1) : "))
email_verified = bool(input("Have you verified your email (0/1) : "))

if is_admin == True:
    print("You are an admin and your account status is : ", not is_banned or email_verified)
elif is_mod == True:
    print("You are a mod and your account status is : ", not is_banned or email_verified)
else:
    print("You are neither an admin nor a mod.")