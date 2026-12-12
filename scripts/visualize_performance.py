# ============================================
# STUDENT PERFORMANCE DATA ANALYSIS
# Data Visualization
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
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

FIGURE_DIR = os.path.join(
    BASE_DIR,
    "outputs",
    "figures"
)

os.makedirs(FIGURE_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)

subjects = [
    "math score",
    "reading score",
    "writing score"
]

# 1. Subject-wise average marks
subject_averages = df[subjects].mean()

plt.figure(figsize=(8, 5))
subject_averages.plot(kind="bar")

plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    os.path.join(FIGURE_DIR, "subject_averages.png")
)
plt.close()

# 2. Grade distribution
grade_counts = df["grade"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
grade_counts.plot(kind="bar")

plt.title("Grade Distribution")
plt.xlabel("Grades")
plt.ylabel("Number of Students")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    os.path.join(FIGURE_DIR, "grade_distribution.png")
)
plt.close()

# 3. Average marks distribution
plt.figure(figsize=(8, 5))

plt.hist(
    df["average_marks"],
    bins=15,
    edgecolor="black"
)

plt.title("Distribution of Average Marks")
plt.xlabel("Average Marks")
plt.ylabel("Number of Students")
plt.tight_layout()

plt.savefig(
    os.path.join(FIGURE_DIR, "average_marks_distribution.png")
)
plt.close()

# 4. Performance category distribution
performance_counts = df["performance"].value_counts()

plt.figure(figsize=(7, 7))
performance_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Performance Distribution")
plt.ylabel("")

plt.savefig(
    os.path.join(FIGURE_DIR, "performance_distribution.png")
)
plt.close()

print("\nAll visualizations generated successfully!")

print("\nSaved charts:")
for file in os.listdir(FIGURE_DIR):
    print(file)
    