from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)
# Load data
students = pd.read_csv("students.csv")
courses = pd.read_csv("courses.csv")
enrollments = pd.read_csv("enrollments.csv")

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/search', methods=['POST'])
def search():
    query = request.form['query'].lower()

    course = courses[courses['course_name'].str.lower().str.contains(query)]
    student = students[students['name'].str.lower().str.contains(query)]

    result = {}

    # Course logic
    if not course.empty:
        course_id = course.iloc[0]['course_id']
        course_name = course.iloc[0]['course_name']

        course_enrollments = enrollments[enrollments['course_id'] == course_id]

        result = {
            "type": "course",
            "course_name": course_name,
            "total_enrollments": len(course_enrollments),
            "completion": course_enrollments['completion_status'].value_counts().to_dict()
        }

    # Student logic
    elif not student.empty:
        student_id = student.iloc[0]['student_id']
        student_name = student.iloc[0]['name']

        student_courses = enrollments[enrollments['student_id'] == student_id]
        merged = student_courses.merge(courses, on='course_id')

        result = {
            "type": "student",
            "student_name": student_name,
            "courses": merged[['course_name', 'completion_status']].to_dict(orient='records')
        }

    else:
        result = {"type": "none"}

    # 🔥 Dynamic chart logic
    chart_data = enrollments

    if result["type"] == "course":
        chart_data = enrollments[enrollments['course_id'] == course.iloc[0]['course_id']]

    elif result["type"] == "student":
        chart_data = enrollments[enrollments['student_id'] == student.iloc[0]['student_id']]

    chart_labels = [str(x) for x in chart_data['completion_status'].value_counts().keys()]
    chart_values = [int(x) for x in chart_data['completion_status'].value_counts().values]

    return render_template("result.html",
                           result=result,
                           total_students=len(students),
                           total_courses=len(courses),
                           total_enrollments=len(enrollments),
                           chart_labels=chart_labels,
                           chart_values=chart_values)

if __name__ == '__main__':
    app.run(debug=True)