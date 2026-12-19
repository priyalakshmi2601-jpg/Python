byte = input("Enter an 8-bit binary number: ")

if len(byte) != 8 or any(bit not in "01" for bit in byte):
    print("Enter exactly 8 binary bits")
else:
    ones = byte.count("1")

    even_bit = ones % 2
    odd_bit = 1 - even_bit

    print("Number of 1s:", ones)
    print("Even parity bit:", even_bit)
    print("Odd parity bit:", odd_bit)
