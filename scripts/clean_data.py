# ============================================
# STUDENT PERFORMANCE DATA ANALYSIS
# Data Cleaning and Preprocessing
# ============================================

import pandas as pd
import os

# Project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# File paths
RAW_PATH = os.path.join(
    BASE_DIR, "data", "raw", "StudentsPerformance.csv"
)

PROCESSED_PATH = os.path.join(
    BASE_DIR, "data", "processed", "cleaned_students.csv"
)

# Load original dataset
df = pd.read_csv(RAW_PATH)

print("\nDATA CLEANING AND PREPROCESSING")
print("=" * 50)

# Original dataset information
print("\nOriginal Dataset Shape:", df.shape)

# Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Handle missing values
for column in df.columns:
    if df[column].isnull().sum() > 0:
        if df[column].dtype == "object":
            df[column] = df[column].fillna(
                df[column].mode()[0]
            )
        else:
            df[column] = df[column].fillna(
                df[column].median()
            )

# Remove duplicate records
duplicate_count = df.duplicated().sum()
df = df.drop_duplicates()

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Standardize categorical text
categorical_columns = df.select_dtypes(
    include="object"
).columns

for column in categorical_columns:
    df[column] = df[column].str.strip().str.lower()

# Check cleaned dataset
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicates Removed:", duplicate_count)

print("\nCleaned Dataset Shape:", df.shape)

# Save processed dataset
os.makedirs(
    os.path.dirname(PROCESSED_PATH),
    exist_ok=True
)

df.to_csv(PROCESSED_PATH, index=False)

print("\nCleaned dataset saved successfully!")
print("Location:", PROCESSED_PATH)

print("\nDATA CLEANING COMPLETED!")
print("=" * 50)
