import numpy as np

rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

data = []
for i in range(rows):
    data.append(list(map(int, input("Enter row: ").split())))

a = np.array(data)

print("Matrix:\n", a)
print("Element at row 0, column 0:", a[0, 0])
print("Sorted elements:", np.sort(a, axis=None))
print("Sorted rows:\n", np.sort(a, axis=1))
