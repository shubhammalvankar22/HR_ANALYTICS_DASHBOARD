"""
HR Analytics Data Preparation Pipeline
Cleans, enriches, and exports the HR dataset.
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

random.seed(42)
np.random.seed(42)

# ── Load raw data ──────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_PATH = os.path.join(BASE_DIR, "employee_data.csv")
OUT_PATH = os.path.join(BASE_DIR, "employee_clean.csv")

df = pd.read_csv(RAW_PATH)
print(f"Loaded: {df.shape[0]} rows × {df.shape[1]} cols")

# ── Step 1: Remove duplicates ──────────────────────────────────────────────────
df.drop_duplicates(inplace=True)

# ── Step 2: Handle missing values ─────────────────────────────────────────────
for col in df.select_dtypes(include="number").columns:
    df[col].fillna(df[col].median(), inplace=True)
for col in df.select_dtypes(include="object").columns:
    df[col].fillna(df[col].mode()[0], inplace=True)

# ── Step 3: Rename columns to project schema ──────────────────────────────────
df.rename(columns={
    "EmployeeNumber":        "Employee_ID",
    "JobRole":               "Job_Role",
    "EducationField":        "Education_Field",
    "Education":             "Education_Level",
    "TotalWorkingYears":     "Experience_Years",
    "MonthlyIncome":         "Monthly_Salary",
    "JobSatisfaction":       "Job_Satisfaction",
    "PerformanceRating":     "Performance_Rating",
    "OverTime":              "Overtime",
    "WorkLifeBalance":       "Work_Life_Balance",
    "MaritalStatus":         "Marital_Status",
}, inplace=True)

# ── Step 4: Add synthetic columns not in source ────────────────────────────────
FIRST_NAMES = ["Aarav","Priya","Rahul","Sneha","Arjun","Divya","Vikram","Neha",
               "Karan","Ananya","Rohan","Pooja","Amit","Sanya","Nikhil","Isha",
               "Aditya","Kavya","Siddharth","Meera","Dev","Tanya","Rishi","Nisha",
               "Akash","Swati","Harsh","Riya","Varun","Simran"]
LAST_NAMES  = ["Sharma","Patel","Singh","Kumar","Verma","Gupta","Joshi","Mehta",
               "Shah","Reddy","Nair","Pillai","Chatterjee","Mukherjee","Das",
               "Iyer","Menon","Bhat","Rao","Mishra","Tiwari","Pandey","Kapoor",
               "Malhotra","Khanna","Aggarwal","Bajaj","Bansal","Chopra","Dutta"]
CITIES      = ["Mumbai","Pune","Bangalore","Hyderabad","Chennai","Delhi","Ahmedabad",
               "Kolkata","Noida","Gurugram","Jaipur","Surat","Indore","Bhopal","Nagpur"]

df["Employee_Name"] = [f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
                       for _ in range(len(df))]
df["City"] = [random.choice(CITIES) for _ in range(len(df))]

# Joining_Date based on YearsAtCompany
BASE_DATE = datetime(2024, 1, 1)
df["Joining_Date"] = df["YearsAtCompany"].apply(
    lambda y: (BASE_DATE - timedelta(days=int(y * 365) + random.randint(0, 30))).strftime("%Y-%m-%d")
)

# ── Step 5: Standardize & encode ──────────────────────────────────────────────
df["Attrition_Flag"] = (df["Attrition"] == "Yes").astype(int)

EDUCATION_MAP = {1:"Below College", 2:"College", 3:"Bachelor", 4:"Master", 5:"Doctor"}
df["Education_Label"] = df["Education_Level"].map(EDUCATION_MAP)

WLB_MAP = {1:"Bad", 2:"Good", 3:"Better", 4:"Best"}
df["WLB_Label"] = df["Work_Life_Balance"].map(WLB_MAP)

PERF_MAP = {1:"Low", 2:"Good", 3:"Excellent", 4:"Outstanding"}
df["Performance_Label"] = df["Performance_Rating"].map(PERF_MAP)

SAT_MAP = {1:"Low", 2:"Medium", 3:"High", 4:"Very High"}
df["Satisfaction_Label"] = df["Job_Satisfaction"].map(SAT_MAP)

# ── Step 6: Calculated columns ────────────────────────────────────────────────
# Age Group
bins_age   = [0, 25, 35, 45, 60, 100]
labels_age = ["<25", "25-35", "35-45", "45-60", "60+"]
df["Age_Group"] = pd.cut(df["Age"], bins=bins_age, labels=labels_age, right=False)

# Experience Group
bins_exp   = [0, 2, 5, 10, 20, 50]
labels_exp = ["0-2 yrs", "3-5 yrs", "6-10 yrs", "11-20 yrs", "20+ yrs"]
df["Experience_Group"] = pd.cut(df["Experience_Years"], bins=bins_exp,
                                labels=labels_exp, right=False)

# Salary Band
bins_sal   = [0, 3000, 6000, 10000, 15000, 25000]
labels_sal = ["<3k", "3k-6k", "6k-10k", "10k-15k", "15k+"]
df["Salary_Band"] = pd.cut(df["Monthly_Salary"], bins=bins_sal,
                           labels=labels_sal, right=False)

# Employee Status
df["Employee_Status"] = df["Attrition"].apply(lambda x: "Active" if x == "No" else "Attrited")

# Attrition Rate (as a department-level column)
dept_attr = df.groupby("Department")["Attrition_Flag"].mean().rename("Dept_Attrition_Rate")
df = df.merge(dept_attr, on="Department", how="left")

# ── Step 7: Validate & export ─────────────────────────────────────────────────
assert df["Employee_ID"].nunique() == len(df), "Duplicate Employee IDs!"
df["Monthly_Salary"] = df["Monthly_Salary"].clip(lower=0)
df["Age"] = df["Age"].clip(18, 65)

df.to_csv(OUT_PATH, index=False)
print(f"Cleaned dataset saved → {OUT_PATH}")
print(f"Final shape: {df.shape[0]} rows × {df.shape[1]} cols")
print(f"Attrition rate: {df['Attrition_Flag'].mean():.1%}")
