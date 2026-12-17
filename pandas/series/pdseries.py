
import pandas as pd

# Create a Series with custom index labels
marks = pd.Series(
    [85, 92, 78, 64],
    index=["Amina", "Brian", "Chloe", "David"],
    name="Math"
)

# Core attributes
print("Values:")
print(marks.values)

print("\nIndex:")
print(marks.index)

print("\nData type:")
print(marks.dtype)

# Access by label or position
print("\nBrian's marks:")
print(marks["Brian"])

print("\nFirst student's marks:")
print(marks.iloc[0])

# Vectorized mathematics
bonus_marks = marks + 5

print("\nMarks after adding 5 bonus marks:")
print(bonus_marks)
