# ============================================================
# PROJECT: HR INTELLIGENCE
# EMPLOYEE ATTRITION ANALYTICS & PREDICTIVE INTELLIGENCE
# ============================================================

# STEP 1: IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")

# Visualization settings
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)

print("=" * 60)
print("          HR INTELLIGENCE PROJECT")
print("     EMPLOYEE ATTRITION ANALYTICS")
print("=" * 60)

print("\nAll libraries imported successfully!")


# ============================================================
# STEP 2: LOAD HR EMPLOYEE DATASET
# ============================================================

file_path = r"E:\Data Analyst\Data Analyst Projects\Project 2 - HR Analytics & Employee Attrition\Dataset\WA_Fn-UseC_-HR-Employee-Attrition.csv"

# Load CSV file
df = pd.read_csv(file_path)

print("\n" + "=" * 60)
print("             DATASET LOADED SUCCESSFULLY")
print("=" * 60)

print(f"Total Employees       : {df.shape[0]}")
print(f"Total Features        : {df.shape[1]}")
print(f"Total Data Points     : {df.size}")
print(f"Memory Usage          : {df.memory_usage(deep=True).sum() / 1024:.2f} KB")


# ============================================================
# STEP 3: FIRST 10 EMPLOYEE RECORDS
# ============================================================

print("\nFIRST 10 EMPLOYEE RECORDS")

print(df.head(10).to_string(index=False))



# ============================================================
# STEP 4: COLUMN INFORMATION
# ============================================================

print("\nDATASET COLUMN INFORMATION")

for number, column in enumerate(df.columns, start=1):
    print(f"{number}. {column}")




# ============================================================
# STEP 5: DATA TYPES
# ============================================================

print("\nDATA TYPES")

print(df.dtypes)


# ============================================================
# STEP 6: MISSING VALUE ANALYSIS
# ============================================================

print("\n" + "=" * 65)
print("                 MISSING VALUE ANALYSIS")
print("=" * 65)

missing_report = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().mean() * 100).round(2)
})

missing_report = missing_report.sort_values(
    by="Missing_Count",
    ascending=False
)

print(missing_report.to_string())

print("\nTotal Missing Values:", df.isnull().sum().sum())


# ============================================================
# STEP 8: CONSTANT COLUMN DETECTION
# ============================================================

print("\n" + "=" * 65)
print("                 CONSTANT COLUMN ANALYSIS")
print("=" * 65)

constant_columns = []

for column in df.columns:

    if df[column].nunique(dropna=False) == 1:

        constant_columns.append(column)

        print(
            f"{column}: {df[column].unique()}"
        )

print("\nTotal Constant Columns:", len(constant_columns))

# ============================================================
# STEP 9: UNIQUE VALUE ANALYSIS
# ============================================================

print("\n" + "=" * 65)
print("                 UNIQUE VALUE ANALYSIS")
print("=" * 65)

unique_report = pd.DataFrame({
    "Column": df.columns,
    "Unique_Values": [df[col].nunique() for col in df.columns],
    "Data_Type": df.dtypes.astype(str).values
})

print(unique_report.to_string(index=False))


# ============================================================
# STEP 10: EMPLOYEE ID VALIDATION
# ============================================================

print("\n" + "=" * 65)
print("                 EMPLOYEE ID VALIDATION")
print("=" * 65)

print("Total Employee Records:", len(df))

print("Unique Employee Numbers:",
      df["EmployeeNumber"].nunique())

print("Duplicate Employee Numbers:",
      df["EmployeeNumber"].duplicated().sum())

print("Missing Employee Numbers:",
      df["EmployeeNumber"].isnull().sum())

# ============================================================
# STEP 11: HR DATA QUALITY SCORECARD
# ============================================================

print("\n" + "=" * 70)
print("                HR DATA QUALITY SCORECARD")
print("=" * 70)

total_records = len(df)
total_columns = len(df.columns)

missing_values = df.isnull().sum().sum()
duplicate_records = df.duplicated().sum()
duplicate_ids = df["EmployeeNumber"].duplicated().sum()

constant_columns = [
    col for col in df.columns
    if df[col].nunique(dropna=False) == 1
]

quality_report = pd.DataFrame({
    "Quality_Metric": [
        "Total Employee Records",
        "Total Columns",
        "Missing Values",
        "Duplicate Records",
        "Duplicate Employee IDs",
        "Constant Columns",
        "Unique Employee IDs"
    ],

    "Result": [
        total_records,
        total_columns,
        missing_values,
        duplicate_records,
        duplicate_ids,
        len(constant_columns),
        df["EmployeeNumber"].nunique()
    ]
})

print(quality_report.to_string(index=False))

print("\nConstant Columns Identified:")

for col in constant_columns:
    print(f"- {col}")


# ============================================================
# STEP 12: CATEGORICAL VALUE VALIDATION
# ============================================================

categorical_columns = df.select_dtypes(
    include=["object", "str", "category"]
).columns

print("\nCATEGORICAL DATA PROFILING")
print("=" * 70)

for column in categorical_columns:

    print(f"\nColumn: {column}")

    print("Unique Categories:",
          df[column].nunique())

    print("Values:",
          df[column].unique())


# ============================================================
# STEP 13: OVERALL EMPLOYEE ATTRITION ANALYSIS
# ============================================================

print("\n" + "=" * 70)
print("             OVERALL EMPLOYEE ATTRITION ANALYSIS")
print("=" * 70)

# Total employees
total_employees = len(df)

# Employees who left
employees_left = (df["Attrition"] == "Yes").sum()

# Employees who stayed
employees_stayed = (df["Attrition"] == "No").sum()

# Attrition rate
attrition_rate = (employees_left / total_employees) * 100

# Retention rate
retention_rate = (employees_stayed / total_employees) * 100

print(f"Total Employees       : {total_employees}")
print(f"Employees Left        : {employees_left}")
print(f"Employees Stayed      : {employees_stayed}")
print(f"Attrition Rate        : {attrition_rate:.2f}%")
print(f"Retention Rate        : {retention_rate:.2f}%")


# ============================================================
# STEP 14: ATTRITION DISTRIBUTION
# ============================================================

attrition_counts = df["Attrition"].value_counts()

plt.figure(figsize=(9, 6))

ax = sns.barplot(
    x=attrition_counts.index,
    y=attrition_counts.values
)

for container in ax.containers:
    ax.bar_label(container, padding=3)

plt.title("Employee Attrition Distribution",
          fontsize=16, fontweight="bold")

plt.xlabel("Attrition Status")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.show()

# ============================================================
# STEP 15: DEPARTMENT-WISE ATTRITION ANALYSIS
# ============================================================

print("\n" + "=" * 70)
print("          DEPARTMENT-WISE ATTRITION ANALYSIS")
print("=" * 70)

department_analysis = df.groupby("Department").agg(
    Total_Employees=("EmployeeNumber", "count"),
    Employees_Left=("Attrition",
                    lambda x: (x == "Yes").sum())
)

department_analysis["Employees_Retained"] = (
    department_analysis["Total_Employees"] -
    department_analysis["Employees_Left"]
)

department_analysis["Attrition_Rate"] = (
    department_analysis["Employees_Left"] /
    department_analysis["Total_Employees"] * 100
).round(2)

department_analysis["Retention_Rate"] = (
    department_analysis["Employees_Retained"] /
    department_analysis["Total_Employees"] * 100
).round(2)

department_analysis = department_analysis.sort_values(
    by="Attrition_Rate",
    ascending=False
)

print(department_analysis.to_string())


# ============================================================
# STEP 16: DEPARTMENT ATTRITION VISUALIZATION
# ============================================================

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    data=department_analysis.reset_index(),
    x="Department",
    y="Attrition_Rate"
)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=4)

