# enter marks manually
import numpy as np
marks = np.array([45,78,90,56,67,89,92,73,88,95])

print("Student marks:" , marks)

# allow users to enter marks manually
marks =[]

for i in range(10):
    mark =float(input(f"Enter mark for student {i+1}: "))
    marks.append(mark)
    
    #convert list to numpy array
marks = np.array(marks)

print("\nStudent marks:", marks)
print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))
