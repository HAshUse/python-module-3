import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


data = {
    'Name':['Akshay','Priya','Rahul'	,'Sneha','Aman'],
    'Marks':[85,92,78,88,70],
    'Class':[10,10,9,10,9]
}


df = pd.DataFrame(data)
# print(df)

# 2. Create a Bar Chart
# Using Matplotlib:

# Student names on the X-axis
# Marks on the Y-axis
Name = df['Name']
Class = df['Class']
Marks = df['Marks']


# plt.bar(Name, Marks, color=['blue','red','yellow','green','black'])
# # Customize the graph by adding:

# # Title
# plt.title("Student marks per class")
# # X-axis label
# plt.xlabel('Student Names')

# # Y-axis label
# plt.ylabel('Student Marks')

# # Different colors for each bar

# plt.show()


# 3. Create a Line Graph
# Display the marks of students using a line graph.
#  Customize the graph by adding:
# Markers
# Green line color
# Dashed line style
# Grid
# Title
plt.plot(Marks, marker='o',color='green',linestyle='--')
plt.title("Student Marks")
plt.grid()
plt.show()




# 4. Create a Pie Chart
# Display the number of students in each class.

# Requirements:

# Use labels
# Use different colors
# Add a suitable title
# 5. Create a Scatter Plot
# Use:

# X-axis → Study Hours
# [2, 4, 5, 3, 6]
# Y-axis → Student Marks
# Display the relationship between study hours and marks.

# Customize by adding:

# Title
# Axis labels
# Blue color
# Marker size of 100
# 6. Create a Histogram
# Create a histogram using the student marks.

# Requirements:

# Use 5 bins
# Sky blue bars
# Black borders
# Title
# Axis labels
# 7. Data Visualization Using Pandas
# Using the DataFrame:

# a) Create a Bar Chart
# Display the Marks column using:

# df["Marks"].plot(kind="bar")
# b) Create Average Marks by Class
# Use:

# groupby()

# mean()

# plot(kind="bar")
# Display the average marks for each class.

# c) Create a Pie Chart
# Use:

# value_counts()

# plot(kind="pie")
# Display the number of students in each class.