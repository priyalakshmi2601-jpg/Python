n = int(input("Enter number of power readings: "))

power = list(map(int, input("Enter the power readings: ").split()))

print("Power at first time:", power[0], "kW")
print("Power at third time:", power[2], "kW")
print("Power at fifth time:", power[4], "kW")

power.sort()

print("Sorted Power Readings:", power)
print("Minimum Power Output:", power[0], "kW")
print("Peak Power Output:", power[-1], "kW")