plt.title(
    "Department-wise Employee Attrition Rate",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Department")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()
plt.savefig(
    "department_attrition_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 17: JOB ROLE-WISE ATTRITION ANALYSIS
# ============================================================

print("\n" + "=" * 75)
print("             JOB ROLE-WISE ATTRITION ANALYSIS")
print("=" * 75)

jobrole_analysis = df.groupby("JobRole").agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
)

# Calculate employees retained

jobrole_analysis["Employees_Retained"] = (
    jobrole_analysis["Total_Employees"] -
    jobrole_analysis["Employees_Left"]
)

# Calculate attrition rate

jobrole_analysis["Attrition_Rate"] = (
    jobrole_analysis["Employees_Left"] /
    jobrole_analysis["Total_Employees"] * 100
).round(2)

# Calculate retention rate

jobrole_analysis["Retention_Rate"] = (
    jobrole_analysis["Employees_Retained"] /
    jobrole_analysis["Total_Employees"] * 100
).round(2)

# Rank job roles by attrition rate

jobrole_analysis = jobrole_analysis.sort_values(
    by="Attrition_Rate",
    ascending=False
)

print("\nJOB ROLE ATTRITION REPORT")

print(jobrole_analysis.to_string())


# ============================================================
# STEP 18: JOB ROLE ATTRITION VISUALIZATION
# ============================================================

plt.figure(figsize=(12, 7))

plot_data = jobrole_analysis.reset_index().sort_values(
    by="Attrition_Rate",
    ascending=True
)

ax = sns.barplot(
    data=plot_data,
    x="Attrition_Rate",
    y="JobRole"
)

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.2f%%",
        padding=5
    )

plt.title(
    "Job Role-wise Employee Attrition Rate",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Attrition Rate (%)")
plt.ylabel("Job Role")

plt.tight_layout()

plt.savefig(
    "jobrole_attrition_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 19: HIGHEST ATTRITION JOB ROLE
# ============================================================

highest_attrition_role = jobrole_analysis.iloc[0]

print("\nHIGHEST ATTRITION JOB ROLE")
print("=" * 55)

print("Job Role:", jobrole_analysis.index[0])

print("Total Employees:",
      highest_attrition_role["Total_Employees"])

print("Employees Left:",
      highest_attrition_role["Employees_Left"])

print("Attrition Rate:",
      highest_attrition_role["Attrition_Rate"], "%")

# ============================================================
# STEP 20: SALARY VS EMPLOYEE ATTRITION ANALYSIS
# ============================================================

print("\n" + "=" * 70)
print("          SALARY VS EMPLOYEE ATTRITION ANALYSIS")
print("=" * 70)

salary_analysis = df.groupby("Attrition")["MonthlyIncome"].agg(
    ["count", "mean", "median", "min", "max"]
)

salary_analysis.columns = [
    "Employee_Count",
    "Average_Salary",
    "Median_Salary",
    "Minimum_Salary",
    "Maximum_Salary"
]

salary_analysis = salary_analysis.round(2)

print("\nSALARY COMPARISON REPORT")
print(salary_analysis.to_string())


# ============================================================
# STEP 21: SALARY DISTRIBUTION BY ATTRITION
# ============================================================

plt.figure(figsize=(11, 6))

sns.boxplot(
    data=df,
    x="Attrition",
    y="MonthlyIncome"
)

plt.title(
    "Monthly Salary Distribution by Employee Attrition",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Employee Attrition")
plt.ylabel("Monthly Income")

plt.tight_layout()

plt.savefig(
    "salary_distribution_attrition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 22: SALARY GROUP ATTRITION ANALYSIS
# ============================================================

df["Salary_Group"] = pd.qcut(
    df["MonthlyIncome"],
    q=4,
    labels=["Q1 - Low", "Q2 - Lower Middle",
            "Q3 - Upper Middle", "Q4 - High"]
)

salary_group_analysis = df.groupby(
    "Salary_Group",
    observed=True
).agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
)

salary_group_analysis["Attrition_Rate"] = (
    salary_group_analysis["Employees_Left"] /
    salary_group_analysis["Total_Employees"] * 100
).round(2)

print("\nSALARY GROUP ATTRITION REPORT")
print("=" * 70)

print(salary_group_analysis.to_string())


# ============================================================
# STEP 23: SALARY GROUP ATTRITION VISUALIZATION
# ============================================================

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    data=salary_group_analysis.reset_index(),
    x="Salary_Group",
    y="Attrition_Rate"
)

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.2f%%",
        padding=4
    )

plt.title(
    "Employee Attrition Rate Across Salary Groups",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Salary Group")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(
    "salary_group_attrition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 24: EMPLOYEE AGE GROUP ANALYSIS
# ============================================================

print("\n" + "=" * 70)
print("             EMPLOYEE AGE GROUP ANALYSIS")
print("=" * 70)

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[17, 25, 35, 45, 55, 65],
    labels=[
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56-65"
    ]
)

age_analysis = df.groupby(
    "Age_Group",
    observed=True
).agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
)

age_analysis["Employees_Retained"] = (
    age_analysis["Total_Employees"] -
    age_analysis["Employees_Left"]
)

age_analysis["Attrition_Rate"] = (
    age_analysis["Employees_Left"] /
    age_analysis["Total_Employees"] * 100
).round(2)

age_analysis["Retention_Rate"] = (
    age_analysis["Employees_Retained"] /
    age_analysis["Total_Employees"] * 100
).round(2)

print("\nAGE GROUP ATTRITION REPORT")
print(age_analysis.to_string())


# ============================================================
# STEP 25: AGE GROUP ATTRITION VISUALIZATION
# ============================================================

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    data=age_analysis.reset_index(),
    x="Age_Group",
    y="Attrition_Rate"
)

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.2f%%",
        padding=4
    )

plt.title(
    "Employee Attrition Rate Across Age Groups",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Employee Age Group")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(
    "age_group_attrition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 26: AVERAGE AGE BY ATTRITION
# ============================================================

age_comparison = df.groupby("Attrition")["Age"].agg(
    ["count", "mean", "median", "min", "max"]
)

age_comparison.columns = [
    "Employee_Count",
    "Average_Age",
    "Median_Age",
    "Minimum_Age",
    "Maximum_Age"
]

print("\nAVERAGE AGE COMPARISON")
print(age_comparison.round(2).to_string())


# ============================================================
# STEP 26: AVERAGE AGE BY ATTRITION
# ============================================================

age_comparison = df.groupby("Attrition")["Age"].agg(
    ["count", "mean", "median", "min", "max"]
)

age_comparison.columns = [
    "Employee_Count",
    "Average_Age",
    "Median_Age",
    "Minimum_Age",
    "Maximum_Age"
]

print("\nAVERAGE AGE COMPARISON")
print(age_comparison.round(2).to_string())


# ============================================================
# STEP 27: EMPLOYEE EXPERIENCE ANALYSIS
# ============================================================

experience_analysis = df.groupby("Attrition").agg(
    Average_Company_Experience=("YearsAtCompany", "mean"),

    Average_Total_Experience=("TotalWorkingYears", "mean"),

    Average_Current_Role_Experience=(
        "YearsInCurrentRole", "mean"
    ),

    Average_Years_Since_Promotion=(
        "YearsSinceLastPromotion", "mean"
    ),

    Average_Manager_Experience=(
        "YearsWithCurrManager", "mean"
    )
)

print("\nEMPLOYEE EXPERIENCE COMPARISON")

print(experience_analysis.round(2).to_string())

# ============================================================
# STEP 28: OVERTIME & EMPLOYEE ATTRITION ANALYSIS
# ============================================================

print("\n" + "=" * 70)
print("          OVERTIME & EMPLOYEE ATTRITION ANALYSIS")
print("=" * 70)

overtime_analysis = df.groupby("OverTime").agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
)

overtime_analysis["Employees_Retained"] = (
    overtime_analysis["Total_Employees"]
    - overtime_analysis["Employees_Left"]
)

overtime_analysis["Attrition_Rate"] = (
    overtime_analysis["Employees_Left"]
    / overtime_analysis["Total_Employees"] * 100
).round(2)

overtime_analysis["Retention_Rate"] = (
    overtime_analysis["Employees_Retained"]
    / overtime_analysis["Total_Employees"] * 100
).round(2)

print("\nOVERTIME ATTRITION REPORT")

