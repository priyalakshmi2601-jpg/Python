sensors = {}

n = int(input("Enter number of sensors: "))

for i in range(n):
    name = input("Enter sensor name: ")
    voltage = list(map(float, input("Enter voltage readings: ").split()))
    current = list(map(float, input("Enter current readings: ").split()))
    sensors[name] = (voltage, current)

name = input("Enter sensor to retrieve: ")
index = int(input("Enter time index (starting from 0): "))

print("Voltage:", sensors[name][0][index])
print("Current:", sensors[name][1][index])

all_voltages = []
for voltage, current in sensors.values():
    all_voltages.extend(voltage)

print("Sorted voltages:", sorted(all_voltages))
