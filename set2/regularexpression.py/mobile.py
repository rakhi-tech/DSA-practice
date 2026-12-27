import re
text = """ Student Rahul : 7776931211
Student Rakhi: 7276344673
Student Amit : 676758699
Student Sneha : 68797099
"""
pattern = r"[6-9]\d{9}"
result = re.findall(pattern,text)
print(result)
