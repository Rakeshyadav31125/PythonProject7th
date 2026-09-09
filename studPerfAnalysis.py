import numpy as np
import pandas as pd

marks=np.array([
    [85,80,90], 
    [70,75,65],
    [92,88,95],
    [60,72,68],
    [78,82,80]
])

#1.How will you calculate the total marks obtained by each student?
total_marks = np.sum(marks,axis=1) 
print("Total marks obtained by each student:", total_marks)

# 2. How will you calculate the average marks of each student? 
average_marks = np.mean(marks,axis=1)
average_marks = np.round(average_marks, 2)
print("Average marks of each student:", average_marks)

# 3. How will you calculate the average marks in each subject? 
average_marks_sub=np.mean(marks,axis=0)
print("Average marks in each subject:", average_marks_sub)

# 4. How will you find the highest score in each subject? 
highest_score_sub = np.max(marks, axis=0)
print("Highest score in each subject:", highest_score_sub)

# 5. How will you find the lowest score in each subject?
lowest_score_sub = np.min(marks, axis=0)
print("Lowest score in each subject:", lowest_score_sub)

# 6. How will you find students whose average marks are above 80?
high_performers = np.where(average_marks > 80)
print("Students with average marks above 80:", high_performers[0])
# 7. How will you use np.where() to assign Pass or Fail status? 
status = np.where(average_marks >= 50, 'Pass', 'Fail')
print("Pass/Fail status of each student:",status)

# 8. How will you find the index of the highest-performing student?
highest_performer_index = np.argmax(average_marks)
print("Index of the highest-performing student:", highest_performer_index)

# 9. How will you calculate the standard deviation for each subject? 
std_dev_sub = np.std(marks, axis=0)
std_dev_sub2 = np.round(std_dev_sub,2)
print("Standard deviation for each subject:", std_dev_sub2)

# 10. How will you convert the final results into a Pandas DataFrame?
df = pd.DataFrame({
    "Python": marks[:, 0],
    "SQL": marks[:, 1],
    "Machine Learning": marks[:, 2],
    "Total": total_marks,
    "Average": average_marks,
    "Status": status
})

print("\nFinal DataFrame:")
print(df)


# import numpy as np
# import pandas as pd

# # Dataset
# salary = np.array([
#     [25000, 2, 80],
#     [45000, 5, 90],
#     [30000, 3, 75],
#     [60000, 8, 95],
#     [35000, 4, 85]
# ])

# # Columns
# # Salary | Experience | Performance Score

# # 1. Average salary
# average_salary = np.mean(salary[:, 0])
# print("1. Average Salary:", average_salary)


# # 2. Highest salary
# highest_salary = np.max(salary[:, 0])
# print("2. Highest Salary:", highest_salary)


# # 3. Lowest salary
# lowest_salary = np.min(salary[:, 0])
# print("3. Lowest Salary:", lowest_salary)


# # 4. Average experience
# average_experience = np.mean(salary[:, 1])
# print("4. Average Experience:", average_experience)


# # 5. Employees whose salary is greater than ₹40,000
# salary_greater_40000 = salary[salary[:, 0] > 40000]
# print("5. Salary greater than ₹40,000:")
# print(salary_greater_40000)


# # 6. Employees whose performance score is greater than 80
# performance_greater_80 = salary[salary[:, 2] > 80]
# print("6. Performance Score greater than 80:")
# print(performance_greater_80)


# # 7. Employee with highest performance score
# highest_performance = np.max(salary[:, 2])
# employee_highest_performance = salary[salary[:, 2] == highest_performance]

# print("7. Highest Performance Score:", highest_performance)
# print("Employee with highest performance:")
# print(employee_highest_performance)


# # 8. Standard deviation of salaries
# salary_std = np.std(salary[:, 0])
# print("8. Salary Standard Deviation:", salary_std)


# # 9. Classify employees as High Salary or Low Salary
# # Salary > ₹40,000 = High Salary
# # Otherwise = Low Salary
# salary_classification = np.where(
#     salary[:, 0] > 40000,
#     "High Salary",
#     "Low Salary"
# )

# print("9. Salary Classification:")
# print(salary_classification)


# # 10. Convert results into Pandas DataFrame
# df = pd.DataFrame(
#     salary,
#     columns=["Salary", "Experience", "Performance Score"]
# )

# # Add salary classification column
# df["Salary Category"] = salary_classification

# print("10. Pandas DataFrame:")
# print(df)