
import pandas as pd
import matplotlib.pyplot as plt

students = pd.read_csv("students.csv")
courses = pd.read_csv("courses.csv")
enrollments = pd.read_csv("enrollments.csv")

print("Total Students:", len(students))
print("Total Courses:", len(courses))
print("Total Enrollments:", len(enrollments))

# Completion status analysis
status_counts = enrollments['completion_status'].value_counts()
print(status_counts)

status_counts.plot(kind='bar')
plt.title("Course Completion Status")
plt.xlabel("Status")
plt.ylabel("Number of Students")
plt.show()
