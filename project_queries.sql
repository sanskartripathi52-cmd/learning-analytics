
-- Database
CREATE DATABASE learning_platform;
USE learning_platform;

-- Tables
CREATE TABLE Students (
    student_id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    country VARCHAR(50)
);

CREATE TABLE Courses (
    course_id INT PRIMARY KEY,
    course_name VARCHAR(100),
    category VARCHAR(50),
    instructor VARCHAR(50)
);

CREATE TABLE Enrollments (
    enrollment_id INT PRIMARY KEY,
    student_id INT,
    course_id INT,
    enrollment_date DATE,
    completion_status VARCHAR(20),
    FOREIGN KEY(student_id) REFERENCES Students(student_id),
    FOREIGN KEY(course_id) REFERENCES Courses(course_id)
);

-- Example Analytics Queries
SELECT COUNT(*) AS total_students FROM Students;
SELECT COUNT(*) AS total_courses FROM Courses;

SELECT c.course_name, COUNT(e.enrollment_id) AS enrollments
FROM Courses c
JOIN Enrollments e ON c.course_id = e.course_id
GROUP BY c.course_name
ORDER BY enrollments DESC;

SELECT completion_status, COUNT(*)
FROM Enrollments
GROUP BY completion_status;

SELECT country, COUNT(*) AS total_students
FROM Students
GROUP BY country;
