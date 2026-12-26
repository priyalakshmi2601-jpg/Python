n = int(input("Enter the number of serial numbers of machines: "))

even = []
odd = []

for i in range(n):
    num = int(input("Enter serial number: "))

    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("\nEven Serial Numbers:", even)
print("Odd Serial Numbers:", odd)
