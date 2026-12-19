class Car:
    def __init__(self, model, price):
        self.model = model
        self.price = price

    def display(self): 
        print("Model:", self.model)
        print("Price:", self.price)

car1 = Car(input("Enter car model: "),
           float(input("Enter car price: ")))

car1.display()
