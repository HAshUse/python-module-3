# import matplotlib.pyplot as plt


# marks = [56,65,67,68,76,46,34,56,46,45,64,56,45]

# plt.hist(marks, bins=5, color='red', edgecolor='black')
# plt.title('Distribution of student marks')
# plt.xlabel('Marks')
# plt.ylabel('Frequency')

# plt.show()



# import matplotlib.pyplot as plt
# names = ["Amit", "Sara", "John"]
# marks = [85,90,78]

# plt.bar(
#     names,
#     marks,
#     color=["blue","green","orange"]
# )
# plt.title("Student Marks Comparison")
# plt.xlabel("Students")
# plt.ylabel("Marks")
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# categories = ["Grains", "Fruit", "Vegetables", "Protein", "Dairy", "Sweets"]
# values = [4, 3, 2, 5, 3, 1]

# categories = np.array(categories)
# values = np.array(values)

# plt.barh(categories, values, color="skyblue")

# plt.title("Daily Consumption")
# plt.xlabel("Quantity")
# plt.ylabel("Food")

# plt.show()


# import matplotlib.pyplot as plt

# tests = ["Test 1", "Test 2", "Test 3", "Test 4", 'Test 5', 'Test 6']
# marks = [70,50,75,80,60,85]

# plt.plot(tests, marks, marker='o', color='red', linestyle='--')
# plt.grid()
# plt.title("Student Marks Improvement")
# plt.xlabel("Tests")
# plt.ylabel("Marks")

# plt.show()



# import matplotlib.pyplot as plt
# labels = ["Class 9","Class 10"]
# sizes = [3,3]
# plt.pie(sizes,labels=labels)

# plt.title("Student Distribution by Class")
# plt.show()


import matplotlib.pyplot as plt

study_hours = [1,2,3,4,5]
marks = [50,55,65,70,80]

plt.scatter(study_hours, marks, s=100)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()