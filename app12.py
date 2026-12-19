import pandas as pd

data = {
    "Equipment_ID": ["E001", "E002", "E003", "E004", "E005",
                     "E006", "E007", "E008", "E009", "E010"],
    "Equipment": ["Transformer", "Motor", "Generator", "Transformer",
                  "Motor", "Solar Panel", "Generator", "Motor",
                  "Transformer", "Solar Panel"],
    "Voltage_V": [230, 415, 400, 230, 415, 240, 400, 415, 230, 240],
    "Current_A": [12, 15, 18, 10, 20, 8, 22, 17, 14, 9],
    "Power_kW": [2.76, 5.50, 7.20, 2.30, 7.10,
                 1.92, 8.80, 6.80, 3.22, 2.16],
    "Efficiency_Percent": [94, 91, 89, 95, 90, 87, 92, 91, 96, 88],
    "Operating_Hours": [8, 10, 12, 7, 9, 6, 11, 10, 8, 7],
    "Power_Factor": [0.92, 0.88, 0.85, 0.94, 0.87,
                     0.96, 0.84, 0.89, 0.93, 0.95],
    "Temperature_C": [35, 42, 48, 33, 45, 38, 51, 44, 36, 40]
}


df = pd.DataFrame(data)


df.eval("Energy_Consumption_kWh = Power_kW * Operating_Hours", inplace=True)


motors = df.query("Equipment == 'Motor'")

print("Motor Energy Consumption:")
print(motors[["Equipment_ID", "Power_kW",
              "Operating_Hours", "Energy_Consumption_kWh"]])


result = df.query("Equipment == 'Motor' and Operating_Hours > 9")

print("\nMotors operating for more than 9 hours:")
print(result[["Equipment_ID", "Operating_Hours",
              "Energy_Consumption_kWh"]])
