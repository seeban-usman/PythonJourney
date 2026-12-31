text = "968-Maria, ( D@t@ Engineer );; 27y  "
print("The text before : \""+ text+"\"" )
text = text.strip().strip("968-")
name = text[0:5]
role = text
role = role.strip("Maria, ( ").strip(" )")
age = role
role = role[0:13]
role = role.replace("@", "a").lower()
age = age.strip("D@t@ Engineer );; ")
age = age.strip()
age = age.strip("y")

print(f"name: {name.lower()} | role: {role} | age: {age}")