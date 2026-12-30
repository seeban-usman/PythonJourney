a = ['a', 'b', 'c', 'b']
# a.clear()
# print(a)

# a.remove('b') # Only removes the first match
# print(a)
# r1 = a.pop() # By default its the last index
# r2 = a.pop(1) # Removes by index
# print(r1) # It returns the popped value
# print(r2) 
# print(a)

# REMOVING IN MATRIX 

matrix = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i']
]
# matrix.remove(['a', 'b', 'c'])
# matrix.pop()
matrix[1].remove('d')
matrix[-1].pop(1)
matrix[0].pop()
print(matrix)
