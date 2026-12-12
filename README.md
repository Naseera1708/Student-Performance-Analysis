# Student Performance Data Analysis

## 1. Project Overview

Student Performance Data Analysis is a Python-based data analytics project developed to explore, clean, analyze, and visualize students' academic performance.

The project uses examination data containing Mathematics, Reading, and Writing scores along with other student-related attributes. It aims to identify academic performance patterns, compare subject-wise results, examine score distributions, and understand students' overall performance.

Using Python libraries such as Pandas, NumPy, and Matplotlib, the dataset is processed and transformed into meaningful information. The results are presented through statistical summaries, graphical visualizations, and analytical findings.

## 2. Project Objectives

- To explore and understand the structure of the student performance dataset.
- To identify missing values and duplicate records.
- To clean and preprocess the dataset.
- To calculate subject-wise average scores.
- To examine the distribution of students' academic scores.
- To classify students based on their average marks.
- To analyze grade-wise student distribution.
- To create meaningful data visualizations.
- To generate a summary of important analytical findings.

## 3. Dataset Description

**Dataset Name:** Students Performance in Exams

**Data Source:** Kaggle

**Dataset File:** `StudentsPerformance.csv`

**Dataset Size:** 1,000 rows and 8 columns.

The dataset contains student-related information and examination scores.

### Dataset Attributes

| Attribute | Description |
|---|---|
| gender | Gender of the student |
| race/ethnicity | Student's race or ethnicity group |
| parental level of education | Parent's educational qualification |
| lunch | Type of lunch received by the student |
| test preparation course | Test preparation course completion status |
| math score | Marks obtained in Mathematics |
| reading score | Marks obtained in Reading |
| writing score | Marks obtained in Writing |

**Dataset Link:**  
https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

## 4. Technologies Used

### Programming Language
- Python

### Libraries
- **Pandas:** Data manipulation, cleaning, and analysis.
- **NumPy:** Numerical operations and calculations.
- **Matplotlib:** Data visualization and graphical representation.

### Development Tools
- Visual Studio Code
- Python Virtual Environment (.venv)
- Git and GitHub

## 5. Project Methodology

The project follows a systematic data analysis workflow.

### 5.1 Data Collection

The student performance dataset is downloaded from Kaggle in CSV format and stored in the raw data directory.

### 5.2 Data Exploration

The dataset is explored to understand its structure and characteristics.

The exploration process includes:

- Displaying the first five records.
- Identifying the number of rows and columns.
- Examining column names and data types.
- Checking missing values.
- Identifying duplicate records.
- Generating descriptive statistical summaries.

### 5.3 Data Cleaning and Preprocessing

The dataset is cleaned and prepared for further analysis.

The cleaning process includes:

- Checking and handling missing values.
- Identifying and removing duplicate records.
- Standardizing categorical values.
- Preparing the cleaned dataset for analysis.

### 5.4 Data Analysis

The cleaned dataset is analyzed to understand students' academic performance.

The analysis includes:

- Calculating total marks.
- Calculating average marks.
- Comparing Mathematics, Reading, and Writing scores.
- Identifying the highest and lowest average-performing subjects.
- Classifying students based on average marks.
- Examining grade distribution.

### 5.5 Data Visualization

Matplotlib is used to create graphical representations of the analysis results.

The visualizations help compare subject averages, understand score distributions, and identify academic performance patterns.

### 5.6 Findings Generation

A summary of important statistical results and analytical observations is generated and saved for documentation and future reference.

## 6. Analysis Performed

The following analyses are performed in this project:

### 6.1 Subject-Wise Performance Analysis

Compares the average marks obtained by students in Mathematics, Reading, and Writing.

### 6.2 Grade Distribution Analysis

Examines the number of students falling under different grade categories based on their average marks.

### 6.3 Average Marks Distribution

Studies how students' average marks are distributed across the dataset.

### 6.4 Overall Performance Classification

Groups students into performance categories based on their average marks.

