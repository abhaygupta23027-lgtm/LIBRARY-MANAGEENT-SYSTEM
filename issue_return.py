
from database import connect_db
from datetime import date


def issue_book(book_id, student_id):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        # Check book availability
        cursor.execute(
            "SELECT quantity FROM books WHERE book_id=?",
            (book_id,)
        )
        book = cursor.fetchone()

        if book is None:
            return "Book not found!"

        if book[0] <= 0:
            return "Book is not available!"

        # Check student
        cursor.execute(
            "SELECT student_id FROM students WHERE student_id=?",
            (student_id,)
        )
        student = cursor.fetchone()

        if student is None:
            return "Student not found!"

        # Issue book
        cursor.execute("""
            INSERT INTO issued_books
            (book_id, student_id, issue_date, status)
            VALUES (?, ?, ?, 'Issued')
        """, (book_id, student_id, date.today().isoformat()))

        # Reduce available quantity
        cursor.execute("""
            UPDATE books
            SET quantity = quantity - 1
            WHERE book_id=?
        """, (book_id,))

        conn.commit()
        return "Book issued successfully!"

    except Exception as e:
        conn.rollback()
        return f"Error: {e}"

    finally:
        conn.close()


def return_book(issue_id):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT book_id, status
            FROM issued_books
            WHERE issue_id=?
        """, (issue_id,))

        record = cursor.fetchone()

        if record is None:
            return "Issue record not found!"

        book_id, status = record

        if status == "Returned":
            return "Book already returned!"

        # Update issue record
        cursor.execute("""
            UPDATE issued_books
            SET status='Returned', return_date=?
            WHERE issue_id=?
        """, (date.today().isoformat(), issue_id))

        # Increase available quantity
        cursor.execute("""
            UPDATE books
            SET quantity = quantity + 1
            WHERE book_id=?
        """, (book_id,))

        conn.commit()
        return "Book returned successfully!"

    except Exception as e:
        conn.rollback()
        return f"Error: {e}"

    finally:
        conn.close()


def show_issued_books():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            i.issue_id,
            b.title,
            s.student_id,
            s.name,
            i.issue_date,
            i.return_date,
            i.status
        FROM issued_books i
        JOIN books b ON i.book_id = b.book_id
        JOIN students s ON i.student_id = s.student_id
        ORDER BY i.issue_id DESC
    """)

    records = cursor.fetchall()

    conn.close()
    return records
