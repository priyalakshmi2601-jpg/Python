import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []

print("Enter the matrix:")
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

matrix = np.array(matrix)

row_mean = np.mean(matrix, axis=1)
column_mean = np.mean(matrix, axis=0)

print("Mean of each row:", row_mean)
print("Mean of each column:", column_mean)
