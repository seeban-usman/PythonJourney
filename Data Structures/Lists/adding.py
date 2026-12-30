'''letters = ['a', 'b', 'c']

letters.append('d')
letters.append('e')
print(letters)

letters.insert(0, 'why')
letters.insert(1,'hello')

print(letters)
'''

# Adding 1 more list at end of matrix

matrix = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i']
]
matrix.append(['x','y', 'z'])
# matrix.append('x')
matrix[1].append('x')
matrix.insert(0, ['p', 'q', 'r'])
matrix[0].insert(0,'start')
print(matrix)