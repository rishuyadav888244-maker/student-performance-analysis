
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Create data for 100 students
# -------------------------------
np.random.seed(1)

student_id = list(range(1, 101))
student_name = [f"Student_{i}" for i in student_id]
marks = np.random.randint(30, 101, 100)

# Create DataFrame
df = pd.DataFrame({
    "Student_ID": student_id,
    "Student_Name": student_name,
    "Marks": marks
})

# -------------------------------
# Arrange (sort) marks
# -------------------------------
df = df.sort_values(by="Marks")

# -------------------------------
# Grade and Pass/Fail
# -------------------------------
def grade(m):
    if m >= 75:
        return "A"
    elif m >= 60:
        return "B"
    elif m >= 45:
        return "C"
    else:
        return "F"

df["Grade"] = df["Marks"].apply(grade)
df["Result"] = df["Marks"].apply(lambda x: "Pass" if x >= 45 else "Fail")

print(df.head())

# -------------------------------
# Bar Chart
# -------------------------------
plt.figure()
plt.bar(df["Student_ID"], df["Marks"])
plt.xlabel("Student ID")
plt.ylabel("Marks")
plt.title("Bar Chart of Student Marks")
plt.show()

# -------------------------------
# Horizontal Bar Chart
# -------------------------------
plt.figure()
plt.barh(df["Student_ID"], df["Marks"])
plt.xlabel("Marks")
plt.ylabel("Student ID")
plt.title("Horizontal Bar Chart of Student Marks")
plt.show()

# -------------------------------
# Scatter Plot
# -------------------------------
plt.figure()
plt.scatter(df["Student_ID"], df["Marks"])
plt.xlabel("Student ID")
plt.ylabel("Marks")
plt.title("Scatter Plot of Student Marks")
plt.show()

# -------------------------------
# Line Chart
# -------------------------------
plt.figure()
plt.plot(df["Student_ID"], df["Marks"])
plt.xlabel("Student ID")
plt.ylabel("Marks")
plt.title("Line Chart of Student Marks")
plt.show()

# -------------------------------
# Histogram (Stograph)
# -------------------------------
plt.figure()
plt.hist(df["Marks"])
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.title("Histogram of Student Marks")
plt.show()