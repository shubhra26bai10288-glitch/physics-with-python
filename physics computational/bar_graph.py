import matplotlib.pyplot as plt

# Data
subjects = ['Physics', 'Maths', 'Chemistry', 'Computer', 'English']
marks = [85, 90, 78, 92, 88]

# Bar Graph
plt.bar(subjects, marks, color=['blue', 'green', 'red', 'purple', 'orange'])
plt.xlabel('Subjects')
plt.ylabel('Marks')
plt.title('Marks in Different Subjects')
plt.show()
