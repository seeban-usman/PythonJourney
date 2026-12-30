# a = ['a','b','c']
# a[0] = 0
# a[1] = 1
# a[2] = 2
# print(a)
# a = 'a'
# print(a)
# print(type(a))

matrix = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i']
]
matrix[-1] = ['x', 'y', 'z']
matrix[0][0] = '@'
matrix[1][1] = '&'
matrix[-1][-1] = 'ZZZZZ'
print(matrix)