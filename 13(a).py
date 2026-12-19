import pandas as pd

data = {
    "ID": [101, 102, 103],
    "Name": ["Arun", "Bala", "Charan"],
    "Salary": [20000, 25000, 30000]
}

df = pd.DataFrame(data)

emp_id = int(input("Enter employee ID: "))
bonus_percent = float(input("Enter bonus percentage: "))

employee = df.query("ID == @emp_id")

if not employee.empty:
    salary = employee["Salary"].iloc[0]
    bonus = eval("salary * percent / 100",
                 {"__builtins__": {}},
                 {"salary": salary, "percent": bonus_percent})
    gross = salary + bonus

    print("Employee:", employee["Name"].iloc[0])
    print("Basic Salary:", salary)
    print("Bonus:", bonus)
    print("Gross Salary:", gross)
else:
    print("Employee not found")