print(overtime_analysis.to_string())


# ============================================================
# STEP 29: OVERTIME ATTRITION VISUALIZATION
# ============================================================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=overtime_analysis.reset_index(),
    x="OverTime",
    y="Attrition_Rate"
)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=4)

plt.title(
    "Overtime vs Employee Attrition Rate",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Overtime Status")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(
    "overtime_attrition_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 30: WORK-LIFE BALANCE ANALYSIS
# ============================================================

print("\n" + "=" * 70)
print("WORK-LIFE BALANCE ATTRITION ANALYSIS")
print("=" * 70)

worklife_analysis = df.groupby("WorkLifeBalance").agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
)

worklife_analysis["Employees_Retained"] = (
    worklife_analysis["Total_Employees"]
    - worklife_analysis["Employees_Left"]
)

worklife_analysis["Attrition_Rate"] = (
    worklife_analysis["Employees_Left"]
    / worklife_analysis["Total_Employees"] * 100
).round(2)

worklife_analysis["Retention_Rate"] = (
    worklife_analysis["Employees_Retained"]
    / worklife_analysis["Total_Employees"] * 100
).round(2)

print(worklife_analysis.to_string())



# ============================================================
# STEP 31: WORK-LIFE BALANCE VISUALIZATION
# ============================================================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=worklife_analysis.reset_index(),
    x="WorkLifeBalance",
    y="Attrition_Rate"
)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=4)

plt.title(
    "Work-Life Balance vs Employee Attrition",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Work-Life Balance Rating")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(
    "worklife_balance_attrition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 32: JOB SATISFACTION ANALYSIS
# ============================================================

print("\n" + "=" * 70)
print("JOB SATISFACTION ATTRITION ANALYSIS")
print("=" * 70)

satisfaction_analysis = df.groupby("JobSatisfaction").agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
)

satisfaction_analysis["Attrition_Rate"] = (
    satisfaction_analysis["Employees_Left"]
    / satisfaction_analysis["Total_Employees"] * 100
).round(2)

print(satisfaction_analysis.to_string())



# ============================================================
# STEP 33: JOB SATISFACTION VISUALIZATION
# ============================================================

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=satisfaction_analysis.reset_index(),
    x="JobSatisfaction",
    y="Attrition_Rate"
)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=4)

plt.title(
    "Job Satisfaction vs Employee Attrition",
    fontsize=15,
    fontweight="bold"
)

plt.xlabel("Job Satisfaction Rating")
plt.ylabel("Attrition Rate (%)")

plt.tight_layout()

plt.savefig(
    "job_satisfaction_attrition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ============================================================
# STEP 34: ENVIRONMENT SATISFACTION ANALYSIS
# ============================================================

environment_analysis = df.groupby("EnvironmentSatisfaction").agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
)

environment_analysis["Attrition_Rate"] = (
    environment_analysis["Employees_Left"]
    / environment_analysis["Total_Employees"] * 100
).round(2)

print("\nENVIRONMENT SATISFACTION ANALYSIS")

print(environment_analysis.to_string())


# ============================================================
# STEP 35: RELATIONSHIP SATISFACTION ANALYSIS
# ============================================================

relationship_analysis = df.groupby("RelationshipSatisfaction").agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
)

relationship_analysis["Attrition_Rate"] = (
    relationship_analysis["Employees_Left"]
    / relationship_analysis["Total_Employees"] * 100
).round(2)

print("\nRELATIONSHIP SATISFACTION ANALYSIS")

print(relationship_analysis.to_string())


# ============================================================
# STEP 36: STATISTICAL ANALYSIS
# ============================================================

from scipy.stats import chi2_contingency
import pandas as pd
import numpy as np

print("\n" + "=" * 70)
print("       ADVANCED HR STATISTICAL ANALYSIS")
print("=" * 70)

print("Statistical libraries imported successfully!")


# ============================================================
# STEP 37: CHI-SQUARE TEST OF INDEPENDENCE
# ============================================================

categorical_features = [
    "OverTime",
    "Department",
    "JobRole",
    "MaritalStatus",
    "JobSatisfaction",
    "EnvironmentSatisfaction",
    "WorkLifeBalance",
    "RelationshipSatisfaction"
]

chi_square_results = []

for feature in categorical_features:

    contingency_table = pd.crosstab(
        df[feature],
        df["Attrition"]
    )

    chi2, p_value, dof, expected = chi2_contingency(
        contingency_table
    )

    total = contingency_table.to_numpy().sum()

    cramers_v = np.sqrt(
        chi2 / (
            total * min(
                contingency_table.shape[0] - 1,
                contingency_table.shape[1] - 1
            )
        )
    )

    chi_square_results.append({

        "Feature": feature,

        "Chi_Square": round(chi2, 3),

        "P_Value": p_value, 

        "Degrees_of_Freedom": dof,

        "Cramers_V": round(cramers_v, 4),

        "Significant": (
            "Yes" if p_value < 0.05 else "No"
        )
    })


chi_square_report = pd.DataFrame(chi_square_results)

print("\nCHI-SQUARE STATISTICAL RESULTS")

print("=" * 90)

print(chi_square_report.to_string(index=False))


# ============================================================
# STEP 38: ADVANCED STATISTICAL INTERPRETATION
# ============================================================

print("\n" + "=" * 90)
print("       ADVANCED STATISTICAL INTERPRETATION")
print("=" * 90)

# Apply Bonferroni correction for multiple testing

number_of_tests = len(chi_square_report)

chi_square_report["Adjusted_P_Value"] = (
    chi_square_report["P_Value"] * number_of_tests
).clip(upper=1).round(6)

chi_square_report["Final_Result"] = np.where(
    chi_square_report["Adjusted_P_Value"] < 0.05,
    "Statistically Significant",
    "Not Statistically Significant"
)

print("\nSTATISTICAL SIGNIFICANCE REPORT")

print(
    chi_square_report[
        [
            "Feature",
            "P_Value",
            "Adjusted_P_Value",
            "Cramers_V",
            "Final_Result"
        ]
    ].to_string(index=False)
)

print("\n" + "=" * 90)
print("BUSINESS INTERPRETATION")
print("=" * 90)

for _, row in chi_square_report.iterrows():

    print(f"\nFactor: {row['Feature']}")

    print(f"P-Value: {row['P_Value']}")

    print(f"Adjusted P-Value: {row['Adjusted_P_Value']}")

    print(f"Cramer's V: {row['Cramers_V']}")

    if row["Adjusted_P_Value"] < 0.05:

        print(
            "Finding: Evidence of a statistically significant "
            "association with employee attrition."
        )

    else:

        print(
            "Finding: Insufficient evidence of a statistically "
            "significant association after correction."
        )

print("\nSTATISTICAL INTERPRETATION COMPLETED!")


# ============================================================
# STEP 39: EXPORT STATISTICAL RESULTS
# ============================================================

output_file = "HR_Statistical_Analysis.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    chi_square_report.to_excel(
        writer,
        sheet_name="Chi_Square_Results",
        index=False
    )

    job_satisfaction_analysis = df.groupby(
        "JobSatisfaction"
    )["Attrition"].apply(
        lambda x: (x == "Yes").mean() * 100
    ).reset_index(name="Attrition_Rate")

    job_satisfaction_analysis.to_excel(
        writer,
        sheet_name="Job_Satisfaction",
        index=False
    )

print("\nStatistical Excel report exported successfully!")
print("File:", output_file)


# ============================================================
# STEP 40: ADVANCED CORRELATION ANALYSIS
# ============================================================

print("\n" + "=" * 80)
print("       ADVANCED HR CORRELATION ANALYSIS")
print("=" * 80)

# Create analysis copy
correlation_df = df.copy()

# Convert Attrition into numerical format
correlation_df["Attrition_Encoded"] = (
    correlation_df["Attrition"].map({
        "No": 0,
        "Yes": 1
    })
)

# Select numerical columns
numeric_df = correlation_df.select_dtypes(
    include=np.number
)

