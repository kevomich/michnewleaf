import pandas as pd
import numpy as np
import random

# -----------------------------
# SOFTWARE ECONOMICS SIMULATION
# -----------------------------

np.random.seed(42)

# Number of employees
num_employees = 60

# Employee IDs
employee_ids = [f"E{i+1}" for i in range(num_employees)]

# Biological Factors
ages = np.random.randint(22, 60, num_employees)

health_conditions = [
    random.choice([
        "None",
        "Hypertension",
        "Diabetes",
        "Sleep Disorder"
    ])
    for _ in range(num_employees)
]

# Demographic Factors
education_levels = [
    random.choice([
        "Certificate",
        "Diploma",
        "Degree",
        "Masters"
    ])
    for _ in range(num_employees)
]

genders = [
    random.choice(["Male", "Female"])
    for _ in range(num_employees)
]

# Departments
departments = [
    random.choice([
        "Customer Service",
        "IT Support",
        "Finance",
        "Sales",
        "HR",
        "Management"
    ])
    for _ in range(num_employees)
]

# Stressful Tasks
tasks = []

for dept in departments:

    if dept == "Customer Service":
        tasks.append("High Call Volume")

    elif dept == "IT Support":
        tasks.append("System Troubleshooting")

    elif dept == "Finance":
        tasks.append("Payroll Processing")

    elif dept == "Sales":
        tasks.append("Meeting Targets")

    elif dept == "HR":
        tasks.append("Employee Conflict Resolution")

    else:
        tasks.append("Decision Making")


# Physiological Factors
# Cortisol level (stress hormone)

cortisol_levels = []

for dept in departments:

    if dept in ["Customer Service", "IT Support"]:
        cortisol_levels.append(np.random.uniform(18, 30))

    elif dept in ["Sales"]:
        cortisol_levels.append(np.random.uniform(15, 25))

    else:
        cortisol_levels.append(np.random.uniform(5, 18))


# Determine Stress Level

stress_levels = []

for cortisol in cortisol_levels:

    if cortisol < 10:
        stress_levels.append("Low")

    elif cortisol < 18:
        stress_levels.append("Moderate")

    else:
        stress_levels.append("High")


# Build DataFrame
employees = pd.DataFrame({
    "Employee ID": employee_ids,
    "Age": ages,
    "Gender": genders,
    "Education": education_levels,
    "Department": departments,
    "Task": tasks,
    "Health Condition": health_conditions,
    "Cortisol": np.round(cortisol_levels, 2),
    "Stress Level": stress_levels
})

# -----------------------------
# MENTAL HEALTH REPORT
# -----------------------------

print("\n==============================")
print("MENTAL HEALTH REPORT")
print("==============================")

stress_summary = employees["Stress Level"].value_counts()

print("\nStress Distribution:")
print(stress_summary)

high_stress = len(
    employees[
        employees["Stress Level"] == "High"
    ]
)

print(f"\nHigh Stress Employees: {high_stress}")

# Department Stress Analysis

print("\nStress by Department:")

department_stress = employees.groupby(
    "Department"
)["Stress Level"].apply(
    lambda x: (x == "High").sum()
)

print(department_stress)

# -----------------------------
# SOFTWARE SOLUTIONS
# -----------------------------

software_solutions = {
    "Customer Service": "Zendesk + AI Chatbot",
    "IT Support": "Jira Service Management",
    "Finance": "QuickBooks + Power BI",
    "Sales": "Salesforce CRM",
    "HR": "Workday HRM",
    "Management": "Microsoft Power BI"
}

employees["Software Solution"] = employees[
    "Department"
].map(software_solutions)

print("\nSoftware Solutions:")
print(employees[
    ["Department",
     "Task",
     "Software Solution"]
].drop_duplicates())

# -----------------------------
# FINANCIAL ANALYSIS
# -----------------------------

print("\n==============================")
print("FINANCIAL ANALYSIS")
print("==============================")

monthly_salary = 80000

# Productivity loss = 20%
productivity_loss_before = (
    high_stress
    * monthly_salary
    * 0.20
    * 12
)

# Sick leave cost

daily_wage = 3000

sick_leave_cost_before = (
    high_stress
    * 8
    * daily_wage
)

total_cost_before = (
    productivity_loss_before
    + sick_leave_cost_before
)

# After software implementation
stress_reduction = 0.40

productivity_loss_after = (
    productivity_loss_before
    * (1 - stress_reduction)
)

sick_leave_cost_after = (
    sick_leave_cost_before
    * (1 - stress_reduction)
)

total_cost_after = (
    productivity_loss_after
    + sick_leave_cost_after
)

annual_savings = (
    total_cost_before
    - total_cost_after
)

print(f"\nTotal Cost Before Software: KES {total_cost_before:,.0f}")
print(f"Total Cost After Software : KES {total_cost_after:,.0f}")
print(f"Annual Savings            : KES {annual_savings:,.0f}")

# -----------------------------
# MEDICAL COVER ANALYSIS
# -----------------------------

medical_cover = 20_000_000

mental_health_budget = (
    medical_cover * 0.35
)

print("\n==============================")
print("MEDICAL COVER ANALYSIS")
print("==============================")

print(f"Total Medical Cover Budget : KES {medical_cover:,.0f}")
print(f"Mental Health Allocation   : KES {mental_health_budget:,.0f}")

# -----------------------------
# FINAL ORGANIZATIONAL REPORT
# -----------------------------

print("\n==============================")
print("ORGANIZATIONAL SUMMARY")
print("==============================")

print(f"Total Employees       : {num_employees}")
print(f"High Stress Employees : {high_stress}")
print(f"Annual Savings        : KES {annual_savings:,.0f}")

print("\nRecommended Software Investments:")

for dept, software in software_solutions.items():
    print(f"{dept}: {software}")

# Optional Save Report

employees.to_csv(
    "software_economics_report.csv",
    index=False
)

print("\nEmployee dataset has been saved as:")
print("software_economics_report.csv")