import pandas as pd

# Employee Data
employees = {
    "id": [1, 2, 3, 4, 5],
    "name": ["Ajay", "Rahul", "Priya", "Kiran", "Sneha"],
    "department": ["AI", "HR", "AI", "Finance", "HR"],
    "salary": [50000, 40000, 55000, 45000, 42000]
}

# Create DataFrame
df = pd.DataFrame(employees)

# Analysis
total_employees = len(df)
average_salary = df["salary"].mean()
highest_salary = df["salary"].max()
lowest_salary = df["salary"].min()

department_employee_count = df["department"].value_counts()

department_average_salary = (
    df.groupby("department")["salary"]
    .mean()
)

# Report
print("\n" + "=" * 50)
print("EMPLOYEE ANALYSIS REPORT")
print("=" * 50)

print(f"\nTotal Employees : {total_employees}")
print(f"Average Salary  : {average_salary:.2f}")
print(f"Highest Salary  : {highest_salary}")
print(f"Lowest Salary   : {lowest_salary}")

print("\nDepartment-wise Employee Count")
print("-" * 30)
print(department_employee_count)

print("\nDepartment-wise Average Salary")
print("-" * 30)
print(department_average_salary)

print("\n" + "=" * 50)




# Output :
# =====
# EMPLOYEE ANALYSIS REPORT
# ==================================================

# Total Employees : 5
# Average Salary  : 46400.00
# Highest Salary  : 55000
# Lowest Salary   : 40000

# Department-wise Employee Count
# ------------------------------
# department
# AI         2
# HR         2
# Finance    1
# Name: count, dtype: int64

# Department-wise Average Salary
# ------------------------------
# department
# AI         52500.0
# Finance    45000.0
# HR         41000.0
# Name: salary, dtype: float64