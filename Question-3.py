def remove(s, n):
    a = ""
    for i in range(len(s)):
        if i != n:
            a += s[i]
    return a


text = input("Enter a string: ")
n = int(input("Enter the index to remove: "))

if 0 <= n < len(text):
    result = remove(text, n)
    print("Modified string:", result)
else:
    print("Invalid index.")