# Remove identifiers and constant columns
exclude_columns = [
    "EmployeeNumber",
    "EmployeeCount",
    "StandardHours"
]

numeric_df = numeric_df.drop(
    columns=exclude_columns,
    errors="ignore"
)

# Remove constant columns
numeric_df = numeric_df.loc[
    :, numeric_df.nunique() > 1
]

# Calculate Spearman correlation
correlation_matrix = numeric_df.corr(
    method="spearman"
)

print("\nSPEARMAN CORRELATION MATRIX")

print(correlation_matrix.round(3).to_string())

print("\nCorrelation analysis completed successfully!")


# ============================================================
# STEP 41: ATTRITION CORRELATION RANKING
# ============================================================

attrition_correlation = (
    correlation_matrix["Attrition_Encoded"]
    .drop("Attrition_Encoded")
    .sort_values(
        key=lambda x: x.abs(),
        ascending=False
    )
)

print("\n" + "=" * 80)
print("       ATTRITION CORRELATION RANKING")
print("=" * 80)

print(attrition_correlation.round(4).to_string())


# ============================================================
# STEP 42: CORRELATION HEATMAP
# ============================================================

plt.figure(figsize=(18, 12))

sns.heatmap(
    correlation_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    linewidths=0.5
)

plt.title(
    "HR Analytics - Spearman Correlation Heatmap",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    "HR_Correlation_Heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ============================================================
# STEP 43: EXPORT CORRELATION RESULTS
# ============================================================

correlation_matrix.to_csv(
    "HR_Correlation_Matrix.csv"
)

attrition_correlation.to_csv(
    "HR_Attrition_Correlation_Ranking.csv",
    header=["Correlation"]
)

print("\nCorrelation reports exported successfully!")

print("1. HR_Correlation_Matrix.csv")
print("2. HR_Attrition_Correlation_Ranking.csv")
print("3. HR_Correlation_Heatmap.png")


# ============================================================
# STEP 44: EMPLOYEE RISK SEGMENTATION
# ============================================================

print("\n" + "=" * 80)
print("       EMPLOYEE RISK SEGMENTATION")
print("=" * 80)

risk_segmentation = df.groupby(
    ["OverTime", "JobSatisfaction", "WorkLifeBalance"]
).agg(
    Total_Employees=("EmployeeNumber", "count"),

    Employees_Left=(
        "Attrition",
        lambda x: (x == "Yes").sum()
    )
).reset_index()

risk_segmentation["Attrition_Rate"] = (
    risk_segmentation["Employees_Left"]
    / risk_segmentation["Total_Employees"] * 100
).round(2)

risk_segmentation["Retention_Rate"] = (
    100 - risk_segmentation["Attrition_Rate"]
).round(2)

risk_segmentation = risk_segmentation.sort_values(
    by="Attrition_Rate",
    ascending=False
)

print("\nEMPLOYEE RISK SEGMENT REPORT")

print(risk_segmentation.to_string(index=False))



# ============================================================
# STEP 45: HIGH-ATTRITION SEGMENT IDENTIFICATION
# ============================================================

high_risk_segments = risk_segmentation[
    (risk_segmentation["Attrition_Rate"] >= 25) &
    (risk_segmentation["Total_Employees"] >= 20)
]

print("\n" + "=" * 80)
print("       HIGH-ATTRITION EMPLOYEE SEGMENTS")
print("=" * 80)

print(high_risk_segments.to_string(index=False))



# ============================================================
# STEP 46: EXPORT RISK SEGMENTATION
# ============================================================

risk_segmentation.to_csv(
    "HR_Employee_Risk_Segmentation.csv",
    index=False
)

high_risk_segments.to_csv(
    "HR_High_Attrition_Segments.csv",
    index=False
)

print("\nRisk segmentation reports exported successfully!")

print("1. HR_Employee_Risk_Segmentation.csv")
print("2. HR_High_Attrition_Segments.csv")



# ============================================================
# STEP 47: EMPLOYEE ATTRITION PREDICTION READINESS ANALYSIS
# ============================================================

print("\n" + "=" * 80)
print("       EMPLOYEE ATTRITION PREDICTION READINESS ANALYSIS")
print("=" * 80)

# 1. Target variable distribution

target_distribution = df["Attrition"].value_counts()

print("\nTARGET VARIABLE DISTRIBUTION")
print(target_distribution)

# 2. Target variable percentage

target_percentage = (
    df["Attrition"].value_counts(normalize=True) * 100
).round(2)

print("\nTARGET VARIABLE PERCENTAGE")
print(target_percentage)

# 3. Class imbalance analysis

majority_class = target_distribution.max()
minority_class = target_distribution.min()

imbalance_ratio = round(majority_class / minority_class, 2)

print("\nCLASS IMBALANCE ANALYSIS")
print("Majority Class:", majority_class)
print("Minority Class:", minority_class)
print("Imbalance Ratio:", imbalance_ratio)

# 4. Identify categorical and numerical features

categorical_features = df.select_dtypes(
    include=["object"]
).columns.tolist()

numerical_features = df.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

print("\nCATEGORICAL FEATURES")
print(categorical_features)

print("\nNUMERICAL FEATURES")
print(numerical_features)

# 5. Identify constant columns

constant_features = [
    col for col in df.columns
    if df[col].nunique() <= 1
]

print("\nCONSTANT FEATURES")
print(constant_features)

# 6. Prediction readiness summary

print("\nPREDICTION READINESS SUMMARY")
print("Total Records:", df.shape[0])
print("Total Features:", df.shape[1] - 1)
print("Target Variable: Attrition")
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())

print("\nSTEP 47 COMPLETED SUCCESSFULLY!")


# ============================================================
# STEP 48: MACHINE LEARNING FEATURE SELECTION
# ============================================================

print("\n" + "=" * 80)
print("       MACHINE LEARNING FEATURE SELECTION")
print("=" * 80)

# Remove unnecessary columns

drop_columns = [
    "EmployeeNumber",
    "EmployeeCount",
    "Over18",
    "StandardHours"
]

X = df.drop(
    columns=drop_columns + ["Attrition"],
    errors="ignore"
)

y = df["Attrition"].map({
    "No": 0,
    "Yes": 1
})

print("\nFEATURE SELECTION SUMMARY")

print("Original Dataset Shape:", df.shape)

print("Selected Feature Shape:", X.shape)

print("Target Variable Shape:", y.shape)

print("\nSelected Categorical Features:")
print(X.select_dtypes(include="object").columns.tolist())

print("\nSelected Numerical Features:")
print(X.select_dtypes(include=np.number).columns.tolist())

print("\nTarget Distribution:")
print(y.value_counts())

print("\nSTEP 48 COMPLETED SUCCESSFULLY!")


# ============================================================
# STEP 49: TRAIN-TEST SPLIT
# ============================================================

from sklearn.model_selection import train_test_split

print("\n" + "=" * 70)
print("TRAIN-TEST SPLIT")
print("=" * 70)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTRAINING DATA:", X_train.shape)
print("TESTING DATA:", X_test.shape)

print("\nTRAINING TARGET DISTRIBUTION:")
print(y_train.value_counts())

print("\nTESTING TARGET DISTRIBUTION:")
print(y_test.value_counts())

print("\nSTEP 49 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 50: DATA PREPROCESSING
# ============================================================

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

print("\n" + "=" * 70)
print("DATA PREPROCESSING")
print("=" * 70)

# Identify feature types

categorical_features = X_train.select_dtypes(
    include=["object"]
).columns.tolist()

numerical_features = X_train.select_dtypes(
    include=np.number
).columns.tolist()

# Create preprocessing pipeline

preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numerical_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
    ]
)

# Fit and transform training data

X_train_processed = preprocessor.fit_transform(X_train)

# Transform testing data

X_test_processed = preprocessor.transform(X_test)

print("\nPREPROCESSING SUMMARY")

print("Categorical Features:", len(categorical_features))
print("Numerical Features:", len(numerical_features))

print("Training Data Before:", X_train.shape)
print("Training Data After:", X_train_processed.shape)

print("Testing Data Before:", X_test.shape)
print("Testing Data After:", X_test_processed.shape)

