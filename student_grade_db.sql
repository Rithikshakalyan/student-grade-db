
-- DROP existing database if it exists (fresh start)
DROP DATABASE IF EXISTS student_grades_db;

-- Create new database
CREATE DATABASE student_grades_db;

-- Select the database
USE student_grades_db;

CREATE TABLE students(
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    enrollment_date DATE DEFAULT (current_date())
);

-- =========================================================
-- CREATE SUBJECTS TABLE
-- =========================================================
CREATE TABLE subjects (
    subject_id INT AUTO_INCREMENT PRIMARY KEY,
    subject_name VARCHAR(100) NOT NULL,
    subject_code VARCHAR(10) UNIQUE NOT NULL
);

-- =========================================================
-- CREATE GRADES TABLE
-- =========================================================
CREATE TABLE grades (
    grade_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    subject_id INT NOT NULL,
    marks_obtained INT NOT NULL,
    exam_data DATE, 
    
    FOREIGN KEY (student_id) 
    REFERENCES students(student_id) 
    ON DELETE CASCADE,
    FOREIGN KEY (subject_id) 
    REFERENCES subjects(subject_id) 
    ON DELETE CASCADE
);

-- =========================================================
-- INSERT SAMPLE DATA - STUDENTS
-- =========================================================
INSERT INTO students (name, email) VALUES
('Aarav Sharma', 'aarav@school.com'),
('Priya Verma', 'priya@school.com'),
('Rohan Singh', 'rohan@school.com'),
('Ananya Gupta', 'ananya@school.com'),
('Vikram Patel', 'vikram@school.com');

-- =========================================================
-- INSERT SAMPLE DATA - SUBJECTS
-- =========================================================
INSERT INTO subjects (subject_name, subject_code) VALUES
('Mathematics', 'MATH'),
('English', 'ENG'),
('Science', 'SCI'),
('Computer Science', 'CS'),
('Social Studies', 'SS');

-- =========================================================
-- INSERT SAMPLE DATA - GRADES
-- =========================================================
INSERT INTO grades (student_id, subject_id, marks_obtained) VALUES
(1, 1, 85),
(1, 2, 78),
(1, 3, 92),
(2, 1, 90),
(2, 2, 88),
(2, 4, 95),
(3, 1, 75),
(3, 3, 80),
(3, 4, 70),
(4, 2, 92),
(4, 4, 88),
(5, 1, 82),
(5, 3, 85);

-- =========================================================
-- VERIFY DATA INSERTION
-- =========================================================
SELECT COUNT(*) as Total_Students FROM students;
SELECT COUNT(*) as Total_Subjects FROM subjects;
SELECT COUNT(*) as Total_Grades FROM grades;

-- =========================================================
-- END OF SCRIPT - SUCCESS!
-- =========================================================