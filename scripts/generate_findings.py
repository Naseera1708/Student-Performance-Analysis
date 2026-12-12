# ============================================
# STUDENT PERFORMANCE DATA ANALYSIS
# Findings Generation
# ============================================

import pandas as pd
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "outputs",
    "findings",
    "student_performance.csv"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR,
    "outputs",
    "findings",
    "analysis_summary.txt"
)

df = pd.read_csv(DATA_PATH)

subjects = [
    "math score",
    "reading score",
    "writing score"
]

# Calculate statistics
total_students = len(df)

overall_average = df["average_marks"].mean()

subject_averages = df[subjects].mean()

highest_subject = subject_averages.idxmax()
lowest_subject = subject_averages.idxmin()

top_student = df.loc[
    df["average_marks"].idxmax()
]

grade_distribution = df["grade"].value_counts()

performance_distribution = (
    df["performance"].value_counts()
)

# Generate findings
findings = []

findings.append("STUDENT PERFORMANCE DATA ANALYSIS")
findings.append("=" * 50)

findings.append(f"\nTotal Students Analysed: {total_students}")

findings.append(
    f"\nOverall Average Marks: {overall_average:.2f}"
)

findings.append("\nSUBJECT-WISE AVERAGES")

for subject, average in subject_averages.items():
    findings.append(
        f"{subject.title()}: {average:.2f}"
    )

findings.append(
    f"\nHighest Average Subject: {highest_subject.title()}"
)

findings.append(
    f"Lowest Average Subject: {lowest_subject.title()}"
)

findings.append("\nGRADE DISTRIBUTION")

for grade, count in grade_distribution.items():
    findings.append(f"Grade {grade}: {count} students")

findings.append("\nPERFORMANCE DISTRIBUTION")

for category, count in performance_distribution.items():
    findings.append(f"{category}: {count} students")

findings.append("\nTOP-PERFORMING STUDENT")

findings.append(
    f"Average Marks: {top_student['average_marks']:.2f}"
)

findings.append(
    f"Total Marks: {top_student['total_marks']}"
)

findings.append("\nANALYSIS COMPLETED SUCCESSFULLY")

# Save findings
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    file.write("\n".join(findings))

print("\n".join(findings))

print("\nFindings saved successfully!")
print("Location:", OUTPUT_PATH)
