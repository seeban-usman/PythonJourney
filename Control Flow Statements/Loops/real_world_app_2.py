# TASK : 
#
# SCAN EMAILS TO BLOCK UNSAF DATA FROM ENTERING YOUR SYSTEMS.

emails = [
    'seeban@gmail.com',
    'human@outlook.com',
    'DROP TABLE USERS;',
    'ali@gmail.com'
]

for email in emails:
    if ';' in email:
        print("SQL Injection Attempt.")
        continue
    print(f"Processing Email : {email}")