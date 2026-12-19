import numpy as np

n = int(input("Enter number of battery cells: "))

print("Enter the cell voltages:")
voltages = list(map(float, input().split()))

battery = np.array(voltages)

total_voltage = np.sum(battery)
average_voltage = np.mean(battery)
highest_voltage = np.max(battery)
lowest_voltage = np.min(battery)

print("Total Battery Voltage:", total_voltage, "V")
print("Average Cell Voltage:", average_voltage, "V")
print("Highest Cell Voltage:", highest_voltage, "V")
print("Lowest Cell Voltage:", lowest_voltage, "V")
