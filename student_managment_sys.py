#project by 056, 015, 018 25fa-ds

import tkinter as tk
from tkinter import messagebox

CORRECT_USERNAME = "admin"
CORRECT_PASSWORD = "000"

students = []

def open_student_window():
    student_win = tk.Toplevel()
    student_win.title("Student Management System")
    student_win.geometry("400x400")
    student_win.configure(bg="#F1F7FF")

    title = tk.Label(student_win, text="Student Management", font=("Arial", 16, "bold"), bg="#F1F7FF", fg="#1A374D")
    title.pack(pady=10)

    
    tk.Label(student_win, text="Enter Student Name:", bg="#F1F7FF", font=("Arial", 12)).pack()
    entry_student = tk.Entry(student_win, width=30)
    entry_student.pack(pady=5)

    def add_student():
        name = entry_student.get()
        if name:
            students.append(name)
            messagebox.showinfo("Success", f"{name} added!")
            entry_student.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a name.")

    tk.Button(student_win, text="Add Student", command=add_student, bg="#1A374D", fg="white", width=20).pack(pady=5)

    
    def remove_student():
        name = entry_student.get()
        if name in students:
            students.remove(name)
            messagebox.showinfo("Removed", f"{name} removed!")
            entry_student.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Student not found.")

    tk.Button(student_win, text="Remove Student", command=remove_student, bg="#5A7684", fg="white", width=20).pack(pady=5)

    
    def update_student():
        old = entry_student.get()

        if old not in students:
            messagebox.showerror("Error", "Student not found!")
            return

        new_window = tk.Toplevel(student_win)
        new_window.title("Update Student")
        new_window.geometry("300x150")
        new_window.configure(bg="#F1F7FF")

        tk.Label(new_window, text="Enter New Name:", bg="#F1F7FF").pack(pady=10)
        new_entry = tk.Entry(new_window, width=25)
        new_entry.pack()

        def save_new_name():
            new = new_entry.get()
            if new:
                index = students.index(old)
                students[index] = new
                messagebox.showinfo("Updated", f"{old} updated to {new}")
                new_window.destroy()
            else:
                messagebox.showwarning("Input Error", "Enter a valid name.")

        tk.Button(new_window, text="Save", command=save_new_name, bg="#1A374D", fg="white").pack(pady=10)

    tk.Button(student_win, text="Update Student", command=update_student, bg="#406882", fg="white", width=20).pack(pady=5)

    
    def view_students():
        if not students:
            messagebox.showinfo("Students", "No students added yet.")
            return

        list_window = tk.Toplevel(student_win)
        list_window.title("Student List")
        list_window.geometry("300x300")
        list_window.configure(bg="#F1F7FF")

        tk.Label(list_window, text="Student List:", bg="#F1F7FF", font=("Arial", 14, "bold")).pack(pady=10)

        for s in students:
            tk.Label(list_window, text=s, bg="#F1F7FF", font=("Arial", 12)).pack()

    tk.Button(student_win, text="View Students", command=view_students, bg="#1A374D", fg="white", width=20).pack(pady=10)


def check_login():
    username = entry_username.get()
    password = entry_password.get()

    if username == CORRECT_USERNAME and password == CORRECT_PASSWORD:
        messagebox.showinfo("Login Result", "You are accepted!")
        open_student_window()
    else:
        messagebox.showerror("Login Result", "You are not accepted!")


root = tk.Tk()
root.title("Login Window")
root.geometry("330x250")
root.configure(bg="#D8E3E7")

tk.Label(root, text="Login System", font=("Arial", 16, "bold"), bg="#D8E3E7", fg="#1A374D").pack(pady=10)

tk.Label(root, text="Username:", bg="#D8E3E7", font=("Arial", 12)).pack()
entry_username = tk.Entry(root, width=25)
entry_username.pack(pady=5)

tk.Label(root, text="Password:", bg="#D8E3E7", font=("Arial", 12)).pack()
entry_password = tk.Entry(root, width=25, show="*")
entry_password.pack(pady=5)

tk.Button(root, text="Login", command=check_login, bg="#1A374D", fg="white", font=("Arial", 12, "bold"), width=12).pack(pady=20)

root.mainloop()
