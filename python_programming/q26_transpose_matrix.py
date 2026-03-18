A = [[1, 2, 3],
     [4, 5, 6]]

result = [[0, 0],
          [0, 0],
          [0, 0]]

for i in range(len(A)):
    for j in range(len(A[0])):
        result[j][i] = A[i][j]

print("Transpose matrix:")
for row in result:
    print(row)