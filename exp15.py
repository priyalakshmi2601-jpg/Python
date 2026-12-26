total = 0
count = 0

while True:
    value = input("Enter energy consumption (or 'stop' to end): ")

    if value.lower() == "stop":
        break

    energy = float(value)

    total += energy
    count += 1

    average = total / count

    print("Total Energy Consumption:", total, "kWh")
    print("Average Energy Consumption:", average, "kWh")
