score = int(input("Enter your score : "))
# if score >= 90:
#     print("A")
# elif score >= 80:
#     print("B")
# else:
#     print("F")
'''
result = ("A" if score >= 90 
        else "B" if score >= 80 
        else "F")
'''
# Or

result = "A" if score >= 90 else "B" if score >= 80 else "F"

print(result)