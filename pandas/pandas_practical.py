
import pandas as pd

# Student academic records
data = {
    "Student": [
        "Apollo", "John", "Mary", "Peter",
        "Sarah", "David", "Grace", "James"
    ],
    "Registration": [
        "CS001", "CS002", "CS003", "CS004",
        "CS005", "CS006", "CS007", "CS008"
    ],
    "Course": [
        "CS", "IT", "CS", "SE",
        "IT", "CS", "SE", "CS"
    ],
    "Marks": [85, 45, 90, 65, 55, 78, 92, 40]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display all records
print("STUDENT RECORDS")
print(df)

# Display DataFrame information
print("\nDATAFRAME INFORMATION")
print(df.info())

# Calculate average marks
print("\nAVERAGE MARKS")
print(df["Marks"].mean())

# Identify students who passed
print("\nPASSED STUDENTS")
print(df[df["Marks"] >= 50])

# Identify students who failed
print("\nFAILED STUDENTS")
print(df[df["Marks"] < 50])

# Find the highest mark
print("\nHIGHEST MARK")
print(df["Marks"].max())

# Sort students by marks
print("\nRANKING")
print(df.sort_values(by="Marks", ascending=False))
