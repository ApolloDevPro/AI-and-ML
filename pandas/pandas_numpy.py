
import numpy as np
import pandas as pd



# 1. GENERATE STUDENT DATA USING NUMPY
np.random.seed(42)

students = [
    "Apollo", "John", "Mary", "Peter",
    "Sarah", "David", "Grace", "James"
]

# Generate random marks between 40 and 100
# Each subject has 8 marks for 8 students

math = np.random.randint(40, 101, size=8)
science = np.random.randint(40, 101, size=8)
programming = np.random.randint(40, 101, size=8)



# 2. COMBINE MARKS INTO A 2D NUMPY ARRAY

marks = np.array([math, science, programming]).T

print("\n NUMPY MARKS ARRAY ")
print(marks)

print("\nArray shape:", marks.shape)
print("Number of students:", marks.shape[0])
print("Number of subjects:", marks.shape[1])



# 3. CONVERT NUMPY ARRAY INTO PANDAS DATAFRAM

df = pd.DataFrame(
    marks,
    columns=["Math", "Science", "Programming"]
)

# Insert student names as the first column
df.insert(0, "Student", students)

print("\n STUDENT MARKS ")
print(df)



# 4. CALCULATE STUDENT PERFORMANCE USING NUMPY FUNCTIONS
# Calculate total marks for each student
df["Total"] = np.sum(marks, axis=1)

# Calculate average marks for each student
df["Average"] = np.mean(marks, axis=1)

print("\n TOTAL AND AVERAGE MARKS ")
print(df)



# 5. CLASSIFY STUDENTS USING NP.WHERE()

df["Grade"] = np.where(
    df["Average"] >= 80, "Excellent",
    np.where(
        df["Average"] >= 70, "Good",
        np.where(
            df["Average"] >= 50, "Pass",
            "Fail"
        )
    )
)

print("\n STUDENT GRADES ")
print(df[["Student", "Average", "Grade"]])


# 6. FILTER STUDENTS USING PANDAS
# Students scoring at least 70
high_performers = df[df["Average"] >= 70]

print("\n HIGH PERFORMERS ")
print(high_performers)

# Students who failed
failed_students = df[df["Grade"] == "Fail"]

print("\n STUDENTS WHO FAILED ")
print(failed_students)



# 7. STATISTICAL ANALYSIS

print("\n STATISTICAL ANALYSIS ")

print("Highest average:", df["Average"].max())
print("Lowest average:", df["Average"].min())
print("Class average:", df["Average"].mean())
print("Median average:", df["Average"].median())

print("\n SUBJECT STATISTICS ")

print(
    df[["Math", "Science", "Programming"]].describe()
)


# 8. SUBJECT PERFORMANCE ANALYSIS

print("\n SUBJECT AVERAGES ")

subject_averages = df[
    ["Math", "Science", "Programming"]
].mean()

print(subject_averages)

# Identify the best-performing subject
best_subject = subject_averages.idxmax()

print("\nBest-performing subject:", best_subject)



# 9. RANK STUDENTS
df = df.sort_values(
    by="Average",
    ascending=False
).copy()

# Assign positions based on ranking
df["Rank"] = np.arange(1, len(df) + 1)

print("\n STUDENT RANKINGS ")
print(
    df[
        ["Rank", "Student", "Total", "Average", "Grade"]
    ].to_string(index=False)
)


# 10. ADD CLASS PERFORMANCE SUMMARY
print("\n CLASS PERFORMANCE SUMMARY ")

print("Total students:", len(df))
print("Excellent:", (df["Grade"] == "Excellent").sum())
print("Good:", (df["Grade"] == "Good").sum())
print("Pass:", (df["Grade"] == "Pass").sum())
print("Fail:", (df["Grade"] == "Fail").sum())



# 11. SAVE RESULTS TO CSV
df.to_csv("student_performance.csv", index=False)

print("\nResults saved successfully!")
print("File: student_performance.csv")



# 12. FINAL DATAFRAME
print("\n FINAL STUDENT PERFORMANCE REPORT ")
print(df.to_string(index=False))
