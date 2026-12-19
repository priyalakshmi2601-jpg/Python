while True:
    voltage = float(input("Enter battery voltage (V): "))
    current = float(input("Enter battery current (A): "))
    temperature = float(input("Enter battery temperature (°C): "))

    unsafe = False

    if voltage < 10 or voltage > 14:
        print("Unsafe: Voltage is out of safe range.")
        unsafe = True

    if current > 20:
        print("Unsafe: Current is too high.")
        unsafe = True

    if temperature < 0 or temperature > 45:
        print("Unsafe: Temperature is out of safe range.")
        unsafe = True

    if not unsafe:
        print("Battery condition is SAFE.")

    choice = input("Do you want to continue? (yes/no): ")

    if choice.lower() == "no":
        break
