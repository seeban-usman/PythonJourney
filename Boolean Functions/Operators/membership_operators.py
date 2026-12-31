# IN & Not IN

# print('o' in 'Hello')
# print('Hello' not in ["Hello", "Hi", "Where"])

'''

# Real - World Usage (e.g): 

Security Check: Ensure that domain isn't banned.

'''

domain = "spam.com"

banned_domains = ["spam.com", "fake.org", "bots.dev"]

print(domain not in banned_domains)