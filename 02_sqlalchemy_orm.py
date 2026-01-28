"""
SQLAlchemy ORM Examples
Demonstrates Object-Relational Mapping with SQLAlchemy
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

# Create base class for declarative models
Base = declarative_base()


class Student(Base):
    """Student model"""
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    enrollment_date = Column(DateTime, default=datetime.now)
    
    # Relationship
    grades = relationship("Grade", back_populates="student", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}', email='{self.email}')>"
    
    def get_average_grade(self):
        """Calculate average grade"""
        if not self.grades:
            return 0
        total = sum(grade.score for grade in self.grades)
        return total / len(self.grades)


class Grade(Base):
    """Grade model"""
    __tablename__ = 'grades'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    subject = Column(String(50), nullable=False)
    score = Column(Float, nullable=False)
    
    # Relationship
    student = relationship("Student", back_populates="grades")
    
    def __repr__(self):
        return f"<Grade(subject='{self.subject}', score={self.score})>"


class StudentManager:
    """Manager class for database operations"""
    
    def __init__(self, database_url='sqlite:///sqlalchemy_example.db'):
        self.engine = create_engine(database_url, echo=False)
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
    
    def add_student(self, name, email):
        """Add a new student"""
        student = Student(name=name, email=email)
        self.session.add(student)
        self.session.commit()
        return student
    
    def add_grade(self, student_id, subject, score):
        """Add a grade for a student"""
        student = self.session.query(Student).filter_by(id=student_id).first()
        if student:
            grade = Grade(student_id=student_id, subject=subject, score=score)
            self.session.add(grade)
            self.session.commit()
            return grade
        return None
    
    def get_all_students(self):
        """Get all students"""
        return self.session.query(Student).all()
    
    def get_student_by_id(self, student_id):
        """Get a student by ID"""
        return self.session.query(Student).filter_by(id=student_id).first()
    
    def get_student_by_email(self, email):
        """Get a student by email"""
        return self.session.query(Student).filter_by(email=email).first()
    
    def get_students_by_name(self, name):
        """Get students by name (partial match)"""
        return self.session.query(Student).filter(Student.name.contains(name)).all()
    
    def get_top_performers(self, min_average=85):
        """Get students with average grade above threshold"""
        students = self.get_all_students()
        return [s for s in students if s.get_average_grade() >= min_average]
    
    def update_student_email(self, student_id, new_email):
        """Update student email"""
        student = self.get_student_by_id(student_id)
        if student:
            student.email = new_email
            self.session.commit()
            return True
        return False
    
    def delete_student(self, student_id):
        """Delete a student"""
        student = self.get_student_by_id(student_id)
        if student:
            self.session.delete(student)
            self.session.commit()
            return True
        return False
    
    def get_grades_by_subject(self, subject):
        """Get all grades for a specific subject"""
        return self.session.query(Grade).filter_by(subject=subject).all()
    
    def close(self):
        """Close database session"""
        self.session.close()


def main():
    # Initialize database manager
    manager = StudentManager()
    
    # Add students
    print("\n--- Adding Students (SQLAlchemy ORM) ---")
    student1 = manager.add_student("Diana Prince", "diana@university.edu")
    student2 = manager.add_student("Emma Stone", "emma@university.edu")
    student3 = manager.add_student("Frank Miller", "frank@university.edu")
    print(f"✓ Added {len(manager.get_all_students())} students")
    
    # Add grades
    print("\n--- Adding Grades ---")
    manager.add_grade(student1.id, "Math", 98)
    manager.add_grade(student1.id, "Physics", 95)
    manager.add_grade(student1.id, "Chemistry", 97)
    
    manager.add_grade(student2.id, "Math", 82)
    manager.add_grade(student2.id, "Physics", 85)
    
    manager.add_grade(student3.id, "Math", 88)
    manager.add_grade(student3.id, "Physics", 91)
    manager.add_grade(student3.id, "Chemistry", 89)
    print("✓ Grades added")
    
    # Display all students with their grades
    print("\n--- All Students with Grades ---")
    students = manager.get_all_students()
    for student in students:
        print(f"\n{student.name} ({student.email})")
        for grade in student.grades:
            print(f"  {grade.subject}: {grade.score}")
        print(f"  Average: {student.get_average_grade():.2f}")
    
    # Find top performers
    print("\n--- Top Performers (Average ≥ 85) ---")
    top_students = manager.get_top_performers(85)
    for student in top_students:
        print(f"{student.name}: {student.get_average_grade():.2f}")
    
    # Get grades by subject
    print("\n--- Physics Grades ---")
    physics_grades = manager.get_grades_by_subject("Physics")
    for grade in physics_grades:
        print(f"{grade.student.name}: {grade.score}")
    
    # Search by name
    print("\n--- Search for 'Emma' ---")
    search_results = manager.get_students_by_name("Emma")
    for student in search_results:
        print(f"Found: {student}")
    
    # Update email
    print("\n--- Updating Student Email ---")
    manager.update_student_email(student1.id, "diana.prince@university.edu")
    updated_student = manager.get_student_by_id(student1.id)
    print(f"✓ Updated: {updated_student.email}")
    
    # Close connection
    manager.close()


if __name__ == "__main__":
    main()
