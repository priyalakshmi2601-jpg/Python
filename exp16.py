import time

limit = 40

print("Real-Time Temperature Monitoring")
print("Temperature limit:", limit, "°C")

while True:
    temperature = float(input("Enter temperature (°C): "))

    print("Current Temperature:", temperature, "°C")

    if temperature > limit:
        print("WARNING: Temperature exceeds the specified limit!")
    else:
        print("Temperature is within the safe limit.")

    choice = input("Continue monitoring? (y/n): ")

    if choice.lower() != 'y':
        print("Monitoring stopped.")
        break

    time.sleep(1)
