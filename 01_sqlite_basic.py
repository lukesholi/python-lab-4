"""
SQLite Basic Operations
Demonstrates raw SQL operations with SQLite3
"""

import sqlite3
from datetime import datetime


class SQLiteDatabase:
    def __init__(self, db_name='students.db'):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
    
    def connect(self):
        """Connect to the database"""
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
        print(f"✓ Connected to {self.db_name}")
    
    def create_tables(self):
        """Create students and grades tables"""
        # Students table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                enrollment_date TEXT NOT NULL
            )
        ''')
        
        # Grades table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS grades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                subject TEXT NOT NULL,
                score REAL NOT NULL,
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        ''')
        
        self.conn.commit()
        print("✓ Tables created")
    
    def insert_student(self, name, email):
        """Insert a new student"""
        today = datetime.now().strftime('%Y-%m-%d')
        self.cursor.execute(
            'INSERT INTO students (name, email, enrollment_date) VALUES (?, ?, ?)',
            (name, email, today)
        )
        self.conn.commit()
        return self.cursor.lastrowid
    
    def insert_grade(self, student_id, subject, score):
        """Insert a grade for a student"""
        self.cursor.execute(
            'INSERT INTO grades (student_id, subject, score) VALUES (?, ?, ?)',
            (student_id, subject, score)
        )
        self.conn.commit()
    
    def get_all_students(self):
        """Retrieve all students"""
        self.cursor.execute('SELECT * FROM students')
        return self.cursor.fetchall()
    
    def get_student_grades(self, student_id):
        """Get grades for a specific student"""
        self.cursor.execute(
            'SELECT subject, score FROM grades WHERE student_id = ?',
            (student_id,)
        )
        return self.cursor.fetchall()
    
    def get_average_grade(self, student_id):
        """Calculate average grade for a student"""
        self.cursor.execute(
            'SELECT AVG(score) FROM grades WHERE student_id = ?',
            (student_id,)
        )
        result = self.cursor.fetchone()
        return result[0] if result[0] else 0
    
    def update_student_email(self, student_id, new_email):
        """Update student email"""
        self.cursor.execute(
            'UPDATE students SET email = ? WHERE id = ?',
            (new_email, student_id)
        )
        self.conn.commit()
    
    def delete_student(self, student_id):
        """Delete a student and their grades"""
        self.cursor.execute('DELETE FROM grades WHERE student_id = ?', (student_id,))
        self.cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
        self.conn.commit()
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            print("✓ Database connection closed")


def main():
    # Initialize database
    db = SQLiteDatabase('sqlite_example.db')
    db.connect()
    db.create_tables()
    
    # Insert students
    print("\n--- Inserting Students ---")
    student1_id = db.insert_student("Alice Johnson", "alice@university.edu")
    student2_id = db.insert_student("Bob Smith", "bob@university.edu")
    student3_id = db.insert_student("Carol White", "carol@university.edu")
    print(f"✓ Inserted 3 students")
    
    # Insert grades
    print("\n--- Inserting Grades ---")
    db.insert_grade(student1_id, "Math", 95)
    db.insert_grade(student1_id, "Physics", 88)
    db.insert_grade(student1_id, "Chemistry", 92)
    
    db.insert_grade(student2_id, "Math", 78)
    db.insert_grade(student2_id, "Physics", 82)
    
    db.insert_grade(student3_id, "Math", 85)
    db.insert_grade(student3_id, "Physics", 90)
    db.insert_grade(student3_id, "Chemistry", 87)
    print("✓ Inserted grades")
    
    # Retrieve and display data
    print("\n--- All Students ---")
    students = db.get_all_students()
    for student in students:
        sid, name, email, date = student
        print(f"ID: {sid}, Name: {name}, Email: {email}, Enrolled: {date}")
    
    # Display grades and averages
    print("\n--- Student Grades ---")
    for student in students:
        sid, name, _, _ = student
        grades = db.get_student_grades(sid)
        avg = db.get_average_grade(sid)
        print(f"\n{name}:")
        for subject, score in grades:
            print(f"  {subject}: {score}")
        print(f"  Average: {avg:.2f}")
    
    # Update email
    print("\n--- Updating Student Email ---")
    db.update_student_email(student1_id, "alice.johnson@university.edu")
    print(f"✓ Updated Alice's email")
    
    # Close connection
    db.close()


if __name__ == "__main__":
    main()
