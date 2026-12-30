# BREAK : 
# IT EXITS THE LOOP DIRECTLY.

'''

names = ['Ahmed', 'Irfan', '', 'Haris']
for name in names:
    if name == "":
        print("Empty Value Detected!")
        break
    print(f"Name : {name}")

'''

# CONTINUE : 
# SKIPS THE CURRENT ITERATION ONLY.

names = ['Ahmed', 'Irfan', '', 'Haris']
for name in names:
    if name == "":
        print("Empty Value Detected!")
        continue
    print(f"Name : {name}")

# PASS :
# IT'S JUST A PLACE HOLDER AND DOES NOTHING.

'''

names = ['Ahmed', 'Irfan', '', 'Haris']
for name in names:
    if name == "":
        pass # todo : Handle Empty Value. 
        # Then after some time, We could handle the problem.
        name = name.replace('', "Unknown Value.")
    print(f"Name : {name}")

'''