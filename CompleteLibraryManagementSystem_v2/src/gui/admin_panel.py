import tkinter as tk
from backend.book_operations import add_book, delete_book

def show_admin_panel():
    panel = tk.Tk()
    panel.title("Admin Panel")

    tk.Label(panel, text="Title").grid(row=0, column=0)
    tk.Label(panel, text="Author").grid(row=1, column=0)
    tk.Label(panel, text="Genre").grid(row=2, column=0)
    tk.Label(panel, text="Total Copies").grid(row=3, column=0)

    title = tk.Entry(panel)
    author = tk.Entry(panel)
    genre = tk.Entry(panel)
    copies = tk.Entry(panel)

    title.grid(row=0, column=1)
    author.grid(row=1, column=1)
    genre.grid(row=2, column=1)
    copies.grid(row=3, column=1)

    def add_book_callback():
        add_book(title.get(), author.get(), genre.get(), int(copies.get()))
        tk.Label(panel, text="Book added!").grid(row=6, columnspan=2)

    def delete_book_callback():
        delete_book(int(title.get()))
        tk.Label(panel, text="Book deleted!").grid(row=6, columnspan=2)

    tk.Button(panel, text="Add Book", command=add_book_callback).grid(row=4, columnspan=2)
    tk.Button(panel, text="Delete Book (by ID)", command=delete_book_callback).grid(row=5, columnspan=2)
    panel.mainloop()
