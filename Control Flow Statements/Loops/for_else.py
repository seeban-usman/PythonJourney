'''

# Check if there's an even number
items = [1, 4 , 31, 5]
for item in items:
    if item % 2 == 0:
        print("Even number detected.")
        break
else:
    print("All numbers are odd.")

'''

# REAL WORLD USE CASE : 

# GOAL : 
# Check for Missing Names in a List

names = ['Ali', 'Ahmed', None, 'Raza']

for name in names:
    if name == None:
        print("Found an empty name.")
        break
else:
    print("All names are valid.")


# USE CASE - 2

# GOAL : CHECK IF ALL FILES ARE .CSV

files = ['name.csv', 'table.py', 'data.csv']

for file in files:
    if not(file.endswith(".csv")):
        print("Invalid Data Type.")
else:
    print("All files are valid.")