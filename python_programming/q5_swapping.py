# swapping usimg temp variable
a=10
b=20
temp=a
a=b
b=temp
print(a)
print(b)

# without temp
a,b=10,20
a,b=b,a
print(a)
print(b)