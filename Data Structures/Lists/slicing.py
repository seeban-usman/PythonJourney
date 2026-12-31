from pprint import pprint
'''

lst = ['a', 'b', 'c', 'd']
print(lst[:]) # Prints the whole list tho it isnt required
print(lst[1:]) # Prints till end.
print(lst[:4]) # Prints from start

'''
matrix = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i']
         ]

pprint(matrix[0:2], width = 30)
pprint(matrix[1:], width = 30)

# EG : I want to get g and h

pprint(matrix[2][:2], width = 30)