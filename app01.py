V = float(input("Enter the source voltage (V): "))
n = int(input("Enter the number of resistors: "))
resistors = []
for i in range(n):
    R = float(input(f"Enter resistance R{i+1} (Ohms): "))
    resistors.append(R)
Req = sum(resistors)
I = V / Req
print("\n       Circuit Analysis       ")
print(f"Equivalent Resistance = {Req:.2f} Ohms")
print(f"Circuit Current = {I:.2f} A")
print("\nVoltage Drop Across Each Resistor:")
for i in range(n):
    Vdrop = I * resistors[i]
    print(f"Voltage across R{i+1} = {Vdrop:.2f} V")
Power = V * I
print(f"\nTotal Power = {Power:.2f} W")
