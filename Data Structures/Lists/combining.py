'''

letters = ['a', 'b', 'c']
numbers = [1, 2, 3, 4]
# comb = letters + numbers  
# comb = [letters, numbers]
# print(comb)
# print(letters * 2)

# numbers = numbers.extend(letters)
# print(numbers)
# print(letters)

comb = list(zip(letters, numbers, "Hi"))
print(comb)

'''

# REAL WORLD EXAMPLE : 
ids = [100, 101, 102]
names = ['Ali', 'Ahmed', 'Usman']
print(list(zip(ids, names)))