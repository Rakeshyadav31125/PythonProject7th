import matplotlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

x=np.array([[75,80,85],[80,75,95],[78,85,90]])

#total marks obtain bu each student
for i in x:
    total_marks = x.sum(axis=0)
print("Total marks obtained by each student:", total_marks)

#average marks by each student
for i in x:
    average_marks = np.round(x.mean(axis=0), 2)
print("Average marks obtained by each student:", average_marks)

#parcentage of each student
for i in x:
    percentage = np.round((x.sum(axis=0)/300)*100, 2)
print("Percentage of each student:", percentage)

x=np.array([3,4,5])
y=np.array([2,7,8])

plt.plot(x,y)
plt.show()

#plot a line graph showing performance of students in each subject
graph = pd.DataFrame({
    'Subject': ['Math', 'Science', 'English'],
    'Student 1': [75, 80, 85],
    'Student 2': [80, 75, 95],
    'Student 3': [78, 85, 90]
})
plt.bar(
    graph['Subject'],
    graph['Student 1'],
    label='Student 1'
)
plt.xlabel('Subject')
plt.ylabel('Marks')
plt.title('Performance of Student 1')
plt.legend()
plt.show()

#plot a bar graph showing the performance of students in each student
x_pos = np.arange(len(graph['Subject']))
width = 0.25

plt.bar(x_pos - width, graph['Student 1'], width, label='Student 1')
plt.bar(x_pos, graph['Student 2'], width, label='Student 2')
plt.bar(x_pos + width, graph['Student 3'], width, label='Student 3')

plt.xlabel('Subject')
plt.ylabel('Marks')
plt.title('Performance of Students in Each Subject')
plt.xticks(x_pos, graph['Subject'])
plt.legend()
plt.show()


#subjective performance of each subject line graph
plt.plot(graph['Subject'], graph['Student 1'], marker='o', label='Student 1')
plt.plot(graph['Subject'], graph['Student 2'], marker='o', label='Student 2')
plt.plot(graph['Subject'], graph['Student 3'], marker='o', label='Student 3')

plt.xlabel('Subject')
plt.ylabel('Marks')
plt.title('Subject-wise Performance of Students')
plt.legend()
plt.show()

#subjective performance of each subject bar.
graph.plot(
    x='Subject',
    y=['Student 1', 'Student 2', 'Student 3'],
    kind='bar'
)

plt.xlabel('Subject')
plt.ylabel('Marks')
plt.title('Subject-wise Performance of Students')
plt.legend()
plt.show()

