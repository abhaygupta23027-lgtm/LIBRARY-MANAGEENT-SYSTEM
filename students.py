
from database import connect_db


def add_student(name, class_name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (name, class_name)
        VALUES (?, ?)
    """, (name, class_name))

    conn.commit()
    conn.close()

    return "Student registered successfully!"


def show_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students ORDER BY student_id")
    records = cursor.fetchall()

    conn.close()
    return records


def search_student(keyword):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students
        WHERE CAST(student_id AS TEXT) = ?
        OR name LIKE ?
        OR class_name LIKE ?
    """, (keyword, "%" + keyword + "%", "%" + keyword + "%"))

    records = cursor.fetchall()
    conn.close()

    return records


def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM issued_books
        WHERE student_id=? AND status='Issued'
    """, (student_id,))

    active = cursor.fetchone()[0]

    if active:
        conn.close()
        return False

    cursor.execute(
        "DELETE FROM students WHERE student_id=?",
        (student_id,)
    )

    deleted = cursor.rowcount

    conn.commit()
    conn.close()

    return deleted > 0
