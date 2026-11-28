
# ==============================================
# LAB 2: STUDENT DATA PROCESSING & REPORTING SYSTEM
# Using Python, NumPy and Pandas
# ==============================================

import numpy as np
import pandas as pd

# ----------------------------------------------
# 1. STUDENT DATA USING PYTHON COLLECTIONS
# ----------------------------------------------

students = [
    {"Roll_No": 101, "Name": "Amit", "Branch": "MCA",
     "Marks": 85, "City": "Delhi"},
    {"Roll_No": 102, "Name": "Priya", "Branch": "BCA",
     "Marks": 92, "City": "Jaipur"},
    {"Roll_No": 103, "Name": "Rahul", "Branch": "MCA",
     "Marks": 76, "City": "Delhi"},
    {"Roll_No": 104, "Name": "Neha", "Branch": "BBA",
     "Marks": 88, "City": "Mumbai"},
    {"Roll_No": 105, "Name": "Karan", "Branch": "BCA",
     "Marks": 67, "City": "Jaipur"},
    {"Roll_No": 106, "Name": "Simran", "Branch": "MCA",
     "Marks": 95, "City": "Delhi"},
    {"Roll_No": 107, "Name": "Rohit", "Branch": "BBA",
     "Marks": 72, "City": "Mumbai"},
    {"Roll_No": 108, "Name": "Anjali", "Branch": "BCA",
     "Marks": 81, "City": "Jaipur"},
    {"Roll_No": 109, "Name": "Vikas", "Branch": "MCA",
     "Marks": 60, "City": "Delhi"},
    {"Roll_No": 110, "Name": "Pooja", "Branch": "BBA",
     "Marks": 90, "City": "Mumbai"}
]

# Python List
print("\n========== STUDENT RECORDS ==========")
print(students)

# Python Tuple
subjects = ("Python", "NumPy", "Pandas", "Statistics")
print("\nSubjects:", subjects)

# Python Set
branches = set(student["Branch"] for student in students)
print("\nUnique Branches:", branches)

# Python Dictionary
branch_count = {}

for student in students:
    branch = student["Branch"]
    branch_count[branch] = branch_count.get(branch, 0) + 1

print("\nBranch Frequency:", branch_count)


# ----------------------------------------------
# 2. FILTERING STUDENT DATA
# ----------------------------------------------

print("\n========== FILTERING ==========")

high_scorers = [
    student for student in students
    if student["Marks"] >= 80
]

print("Students scoring 80 or above:")
for student in high_scorers:
    print(student)


# ----------------------------------------------
# 3. SORTING STUDENT DATA
# ----------------------------------------------

print("\n========== SORTING ==========")

sorted_students = sorted(
    students,
    key=lambda student: student["Marks"],
    reverse=True
)

print("Students sorted by marks:")
for student in sorted_students:
    print(student)


# ----------------------------------------------
# 4. GROUPING AND SUMMARIZATION
# ----------------------------------------------

print("\n========== GROUPING ==========")

branch_summary = {}

for student in students:
    branch = student["Branch"]

    if branch not in branch_summary:
        branch_summary[branch] = []

    branch_summary[branch].append(student["Marks"])

for branch, marks in branch_summary.items():
    print(
        branch,
        "Total Students:", len(marks),
        "Average Marks:", round(np.mean(marks), 2)
    )


# ----------------------------------------------
# 5. FREQUENCY ANALYSIS
# ----------------------------------------------

print("\n========== FREQUENCY ANALYSIS ==========")

branch_frequency = pd.Series(
    [student["Branch"] for student in students]
)

print(branch_frequency.value_counts())


# ----------------------------------------------
# 6. NUMPY NUMERICAL PROCESSING
# ----------------------------------------------

print("\n========== NUMPY ANALYSIS ==========")

marks_array = np.array(
    [student["Marks"] for student in students]
)

print("Marks Array:", marks_array)
print("Total Marks:", np.sum(marks_array))
print("Average Marks:", np.mean(marks_array))
print("Maximum Marks:", np.max(marks_array))
print("Minimum Marks:", np.min(marks_array))
print("Standard Deviation:", round(np.std(marks_array), 2))

