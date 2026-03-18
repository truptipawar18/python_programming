s = input("Enter string: ")
flag = True
for i in range(len(s)//2):
    if s[i] != s[len(s)-i-1]:
        flag = False
        break

if flag:
    print("Palindrome")
else:
    print("Not Palindrome")