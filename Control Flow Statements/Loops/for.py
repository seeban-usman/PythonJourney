'''
# for i in (1,2,3,4,5):
#     print("Round : ", i)
items = [1,2,3,4,"HI"]
# WE CAN USE (ANY SEQUENCE OF CHARACTERS(STRINGS), NUMBERS ETC):
#
# items = (1,2,3,4,5)
# items = " HELLO"
# 
# Each one of the above is valid to be used in loops as each one has a sequence of data.
  
for item in items:
    print("Round : ", item)
# for i in range(1,5):
#     print("Round : " ,i)

'''

# WE CAN ALSO USE A BUILT IN FUNCTION CALLED range() for a sequence : 

# range(1(start), 10(end + 1))
# range(1(start), 10(end + 1), 2(increament / step))

'''

for i in range(1,11): # The condition is < not <= that is the reason We always write n+1
    print("Round : ", i)

'''

for i in range(1,11, 2):
    print("Round : ", i)