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