print("\nSTEP 50 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 51: LOGISTIC REGRESSION MODEL
# ============================================================

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

print("\n" + "=" * 70)
print("       LOGISTIC REGRESSION MODEL")
print("=" * 70)

# Create model

logistic_model = LogisticRegression(
    max_iter=1000,
    random_state=42,
    class_weight="balanced"
)

# Train model

logistic_model.fit(X_train_processed, y_train)

# Make predictions

y_pred_logistic = logistic_model.predict(X_test_processed)

# Evaluate model

logistic_accuracy = accuracy_score(
    y_test,
    y_pred_logistic
)

print("\nLOGISTIC REGRESSION RESULTS")

print("Model Accuracy:",
      round(logistic_accuracy * 100, 2), "%")

print("\nCLASSIFICATION REPORT")

print(classification_report(
    y_test,
    y_pred_logistic,
    target_names=["Stayed", "Left"],
    zero_division=0
))

print("\nSTEP 51 COMPLETED SUCCESSFULLY!")


# ============================================================
# STEP 52: RANDOM FOREST CLASSIFICATION
# ============================================================

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

print("\n" + "=" * 70)
print("       RANDOM FOREST CLASSIFICATION MODEL")
print("=" * 70)

# Create Random Forest model

random_forest_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    class_weight="balanced",
    n_jobs=-1
)

# Train model

random_forest_model.fit(
    X_train_processed,
    y_train
)

# Make predictions

y_pred_rf = random_forest_model.predict(
    X_test_processed
)

# Evaluate model

rf_accuracy = accuracy_score(
    y_test,
    y_pred_rf
)

print("\nRANDOM FOREST RESULTS")

print("Model Accuracy:",
      round(rf_accuracy * 100, 2), "%")

print("\nCLASSIFICATION REPORT")

print(classification_report(
    y_test,
    y_pred_rf,
    target_names=["Stayed", "Left"],
    zero_division=0
))

