profile = ['Ahmed', 24, 'SOC Analyst', 'UK']
'''
name, _, role, _ = profile

print(name)
print(role)

'''

name, *_, country = profile
print(name)
print(country)