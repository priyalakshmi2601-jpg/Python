
conversions = {
    1: ("Kilometers to Miles", lambda x: x * 0.621371),
    2: ("Miles to Kilometers", lambda x: x * 1.60934),
    3: ("Celsius to Fahrenheit", lambda x: (x * 9/5) + 32),
    4: ("Fahrenheit to Celsius", lambda x: (x - 32) * 5/9),
    5: ("Kilograms to Pounds", lambda x: x * 2.20462),
    6: ("Pounds to Kilograms", lambda x: x * 0.453592),
    7: ("Meters to Feet", lambda x: x * 3.28084),
    8: ("Feet to Meters", lambda x: x * 0.3048)
}
print("===== UNIT CONVERTER =====")
for key, value in conversions.items():
    print(f"{key}. {value[0]}")
choice = int(input("\nEnter your choice (1-8): "))
if choice in conversions:
    value = float(input("Enter the value to convert: "))
    result = conversions[choice][1](value)
    
    print(f"\nConversion: {conversions[choice][0]}")
    print(f"Result = {result:.2f}")
else:
    print("Invalid choice!")
