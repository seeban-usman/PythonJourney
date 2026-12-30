numbers = [1, 2, 3, 4]

# n1, n2, n3 = numbers # THIS WOULD RESULT IN ERROR
# n1, n2, n3, n4, n5 = numbers # THIS WOULD RESULT IN ERROR

first, *middle, last = numbers

lst = [1]
a, *rest = lst
print(a)
print(rest)

# UNPACKING WORKS WITH EVERYTHING : STR, TUPLES ETC
