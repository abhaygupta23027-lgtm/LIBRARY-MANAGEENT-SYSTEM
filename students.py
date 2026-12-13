
import sqlite3

from database import connect_db


def _is_valid_roll_number(roll_number):

    return (
        isinstance(roll_number, int)
        and not isinstance(roll_number, bool)
        and 1 <= roll_number <= 9_999_999_999
    )


def add_student(
    roll_number,
    name,
    father_name,
    class_name,
    branch,
    academic_year,
    mobile,
    address
):
    if not _is_valid_roll_number(roll_number):
        return "Roll number must be a positive number with at most 10 digits."

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (
                student_id, name, father_name, class_name,
                branch, academic_year, mobile, address
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            roll_number,
            name,
            father_name,
            class_name,
            branch,
            academic_year,
            mobile,
            address
        ))

        conn.commit()
    except sqlite3.IntegrityError as error:
        conn.rollback()
        if "UNIQUE constraint failed: students.student_id" in str(error):
            return "That roll number is already registered."
        raise
    finally:
        conn.close()

    return "Student registered successfully!"


def update_student(
    roll_number,
    name,
    father_name,
    class_name,
    branch,
    academic_year,
    mobile,
    address
):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name=?, father_name=?, class_name=?, branch=?,
            academic_year=?, mobile=?, address=?
        WHERE student_id=?
    """, (
        name,
        father_name,
        class_name,
        branch,
        academic_year,
        mobile,
        address,
        roll_number
    ))

    updated = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return updated


def show_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            student_id, name, father_name, class_name,
            branch, academic_year, mobile, address
        FROM students
        ORDER BY student_id
    """)
    records = cursor.fetchall()

    conn.close()
    return records


def search_student(keyword):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            student_id, name, father_name, class_name,
            branch, academic_year, mobile, address
        FROM students
        WHERE CAST(student_id AS TEXT) = ?
        OR name LIKE ?
        OR father_name LIKE ?
        OR class_name LIKE ?
        OR branch LIKE ?
        OR academic_year LIKE ?
        OR mobile LIKE ?
        OR address LIKE ?
    """, (
        keyword,
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%"
    ))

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
