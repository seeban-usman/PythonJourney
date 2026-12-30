numbers = [1, 4, 6, 8, 7]
numbers2 = [1, 4, 6, 8, 7]
print("Max : ", max(numbers), "\n")
print("Min : ", min(numbers), "\n")
print("Sum : ", sum(numbers), "\n")# Doesn't work with str
print("Len : ", len(numbers), "\n")# Any Datatype

# ALL REQUIRES ALL TRUE
print("All : ", all(numbers), "\n")
print("All : ", all([1,0,2]), "\n")
print("All : ", all([1,'',"hello"]), "\n")

# ANY REQUIRES ATLEAST 1 TRUE
print("Any : ", any([1, 0, '']), "\n")
print("Any : ", any([0, None]), "\n")


print("Count : ", numbers.count(6))
print("Index : ", numbers.index(4)) # Shows the index of the first appearance of element in the list

print("4 In List : ", 4 in numbers)
print("8 Not In List : ", 2 not in numbers)
print("list1 = list2 : ", numbers == numbers2)
print("list is list2 : ", numbers is numbers2)