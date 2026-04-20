import tkinter as tk
from tkinter import messagebox
from backend.user_operations import login_user
from gui.dashboard import show_dashboard

def show_login():
    root = tk.Tk()
    root.title("Library Login")
    tk.Label(root, text="Email").grid(row=0, column=0)
    tk.Label(root, text="Password").grid(row=1, column=0)

    email_entry = tk.Entry(root)
    password_entry = tk.Entry(root, show='*')
    email_entry.grid(row=0, column=1)
    password_entry.grid(row=1, column=1)

    def handle_login():
        email = email_entry.get()
        password = password_entry.get()
        user = login_user(email, password)
        if user:
            messagebox.showinfo("Login Success", f"Welcome {user[1]}")
            root.destroy()
            show_dashboard(user)
        else:
            messagebox.showerror("Login Failed", "Invalid credentials")

    tk.Button(root, text="Login", command=handle_login).grid(row=2, columnspan=2)
    root.mainloop()
