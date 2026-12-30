# IS & IS Not Operators

'''
x = [1, 2 , 3]
y = [1, 2 , 3]

print(x == y)
print(x is y)

x = 10
y = 10

print(x == y)
print(x is y)
'''

# x = [1, 2 , 3]
# y = x

# print(x == y)
# print(x is y)



# USE CASE OF IDENTITY OPERATORS

'''

# GOAL : 

Make sure the email exists, and it's not empty.

'''


email = None
print(email is not None and email != "")

