from .db_connection import get_connection

def list_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Books WHERE copies_available > 0")
    books = cursor.fetchall()
    conn.close()
    return books

def borrow_book(user_id, book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT copies_available FROM Books WHERE book_id = %s", (book_id,))
    available = cursor.fetchone()[0]
    if available > 0:
        cursor.execute("""
            INSERT INTO BorrowedBooks (user_id, book_id, borrow_date, due_date)
            VALUES (%s, %s, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 14 DAY))
        """, (user_id, book_id))
        cursor.execute("UPDATE Books SET copies_available = copies_available - 1 WHERE book_id = %s", (book_id,))
        conn.commit()
    conn.close()

def return_book(user_id, book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE BorrowedBooks SET return_date = CURDATE() WHERE user_id = %s AND book_id = %s AND return_date IS NULL", (user_id, book_id))
    cursor.execute("UPDATE Books SET copies_available = copies_available + 1 WHERE book_id = %s", (book_id,))
    conn.commit()
    conn.close()

def add_book(title, author, genre, copies_total):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Books (title, author, genre, copies_total, copies_available) VALUES (%s, %s, %s, %s, %s)",
                   (title, author, genre, copies_total, copies_total))
    conn.commit()
    conn.close()

def delete_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Books WHERE book_id = %s", (book_id,))
    conn.commit()
    conn.close()
