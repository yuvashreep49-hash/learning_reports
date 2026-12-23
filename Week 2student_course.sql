CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    age INT CHECK (age >= 17),
    department VARCHAR(50) NOT NULL
);

CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(100) UNIQUE NOT NULL,
    duration INT CHECK (duration > 0)
);

CREATE TABLE enrollments (
    enrollment_id SERIAL PRIMARY KEY,
    student_id INT REFERENCES students(student_id),
    course_id INT REFERENCES courses(course_id),
    marks NUMERIC(5,2) CHECK (marks BETWEEN 0 AND 100),
    UNIQUE (student_id, course_id)
);

INSERT INTO students
(student_name, email, age, department)
VALUES
('Arun', 'arun@gmail.com', 21, 'AI & DS'),
('Priya', 'priya@gmail.com', 20, 'CSE'),
('Ravi', 'ravi@gmail.com', 22, 'IT'),
('Divya', 'divya@gmail.com', 21, 'AI & DS');

INSERT INTO courses (course_name, duration)
VALUES
('Python Programming', 3),
('Database Management', 4),
('Machine Learning', 5);

INSERT INTO enrollments (student_id, course_id, marks)
VALUES
(1, 1, 90),
(1, 2, 85),
(2, 1, 95),
(2, 3, 88),
(3, 2, 75),
(4, 3, 92);

SELECT * FROM students;

SELECT *
FROM students
WHERE department = 'AI & DS';

SELECT *
FROM students
ORDER BY age DESC;

UPDATE students
SET department = 'Data Science'
WHERE student_id = 1;

DELETE FROM enrollments
WHERE enrollment_id = 6;

SELECT s.student_name, c.course_name, e.marks
FROM students s
INNER JOIN enrollments e
ON s.student_id = e.student_id
INNER JOIN courses c
ON e.course_id = c.course_id;

SELECT s.student_name, c.course_name
FROM students s
LEFT JOIN enrollments e
ON s.student_id = e.student_id
LEFT JOIN courses c
ON e.course_id = c.course_id;

SELECT c.course_name, AVG(e.marks) AS average_marks
FROM courses c
JOIN enrollments e
ON c.course_id = e.course_id
GROUP BY c.course_name;

SELECT department, COUNT(*) AS total_students
FROM students
GROUP BY department;

SELECT
    MAX(marks) AS highest_marks,
    MIN(marks) AS lowest_marks,
    AVG(marks) AS average_marks
FROM enrollments;

SELECT * FROM students;
SELECT * FROM courses;
SELECT * FROM enrollments;
