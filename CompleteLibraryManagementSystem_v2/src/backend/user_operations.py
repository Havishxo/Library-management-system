from .db_connection import get_connection

def login_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Users WHERE email=%s AND password=%s", (email, password))
    result = cursor.fetchone()
    conn.close()
    return result
