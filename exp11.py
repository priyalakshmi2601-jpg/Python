import pandas as pd
data = {
    "Passenger": ["A", "B", "C", "D", "E", "F", "G", "H",
                  "I", "J", "K", "L"],
    "Pclass": [1, 1, 1, 2, 2, 2, 3, 3, 3, 3, 1, 2],
    "Sex": ["Male", "Female", "Male", "Female", "Male", "Female",
            "Male", "Female", "Male", "Female", "Female", "Male"],
    "Survived": [1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0]
}
df = pd.DataFrame(data)
print("Titanic Dataset:")
print(df)
pivot = pd.pivot_table(
    df,
    values="Survived",
    index="Pclass",
    columns="Sex",
    aggfunc=["sum", "count"],
    fill_value=0
)
print("\nNumber of Survivors and Total Passengers:")
print(pivot)
survivors = pd.pivot_table(
    df,
    values="Survived",
    index="Pclass",
    columns="Sex",
    aggfunc="sum",
    fill_value=0
)
total = pd.pivot_table(
    df,
    values="Survived",
    index="Pclass",
    columns="Sex",
    aggfunc="count",
    fill_value=0
)
non_survivors = total - survivors
print("\nSurvivors:")
print(survivors)
print("\nNon-Survivors:")
print(non_survivors)
