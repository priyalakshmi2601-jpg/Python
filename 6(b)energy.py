import pandas as pd

data = {
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "Energy": [10, 12, None, 14, None, 16, 18]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

df["Energy"] = df["Energy"].fillna(df["Energy"].mean())

print("\nAfter Filling Missing Values:")
print(df)
