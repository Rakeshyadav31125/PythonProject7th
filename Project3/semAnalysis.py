# 1. Create dataset containing marks from Semester 1 to 6
import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Semester": [
        "Semester 1", "Semester 2", "Semester 3",
        "Semester 4", "Semester 5", "Semester 6"
    ],

    "Subject1": [78, 82, 75, 88, 80, 85],
    "Subject2": [72, 79, 81, 84, 76, 89],
    "Subject3": [85, 74, 79, 90, 82, 91],
    "Subject4": [68, 80, 83, 86, 78, 87],
    "Subject5": [80, 77, 88, 82, 85, 90]
}
df = pd.DataFrame(data)
print("dataset:")
print(df)

# 2. How many semesters are present in your dataset?
number_of_semesters = df["Semester"].nunique()
print("\nQ2", number_of_semesters)

# 3. How many subjects have you studied in total?

number_of_subjects = len(df.columns) - 1
print("Q3", number_of_subjects)

# 4. Find your highest marks
highest_marks = df.iloc[:, 1:].max().max()

print("Q4", highest_marks)

# 5. Find your lowest marks

lowest_marks = df.iloc[:, 1:].min().min()

print("Q5", lowest_marks)

# 6. Which semester has the highest total marks?

df["Total Marks"] = df.iloc[:, 1:].sum(axis=1)
highest_total = df["Total Marks"].max()

highest_total_semester = df.loc[
    df["Total Marks"].idxmax(), "Semester"
]

print("6. Semester with highest total marks:",
      highest_total_semester)

print("   Highest total marks:", highest_total)

# 7. Which semester has the lowest total marks?

lowest_total = df["Total Marks"].min()

lowest_total_semester = df.loc[
    df["Total Marks"].idxmin(), "Semester"
]

print("Q7",lowest_total_semester)

print("   Lowest total marks:", lowest_total)

# 8. Display the first five records

print("\n8. First five records:")
print(df.head())

# 9. Find average marks for each semester

subject_columns = df.columns[1:-1]

df["Average Marks"] = df[subject_columns].mean(axis=1)

print("\n9. Average marks for each semester:")

print(df[["Semester", "Average Marks"]])

# 10. Create a line graph of semester-wise average marks

plt.figure(figsize=(8, 5))

plt.plot(
    df["Semester"],
    df["Average Marks"],
    marker="o"
)

plt.title("Semester-wise Average Marks")
plt.xlabel("Semester")
plt.ylabel("Average Marks")
plt.grid(True)

plt.show()

# 11. Create a bar graph of subject-wise average marks

subject_average = df[subject_columns].mean()

print("\n11. Subject-wise average marks:")
print(subject_average)

plt.figure(figsize=(8, 5))

plt.bar(
    subject_average.index,
    subject_average.values
)

plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.show()