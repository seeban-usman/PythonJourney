# GOAL : 
# Check whether any filename appears more than once

# Print "Duplicate Found" if a duplicate exists,
# otherwise print " All files are unique."


file_list = [
    'report.csv',
    'data.xlsx',
    'summary.docx',
    'report.csv',
    'data.csv'
]
seen_file = []
for file in file_list:
    if file in seen_file:
        print("Duplicate Found.")
        break
    seen_file.append(file)
    
else:
    print("All files are unique.")