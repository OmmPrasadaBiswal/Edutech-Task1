# ============================================================
#   Edutech Solution - AI & ML Internship
#   Task 1: Understanding Dataset & Data Types
#   Tool   : Python (Pandas, NumPy)
#   Dataset: students_dataset.csv
# ============================================================

import pandas as pd
import numpy as np

# ─────────────────────────────────────────
# STEP 1: Load Dataset
# ─────────────────────────────────────────
print("=" * 55)
print("     EDUTECH SOLUTION – AI & ML INTERNSHIP")
print("     Task 1: Understanding Dataset & Data Types")
print("=" * 55)

df = pd.read_csv("students_dataset.csv")
print("\n✅ Dataset loaded successfully!")

# ─────────────────────────────────────────
# STEP 2: First 5 Rows
# ─────────────────────────────────────────
print("\n📌 STEP 2: First 5 Rows")
print("-" * 55)
print(df.head())

# ─────────────────────────────────────────
# STEP 3: Shape & Dimensions
# ─────────────────────────────────────────
print("\n📌 STEP 3: Shape & Dimensions")
print("-" * 55)
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

# ─────────────────────────────────────────
# STEP 4: Dataset Info
# ─────────────────────────────────────────
print("\n📌 STEP 4: Dataset Info")
print("-" * 55)
df.info()

# ─────────────────────────────────────────
# STEP 5: Statistical Summary
# ─────────────────────────────────────────
print("\n📌 STEP 5: Statistical Summary (.describe())")
print("-" * 55)
print(df.describe())

# ─────────────────────────────────────────
# STEP 6: Numerical vs Categorical Columns
# ─────────────────────────────────────────
numerical_cols   = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
categorical_cols = df.select_dtypes(include=['object']).columns.tolist()

print("\n📌 STEP 6: Numerical vs Categorical Variables")
print("-" * 55)
print(f"Numerical Columns   : {numerical_cols}")
print(f"Categorical Columns : {categorical_cols}")

# ─────────────────────────────────────────
# STEP 7: Data Types of Each Column
# ─────────────────────────────────────────
print("\n📌 STEP 7: Data Types")
print("-" * 55)
print(df.dtypes)

# ─────────────────────────────────────────
# STEP 8: Missing Values
# ─────────────────────────────────────────
print("\n📌 STEP 8: Missing Values")
print("-" * 55)
print(df.isnull().sum())
print(f"\nTotal Missing Values: {df.isnull().sum().sum()}")

# ─────────────────────────────────────────
# STEP 9: Unique Values in Categorical Columns
# ─────────────────────────────────────────
print("\n📌 STEP 9: Unique Values in Categorical Columns")
print("-" * 55)
for col in categorical_cols:
    print(f"\nColumn : {col}")
    print(f"  Unique Count  : {df[col].nunique()}")
    print(f"  Unique Values : {df[col].unique().tolist()}")

# ─────────────────────────────────────────
# STEP 10: Continuous vs Discrete Variables
# ─────────────────────────────────────────
print("\n📌 STEP 10: Continuous vs Discrete Variables")
print("-" * 55)
print("Continuous Variables : ['CGPA', 'Attendance(%)', 'MonthlyFee']")
print("Discrete Variables   : ['StudentID', 'Age']")

# ─────────────────────────────────────────
# STEP 11: Value Counts
# ─────────────────────────────────────────
print("\n📌 STEP 11: Value Counts for Key Columns")
print("-" * 55)
for col in ['Gender', 'Department', 'Scholarship', 'PassFail']:
    print(f"\n{col}:\n{df[col].value_counts()}")

# ─────────────────────────────────────────
# STEP 12: Final Summary
# ─────────────────────────────────────────
print("\n" + "=" * 55)
print("            DATASET SUMMARY REPORT")
print("=" * 55)
print(f"  Dataset        : Students Academic Dataset")
print(f"  Total Rows     : {df.shape[0]}")
print(f"  Total Columns  : {df.shape[1]}")
print(f"  Numerical Cols : {len(numerical_cols)}")
print(f"  Categorical    : {len(categorical_cols)}")
print(f"  Missing Values : {df.isnull().sum().sum()}")
print(f"  Duplicates     : {df.duplicated().sum()}")
print("=" * 55)
print("\n✅ Task 1 Completed Successfully!")
