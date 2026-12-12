# ============================================
# STUDENT PERFORMANCE DATA ANALYSIS
# Dataset Exploration
# ============================================

import pandas as pd
import numpy as np
import os

# --------------------------------------------
# 1. Define Project Paths
# --------------------------------------------

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "StudentsPerformance.csv"
)

# --------------------------------------------
# 2. Load Dataset
# --------------------------------------------

print("\nSTUDENT PERFORMANCE DATA ANALYSIS")
print("=" * 55)

df = pd.read_csv(DATA_PATH)

print("\nDataset loaded successfully!")

# --------------------------------------------
# 3. Display First Five Records
# --------------------------------------------

print("\nFIRST FIVE STUDENT RECORDS")
print("-" * 55)

print(df.head())

# --------------------------------------------
# 4. Display Dataset Dimensions
# --------------------------------------------

print("\nDATASET DIMENSIONS")
print("-" * 55)

print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

# --------------------------------------------
# 5. Display Column Names
# --------------------------------------------

print("\nDATASET COLUMNS")
print("-" * 55)

for column in df.columns:
    print(column)

# --------------------------------------------
# 6. Display Data Types
# --------------------------------------------

print("\nDATA TYPES")
print("-" * 55)

print(df.dtypes)

# --------------------------------------------
# 7. Dataset Information
# --------------------------------------------

print("\nDATASET INFORMATION")
print("-" * 55)

df.info()

# --------------------------------------------
# 8. Statistical Summary
# --------------------------------------------

print("\nSTATISTICAL SUMMARY")
print("-" * 55)

print(df.describe())

# --------------------------------------------
# 9. Check Missing Values
# --------------------------------------------

print("\nMISSING VALUES")
print("-" * 55)

print(df.isnull().sum())

# --------------------------------------------
# 10. Check Duplicate Records
# --------------------------------------------

print("\nDUPLICATE RECORDS")
print("-" * 55)

print("Total Duplicate Records:", df.duplicated().sum())

# --------------------------------------------
# 11. Check Dataset Shape Again
# --------------------------------------------

print("\nFINAL DATASET OVERVIEW")
print("-" * 55)

print("Total Students:", len(df))
print("Total Features:", len(df.columns))

print("\nDATA EXPLORATION COMPLETED SUCCESSFULLY!")
print("=" * 55)