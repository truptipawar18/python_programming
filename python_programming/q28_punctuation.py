import string
s = "Hello!!! How are you?? Welcome..."
result = ""
for ch in s:
    if ch not in string.punctuation:
        result += ch

print(result)