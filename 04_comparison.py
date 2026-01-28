"""
Database Comparison: SQLite vs SQLAlchemy vs NoSQL
Demonstrates the differences and use cases for each approach
"""

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║           DATABASE COMPARISON: SQLite vs SQLAlchemy vs NoSQL              ║
╚════════════════════════════════════════════════════════════════════════════╝
""")

# 1. SQLite (Raw SQL)
print("\n1. SQLite (Raw SQL Operations)")
print("-" * 70)
print("""
CHARACTERISTICS:
  • Lightweight, file-based relational database
  • No server required
  • Uses raw SQL queries
  • Structured, schema-based approach
  • ACID compliance

PROS:
  ✓ Simple, no setup required
  ✓ Embedded in Python
  ✓ Good for small to medium projects
  ✓ Cross-platform
  ✓ Strong data consistency

CONS:
  ✗ Limited concurrent access
  ✗ Verbose SQL queries
  ✗ Manual connection management
  ✗ Boilerplate code for CRUD operations
  ✗ Less flexible schema

USE CASES:
  • Desktop applications
  • Small web applications
  • Testing/prototyping
  • Local data storage
""")

# 2. SQLAlchemy ORM
print("\n2. SQLAlchemy ORM (Object-Relational Mapping)")
print("-" * 70)
print("""
CHARACTERISTICS:
  • Abstraction layer over SQL databases
  • Maps database tables to Python classes
  • Database-agnostic (SQLite, PostgreSQL, MySQL, etc.)
  • Declarative model definitions
  • Active Record pattern

PROS:
  ✓ Pythonic, object-oriented approach
  ✓ Automatic schema migrations with Alembic
  ✓ Write less boilerplate code
  ✓ Database-agnostic (easy to switch databases)
  ✓ Built-in relationship management
  ✓ Query builder prevents SQL injection
  ✓ Cleaner, more maintainable code

CONS:
  ✗ Steeper learning curve
  ✗ Slight performance overhead vs raw SQL
  ✗ Complex queries can be harder to optimize
  ✗ Lazy/eager loading considerations

USE CASES:
  • Web applications (Flask, Django)
  • Production applications
  • Complex data relationships
  • When switching databases is possible
  • Team projects with multiple developers
""")

# 3. NoSQL (MongoDB)
print("\n3. NoSQL - MongoDB (Document-Based)")
print("-" * 70)
print("""
CHARACTERISTICS:
  • Document-oriented database
  • Schema-less (flexible structure)
  • Stores data as JSON-like documents (BSON)
  • Horizontal scalability (sharding)
  • Eventual consistency

PROS:
  ✓ Flexible schema (easy to adapt)
  ✓ Natural JSON/Python dict mapping
  ✓ Horizontal scalability
  ✓ High performance for reads
  ✓ Easy to prototype with changing requirements
  ✓ Built-in support for nested data structures

CONS:
  ✗ No ACID transactions (until MongoDB 4.0)
  ✗ Data duplication (denormalization needed)
  ✗ Larger document sizes
  ✗ No JOIN operations
  ✗ Eventual consistency (not immediately consistent)
  ✗ Requires MongoDB server

USE CASES:
  • Real-time analytics
  • Content management systems
  • Mobile applications
  • Rapidly evolving requirements
  • Big data applications
  • Caching layers
""")

# Comparison Table
print("\n4. COMPARISON TABLE")
print("-" * 70)
print("""
┌─────────────────┬──────────────┬────────────────┬──────────────────┐
│     Feature     │    SQLite    │   SQLAlchemy   │      NoSQL       │
├─────────────────┼──────────────┼────────────────┼──────────────────┤
│ Setup           │ Easiest      │ Medium         │ Complex          │
│ Learning Curve  │ Easy         │ Medium         │ Easy             │
│ Scalability     │ Limited      │ Good           │ Excellent        │
│ Consistency     │ Strong (ACID)│ Strong (ACID)  │ Eventual         │
│ Flexibility     │ Low          │ Low            │ High             │
│ Query Power     │ Good         │ Excellent      │ Limited          │
│ Code Readability│ Medium       │ Excellent      │ Good             │
│ Performance     │ Good         │ Good           │ Excellent        │
│ Joins           │ Native       │ Native         │ Manual           │
│ Transactions    │ Yes          │ Yes            │ Limited          │
│ Best For        │ Small Apps   │ Web Apps       │ Big Data         │
└─────────────────┴──────────────┴────────────────┴──────────────────┘
""")

# Code Examples Comparison
print("\n5. CODE EXAMPLES - SAME TASK (Add Student & Grade)")
print("-" * 70)

print("\nSQLite (Raw SQL):")
print("""
    cursor.execute(
        'INSERT INTO students (name, email) VALUES (?, ?)',
        ('John Doe', 'john@email.com')
    )
    student_id = cursor.lastrowid
    cursor.execute(
        'INSERT INTO grades (student_id, subject, score) VALUES (?, ?, ?)',
        (student_id, 'Math', 95)
    )
    conn.commit()
""")

print("\nSQLAlchemy ORM:")
print("""
    student = Student(name='John Doe', email='john@email.com')
    grade = Grade(student=student, subject='Math', score=95)
    session.add_all([student, grade])
    session.commit()
""")

print("\nNoSQL (MongoDB):")
print("""
    student = {
        'name': 'John Doe',
        'email': 'john@email.com',
        'grades': [{'subject': 'Math', 'score': 95}]
    }
    students_collection.insert_one(student)
""")

# Selection Guide
print("\n6. HOW TO CHOOSE")
print("-" * 70)
print("""
CHOOSE SQLITE IF:
  • Building a small desktop application
  • Need a quick prototype
  • No concurrent write operations
  • Want minimal dependencies

CHOOSE SQLALCHEMY IF:
  • Building web applications (Flask, Django)
  • Need production-grade database management
  • Want database flexibility (can switch databases)
  • Have complex data relationships
  • Team project with multiple developers

CHOOSE NOSQL (MongoDB) IF:
  • Working with unstructured/semi-structured data
  • Need rapid prototyping with changing schemas
  • Building real-time applications
  • Need horizontal scalability
  • Working with large amounts of data
  • Data structure changes frequently
""")

print("\n" + "="*70)
print("For this lab, all three examples are in separate files!")
print("Run: 01_sqlite_basic.py, 02_sqlalchemy_orm.py, 03_nosql_mongodb.py")
print("="*70)
