
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "library.db")


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            class_name TEXT NOT NULL,
            father_name TEXT NOT NULL DEFAULT '',
            branch TEXT NOT NULL DEFAULT '',
            academic_year TEXT NOT NULL DEFAULT '',
            mobile TEXT NOT NULL DEFAULT '',
            address TEXT NOT NULL DEFAULT ''
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issued_books (
            issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            student_id INTEGER NOT NULL,
            issue_date TEXT NOT NULL,
            return_date TEXT,
            status TEXT DEFAULT 'Issued',
            FOREIGN KEY(book_id) REFERENCES books(book_id),
            FOREIGN KEY(student_id) REFERENCES students(student_id)
        )
    """)

    student_columns = {
        row[1] for row in cursor.execute("PRAGMA table_info(students)")
    }
    new_student_columns = (
        ("father_name", "TEXT NOT NULL DEFAULT ''"),
        ("branch", "TEXT NOT NULL DEFAULT ''"),
        ("academic_year", "TEXT NOT NULL DEFAULT ''"),
        ("mobile", "TEXT NOT NULL DEFAULT ''"),
        ("address", "TEXT NOT NULL DEFAULT ''")
    )
    for column, definition in new_student_columns:
        if column not in student_columns:
            cursor.execute(
                "ALTER TABLE students ADD COLUMN {} {}".format(
                    column,
                    definition
                )
            )

    conn.commit()
    conn.close()

    print("All database tables created successfully!")


if __name__ == "__main__":
    create_tables()