print("\nSTEP 52 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 53: GRADIENT BOOSTING CLASSIFICATION
# ============================================================

from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report

print("\n" + "=" * 70)
print("       GRADIENT BOOSTING CLASSIFICATION")
print("=" * 70)

gb_model = GradientBoostingClassifier(
    n_estimators=150,
    learning_rate=0.05,
    max_depth=3,
    random_state=42
)

# Train model
gb_model.fit(X_train_processed, y_train)

# Predictions
y_pred_gb = gb_model.predict(X_test_processed)

# Accuracy
gb_accuracy = accuracy_score(y_test, y_pred_gb)

print("\nGRADIENT BOOSTING RESULTS")

print("Model Accuracy:",
      round(gb_accuracy * 100, 2), "%")

print("\nCLASSIFICATION REPORT")

print(classification_report(
    y_test,
    y_pred_gb,
    target_names=["Stayed", "Left"],
    zero_division=0
))

print("\nSTEP 53 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 54: CONFUSION MATRIX ANALYSIS
# ============================================================

from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

print("\n" + "=" * 70)
print("             CONFUSION MATRIX ANALYSIS")
print("=" * 70)

# Gradient Boosting predictions
y_pred_gb = gb_model.predict(X_test_processed)

# Calculate confusion matrix
cm = confusion_matrix(y_test, y_pred_gb)

print("\nGRADIENT BOOSTING CONFUSION MATRIX")
print(cm)

tn, fp, fn, tp = cm.ravel()

print("\nCONFUSION MATRIX INTERPRETATION")
print("True Negatives:", tn)
print("False Positives:", fp)
print("False Negatives:", fn)
print("True Positives:", tp)

# Visualize confusion matrix
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Stayed", "Left"]
)

disp.plot(cmap="Blues", values_format="d")

plt.title("Employee Attrition - Confusion Matrix")
plt.tight_layout()

plt.savefig("HR_Confusion_Matrix.png", dpi=300)
plt.show()

print("\nSTEP 54 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 55: ROC-AUC ANALYSIS
# ============================================================

from sklearn.metrics import (
    roc_auc_score,
    roc_curve,
    auc
)
import matplotlib.pyplot as plt

print("\n" + "=" * 70)
print("             ROC-AUC MODEL EVALUATION")
print("=" * 70)

# Gradient Boosting prediction probabilities
y_prob_gb = gb_model.predict_proba(X_test_processed)[:, 1]

# Calculate ROC-AUC
gb_roc_auc = roc_auc_score(y_test, y_prob_gb)

print("\nGRADIENT BOOSTING ROC-AUC SCORE")
print("ROC-AUC:", round(gb_roc_auc, 4))

# ROC Curve
fpr, tpr, thresholds = roc_curve(y_test, y_prob_gb)

plt.figure(figsize=(10, 6))

plt.plot(
    fpr,
    tpr,
    label=f"Gradient Boosting (AUC = {gb_roc_auc:.3f})"
)

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    label="Random Classifier"
)

plt.title("ROC Curve - Employee Attrition Prediction")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig("HR_ROC_AUC_Analysis.png", dpi=300)
plt.show()

print("\nROC-AUC analysis completed successfully!")
print("Chart saved: HR_ROC_AUC_Analysis.png")

print("\nSTEP 55 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 56: HR MODEL PERFORMANCE COMPARISON
# ============================================================

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("\n" + "=" * 75)
print("       HR INTELLIGENCE - MODEL PERFORMANCE COMPARISON")
print("=" * 75)

# Use the actual model variables from previous steps

models = {
    "Logistic Regression": logistic_model,
    "Random Forest": random_forest_model,
    "Gradient Boosting": gb_model
}

results = []

for name, model in models.items():

    predictions = model.predict(X_test_processed)

    probabilities = model.predict_proba(
        X_test_processed
    )[:, 1]

    results.append({
        "Model": name,
        "Accuracy": round(
            accuracy_score(y_test, predictions), 4
        ),
        "Precision": round(
            precision_score(y_test, predictions, zero_division=0), 4
        ),
        "Recall": round(
            recall_score(y_test, predictions, zero_division=0), 4
        ),
        "F1_Score": round(
            f1_score(y_test, predictions, zero_division=0), 4
        ),
        "ROC_AUC": round(
            roc_auc_score(y_test, probabilities), 4
        )
    })

model_comparison = pd.DataFrame(results)

print("\nCOMPLETE MODEL PERFORMANCE REPORT")

print(model_comparison.to_string(index=False))

# Export comparison

model_comparison.to_csv(
    "HR_Final_Model_Comparison.csv",
    index=False
)

# Accuracy visualization

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    data=model_comparison,
    x="Model",
    y="Accuracy"
)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f")

plt.title(
    "HR Employee Attrition - Model Accuracy Comparison",
    fontsize=15,
    fontweight="bold"
)

plt.ylabel("Accuracy")
plt.xlabel("Machine Learning Models")

plt.tight_layout()

plt.savefig(
    "HR_Model_Comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nReports exported successfully!")
print("1. HR_Final_Model_Comparison.csv")
print("2. HR_Model_Comparison.png")

print("\nSTEP 56 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 57: BEST MODEL SELECTION
# ============================================================

print("\n===== BEST MODEL SELECTION =====")

# Compare models using F1, Recall and ROC-AUC
best_model_name = model_comparison.sort_values(
    by=["F1_Score", "Recall", "ROC_AUC"],
    ascending=False
).iloc[0]["Model"]

print("Best Model:", best_model_name)

# Select the model
best_models = {
    "Logistic Regression": logistic_model,
    "Random Forest": random_forest_model,
    "Gradient Boosting": gb_model
}

best_model = best_models[best_model_name]

print("\nSelected Model:", best_model)
print("\nReason: Selected based on F1 Score, Recall and ROC-AUC.")



# ============================================================
# STEP 58: DETAILED RANDOM FOREST EVALUATION
# ============================================================

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

print("\n" + "=" * 75)
print("STEP 58: RANDOM FOREST DETAILED EVALUATION")
print("=" * 75)

# Generate predictions
y_pred_rf = best_model.predict(X_test_processed)

# Generate prediction probabilities
y_prob_rf = best_model.predict_proba(X_test_processed)[:, 1]

# Classification report
print("\nCLASSIFICATION REPORT")

print(classification_report(
    y_test,
    y_pred_rf,
    target_names=["Stayed", "Left"],
    zero_division=0
))

# Calculate evaluation metrics
rf_accuracy = accuracy_score(y_test, y_pred_rf)
rf_precision = precision_score(y_test, y_pred_rf, zero_division=0)
rf_recall = recall_score(y_test, y_pred_rf, zero_division=0)
rf_f1 = f1_score(y_test, y_pred_rf, zero_division=0)
rf_roc_auc = roc_auc_score(y_test, y_prob_rf)

print("\nRANDOM FOREST PERFORMANCE")
print("Accuracy:", round(rf_accuracy, 4))
print("Precision:", round(rf_precision, 4))
print("Recall:", round(rf_recall, 4))
print("F1 Score:", round(rf_f1, 4))
print("ROC-AUC:", round(rf_roc_auc, 4))

# Confusion matrix
cm_rf = confusion_matrix(y_test, y_pred_rf)

print("\nCONFUSION MATRIX")
print(cm_rf)

# Plot confusion matrix
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm_rf,
    display_labels=["Stayed", "Left"]
)

disp.plot(cmap="Blues", values_format="d")

plt.title("Random Forest - Confusion Matrix")
plt.tight_layout()

plt.savefig(
    "HR_Random_Forest_Confusion_Matrix.png",
    dpi=300
)

plt.show()

print("\nSTEP 58 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 59: RANDOM FOREST THRESHOLD OPTIMIZATION
# ============================================================

from sklearn.model_selection import train_test_split
from sklearn.base import clone
from sklearn.metrics import precision_recall_curve
import numpy as np
import matplotlib.pyplot as plt

print("\n" + "=" * 75)
print("STEP 59: RANDOM FOREST THRESHOLD OPTIMIZATION")
print("=" * 75)

# Split training data into training and validation sets
X_train_sub, X_val, y_train_sub, y_val = train_test_split(
    X_train_processed,
    y_train,
    test_size=0.20,
    random_state=42,
    stratify=y_train
)

# Create a separate validation model
validation_model = clone(random_forest_model)

validation_model.fit(X_train_sub, y_train_sub)

# Predict attrition probabilities
y_val_prob = validation_model.predict_proba(X_val)[:, 1]

# Calculate precision and recall
precision, recall, thresholds = precision_recall_curve(
    y_val,
    y_val_prob
)

# Calculate F1 scores
f1_scores = (
    2 * precision[:-1] * recall[:-1] /
    (precision[:-1] + recall[:-1] + 1e-10)
)

# Find the threshold with the highest validation F1
best_index = np.argmax(f1_scores)
optimal_threshold = thresholds[best_index]

print("\nOPTIMAL THRESHOLD:", round(optimal_threshold, 4))
print("Validation Precision:", round(precision[best_index], 4))
print("Validation Recall:", round(recall[best_index], 4))
print("Validation F1 Score:", round(f1_scores[best_index], 4))

# Plot threshold performance
plt.figure(figsize=(10, 6))

plt.plot(thresholds, precision[:-1], label="Precision")
plt.plot(thresholds, recall[:-1], label="Recall")
plt.plot(thresholds, f1_scores, label="F1 Score")

plt.axvline(
    optimal_threshold,
    linestyle="--",
    label="Optimal Threshold"
)

plt.xlabel("Prediction Threshold")
plt.ylabel("Score")
plt.title("Random Forest - Threshold Optimization")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "HR_Threshold_Optimization.png",
    dpi=300
)

plt.show()

print("\nSTEP 59 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 60: EVALUATE OPTIMIZED RANDOM FOREST THRESHOLD
# ============================================================

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("\n" + "=" * 75)
print("STEP 60: OPTIMIZED RANDOM FOREST EVALUATION")
print("=" * 75)

# Predict probabilities on untouched test data
y_test_prob = best_model.predict_proba(X_test_processed)[:, 1]

# Default threshold predictions
y_pred_default = (y_test_prob >= 0.50).astype(int)

# Optimized threshold predictions
y_pred_optimized = (
    y_test_prob >= optimal_threshold
).astype(int)

# Calculate performance metrics
comparison = pd.DataFrame([
    {
        "Threshold": 0.50,
        "Accuracy": accuracy_score(y_test, y_pred_default),
        "Precision": precision_score(y_test, y_pred_default, zero_division=0),
        "Recall": recall_score(y_test, y_pred_default, zero_division=0),
        "F1_Score": f1_score(y_test, y_pred_default, zero_division=0)
    },
    {
        "Threshold": optimal_threshold,
        "Accuracy": accuracy_score(y_test, y_pred_optimized),
        "Precision": precision_score(y_test, y_pred_optimized, zero_division=0),
        "Recall": recall_score(y_test, y_pred_optimized, zero_division=0),
        "F1_Score": f1_score(y_test, y_pred_optimized, zero_division=0)
    }
])

print("\nTHRESHOLD PERFORMANCE COMPARISON")
print(comparison.round(4).to_string(index=False))

# Optimized threshold classification report
print("\nOPTIMIZED THRESHOLD CLASSIFICATION REPORT")

print(classification_report(
    y_test,
    y_pred_optimized,
    target_names=["Stayed", "Left"],
    zero_division=0
))

# Confusion matrix
cm_optimized = confusion_matrix(y_test, y_pred_optimized)

print("\nOPTIMIZED THRESHOLD CONFUSION MATRIX")
print(cm_optimized)

# Save comparison
comparison.to_csv(
    "HR_Threshold_Performance_Comparison.csv",
    index=False
)

# Plot comparison
comparison.set_index("Threshold")[
    ["Accuracy", "Precision", "Recall", "F1_Score"]
].plot(kind="bar", figsize=(10, 6))

plt.title("Random Forest - Default vs Optimized Threshold")
plt.ylabel("Performance Score")
plt.xlabel("Prediction Threshold")
plt.xticks(rotation=0)
plt.ylim(0, 1)
plt.legend(loc="best")
plt.tight_layout()

plt.savefig(
    "HR_Threshold_Performance_Comparison.png",
    dpi=300
)

plt.show()

print("\nSTEP 60 COMPLETED SUCCESSFULLY!")



# STEP 61: SAVE OPTIMIZED RANDOM FOREST MODEL

import os
import joblib
import json

# Get the project root folder
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create the Model folder
model_folder = os.path.join(project_folder, "Model")
os.makedirs(model_folder, exist_ok=True)

# Save model and preprocessing pipeline
joblib.dump(random_forest_model,
            os.path.join(model_folder, "HR_Random_Forest_Model.pkl"))

joblib.dump(preprocessor,
            os.path.join(model_folder, "HR_Preprocessing_Pipeline.pkl"))

# Save metadata
metadata = {
    "model": "Random Forest",
    "optimized_threshold": float(optimal_threshold),
    "accuracy": 0.8401,
    "recall": 0.5319,
    "f1_score": 0.5155
}

with open(os.path.join(model_folder, "HR_Model_Metadata.json"), "w") as f:
    json.dump(metadata, f, indent=4)

print("MODEL SAVED SUCCESSFULLY!")
print("Model folder:", model_folder)
print("Files:", os.listdir(model_folder))


# ============================================================
# STEP 62: LOAD AND TEST SAVED RANDOM FOREST MODEL
# ============================================================

import os
import joblib
import json

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score
)

print("\n" + "=" * 80)
print("STEP 62: LOAD AND TEST SAVED RANDOM FOREST MODEL")
print("=" * 80)

# Locate Model folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

model_folder = os.path.join(project_folder, "Model")

# Load saved model
loaded_model = joblib.load(
    os.path.join(model_folder, "HR_Random_Forest_Model.pkl")
)

# Load preprocessing pipeline
loaded_preprocessor = joblib.load(
    os.path.join(model_folder, "HR_Preprocessing_Pipeline.pkl")
)

# Load model metadata
with open(
    os.path.join(model_folder, "HR_Model_Metadata.json"), "r"
) as file:
    loaded_metadata = json.load(file)

# Transform test data using saved preprocessing pipeline
X_test_loaded = loaded_preprocessor.transform(X_test)

# Generate probabilities
y_prob_loaded = loaded_model.predict_proba(X_test_loaded)[:, 1]

# Apply optimized threshold
loaded_threshold = loaded_metadata["optimized_threshold"]

y_pred_loaded = (y_prob_loaded >= loaded_threshold).astype(int)

# Evaluate loaded model
print("\nSAVED MODEL TEST RESULTS")
print("-" * 60)

print("Optimized Threshold:", round(loaded_threshold, 4))

print("Accuracy:",
      round(accuracy_score(y_test, y_pred_loaded), 4))

print("Precision:",
      round(precision_score(y_test, y_pred_loaded), 4))

print("Recall:",
      round(recall_score(y_test, y_pred_loaded), 4))

print("F1 Score:",
      round(f1_score(y_test, y_pred_loaded), 4))

print("\nCLASSIFICATION REPORT")

print(classification_report(
    y_test,
    y_pred_loaded,
    target_names=["Stayed", "Left"]
))

print("\nCONFUSION MATRIX")
print(confusion_matrix(y_test, y_pred_loaded))

print("\nSaved model loaded and tested successfully!")

print("\nSTEP 62 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 63: RANDOM FOREST FEATURE IMPORTANCE ANALYSIS
# ============================================================

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("\n" + "=" * 80)
print("STEP 63: RANDOM FOREST FEATURE IMPORTANCE ANALYSIS")
print("=" * 80)

# Get feature names after preprocessing
feature_names = preprocessor.get_feature_names_out()

# Get Random Forest feature importance scores
importance_scores = random_forest_model.feature_importances_

# Create feature importance DataFrame
feature_importance = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance_scores
})

