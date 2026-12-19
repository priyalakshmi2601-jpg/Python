import numpy as np

n = int(input("Enter number of voltage readings: "))
voltage = []

for i in range(n):
    voltage.append(float(input("Enter voltage: ")))

print("Mean voltage:", np.mean(voltage))
print("Standard deviation:", np.std(voltage))
