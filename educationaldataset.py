import matplotlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("EducationDataset_2023-24.csv")
df = pd.DataFrame(data)

print(df.info())
# Q1. Which district has the highest and lowest number of schools?
# Q1
if 'No of Schools - Total' in df.columns:
    highest_schools_district = df.loc[
        df['No of Schools - Total'].idxmax(), 'District'
    ]
    lowest_schools_district = df.loc[
        df['No of Schools - Total'].idxmin(), 'District'
    ]

    print("\nQ1.")
    print(f"District with the highest number of schools: {highest_schools_district}")
    print(f"District with the lowest number of schools: {lowest_schools_district}")
# Q2. Which district has the highest total student enrollment?
if 'No of Students - Total' in df.columns:
    highest_enrollment_district = df.loc[
        df['No of Students - Total'].idxmax(), 'District'
    ]

    print("\nQ2.")
    print(f"District with the highest total student enrollment: {highest_enrollment_district}")
# Q3. Which district has the largest gender difference?
if ('No of Students - Boys' in df.columns and
    'No of Students - Girls' in df.columns):

    df['Gender Difference'] = abs(
        df['No of Students - Boys'] -
        df['No of Students - Girls']
    )

    largest_gender_diff_district = df.loc[
        df['Gender Difference'].idxmax(), 'District'
    ]

    print("\nQ3.")
    print(f"District with the largest gender difference: {largest_gender_diff_district}")
# Q4. Which district has the highest Class XII pass percentage?
class_xii_col = 'PASS PERCENTAGE IN CLASS XII - (Before Compt.) - 2023-24'

if class_xii_col in df.columns:

    highest_class_xii_pass_district = df.loc[
        df[class_xii_col].idxmax(), 'District'
    ]

    highest_class_xii_pass_percentage = df[class_xii_col].max()

    print("\nQ4.")
    print(f"District with the highest Class XII pass percentage: "
          f"{highest_class_xii_pass_district}")
    print(f"Highest Class XII pass percentage: "
          f"{highest_class_xii_pass_percentage:.2f}%")

# Q5. Calculate students per school.Which district has the highest value?
if ('No of Students - Total' in df.columns and
    'No of Schools - Total' in df.columns):
    df['Students per School'] = (
        df['No of Students - Total'] /
        df['No of Schools - Total']
    )
    highest_students_per_school_district = df.loc[
        df['Students per School'].idxmax(), 'District'
    ]

    highest_value = df['Students per School'].max()

    print("\nQ5.")
    print(f"District with the highest students per school: "
          f"{highest_students_per_school_district}")

    print(f"Highest students per school value: {highest_value:.2f}")
# Q6. Three important observations based on visualizations

print("\nQ6. Important Observations:")

print("1. Class X and Class XII pass percentages vary across districts.")

print("2. The scatter plot helps determine whether the number of schools "
      "has a clear relationship with Class X pass percentage.")

print("3. The student enrollment scatter plot helps identify whether "
      "higher enrollment is associated with higher or lower Class X "
      "pass percentage.")

# Q4. Which district has the highest Class X pass percentage?

class_x_col = 'PASS PERCENTAGE IN CLASS X - (Before Compt.) - 2023-24'

if class_x_col in df.columns:

    highest_class_x_row = df.loc[df[class_x_col].idxmax()]

    highest_class_x_district = highest_class_x_row['District']
    highest_class_x_percentage = highest_class_x_row[class_x_col]

    print("\nQ4. HIGH SCHOOL (CLASS X)")
    print("--------------------------------")
    print(f"District with the highest Class X pass percentage: "
          f"{highest_class_x_district}")
    print(f"Highest Class X pass percentage: "
          f"{highest_class_x_percentage:.2f}%")

else:
    print(f"Column not found: {class_x_col}")