import tkinter as tk
from tkinter import messagebox
from backend.book_operations import list_books, borrow_book, return_book
from gui.admin_panel import show_admin_panel

def show_dashboard(user):
    root = tk.Tk()
    root.title("Library Dashboard")
    tk.Label(root, text=f"Welcome, {user[1]} ({user[4]})").pack()

    def show_books():
        books = list_books()
        for book in books:
            tk.Label(root, text=f"{book[0]} - {book[1]} by {book[2]} | Available: {book[5]}").pack()
            tk.Button(root, text="Borrow", command=lambda b=book[0]: borrow_book(user[0], b)).pack()
            tk.Button(root, text="Return", command=lambda b=book[0]: return_book(user[0], b)).pack()

    tk.Button(root, text="Show Available Books", command=show_books).pack()

    if user[4] == "admin":
        tk.Button(root, text="Open Admin Panel", command=show_admin_panel).pack()

    root.mainloop()
