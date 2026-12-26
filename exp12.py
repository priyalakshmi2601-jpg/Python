import pandas as pd

data = {
    "ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Arun", "Bala", "Charan", "Divya", "Ezhil", "Farah", "Gokul", "Hari"],
    "Marks": [85, 72, 91, 65, 78, 88, 95, 70],
    "Attendance": [92, 85, 96, 72, 88, 94, 98, 80],
    "Quantity": [5, 8, 3, 10, 6, 4, 7, 9],
    "Unit_Price": [200, 150, 500, 100, 250, 400, 300, 180],
    "Basic_Salary": [25000, 28000, 32000, 22000, 30000, 35000, 40000, 27000],
    "Allowance": [5000, 6000, 8000, 4000, 7000, 9000, 10000, 5500],
    "Regular_Hours": [8, 8, 9, 7, 8, 9, 8, 7],
    "Overtime_Hours": [2, 1, 3, 2, 1, 2, 4, 1],
    "Discount_Percent": [10, 5, 15, 10, 8, 12, 5, 10]
}


df = pd.DataFrame(data)


df.eval("Total_Marks = Marks + Attendance", inplace=True)


print("Student Data:")
print(df[["ID", "Name", "Marks", "Attendance", "Total_Marks"]])


result = df.query("Total_Marks >= 170")

print("\nStudents with Total Marks >= 170:")
print(result[["ID", "Name", "Total_Marks"]])
