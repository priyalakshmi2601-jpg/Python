class Shape:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

class Rectangle(Shape):
    def area(self):
        return self.length * self.breadth

l = float(input("Enter length: "))
b = float(input("Enter breadth: "))

r = Rectangle(l, b)
print("Area of rectangle:", r.area())
