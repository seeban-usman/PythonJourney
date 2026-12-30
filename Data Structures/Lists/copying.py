import copy
# letters = ['a', 'b', 'c']
# # letters_copy= letters
# letters_copy = letters.copy()
# letters_copy.append('xyz')
# print("Original List : ", letters)
# print("Copied List : ", letters_copy)

matrix = [
    ['a', 'b'],
    ['c', 'd']
]
# matrix_copy = matrix.copy()
matrix_copy = copy.deepcopy(matrix)
# matrix_copy = copy.copy(matrix)
matrix.pop()
matrix_copy[1].append('e')
print("Original Matrix : ", matrix)
print("Coppied Matrix : ", matrix_copy)