# Sort by importance
feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)

# Display top 20 features
top_20_features = feature_importance.head(20)

print("\nTOP 20 IMPORTANT FEATURES")
print(top_20_features.to_string(index=False))

# Save CSV report
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

reports_folder = os.path.join(project_folder, "Reports")
os.makedirs(reports_folder, exist_ok=True)

feature_importance.to_csv(
    os.path.join(reports_folder, "HR_Random_Forest_Feature_Importance.csv"),
    index=False
)

# Create visualization folder
visualization_folder = os.path.join(
    reports_folder, "Python_Visualizations"
)
os.makedirs(visualization_folder, exist_ok=True)

# Plot top 20 features
plt.figure(figsize=(12, 9))

sns.barplot(
    data=top_20_features,
    x="Importance",
    y="Feature"
)

plt.title(
    "HR Analytics - Random Forest Feature Importance",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Feature Importance")
plt.ylabel("Employee Attributes")
plt.tight_layout()

plt.savefig(
    os.path.join(
        visualization_folder,
        "17_Random_Forest_Feature_Importance.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nCSV and chart saved successfully!")
print("STEP 63 COMPLETED SUCCESSFULLY!")


# ============================================================
# STEP 64: SHAP MODEL EXPLAINABILITY ANALYSIS
# ============================================================

import os
import shap
import numpy as np
import matplotlib.pyplot as plt

print("\n" + "=" * 80)
print("STEP 64: SHAP MODEL EXPLAINABILITY ANALYSIS")
print("=" * 80)

# Convert test data to dense array if required
if hasattr(X_test_processed, "toarray"):
    X_test_dense = X_test_processed.toarray()
else:
    X_test_dense = np.asarray(X_test_processed)

# Initialize SHAP Tree Explainer
explainer = shap.TreeExplainer(random_forest_model)

# Calculate SHAP values
shap_values = explainer.shap_values(X_test_dense)

# Select the positive class (Employee Left)
if isinstance(shap_values, list):
    shap_values_left = shap_values[1]
elif len(shap_values.shape) == 3:
    shap_values_left = shap_values[:, :, 1]
else:
    shap_values_left = shap_values

# Output folder
project_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

visualization_folder = os.path.join(
    project_folder, "Reports", "Python_Visualizations"
)

os.makedirs(visualization_folder, exist_ok=True)

# SHAP Summary Plot
plt.figure(figsize=(12, 9))

shap.summary_plot(
    shap_values_left,
    X_test_dense,
    feature_names=feature_names,
    show=False
)

plt.title("SHAP Analysis - Employee Attrition Prediction")

plt.savefig(
    os.path.join(
        visualization_folder,
        "18_SHAP_Summary_Analysis.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# SHAP Feature Importance Plot
plt.figure(figsize=(12, 9))

shap.summary_plot(
    shap_values_left,
    X_test_dense,
    feature_names=feature_names,
    plot_type="bar",
    show=False
)

plt.savefig(
    os.path.join(
        visualization_folder,
        "19_SHAP_Feature_Importance.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("SHAP analysis completed successfully!")
print("STEP 64 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 65: SHAP FEATURE IMPORTANCE RANKING
# ============================================================

import pandas as pd
import numpy as np
import os

print("\n" + "=" * 80)
print("STEP 65: SHAP FEATURE IMPORTANCE RANKING")
print("=" * 80)

# Calculate mean absolute SHAP values
mean_shap_values = np.abs(shap_values_left).mean(axis=0)

# Create feature importance DataFrame
shap_importance = pd.DataFrame({
    "Feature": feature_names,
    "Mean_Absolute_SHAP": mean_shap_values
})

# Sort features by importance
shap_importance = shap_importance.sort_values(
    by="Mean_Absolute_SHAP",
    ascending=False
)

# Display top 20 features
print("\nTOP 20 SHAP IMPORTANT FEATURES")
print(shap_importance.head(20).to_string(index=False))

# Save results
shap_importance.to_csv(
    os.path.join(visualization_folder, "HR_SHAP_Feature_Importance.csv"),
    index=False
)

print("\nSHAP importance ranking saved successfully!")
print("STEP 65 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 66: SHAP GLOBAL FEATURE IMPORTANCE VISUALIZATION
# ============================================================

import matplotlib.pyplot as plt
import seaborn as sns
import os

print("\n" + "=" * 80)
print("STEP 66: SHAP GLOBAL FEATURE IMPORTANCE")
print("=" * 80)

# Select top 15 features
top_15_shap = shap_importance.head(15).copy()

# Create chart
plt.figure(figsize=(12, 8))

sns.barplot(
    data=top_15_shap,
    x="Mean_Absolute_SHAP",
    y="Feature"
)

plt.title(
    "Top 15 Factors Influencing Employee Attrition Predictions",
    fontsize=15
)

plt.xlabel("Mean Absolute SHAP Value")
plt.ylabel("Employee Features")
plt.tight_layout()

# Save chart
plt.savefig(
    os.path.join(
        visualization_folder,
        "20_SHAP_Global_Feature_Importance.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("\nSHAP visualization saved successfully!")
print("STEP 66 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 67: INDIVIDUAL EMPLOYEE SHAP EXPLANATION
# ============================================================

import shap
import numpy as np
import matplotlib.pyplot as plt
import os

print("\n" + "=" * 80)
print("STEP 67: INDIVIDUAL EMPLOYEE SHAP EXPLANATION")
print("=" * 80)

# Select one employee from test data
employee_index = 0

# Get SHAP values for selected employee
employee_shap_values = shap_values_left[employee_index]

# Get employee feature values
employee_features = X_test_dense[employee_index]

# Create SHAP waterfall explanation
base_value = explainer.expected_value

if isinstance(base_value, (list, np.ndarray)):
    base_value = np.asarray(base_value).flatten()[-1]

explanation = shap.Explanation(
    values=employee_shap_values,
    base_values=base_value,
    data=employee_features,
    feature_names=feature_names
)

# Generate waterfall plot
shap.plots.waterfall(
    explanation,
    max_display=15,
    show=False
)

plt.title("Individual Employee Attrition Explanation")

plt.savefig(
    os.path.join(
        visualization_folder,
        "21_SHAP_Individual_Employee_Explanation.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

# Display model prediction
employee_probability = random_forest_model.predict_proba(
    X_test_processed[employee_index:employee_index + 1]
)[0][1]

print("\nEMPLOYEE ATTRITION PREDICTION")
print("Employee Index:", employee_index)
print("Attrition Probability:", round(employee_probability, 4))
print("Optimized Threshold:", round(optimal_threshold, 4))

if employee_probability >= optimal_threshold:
    print("Prediction: Potential Attrition Risk")
else:
    print("Prediction: Lower Predicted Attrition Risk")

print("\nSTEP 67 COMPLETED SUCCESSFULLY!")




# ============================================================
# STEP 68: FINAL MODEL PERFORMANCE SUMMARY REPORT
# ============================================================

import pandas as pd
import os
from datetime import date

print("\n" + "=" * 80)
print("STEP 68: FINAL MODEL PERFORMANCE SUMMARY REPORT")
print("=" * 80)

# Verified results from Step 62
performance_summary = pd.DataFrame([{
    "Model": "Random Forest",
    "Dataset": "IBM HR Analytics Employee Attrition",
    "Optimized_Threshold": 0.4828,
    "Accuracy": 0.8401,
    "Precision": 0.5000,
    "Recall": 0.5319,
    "F1_Score": 0.5155,
    "ROC_AUC": 0.8029
}])

# Create Reports folder
project_folder = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
report_folder = os.path.join(project_folder, "Reports")
os.makedirs(report_folder, exist_ok=True)

# Save CSV report
csv_path = os.path.join(
    report_folder,
    "HR_Final_Model_Performance_Summary.csv"
)

performance_summary.to_csv(csv_path, index=False)

# Create text report
txt_path = os.path.join(
    report_folder,
    "HR_Final_Model_Performance_Report.txt"
)

with open(txt_path, "w", encoding="utf-8") as file:
    file.write("=" * 65 + "\n")
    file.write("HR ANALYTICS - FINAL MODEL PERFORMANCE REPORT\n")
    file.write("=" * 65 + "\n\n")

    file.write(f"Report Date: {date.today()}\n")
    file.write("Dataset: IBM HR Analytics Employee Attrition\n")
    file.write("Selected Model: Random Forest\n\n")

    file.write("MODEL PERFORMANCE\n")
    file.write("-" * 40 + "\n")

    for column in performance_summary.columns:
        file.write(
            f"{column}: {performance_summary.iloc[0][column]}\n"
        )

    file.write("\n")
    file.write("CONCLUSION\n")
    file.write("-" * 40 + "\n")
    file.write(
        "The optimized Random Forest model achieved 84.01% accuracy "
        "and 53.19% recall for the employee attrition class.\n"
    )
    file.write(
        "The model provides useful predictive signals, but should not "
        "be treated as a definitive assessment of employee intentions.\n"
    )

print("\nFINAL MODEL PERFORMANCE")
print(performance_summary.to_string(index=False))

print("\nREPORT FILES SAVED:")
print("1. HR_Final_Model_Performance_Summary.csv")
print("2. HR_Final_Model_Performance_Report.txt")

print("\nSTEP 68 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 69: FINAL HR ANALYTICS BUSINESS INSIGHTS
# ============================================================

import pandas as pd
import os

print("\n" + "=" * 80)
print("STEP 69: FINAL HR ANALYTICS BUSINESS INSIGHTS")
print("=" * 80)

# Calculate business insights from the original dataset
total_employees = len(df)

attrition_count = (df["Attrition"] == "Yes").sum()
retained_count = (df["Attrition"] == "No").sum()

attrition_rate = attrition_count / total_employees * 100
retention_rate = retained_count / total_employees * 100

overtime_attrition = (
    df.groupby("OverTime")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

salary_attrition = (
    df.groupby("Salary_Group", observed=True)["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

age_attrition = (
    df.groupby("Age_Group", observed=True)["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

department_attrition = (
    df.groupby("Department")["Attrition"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

# Print results
print("\nOVERALL WORKFORCE")
print(f"Total Employees: {total_employees}")
print(f"Employees Left: {attrition_count}")
print(f"Employees Stayed: {retained_count}")
print(f"Attrition Rate: {attrition_rate:.2f}%")
print(f"Retention Rate: {retention_rate:.2f}%")

print("\nOVERTIME ATTRITION RATE")
print(overtime_attrition.round(2).to_string())

print("\nSALARY GROUP ATTRITION RATE")
print(salary_attrition.round(2).to_string())

print("\nAGE GROUP ATTRITION RATE")
print(age_attrition.round(2).to_string())

print("\nDEPARTMENT ATTRITION RATE")
print(department_attrition.round(2).to_string())

# Save business insights
insights_path = os.path.join(
    report_folder,
    "HR_Final_Business_Insights.txt"
)

with open(insights_path, "w", encoding="utf-8") as file:
    file.write("HR ANALYTICS - BUSINESS INSIGHTS REPORT\n")
    file.write("=" * 60 + "\n\n")

    file.write(f"Total Employees: {total_employees}\n")
    file.write(f"Employees Left: {attrition_count}\n")
    file.write(f"Employees Stayed: {retained_count}\n")
    file.write(f"Attrition Rate: {attrition_rate:.2f}%\n")
    file.write(f"Retention Rate: {retention_rate:.2f}%\n\n")

    file.write("OVERTIME ATTRITION RATE\n")
    file.write(overtime_attrition.round(2).to_string() + "\n\n")

    file.write("SALARY GROUP ATTRITION RATE\n")
    file.write(salary_attrition.round(2).to_string() + "\n\n")

    file.write("AGE GROUP ATTRITION RATE\n")
    file.write(age_attrition.round(2).to_string() + "\n\n")

    file.write("DEPARTMENT ATTRITION RATE\n")
    file.write(department_attrition.round(2).to_string() + "\n")

print("\nBUSINESS INSIGHTS REPORT SAVED SUCCESSFULLY!")
print("STEP 69 COMPLETED SUCCESSFULLY!")



# ============================================================
# STEP 70: HR ANALYTICS EXECUTIVE SUMMARY
# ============================================================

import pandas as pd
import os

print("\n" + "=" * 80)
print("STEP 70: HR ANALYTICS EXECUTIVE SUMMARY")
print("=" * 80)

# Calculate executive KPIs
total_employees = len(df)
employees_left = (df["Attrition"] == "Yes").sum()
employees_stayed = (df["Attrition"] == "No").sum()

attrition_rate = employees_left / total_employees * 100
retention_rate = employees_stayed / total_employees * 100

average_age = df["Age"].mean()
average_monthly_income = df["MonthlyIncome"].mean()
average_years_at_company = df["YearsAtCompany"].mean()

overtime_rate = (
    df.loc[df["OverTime"] == "Yes", "Attrition"].eq("Yes").mean() * 100
)

# Create executive KPI table
executive_summary = pd.DataFrame({
    "KPI": [
        "Total Employees",
        "Employees Left",
        "Employees Stayed",
        "Attrition Rate (%)",
        "Retention Rate (%)",
        "Average Age",
        "Average Monthly Income",
        "Average Years at Company",
        "Overtime Employee Attrition Rate (%)"
    ],
    "Value": [
        total_employees,
        employees_left,
        employees_stayed,
        round(attrition_rate, 2),
        round(retention_rate, 2),
        round(average_age, 2),
        round(average_monthly_income, 2),
        round(average_years_at_company, 2),
        round(overtime_rate, 2)
    ]
})

print("\nEXECUTIVE KPI SUMMARY")
print(executive_summary.to_string(index=False))

# Save dashboard data
dashboard_path = os.path.join(
    report_folder,
    "HR_Executive_Dashboard_KPIs.csv"
)

executive_summary.to_csv(dashboard_path, index=False)

print("\nDASHBOARD KPI DATA SAVED SUCCESSFULLY!")
print("File: HR_Executive_Dashboard_KPIs.csv")
print("STEP 70 COMPLETED SUCCESSFULLY!")