# Students scoring above average
above_average = marks_array[marks_array > np.mean(marks_array)]

print("Above Average Marks:", above_average)


# ----------------------------------------------
# 7. PANDAS DATAFRAME
# ----------------------------------------------

print("\n========== PANDAS DATAFRAME ==========")

df = pd.DataFrame(students)

print(df)

print("\nDataFrame Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())


# ----------------------------------------------
# 8. DATA FILTERING AND SORTING
# ----------------------------------------------

print("\n========== PANDAS FILTERING ==========")

filtered_data = df[df["Marks"] >= 80]
print(filtered_data)

print("\nSorting by Marks:")
print(df.sort_values(by="Marks", ascending=False))


# ----------------------------------------------
# 9. GROUP BY ANALYSIS
# ----------------------------------------------

print("\n========== GROUP BY ANALYSIS ==========")

group_analysis = df.groupby("Branch").agg(
    Total_Students=("Roll_No", "count"),
    Average_Marks=("Marks", "mean"),
    Highest_Marks=("Marks", "max"),
    Lowest_Marks=("Marks", "min")
)

print(group_analysis)


# ----------------------------------------------
# 10. MISSING VALUES AND DUPLICATES
# ----------------------------------------------

print("\n========== DATA CLEANING ==========")

# Create sample data with missing and duplicate records
dirty_data = pd.DataFrame([
    {"Roll_No": 201, "Name": "Arun", "Marks": 78},
    {"Roll_No": 202, "Name": "Kavita", "Marks": np.nan},
    {"Roll_No": 203, "Name": "Manoj", "Marks": 85},
    {"Roll_No": 203, "Name": "Manoj", "Marks": 85},
    {"Roll_No": 204, "Name": "Riya", "Marks": np.nan}
])

print("Original Data:")
print(dirty_data)

print("\nMissing Values:")
print(dirty_data.isnull().sum())

# Fill missing marks with average
dirty_data["Marks"] = dirty_data["Marks"].fillna(
    dirty_data["Marks"].mean()
)

# Remove duplicate records
dirty_data = dirty_data.drop_duplicates()

print("\nCleaned Data:")
print(dirty_data)


# ----------------------------------------------
# 11. BUSINESS DATA ANALYSIS
# ----------------------------------------------

print("\n========== BUSINESS DATA ANALYSIS ==========")

business_data = {
    "Product": ["Laptop", "Mobile", "Tablet",
                "Laptop", "Mobile", "Tablet"],
    "Category": ["Electronics", "Electronics",
                 "Electronics", "Electronics",
                 "Electronics", "Electronics"],
    "Sales": [50000, 25000, 15000, 55000, 30000, 18000],
    "Quantity": [2, 5, 3, 3, 4, 2]
}

business_df = pd.DataFrame(business_data)

print(business_df)

print("\nTotal Business Sales:")
print(business_df["Sales"].sum())

print("\nAverage Sales:")
print(business_df["Sales"].mean())

print("\nProduct Wise Sales:")
print(
    business_df.groupby("Product")["Sales"].sum()
)

print("\nProduct Frequency:")
print(business_df["Product"].value_counts())


# ----------------------------------------------
# 12. FINAL ANALYTICAL REPORT
# ----------------------------------------------

print("\n========== FINAL ANALYTICAL REPORT ==========")

print("Total Students:", len(df))
print("Total Branches:", df["Branch"].nunique())
print("Overall Average Marks:", round(df["Marks"].mean(), 2))
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())

top_student = df.loc[df["Marks"].idxmax()]

print("Topper Name:", top_student["Name"])
print("Topper Marks:", top_student["Marks"])

print("\nTotal Business Revenue:",
      business_df["Sales"].sum())

# Save analytical reports
df.to_csv("student_report.csv", index=False)

group_analysis.to_csv("branch_summary.csv")

business_df.to_csv("business_report.csv", index=False)

print("\nReports Generated Successfully!")
print("1. student_report.csv")
print("2. branch_summary.csv")
print("3. business_report.csv")

print("\n========== PROJECT COMPLETED ==========")