### 6.5 Top-Performing Student Analysis

Identifies the highest average score recorded in the dataset.

## 7. Data Visualizations

The project generates the following visualizations:

| Visualization | Purpose |
|---|---|
| Subject Averages | Compares average marks across three subjects. |
| Grade Distribution | Displays the number of students in each grade. |
| Average Marks Distribution | Shows the distribution of students' average marks. |
| Performance Distribution | Represents the distribution of students across performance categories. |

### Visualization Outputs

#### 1. Subject-Wise Average Scores

![Subject Averages](outputs/figures/subject_averages.png)

#### 2. Grade Distribution

![Grade Distribution](outputs/figures/grade_distribution.png)

#### 3. Average Marks Distribution

![Average Marks Distribution](outputs/figures/average_marks_distribution.png)

#### 4. Performance Distribution

![Performance Distribution](outputs/figures/performance_distribution.png)

## 8. Project Structure

The project follows an organized directory structure to maintain proper separation of data, Python scripts, outputs, and documentation.

```text
Student-Performance-Analysis/
│
├── data/
│   ├── raw/
│   │   └── StudentsPerformance.csv
│   │
│   └── processed/
│       └── cleaned_students.csv
│
├── scripts/
│   ├── explore_data.py
│   ├── clean_data.py
│   ├── analyze_performance.py
│   ├── visualize_performance.py
│   └── generate_findings.py
│
├── outputs/
│   ├── figures/
│   │   ├── subject_averages.png
│   │   ├── grade_distribution.png
│   │   ├── average_marks_distribution.png
│   │   └── performance_distribution.png
│   │
│   └── findings/
│       ├── student_performance.csv
│       └── analysis_summary.txt
│
├── documentation/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 9. How to Run the Project

Follow these steps to execute the project on your local system.

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-link>
```

### Step 2: Navigate to the Project Directory

```bash
cd Student-Performance-Analysis
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Add the Dataset

Download the dataset from Kaggle and place `StudentsPerformance.csv` inside:

`data/raw/`

### Step 7: Execute the Python Scripts

Run the scripts in the following order:

```bash
python scripts/explore_data.py
python scripts/clean_data.py
python scripts/analyze_performance.py
python scripts/visualize_performance.py
python scripts/generate_findings.py
```

### Step 8: View the Results

After successful execution, check the following directories:

- `data/processed/` – Contains the cleaned dataset.
- `outputs/figures/` – Contains generated visualizations.
- `outputs/findings/` – Contains analytical results and summary findings.

## 10. Key Outcomes

The project provides the following outcomes:

- A structured understanding of the student performance dataset.
- A cleaned and processed dataset.
- Subject-wise academic performance comparisons.
- Statistical insights into examination scores.
- Grade-wise and performance-category distributions.
- Graphical representations of analysis results.
- A generated summary of important analytical findings.

## 11. Learning Outcomes

Through this project, practical experience is gained in:

- Working with real-world datasets.
- Importing and manipulating CSV files using Pandas.
- Performing data cleaning and preprocessing.
- Applying numerical operations using NumPy.
- Conducting Exploratory Data Analysis (EDA).
- Creating visualizations using Matplotlib.
- Organizing Python projects using modular scripts.
- Generating analytical reports from processed data.

## 12. Conclusion

Student Performance Data Analysis demonstrates the application of Python programming and data analysis techniques to examine academic examination data.

By following a structured workflow involving data exploration, cleaning, analysis, and visualization, the project transforms raw student records into meaningful statistical information.

The analysis provides an overview of subject-wise performance, score distributions, and different academic performance categories. The generated visualizations and findings make the results easier to understand and interpret.

Overall, this project provides practical exposure to the fundamental stages of a data analytics workflow and strengthens the understanding of Python-based data analysis.

---

**Project Category:** Data Analytics  
**Programming Language:** Python  
**Dataset Source:** Kaggle  
**Libraries:** Pandas, NumPy, Matplotlib  
**Development Environment:** Visual Studio Code
