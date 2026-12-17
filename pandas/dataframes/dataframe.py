# A DataFrame is a two-dimensional data structure arranged in rows and columns.
import pandas as pd

data = {
    "Student": ["Apollo", "John", "Mary", "Peter"],
    "Course": ["CS", "IT", "CS", "SE"],
    "Marks": [85, 70, 90, 65]
}

df = pd.DataFrame(data)

print(df)