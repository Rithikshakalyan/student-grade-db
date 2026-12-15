"""
Student Grade Management System
Manages student information, subjects, and grades using MySQL database
"""

import mysql.connector
from mysql.connector import Error
from datetime import datetime

class GradeManager:
    """Class to manage student grades"""
    
    def __init__(self, host='localhost', user='root', password='your password', database='student_grades_db'):
        """Initialize database connection"""
        try:
            self.connection = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
            )
            self.cursor = self.connection.cursor()
            print("✓ Connected to MySQL Database successfully!")
        except Error as err:
            print(f"Error: {err}")
            self.connection = None
    
    def add_student(self, name, email):
        """Add a new student to the database"""
        try:
            query = "INSERT INTO students (name, email) VALUES (%s, %s)"
            self.cursor.execute(query, (name, email))
            self.connection.commit()
            print(f"✓ Student '{name}' added successfully!")
        except Error as err:
            print(f"Error adding students: {err}")
    
    def add_grade(self, student_id, subject_id, marks):
        """Add a grade for a student in a subject"""
        try:
            if marks < 0 or marks > 100:
                print("Error: Marks must be between 0 and 100")
                return
            
            query = "INSERT INTO grades (student_id, subject_id, marks_obtained) VALUES (%s, %s, %s)"
            self.cursor.execute(query, (student_id, subject_id, marks))
            self.connection.commit()
            print(f"✓ Grade added successfully!")
        except Error as err:
            print(f"Error adding grade: {err}")
    
    def get_student_average(self, student_id):
        """Calculate average grade for a specific student"""
        try:
            query = """
            SELECT s.name, AVG(g.marks_obtained) as average_marks
            FROM students s
            LEFT JOIN grades g ON s.student_id = g.student_id
            WHERE s.student_id = %s
            GROUP BY s.student_id, s.name
            """
            self.cursor.execute(query, (student_id,))
            result = self.cursor.fetchone()
            
            if result:
                print(f"\n Student: {result[0]}")
                print(f"   Average Marks: {result[1]:.2f}")
            else:
                print("Student not found!")
        except Error as err:
            print(f"Error: {err}")
    
    def get_class_average(self):
        """Calculate class average (all students)"""
        try:
            query = """
            SELECT AVG(marks_obtained) as class_average
            FROM grades
            """
            self.cursor.execute(query)
            result = self.cursor.fetchone()
            
            if result[0]:
                print(f"\n Class Average: {result[0]:.2f}")
            else:
                print("No grades found!")
        except Error as err:
            print(f"Error: {err}")
    
    def get_top_performers(self, limit=3):
        """Get top performing students"""
        try:
            query = """
            SELECT s.name, AVG(g.marks_obtained) as average_marks, COUNT(g.grade_id) as subjects_taken
            FROM students s
            LEFT JOIN grades g ON s.student_id = g.student_id
            GROUP BY s.student_id, s.name
            ORDER BY average_marks DESC
            LIMIT %s
            """
            self.cursor.execute(query, (limit,))
            results = self.cursor.fetchall()
            
            if results:
                print(f"\n Top {limit} Performers:")
                for idx, (name, avg, count) in enumerate(results, 1):
                    print(f"   {idx}. {name} - Average: {avg:.2f} ({count} subjects)")
            else:
                print("No data available!")
        except Error as err:
            print(f"Error: {err}")
    
    def get_subject_average(self, subject_id):
        """Get average marks for a specific subject"""
        try:
            query = """
            SELECT sub.subject_name, AVG(g.marks_obtained) as average_marks, COUNT(g.grade_id) as students
            FROM subjects sub
            LEFT JOIN grades g ON sub.subject_id = g.subject_id
            WHERE sub.subject_id = %s
            GROUP BY sub.subject_id, sub.subject_name
            """
            self.cursor.execute(query, (subject_id,))
            result = self.cursor.fetchone()
            
            if result:
                print(f"\n Subject: {result[0]}")
                print(f"   Average Marks: {result[1]:.2f}")
                print(f"   Students: {result[2]}")
            else:
                print("Subject not found!")
        except Error as err:
            print(f"Error: {err}")
    
    def list_all_students(self):
        """Display all students"""
        try:
            query = "SELECT student_id, name, email FROM students"
            self.cursor.execute(query)
            results = self.cursor.fetchall()
            
            if results:
                print("\n All Students:")
                print("-" * 60)
                for student_id, name, email in results:
                    print(f"ID: {student_id} | Name: {name} | Email: {email}")
                print("-" * 60)
            else:
                print("No students found!")
        except Error as err:
            print(f"Error: {err}")
    
    def list_all_subjects(self):
        """Display all subjects"""
        try:
            query = "SELECT subject_id, subject_name, subject_code FROM subjects"
            self.cursor.execute(query)
            results = self.cursor.fetchall()
            
            if results:
                print("\n📚 All Subjects:")
                print("-" * 50)
                for subject_id, name, code in results:
                    print(f"ID: {subject_id} | Name: {name} | Code: {code}")
                print("-" * 50)
            else:
                print("No subjects found!")
        except Error as err:
            print(f"Error: {err}")
    
    def close_connection(self):
        """Close database connection"""
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("\n✓ Database connection closed!")


# Main Program
def main():
    """Main menu for Grade Management System"""
    
    # Initialize Grade Manager
    # IMPORTANT: Change 'your_password' to your MySQL root password
    manager = GradeManager(password='0424')
    
    if manager.connection is None:
        print("Failed to connect to database. Exiting...")
        return
    
    while True:
        print("\n" + "="*50)
        print("📚 STUDENT GRADE MANAGEMENT SYSTEM")
        print("="*50)
        print("1. View All Students")
        print("2. View All Subjects")
        print("3. Add New Student")
        print("4. Add Grade for Student")
        print("5. View Student Average")
        print("6. View Class Average")
        print("7. View Top Performers")
        print("8. View Subject Average")
        print("9. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-9): ").strip()
        
        if choice == '1':
            manager.list_all_students()
        
        elif choice == '2':
            manager.list_all_subjects()
        
        elif choice == '3':
            name = input("Enter student name: ").strip()
            email = input("Enter student email: ").strip()
            manager.add_student(name, email)
        
        elif choice == '4':
            manager.list_all_students()
            student_id = input("\nEnter Student ID: ").strip()
            manager.list_all_subjects()
            subject_id = input("\nEnter Subject ID: ").strip()
            marks = input("Enter marks (0-100): ").strip()
            
            try:
                manager.add_grade(int(student_id), int(subject_id), int(marks))
            except ValueError:
                print("Error: Please enter valid numbers!")
        
        elif choice == '5':
            manager.list_all_students()
            student_id = input("\nEnter Student ID: ").strip()
            try:
                manager.get_student_average(int(student_id))
            except ValueError:
                print("Error: Please enter a valid student ID!")
        
        elif choice == '6':
            manager.get_class_average()
        
        elif choice == '7':
            manager.get_top_performers()
        
        elif choice == '8':
            manager.list_all_subjects()
            subject_id = input("\nEnter Subject ID: ").strip()
            try:
                manager.get_subject_average(int(subject_id))
            except ValueError:
                print("Error: Please enter a valid subject ID!")
        
        elif choice == '9':
            print("\n Thank you for using Grade Management System!")
            manager.close_connection()
            break
        
        else:
            print("Invalid choice! Please enter a number between 1-9.")


if __name__ == "__main__":
    main()
