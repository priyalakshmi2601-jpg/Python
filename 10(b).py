import math

base = float(input("Enter base frequency (Hz): "))
multiple = float(input("Enter frequency multiple: "))
C = float(input("Enter capacitance (microfarads): "))

f = base * multiple
C = C * 1e-6

L = 1 / ((2 * math.pi * f)**2 * C)

print("Resonant frequency:", f, "Hz")
print("Required inductance:", round(L, 6), "H")
