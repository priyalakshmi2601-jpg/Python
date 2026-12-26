num = int(input("Enter a number: "))

table = lambda x, y: x * y

for i in range(1, 11):
    print(f"{num} x {i} = {table(num, i)}")
