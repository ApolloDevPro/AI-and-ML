# NumPy (Numerical Python) is a Python library used for numerical and mathematical operations.
# It makes it easier and faster to work with large amounts of numerical data.

import numpy as np
print("Numpy version", np.__version__)
print("Numpy successfully imported !")

# marks in ID array
math_marks = np.array([75,80,90,55])
print(math_marks)

# create a 2D array for marks in different subjects
marks = np.array([
    [75,80,90],
    [80,85,90],
    [65,70,60],
    [90,95,85],
    [55,60,65]
])
print(marks)

#create a 3D array for marks in different subjects for different students
semester_marks =np.array([
    [
        [75,80,70],
        [80,85,90],
        [65,70,60],
    ],
    [
        [78,82,75],
        [85,88,92],
        [70,75,68]
    ]
])

print(semester_marks)
print("Dimesions:", semester_marks.ndim)
print("Shape:", semester_marks.shape)
print("Size:", semester_marks.size)
print("Data type:", semester_marks.dtype)
print("Item size:", semester_marks.itemsize)
print("Total bytes:", semester_marks.nbytes)
print("Number of elements in each dimension:", semester_marks.shape)
print("Total number of elements in the array:", semester_marks.size)