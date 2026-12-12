# ============================================
# STUDENT PERFORMANCE DATA ANALYSIS
# Performance Analysis
# ============================================

import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "cleaned_students.csv"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR,
    "outputs",
    "findings",
    "student_performance.csv"
)

df = pd.read_csv(DATA_PATH)

print("\nSTUDENT PERFORMANCE ANALYSIS")
print("=" * 55)

# Subject columns
subjects = [
    "math score",
    "reading score",
    "writing score"
]

# Calculate total marks
df["total_marks"] = df[subjects].sum(axis=1)

# Calculate average marks
df["average_marks"] = df[subjects].mean(axis=1).round(2)

# Assign grades
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    elif avg >= 50:
        return "E"
    else:
        return "F"

df["grade"] = df["average_marks"].apply(
    calculate_grade
)

# Performance category
def performance_category(avg):
    if avg >= 75:
        return "Excellent"
    elif avg >= 60:
        return "Good"
    elif avg >= 40:
        return "Average"
    else:
        return "Needs Improvement"

df["performance"] = df["average_marks"].apply(
    performance_category
)

# Subject averages
print("\nSUBJECT-WISE AVERAGES")
print(df[subjects].mean().round(2))

# Overall statistics
print("\nOVERALL AVERAGE:")
print(round(df["average_marks"].mean(), 2))

print("\nHIGHEST AVERAGE:")
print(round(df["average_marks"].max(), 2))

print("\nLOWEST AVERAGE:")
print(round(df["average_marks"].min(), 2))

# Grade distribution
print("\nGRADE DISTRIBUTION")
print(df["grade"].value_counts().sort_index())

# Performance distribution
print("\nPERFORMANCE DISTRIBUTION")
print(df["performance"].value_counts())

# Top-performing students
print("\nTOP 10 STUDENT RECORDS")
print(
    df.nlargest(10, "average_marks")[
        subjects + ["total_marks", "average_marks", "grade"]
    ]
)

# Save results
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

df.to_csv(OUTPUT_PATH, index=False)

print("\nPerformance analysis saved successfully!")
print("Location:", OUTPUT_PATH)

print("\nPERFORMANCE ANALYSIS COMPLETED!")
print("=" * 55)
