import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("../output", exist_ok=True)

# Load Dataset
df = pd.read_csv("../data/HR_Employee_Attrition.csv")

print("Dataset Loaded Successfully")
print(df.head())

# Dataset Shape
print("\nRows and Columns")
print(df.shape)

# Missing Values
print("\nMissing Values")
print(df.isnull().sum())

# Duplicate Records
print("\nDuplicates")
print(df.duplicated().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Save Clean Data
df.to_csv("../output/cleaned_data.csv", index=False)

# KPI Calculations
total_emp = len(df)

attrition_count = len(
    df[df["Attrition"] == "Yes"]
)

attrition_rate = (
    attrition_count / total_emp
) * 100

avg_age = df["Age"].mean()

avg_income = df["MonthlyIncome"].mean()

print("\n===== KPI =====")

print("Total Employees:", total_emp)

print("Attrition Count:", attrition_count)

print("Attrition Rate:",
      round(attrition_rate, 2))

print("Average Age:",
      round(avg_age, 2))

print("Average Income:",
      round(avg_income, 2))


#Add Department Attrition Chart

dept_attrition = (
    df[df["Attrition"] == "Yes"]
    .groupby("Department")
    .size()
)

plt.figure(figsize=(8,5))

dept_attrition.plot(kind="bar")

plt.title("Department Attrition")

plt.tight_layout()

plt.savefig(
    "../output/department_attrition.png"
)

plt.show()


#Add Gender Distribution Chart

plt.figure(figsize=(6,6))

df["Gender"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Gender Distribution")

plt.savefig(
    "../output/gender_distribution.png"
)

plt.show()

#Add Age Distribution Chart

plt.figure(figsize=(8,5))

sns.histplot(
    df["Age"],
    bins=10,
    kde=True
)

plt.title("Age Distribution")

plt.savefig(
    "../output/age_distribution.png"
)

plt.show()

#Add Correlation Heatmap

num_df = df.select_dtypes(
    include="number"
)

plt.figure(figsize=(12,8))

sns.heatmap(
    num_df.corr(),
    annot=True
)

plt.title("Correlation Heatmap")

plt.savefig(
    "../output/heatmap.png"
)

plt.show()

#Add Business Insights

print("\nBUSINESS INSIGHTS")

highest_dept = dept_attrition.idxmax()

print(
    "Highest Attrition Department:",
    highest_dept
)

print(
    "\nOvertime Analysis"
)

print(
    pd.crosstab(
        df["OverTime"],
        df["Attrition"]
    )
)

print(
    "\nJob Satisfaction Analysis"
)

print(
    pd.crosstab(
        df["JobSatisfaction"],
        df["Attrition"]
    )
)


#Create Excel Report

with pd.ExcelWriter(
        "../output/hr_report.xlsx"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Employee Data",
        index=False
    )



