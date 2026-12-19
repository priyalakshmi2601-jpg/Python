n = int(input("Enter the number of battery cells: "))

odd = []
even = []

for i in range(n):
    num = int(input("Enter battery cell number: "))

    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("\nEven Battery Cell Numbers:", even)
print("Total Even Battery Cell Numbers:", len(even))

print("\nOdd Battery Cell Numbers:", odd)
print("Total Odd Battery Cell Numbers:", len(odd))

