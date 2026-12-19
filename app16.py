import matplotlib.pyplot as plt

sources = ["Solar", "Wind", "Hydro", "Thermal"]
consumption = [30, 20, 25, 25]

plt.pie(
    consumption,
    labels=sources,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Percentage Contribution of Energy Sources")
plt.show()
