import numpy as np

# 1. Create NumPy Arrays
# Import NumPy using the alias np.

# Create the following arrays:

# A NumPy array containing:
# [10, 20, 30, 40, 50]
# A 2 × 3 array containing any six numbers.
# Display both arrays.

arr = np.array([10, 20, 30, 40, 50])
arr2 = np.array([[1,2,11],[4,5,21]])
print(arr)
print(arr2)


# 2. Create Arrays Using Built-in Functions
# Using NumPy functions, create and display:

# A 3 × 3 array of zeros.
zero = np.zeros((3,3))
print(zero)

# A 2 × 4 array of ones.
ones = np.ones((2,4))
print(ones)

# Numbers from 0 to 20 with a step of 5 using arange().
arrange = np.arange(0,20,5)
print(arrange)
# Five evenly spaced numbers between 1 and 10 using linspace().
linspace = np.linspace(1,10,5)
print(linspace)

# A 4 × 4 identity matrix using eye().
eye = np.eye(4)
print(eye)

# 3. Array Attributes
# Using the 2 × 3 array created earlier, display:
# Shape
print(arr2.shape)
# Number of dimensions
print(arr2.ndim)
# Total number of elements
print(arr2.size)
# Reshape the array into a 3 × 2 array and display it.
print(arr2.reshape(3,2))
# Then:

# Convert it into a 1D array using flatten().
flat = arr2.flatten()
print(flat)
# Convert it into a 1D array using ravel().
ravel = arr2.ravel()
print(ravel)
# Display all results.

# 4. Indexing and Slicing
# Using the same 2 × 3 array:

# Display:

# The first element.
print(arr2[0,0])
# The last element.
print(arr2[1,2])
# The second row.
print(arr2[1])
# The first column.
print(arr2[:,0])
# The first two columns using slicing.
print(arr2[0:2, 1:3])
# All elements greater than 20 using Boolean Indexing.
print(arr2[arr2 > 20])



# 5. Vectorization and Broadcasting
# Create the following array:

vect = np.array([5, 10, 15])

# Display:

# Array + 5
print(vect + 5)
# Array × 3
print(vect * 3)
# Array squared
print(vect ** 2)
# Create another array:

another_array = np.array([2, 4, 6])
# Display:

# Addition of both arrays.
print(vect + another_array)
# Multiplication of both arrays.
print(vect * another_array)
# Create a 2 × 3 array and demonstrate scalar broadcasting by adding 100 to every element.
scalar = np.array([[2,3,5],[4,5,6]])
print(scalar + 100)

# 6. Mathematical Operations
# Using the following array:

math = np.array([[10,20,30],[40,50,60]])
# Display:

# Total sum
print(math.sum())
# Mean
print(math.mean())
# Maximum value
print(math.max())
# Minimum value
print(math.min())
# Column-wise sum
print(math.sum(axis=0))
# Row-wise sum
print(math.sum(axis=1))
# Column-wise mean
print(math.mean(axis=1))
# Row-wise mean
print(math.mean(axis=1))
# 7. Random Number Generation
# Generate and display:

# Three random decimal numbers using np.random.rand().
print(np.random.rand(3))
# A 3 × 3 matrix of random integers between 1 and 20.
print(np.random.randint(1,20,(3,3)))
# Set the random seed to 42.
np.random.seed(0)
# Generate five random integers between 1 and 10.
print(np.random.randint(1,10,3))
# Run the program again and observe that the same numbers are generated.