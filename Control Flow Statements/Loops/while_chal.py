# GOAL : 

# 3 Attemps
# Yes within 3 attemps -> "Glad We are on the same page."
# Otherwise "3 Strikes, you're out."

attempts = 1
while attempts <= 3:
    answer = input("Do you agree(yes/no) : ")
    if answer == "yes":
        print("Glad We are on the same page.")
        break
    if attempts >= 3 and answer != "yes":
        print("3 Strikes, you're out.")
    attempts += 1

# OR We could use after the while instead of L#13:
# else:
#   print("3 Strikes, you're out.")