import numpy as np

#Dataset
employee_salaries = np.array([
    25000,
    30000,
    45000,
    55000,
    70000,
    85000,
    100000
])
average_salary = np.mean(employee_salaries)
highest_salary = np.max(employee_salaries)
lowest_salary = np.min(employee_salaries)

above_average = employee_salaries[
    employee_salaries > average_salary
]


print("=" * 40)
print("EMPLOYEE SALARY ANALYSIS REPORT")
print("=" * 40)

print(f"Average Salary : {average_salary:.2f}")
print(f"Highest Salary : {highest_salary}")
print(f"Lowest Salary  : {lowest_salary}")

print("\nEmployees Earning Above Average:")
for salary in above_average:
    print(salary)

print("=" * 40)

# Output :
# Highest Salary : 100000
# Lowest Salary  : 25000

# Employees Earning Above Average:
# 70000
# 85000
# 100000