s = "hello how are you"
s = s.lower()
vowels = "aeiou"
count = {}
for v in vowels:
    count[v] = 0

for ch in s:
    if ch in vowels:
        count[ch] += 1

print("Vowel count:")
for v in vowels:
    print(v, "=", count[v])