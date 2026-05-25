# Task 1: Understanding Dataset & Data Types
## Edutech Solution – AI & ML Internship

## 📌 Objective
Build a strong foundation in Exploratory Data Analysis (EDA) by understanding dataset structure, data types, and basic statistics.

## 📁 Files in This Repository
| File | Description |
|------|-------------|
| `Task1_Understanding_Dataset.ipynb` | Main Jupyter Notebook with full analysis |
| `students_dataset.csv` | Dataset used for this task |
| `README.md` | Project documentation |

## 📊 Dataset Description
**Name:** Students Academic Dataset  
**Rows:** 20 | **Columns:** 11

| Column | Type | Category |
|--------|------|----------|
| StudentID | int | Numerical (Discrete) |
| Name | object | Categorical |
| Age | int | Numerical (Discrete) |
| Gender | object | Categorical |
| Department | object | Categorical |
| CGPA | float | Numerical (Continuous) |
| Attendance(%) | float | Numerical (Continuous) |
| Scholarship | object | Categorical |
| MonthlyFee | int | Numerical (Continuous) |
| City | object | Categorical |
| PassFail | object | Categorical |

## 🛠️ Tools & Libraries Used
- Python 3
- Pandas
- NumPy
- Jupyter Notebook

## 🔍 Steps Performed
1. Loaded dataset using `pd.read_csv()`
2. Explored shape and dimensions
3. Used `.info()` to view data types and null counts
4. Used `.describe()` for statistical summary
5. Identified Numerical vs Categorical columns
6. Checked for missing values
7. Found unique values in categorical columns
8. Classified Continuous vs Discrete variables
9. Documented full data type breakdown

## 📝 Key Findings
- **No missing values** found in the dataset
- **5 Numerical columns** and **6 Categorical columns**
- Most students are from Computer Science department
- 6 out of 20 students received a scholarship
- 4 students failed (20% failure rate)

## 💡 Interview Answers
Included inside the notebook at the end.

---
*Submitted as part of Edutech Solution AI & ML Internship – Task 1*
