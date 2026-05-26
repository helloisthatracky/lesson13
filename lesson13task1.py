from random import randint
mat1 = []
mat2 = []
mat3 = []
for i in range(10):
    row = []
    for j in range(10):
        row.append(randint(-100,100))
    mat1.append(row)
for i in range(10):
    row = []
    for j in range(10):
        row.append(randint(-100,100))
    mat2.append(row)
for i in range(10):
    row = []
    for j in range(10):
        row.append(mat1[i][j] + mat2[i][j])
    mat3.append(row)
for row in mat3:
    print(row)