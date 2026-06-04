import pandas as pd

employees = {
    "id": [1, 2, 3, 4, 5],
    "name": ["Ajay", "Rahul", "Priya", "Kiran", "Sneha"],
    "department": ["AI", "HR", "AI", "Finance", "HR"],
    "salary": [50000, 40000, 55000, 45000, 42000]
}


df = pd.DataFrame(employees)


print("=" * 50)
print("EMPLOYEE DATAFRAME")
print("=" * 50)
print(df)


print("\nFirst 3 Records:")
print(df.head(3))


print("\nLast 2 Records:")
print(df.tail(2))


print("\nColumn Names:")
print(df.columns)


print("\nSalary Column:")
print(df["salary"])


print("\nEmployees with Salary > 45000:")
print(df[df["salary"] > 45000])


print("\nEmployees in AI Department:")
print(df[df["department"] == "AI"])


# Output :
# ==================================================
# EMPLOYEE DATAFRAME
# ==================================================
#    id   name department  salary
# 0   1   Ajay         AI   50000
# 1   2  Rahul         HR   40000
# 2   3  Priya         AI   55000
# 3   4  Kiran    Finance   45000
# 4   5  Sneha         HR   42000

# First 3 Records:
#    id   name department  salary
# 0   1   Ajay         AI   50000
# 1   2  Rahul         HR   40000
# 2   3  Priya         AI   55000

# Last 2 Records:
#    id   name department  salary
# 3   4  Kiran    Finance   45000
# 4   5  Sneha         HR   42000

# Column Names:
# Index(['id', 'name', 'department', 'salary'], dtype='str')

# Salary Column:
# 0    50000
# 1    40000
# 2    55000
# 3    45000
# 4    42000
# Name: salary, dtype: int64

# Employees with Salary > 45000:
#    id   name department  salary
# 0   1   Ajay         AI   50000
# 2   3  Priya         AI   55000

# Employees in AI Department:
#    id   name department  salary
# 0   1   Ajay         AI   50000
# 2   3  Priya         AI   55000