# GOAL : 
"Generate a random number between 1 and 100 and check if it's even."

import random

r = random.randint(1,100)

print(f"The number is : {r}.")
if (r % 2) == 0:
    print("The number is Even.")
else:
    print("The number is Odd.")