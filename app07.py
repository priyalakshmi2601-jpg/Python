class TransmissionLine:
    def __init__(self, line_length, resistance_per_km, line_current):
        self.line_length = line_length
        self.resistance_per_km = resistance_per_km
        self.line_current = line_current

    def total_resistance(self):
        return self.line_length * self.resistance_per_km


line_length = float(input("Enter line length (km): "))
resistance_per_km = float(input("Enter resistance per km (Ohm/km): "))
line_current = float(input("Enter line current (A): "))

line = TransmissionLine(line_length, resistance_per_km, line_current)

print("Total Resistance:", line.total_resistance(), "Ohm")
