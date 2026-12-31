import copy
original = [
    ['a', 'b'],
    ['c', 'd']
]

copy1 = original
print("Same Object? ", original is copy1, "\n")

# Shallow Copy
copy2 = original.copy()
print("Same Object? ", original is copy2, "\n")
print("Shared List?", original[0] is copy2[0], "\n")

# Deep Copy
copy3 = copy.deepcopy(original)
print("Same Object? ", original is copy3, "\n")
print("Shared List?", original[0] is copy3[0], "\n")
