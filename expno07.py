class TransmissionLine:
    def line_loss(self):
        return 0


class OverheadLine(TransmissionLine):
    def line_loss(self, current, resistance):
        return current ** 2 * resistance


class UndergroundCable(TransmissionLine):
    def line_loss(self, current, resistance):
        return current ** 2 * resistance


current = float(input("Enter current (A): "))
resistance = float(input("Enter resistance (Ohm): "))

overhead = OverheadLine()
underground = UndergroundCable()

print("Overhead Line Power Loss:", overhead.line_loss(current, resistance), "W")
print("Underground Cable Power Loss:", underground.line_loss(current, resistance), "W")
