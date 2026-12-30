text = " Hello".lstrip()
print(text)

text = "Hello ".rstrip()
print(text)

text = "    Hello  ".strip()
print(text)

text = "Hello Hi".strip()
print(text)# It wouldn't remove the wide space from middle.

text = "###Hello###".strip("#")
print(text)

# TO Calculate the Quality of Data

text = " Helloo   "
print(len(text))
print(len(text.strip()))
print(len(text) - len(text.strip()))
print(len(text) == len(text.strip()))