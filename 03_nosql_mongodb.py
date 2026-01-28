"""
NoSQL with MongoDB/PyMongo
Demonstrates document-based NoSQL database operations
Note: Requires MongoDB to be running locally or use MongoDB Atlas
"""

from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError
from datetime import datetime
from bson.objectid import ObjectId


class MongoDBManager:
    """Manager class for MongoDB operations"""
    
    def __init__(self, uri='mongodb://localhost:27017/', db_name='university_db'):
        """
        Initialize MongoDB connection
        For MongoDB Atlas: mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
        """
        try:
            self.client = MongoClient(uri)
            self.db = self.client[db_name]
            self.students_collection = self.db['students']
            self.courses_collection = self.db['courses']
            
            # Verify connection
            self.client.admin.command('ping')
            print(f"✓ Connected to MongoDB: {db_name}")
        except Exception as e:
            print(f"✗ MongoDB connection failed: {e}")
            print("  Make sure MongoDB is running: mongod")
    
    def create_indexes(self):
        """Create indexes for better query performance"""
        self.students_collection.create_index("email", unique=True)
        self.courses_collection.create_index("code", unique=True)
        print("✓ Indexes created")
    
    def insert_student(self, name, email, major=None):
        """Insert a new student document"""
        student = {
            'name': name,
            'email': email,
            'major': major,
            'enrollment_date': datetime.now(),
            'grades': []
        }
        try:
            result = self.students_collection.insert_one(student)
            return result.inserted_id
        except DuplicateKeyError:
            print(f"✗ Error: Email {email} already exists")
            return None
    
    def insert_course(self, code, name, credits):
        """Insert a new course document"""
        course = {
            'code': code,
            'name': name,
            'credits': credits,
            'created_date': datetime.now()
        }
        try:
            result = self.courses_collection.insert_one(course)
            return result.inserted_id
        except DuplicateKeyError:
            print(f"✗ Error: Course code {code} already exists")
            return None
    
    def add_grade_to_student(self, student_id, course_code, score, semester):
        """Add a grade to a student's record"""
        grade = {
            'course_code': course_code,
            'score': score,
            'semester': semester,
            'date': datetime.now()
        }
        self.students_collection.update_one(
            {'_id': ObjectId(student_id)},
            {'$push': {'grades': grade}}
        )
    
    def get_all_students(self):
        """Retrieve all students"""
        return list(self.students_collection.find())
    
    def get_student_by_id(self, student_id):
        """Get a student by ID"""
        return self.students_collection.find_one({'_id': ObjectId(student_id)})
    
    def get_student_by_email(self, email):
        """Get a student by email"""
        return self.students_collection.find_one({'email': email})
    
    def get_students_by_major(self, major):
        """Get all students in a specific major"""
        return list(self.students_collection.find({'major': major}))
    
    def get_student_average_grade(self, student_id):
        """Calculate average grade for a student"""
        student = self.get_student_by_id(student_id)
        if student and student['grades']:
            total = sum(grade['score'] for grade in student['grades'])
            return total / len(student['grades'])
        return 0
    
    def get_top_students(self, min_average=85):
        """Get students with average grade above threshold"""
        students = self.get_all_students()
        top_students = []
        for student in students:
            avg = self.get_student_average_grade(student['_id'])
            if avg >= min_average:
                top_students.append((student, avg))
        return sorted(top_students, key=lambda x: x[1], reverse=True)
    
    def update_student_major(self, student_id, new_major):
        """Update student's major"""
        result = self.students_collection.update_one(
            {'_id': ObjectId(student_id)},
            {'$set': {'major': new_major}}
        )
        return result.modified_count > 0
    
    def delete_student(self, student_id):
        """Delete a student"""
        result = self.students_collection.delete_one({'_id': ObjectId(student_id)})
        return result.deleted_count > 0
    
    def get_all_courses(self):
        """Retrieve all courses"""
        return list(self.courses_collection.find())
    
    def get_grades_by_course(self, course_code):
        """Get all grades for a specific course"""
        students = self.get_all_students()
        grades = []
        for student in students:
            for grade in student.get('grades', []):
                if grade['course_code'] == course_code:
                    grades.append({
                        'student': student['name'],
                        'score': grade['score'],
                        'semester': grade['semester']
                    })
        return grades
    
    def close(self):
        """Close MongoDB connection"""
        self.client.close()
        print("✓ MongoDB connection closed")


def main():
    # Initialize MongoDB manager
    manager = MongoDBManager()
    manager.create_indexes()
    
    # Insert students
    print("\n--- Adding Students (NoSQL/MongoDB) ---")
    student1_id = manager.insert_student("Grace Hopper", "grace@university.edu", "Computer Science")
    student2_id = manager.insert_student("Isaac Newton", "isaac@university.edu", "Physics")
    student3_id = manager.insert_student("Marie Curie", "marie@university.edu", "Chemistry")
    print("✓ Students added")
    
    # Insert courses
    print("\n--- Adding Courses ---")
    manager.insert_course("CS101", "Intro to Computer Science", 3)
    manager.insert_course("PHYS201", "Physics II", 4)
    manager.insert_course("CHEM101", "Chemistry I", 3)
    print("✓ Courses added")
    
    # Add grades to students
    print("\n--- Adding Grades ---")
    if student1_id:
        manager.add_grade_to_student(student1_id, "CS101", 96, "Fall 2024")
        manager.add_grade_to_student(student1_id, "PHYS201", 88, "Fall 2024")
    
    if student2_id:
        manager.add_grade_to_student(student2_id, "PHYS201", 94, "Fall 2024")
        manager.add_grade_to_student(student2_id, "CHEM101", 91, "Fall 2024")
    
    if student3_id:
        manager.add_grade_to_student(student3_id, "CHEM101", 98, "Fall 2024")
        manager.add_grade_to_student(student3_id, "CS101", 85, "Fall 2024")
    
    print("✓ Grades added")
    
    # Display all students
    print("\n--- All Students ---")
    students = manager.get_all_students()
    for student in students:
        print(f"\nName: {student['name']}")
        print(f"Email: {student['email']}")
        print(f"Major: {student.get('major', 'N/A')}")
        print(f"Grades:")
        for grade in student.get('grades', []):
            print(f"  {grade['course_code']}: {grade['score']} ({grade['semester']})")
        avg = manager.get_student_average_grade(student['_id'])
        print(f"Average: {avg:.2f}")
    
    # Top students
    print("\n--- Top Performers (Average ≥ 85) ---")
    top_students = manager.get_top_students(85)
    for student, avg in top_students:
        print(f"{student['name']}: {avg:.2f}")
    
    # Get grades by course
    print("\n--- CS101 Grades ---")
    cs_grades = manager.get_grades_by_course("CS101")
    for grade in cs_grades:
        print(f"{grade['student']}: {grade['score']}")
    
    # Get students by major
    print("\n--- Computer Science Majors ---")
    cs_students = manager.get_students_by_major("Computer Science")
    for student in cs_students:
        print(f"- {student['name']}")
    
    # Close connection
    manager.close()


if __name__ == "__main__":
    main()
