import pandas as pd

# Read CSV file
df = pd.read_csv("dirty_employees.csv")

print("=" * 50)
print("ORIGINAL DATA")
print("=" * 50)
print(df)

# Detect Null Values
print("\nNULL VALUES")
print(df.isnull().sum())

# Remove Duplicates
df = df.drop_duplicates()

# Fill Missing Names
df["name"] = df["name"].fillna("Unknown")

# Fill Missing Salaries with Average Salary
average_salary = df["salary"].mean()

df["salary"] = df["salary"].fillna(average_salary)

# Save Cleaned Data
df.to_csv("cleaned_employees.csv", index=False)

print("\nCLEANED DATA")
print(df)

print("\nCleaned dataset saved as 'cleaned_employees.csv'")


# # OUTPUT :
# ==================================================
# ORIGINAL DATA
# ==================================================
#     id   name department   salary
# 0    1   Ajay         AI  50000.0
# 1    2    NaN         HR  40000.0
# 2    3  Priya         AI      NaN
# 3    4  Kiran    Finance  45000.0
# 4    5  Sneha         HR  42000.0
# 5    6   Ravi         AI  65000.0
# 6    6   Ravi         AI  65000.0
# 7    7    NaN    Finance  52000.0
# 8    8  Vijay         AI      NaN
# 9    9  Pooja         HR  38000.0
# 10  10   Aman    Finance  61000.0

# NULL VALUES
# id            0
# name          2
# department    0
# salary        2
# dtype: int64

# CLEANED DATA
#     id     name department   salary
# 0    1     Ajay         AI  50000.0
# 1    2  Unknown         HR  40000.0
# 2    3    Priya         AI  49125.0
# 3    4    Kiran    Finance  45000.0
# 4    5    Sneha         HR  42000.0
# 5    6     Ravi         AI  65000.0
# 7    7  Unknown    Finance  52000.0
# 8    8    Vijay         AI  49125.0
# 9    9    Pooja         HR  38000.0
# 10  10     Aman    Finance  61000.0

# Cleaned dataset saved as 'cleaned_employees.csv'
