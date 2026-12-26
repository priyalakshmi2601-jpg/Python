class Laptop:
    def __init__(self, brand, processor, price):
        self.brand = brand
        self.processor = processor
        self.price = price

    def discounted_price(self, discount):
        return self.price - (self.price * discount / 100)


brand = input("Enter laptop brand: ")
processor = input("Enter processor: ")
price = float(input("Enter price: "))
discount = float(input("Enter discount percentage: "))

laptop = Laptop(brand, processor, price)

print("Brand:", laptop.brand)
print("Processor:", laptop.processor)
print("Original Price:", laptop.price)
print("Price after discount:", laptop.discounted_price(discount))
