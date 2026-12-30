# for x in range(3):
#     for z in range(2):
#         print(f"{x}, {z}")

# REAL WORLD USE CASES : 
# CROSSING / COMBINING LISTS / DATA
colors = ['red', 'green', 'orange']
sizes = ['L', 'M', 'S']
for color in colors:
    for size in sizes:
        print(f"{color}, {size}")

# USE CASE - 2
# DEALING WITH HEIRARCHY
years = [2026, 2027]
months = ['Jan', 'Feb']
days = range(1,29)
for y in years:
    for m in months:
        for d in days:
            print(f"report_{y}-{m}-{d}.csv")

# USE CASE - 3
# Select count(*) FROM customers where id IS NULL:

tables = ['customers', 'orders', 'products', 'prices']
columns = ['id', 'create_date']
for t in tables:
    for c in columns:
        print(f"Select count(*) from {t} WHERE {c} is NULL;")