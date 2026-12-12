# ============================================
# STUDENT PERFORMANCE DATA ANALYSIS
# Data Visualization
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------------
# 1. PROJECT PATHS
# -----------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    BASE_DIR,
    "outputs",
    "findings",
    "student_performance.csv"
)

FIGURE_PATH = os.path.join(BASE_DIR, "outputs", "figures")

os.makedirs(FIGURE_PATH, exist_ok=True)


# -----------------------------------
# 2. LOAD DATA
# -----------------------------------

df = pd.read_csv(DATA_PATH)

# Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace("_", " ", regex=False)
)

# Required subject columns
subjects = ["math score", "reading score", "writing score"]

for subject in subjects:
    if subject not in df.columns:
        raise ValueError(
            f"Missing column: {subject}. "
            f"Available columns: {df.columns.tolist()}"
        )

# Calculate average score if it does not exist
if "average score" not in df.columns:
    df["average score"] = df[subjects].mean(axis=1)

# Calculate grade if it does not exist
if "grade" not in df.columns:
    df["grade"] = pd.cut(
        df["average score"],
        bins=[-1, 49, 59, 69, 79, 89, 100],
        labels=["F", "E", "D", "C", "B", "A"]
    )

# Calculate performance category if it does not exist
if "performance" not in df.columns:
    df["performance"] = pd.cut(
        df["average score"],
        bins=[-1, 39, 59, 74, 100],
        labels=[
            "Needs Improvement",
            "Average",
            "Good",
            "Excellent"
        ]
    )

# Colour palette
blue = "#4361EE"
purple = "#7209B7"
teal = "#2A9D8F"
coral = "#F4A261"
pink = "#E76F91"
green = "#90BE6D"

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.titlesize"] = 15


# -----------------------------------
# 3. SUBJECT-WISE AVERAGE SCORES
# -----------------------------------

averages = df[subjects].mean()

plt.figure(figsize=(9, 6))

bars = plt.bar(
    ["Mathematics", "Reading", "Writing"],
    averages,
    color=[blue, purple, teal],
    width=0.6
)

plt.title("Subject-wise Average Scores", pad=15)
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.ylim(0, 100)

plt.bar_label(bars, fmt="%.1f", padding=5)
plt.grid(axis="y", alpha=0.2)

plt.tight_layout()

plt.savefig(
    os.path.join(FIGURE_PATH, "subject_averages.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# -----------------------------------
# 4. GRADE DISTRIBUTION
# -----------------------------------

grade_counts = df["grade"].value_counts().sort_index()

plt.figure(figsize=(8, 6))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=[blue, purple, teal, coral, pink, green],
    wedgeprops={"edgecolor": "white", "linewidth": 2}
)

plt.title("Grade Distribution", pad=15)
plt.tight_layout()

plt.savefig(
    os.path.join(FIGURE_PATH, "grade_distribution.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# -----------------------------------
# 5. AVERAGE MARKS DISTRIBUTION
# -----------------------------------

plt.figure(figsize=(9, 6))

plt.hist(
    df["average score"],
    bins=15,
    color=teal,
    edgecolor="white",
    linewidth=1.2
)

plt.title("Average Marks Distribution", pad=15)
plt.xlabel("Average Score")
plt.ylabel("Number of Students")

plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    os.path.join(FIGURE_PATH, "average_marks_distribution.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# -----------------------------------
# 6. PERFORMANCE DISTRIBUTION
# -----------------------------------

performance_counts = df["performance"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    performance_counts,
    labels=performance_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=[teal, blue, coral, pink],
    wedgeprops={"edgecolor": "white", "linewidth": 2}
)

plt.title("Performance Distribution", pad=15)
plt.tight_layout()

plt.savefig(
    os.path.join(FIGURE_PATH, "performance_distribution.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# -----------------------------------
# 7. COMPLETION MESSAGE
# -----------------------------------

print("\nAll four colourful visualizations generated successfully!")

print("\nGenerated files:")
print("1. subject_averages.png")
print("2. grade_distribution.png")
print("3. average_marks_distribution.png")
print("4. performance_distribution.png")
