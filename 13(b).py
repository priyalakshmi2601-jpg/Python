voltage = float(input("Enter voltage (V): "))
current = float(input("Enter current (A): "))
hours = float(input("Enter operating time (hours): "))
output_power = float(input("Enter output power (W): "))

input_power = lambda v, i: v * i
energy = lambda p, t: p * t
efficiency = lambda out, inp: (out / inp) * 100 if inp != 0 else 0

p = input_power(voltage, current)

print("Input Power:", p, "W")
print("Energy Consumed:", energy(p, hours), "Wh")
print("Efficiency:", round(efficiency(output_power, p), 2), "%")
