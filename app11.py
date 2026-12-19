import pandas as pd

data = {
    "Equipment_ID": ["E001", "E002", "E003", "E004", "E005",
                     "E006", "E007", "E008", "E009", "E010",
                     "E011", "E012", "E013", "E014", "E015"],

    "Equipment_Type": ["Transformer", "Motor", "Transformer", "Motor",
                       "Solar Panel", "Transformer", "Motor", "Solar Panel",
                       "Transformer", "Motor", "Solar Panel", "Transformer",
                       "Motor", "Solar Panel", "Transformer"],

    "Feeder": ["F1", "F1", "F2", "F2", "F3",
               "F1", "F2", "F3", "F2", "F1",
               "F3", "F1", "F2", "F3", "F2"],

    "Shift": ["Morning", "Morning", "Afternoon", "Afternoon", "Evening",
              "Morning", "Afternoon", "Evening", "Morning", "Afternoon",
              "Evening", "Afternoon", "Morning", "Afternoon", "Evening"],

    "Voltage_V": [230, 232, 235, 228, 225, 231, 229, 224,
                  236, 230, 226, 223, 227, 223, 234],

    "Current_A": [12.5, 15.2, 13.8, 16.1, 8.5, 12.9, 15.8,
                  8.2, 14.1, 16.4, 8.7, 13.2, 15.5, 8.9, 13.6],

    "Power_kW": [2.75, 3.52, 3.10, 3.67, 1.91, 2.98, 3.62,
                 1.84, 3.32, 3.74, 1.96, 3.08, 3.51, 1.88, 3.18],

    "Temperature_C": [32, 38, 41, 43, 35, 34, 40, 36,
                      42, 44, 37, 39, 41, 34, 43],

    "Efficiency_Percent": [94, 91, 95, 89, 87, 93, 90, 88,
                           96, 89, 86, 94, 92, 89, 95],

    "Power_Factor": [0.92, 0.88, 0.94, 0.86, 0.96, 0.91, 0.87,
                     0.95, 0.93, 0.85, 0.97, 0.90, 0.89, 0.94, 0.92],

    "Energy_Consumption_kWh": [22.0, 28.2, 24.8, 29.4, 15.3, 23.8,
                               28.9, 14.7, 26.6, 30.0, 15.7, 24.6,
                               28.1, 15.0, 25.4]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

pivot = pd.pivot_table(
    df,
    values="Voltage_V",
    index="Equipment_Type",
    columns="Shift",
    aggfunc="mean"
)

print("\nAverage Battery Voltage based on Equipment Type and Shift:")
print(pivot)
