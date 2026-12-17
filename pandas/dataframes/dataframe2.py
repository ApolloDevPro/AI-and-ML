import pandas as pd

# Create a DataFrame from a dictionary of lists
df = pd.DataFrame({
    "student": ["Amina", "Brian", "Chloe", "David"],
    "math": [85, 92, 78, 64],
    "science": [90, 88, 82, 70]
})

# Core attributes
print("DataFrame shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nRow index:")
print(df.index)

print("\nData types:")
print(df.dtypes)

# Extracting a column returns a Series
math_col = df["math"]

print("\nMath column:")
print(math_col)

print("\nType of math_col:")
print(type(math_col))

# Add a new column containing average marks
df["average"] = (df["math"] + df["science"]) / 2

print("\nUpdated DataFrame:")
print(df)