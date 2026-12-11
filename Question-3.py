import re
string = input()

pattern = r"[A-Z]+@[A-Z]+"

if re.search(pattern, string):
    print("Found a match!")
    
else:
    print("Not matched!")