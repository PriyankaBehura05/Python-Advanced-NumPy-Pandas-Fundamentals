import pandas as pd
import numpy as np

# Read employee data
df = pd.read_csv("employees.csv")

while True:
    print("\n" + "=" * 40)
    print("EMPLOYEE ANALYTICS DASHBOARD")
    print("=" * 40)
    print("1. View Employees")
    print("2. Average Salary")
    print("3. Highest Salary")
    print("4. Department Analysis")
    print("5. Export Report")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    # View Employees
    if choice == "1":
        print("\nEmployee Details")
        print(df)

    # Average Salary
    elif choice == "2":
        avg_salary = np.mean(df["salary"])
        print(f"\nAverage Salary: ₹{avg_salary:.2f}")

    # Highest Salary
    elif choice == "3":
        highest_salary = np.max(df["salary"])
        print(f"\nHighest Salary: ₹{highest_salary}")

    # Department Analysis
    elif choice == "4":
        print("\nDepartment-wise Employee Count")
        print(df["department"].value_counts())

        print("\nDepartment-wise Average Salary")
        print(df.groupby("department")["salary"].mean())

    # Export Report
    elif choice == "5":

        report = []

        report.append("EMPLOYEE ANALYTICS REPORT")
        report.append("=" * 40)
        report.append(f"Total Employees: {len(df)}")
        report.append(f"Average Salary: {np.mean(df['salary']):.2f}")
        report.append(f"Highest Salary: {np.max(df['salary'])}")
        report.append(f"Lowest Salary: {np.min(df['salary'])}")

        report.append("\nDepartment-wise Employee Count:")
        report.append(str(df["department"].value_counts()))

        report.append("\nDepartment-wise Average Salary:")
        report.append(str(df.groupby("department")["salary"].mean()))

        with open("employee_report.txt", "w") as file:
            file.write("\n".join(report))

        print("\nReport exported successfully!")
        print("File Name: employee_report.txt")

    # Exit
    elif choice == "6":
        print("\nThank you for using Employee Analytics Dashboard!")
        break

    else:
        print("\nInvalid choice. Please try again.")

# Output : 
# ========================================
# EMPLOYEE ANALYTICS DASHBOARD
# ========================================
# 1. View Employees
# 2. Average Salary
# 3. Highest Salary
# 4. Department Analysis
# 5. Export Report
# 6. Exit

# Enter your choice: 2

# Average Salary: ₹54850.00

# ========================================