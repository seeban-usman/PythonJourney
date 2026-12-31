# EG USE CASE 1 : 
#
# We want to find the total of scores :  
'''

scores = [100, 60, 49, 55, 82]
total = 0
for score in scores:
    total = total + score
    print("Current total : ", total)

print("Final Total : ", total)

'''

# EG USE CASE 2 : 

# DATA PREPERATION  :

files = [" Report.csv", "dATA.csv", "work.xlsx"]
for file in files:
    file = file.strip().lower().replace(".xlsx", ".csv")
    print("Processing : ", file)
