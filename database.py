
import sqlite3

DB_NAME = "students.db"


# Create or update database table
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(students)")
    columns = [column[1] for column in cursor.fetchall()]

    if not columns:
        cursor.execute("""
            CREATE TABLE students (
                student_id TEXT PRIMARY KEY,
                name TEXT,
                age INTEGER,
                course TEXT
            )
        """)

    elif "student_id" not in columns:
        cursor.execute("""
            ALTER TABLE students RENAME TO old_students
        """)

        cursor.execute("""
            CREATE TABLE students (
                student_id TEXT PRIMARY KEY,
                name TEXT,
                age INTEGER,
                course TEXT
            )
        """)

        cursor.execute("""
            INSERT INTO students (student_id, name, age, course)
            SELECT ID, Name, Age, Course
            FROM old_students
        """)

        cursor.execute("DROP TABLE old_students")

    conn.commit()
    conn.close()


# Add Student
def add_student(student_id, name, age, course):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (student_id, name, age, course)
        VALUES (?, ?, ?, ?)
    """, (student_id, name, age, course))

    conn.commit()
    conn.close()


# Display Students


def get_students():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    conn.close()

    return records



# Search Student
def search_student(student_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE TRIM(student_id) = ?",
        (student_id.strip(),)
    )

    student = cursor.fetchone()

    conn.close()
    return student

# Update Student
def update_student(student_id, name, age, course):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, course = ?
        WHERE student_id = ?
    """, (name, age, course, student_id))

    conn.commit()
    conn.close()


# Delete Student
def delete_student(student_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM students
        WHERE student_id = ?
    """, (student_id,))

    conn.commit()
    conn.close()


# Initialize Database
create_table()
