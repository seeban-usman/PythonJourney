count = 1
while count <= 5:
    print(count)
    count += 1

# answer = ""
# while answer != "yes":
#     answer = input("Do you agree(yes/no) : ")
# print("Thank You!")


while True:
    answer = input("Do you agree(yes/no) : ")
    if answer == "yes":
        break
print("Thank You!")