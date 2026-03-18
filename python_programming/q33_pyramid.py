n = 5

# Left Pyramid
for i in range(1, n+1):
     print("*" * i)


# Right Pyramid
for i in range(1, n+1):
    print(" " * (n-i) + "*" * i)


# Full Pyramid
for i in range(1, n+1):
    print(" " * (n-i) + "* " * i)


# Inverted Pyramid
for i in range(n, 0, -1):
    print("* " * i)


# Number Pyramid
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()