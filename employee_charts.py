import pandas as pd
import matplotlib.pyplot as plt

# Read CSV File
df = pd.read_csv("employees.csv")

# -----------------------------
# Chart 1: Salary Distribution
# -----------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.savefig("salary_distribution.png")
plt.close()

print("salary_distribution.png saved successfully")

# -----------------------------------
# Chart 2: Department Employee Count
# -----------------------------------
department_count = df["department"].value_counts()

plt.figure(figsize=(8, 5))
department_count.plot(kind="bar")
plt.title("Department Employee Count")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.savefig("department_count.png")
plt.close()

print("department_count.png saved successfully")

# ------------------------------------
# Chart 3: Average Salary by Department
# ------------------------------------
average_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
average_salary.plot(kind="bar")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.savefig("avg_salary_department.png")
plt.close()

print("avg_salary_department.png saved successfully")

print("\nAll charts generated successfully!")