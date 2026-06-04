import pandas as pd

# Read CSV File
df = pd.read_csv("employees.csv")

# Display Data
print("\nEMPLOYEE DATA")
print(df)

# Filter Employees with salary > 50000
high_salary = df[df["salary"] > 50000]

print("\nHIGH SALARY EMPLOYEES")
print(high_salary)

# Sort by Salary (Highest to Lowest)
sorted_data = df.sort_values(
    by="salary",
    ascending=False
)

print("\nSORTED BY SALARY")
print(sorted_data)

# Export Filtered Data
high_salary.to_csv(
    "high_salary_employees.csv",
    index=False
)

print("\nFiltered data exported successfully!")


# Output :
# EMPLOYEE DATA
#     id    name department  salary
# 0    1    Ajay         AI   50000
# 1    2   Rahul         HR   40000
# 2    3   Priya         AI   55000
# 3    4   Kiran    Finance   45000
# 4    5   Sneha         HR   42000
# 5    6    Ravi         AI   65000
# 6    7     Anu    Finance   52000
# 7    8   Vijay         AI   72000
# 8    9   Pooja         HR   38000
# 9   10    Aman    Finance   61000
# 10  11  Suresh         AI   58000
# 11  12   Meena         HR   46000
# 12  13   Kavya    Finance   49000
# 13  14   Arjun         AI   80000
# 14  15   Deepa         HR   43000
# 15  16  Rakesh    Finance   67000
# 16  17  Nikhil         AI   74000
# 17  18  Swathi         HR   45000
# 18  19   Rohan    Finance   55000
# 19  20    Neha         AI   60000

# HIGH SALARY EMPLOYEES
#     id    name department  salary
# 2    3   Priya         AI   55000
# 5    6    Ravi         AI   65000
# 6    7     Anu    Finance   52000
# 7    8   Vijay         AI   72000
# 9   10    Aman    Finance   61000
# 10  11  Suresh         AI   58000
# 13  14   Arjun         AI   80000
# 15  16  Rakesh    Finance   67000
# 16  17  Nikhil         AI   74000
# 18  19   Rohan    Finance   55000
# 19  20    Neha         AI   60000

# SORTED BY SALARY
#     id    name department  salary
# 13  14   Arjun         AI   80000
# 16  17  Nikhil         AI   74000
# 7    8   Vijay         AI   72000
# 15  16  Rakesh    Finance   67000
# 5    6    Ravi         AI   65000
# 9   10    Aman    Finance   61000
# 19  20    Neha         AI   60000
# 10  11  Suresh         AI   58000
# 2    3   Priya         AI   55000
# 18  19   Rohan    Finance   55000
# 6    7     Anu    Finance   52000
# 0    1    Ajay         AI   50000
# 12  13   Kavya    Finance   49000
# 11  12   Meena         HR   46000
# 3    4   Kiran    Finance   45000
# 17  18  Swathi         HR   45000
# 14  15   Deepa         HR   43000
# 4    5   Sneha         HR   42000
# 1    2   Rahul         HR   40000
# 8    9   Pooja         HR   38000

# Filtered data exported successfully!