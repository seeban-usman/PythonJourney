# Skip Weekends in a calender loop.

days = ['Mon', 'Tues', 'Wen', 'Thurs', 'Fri', 'Sat', 'Sun']

for day in days:
    if day == 'Sun' or day == 'Sat': # OR 
        # if day in ['Sat', 'Sun']
        print(f"The day is a Weekend day : {day}.")
        continue
    print(f"Working Day : {day}")