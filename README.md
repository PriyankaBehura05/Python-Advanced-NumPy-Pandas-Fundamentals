# AI/ML Training Day 2 – PythonAdvance with NumPy and Pandas

## Overview

This project demonstrates data processing, analysis, cleaning, and visualization using NumPy and Pandas. These skills are essential for Machine Learning, Generative AI, Chatbots, RAG Systems, AI Agents, and other AI applications.

---

## Objectives

- Learn NumPy array operations
- Perform statistical analysis
- Work with Pandas DataFrames
- Read and write CSV files
- Clean real-world datasets
- Generate visualizations using Matplotlib
- Build a simple Employee Analytics Dashboard

---

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib

---

## Project Structure

```text
day2-data-processing/
│
├── numpy_basics.py
├── employee_salary_analysis.py
├── pandas_basics.py
├── employee_analysis.py
├── csv_processing.py
├── data_cleaning.py
├── employee_charts.py
├── dashboard.py
├── employees.csv
├── README.md
```

---

## Task 1: Environment Setup

Created a virtual environment and installed the required libraries.

### Installation

```bash
pip install numpy pandas matplotlib
```

---

## Task 2: NumPy Fundamentals

### Concepts Covered

- 1D Array Creation
- 2D Array Creation
- 3D Array Creation

### Operations Performed

- Addition
- Subtraction
- Multiplication
- Division

### Statistical Functions

- Mean
- Median
- Standard Deviation
- Maximum
- Minimum
- Sum

**File:** `numpy_basics.py`

---

## Task 3: Employee Salary Analysis

Analyzed employee salary data using NumPy.

### Calculations

- Average Salary
- Highest Salary
- Lowest Salary
- Employees earning above average salary

**File:** `employee_salary_analysis.py`

---

## Task 4: Pandas Fundamentals

Created a DataFrame and performed various operations.

### Operations

- Display DataFrame
- Display first 3 records
- Display last 2 records
- Show column names
- Display salary column
- Filter salary > 45000
- Filter department = AI

**File:** `pandas_basics.py`

---

## Task 5: Employee Analysis

Generated a complete employee analysis report.

### Report Includes

- Total Employees
- Average Salary
- Highest Salary
- Lowest Salary
- Department-wise Employee Count
- Department-wise Average Salary

**File:** `employee_analysis.py`

---

## Task 6: CSV Processing

Performed CSV operations using Pandas.

### Features

- Read employee data from CSV
- Display data
- Filter high-salary employees
- Sort employees by salary
- Export filtered data

### Files

Input:

```text
employees.csv
```

Output:

```text
high_salary_employees.csv
```

**File:** `csv_processing.py`

---

## Task 7: Data Cleaning

Created and cleaned a dataset containing missing and duplicate values.

### Cleaning Steps

- Detect null values
- Remove duplicate records
- Fill missing names
- Fill missing salaries using average salary
- Save cleaned dataset

### Output

```text
cleaned_employees.csv
```

**File:** `data_cleaning.py`

---

## Task 8: Data Visualization

Generated charts using Matplotlib.

### Charts Created

1. Salary Distribution
2. Department Employee Count
3. Average Salary by Department

### Output Files

```text
salary_distribution.png
department_count.png
avg_salary_department.png
```

**File:** `employee_charts.py`

---

## Bonus Challenge: Employee Analytics Dashboard

Built a menu-driven dashboard using Pandas and NumPy.

### Features

1. View Employees
2. Average Salary
3. Highest Salary
4. Department Analysis
5. Export Report

### Output

```text
employee_report.txt
```

**File:** `dashboard.py`

---

## Learning Outcomes

Through this project, I learned:

- NumPy array manipulation
- Statistical analysis using NumPy
- Pandas DataFrame operations
- Data filtering and aggregation
- CSV file handling
- Data cleaning techniques
- Data visualization with Matplotlib
- Building a simple analytics dashboard

---

## How to Run

Run any Python file using:

```bash
python filename.py
```

Examples:

```bash
python numpy_basics.py
python employee_salary_analysis.py
python employee_analysis.py
python dashboard.py
```

---

## Author

**Priyanka Behura**  
AI/ML Trainee
