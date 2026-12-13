
from database import connect_db


def add_book(title, author, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO books (title, author, quantity) VALUES (?, ?, ?)",
        (title, author, quantity)
    )

    conn.commit()
    conn.close()
    return "Book added successfully!"


def show_books():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books ORDER BY book_id")
    records = cursor.fetchall()

    conn.close()
    return records


def search_book(keyword):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM books
        WHERE CAST(book_id AS TEXT) = ?
        OR title LIKE ?
        OR author LIKE ?
    """, (keyword, "%" + keyword + "%", "%" + keyword + "%"))

    records = cursor.fetchall()
    conn.close()
    return records


def update_book(book_id, title, author, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE books
        SET title=?, author=?, quantity=?
        WHERE book_id=?
    """, (title, author, quantity, book_id))

    changed = cursor.rowcount
    conn.commit()
    conn.close()

    return changed > 0


def delete_book(book_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM issued_books
        WHERE book_id=? AND status='Issued'
    """, (book_id,))

    active = cursor.fetchone()[0]

    if active:
        conn.close()
        return False

    cursor.execute("DELETE FROM books WHERE book_id=?", (book_id,))
    deleted = cursor.rowcount

    conn.commit()
    conn.close()

    return deleted > 0
