letters = [None, 'a', 'b', '', 'c', False]
# print(list(map(str.upper, letters)))

# numbers = ['1', '2', '3']

# print(list(map(int, numbers)))

# names = ['Ahmed ', ' John', 'Ali']
# for n in map(str.strip, names):
#     print(n)

# print(list(filter(bool, letters)))
# print(list(filter(None, letters)))

items = ['sql', '52', 'what', '11']
for i in filter(str.isalpha, items):
    print(i)