import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/students.csv")

# Display all records
print("\nALL STUDENTS RECORDS:")
print(df.to_string())

# Display total records
print("\nTotal records:", len(df))


# Display dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicates
print("\nDuplicate Records:")
print(df.duplicated().sum())