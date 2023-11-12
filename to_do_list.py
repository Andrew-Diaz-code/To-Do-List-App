import tkinter as tk
from PIL import Image, ImageTk

def add_task():
    task = task_entry.get()
    if task:
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)

def delete_task():
    selected_task = task_list.curselection()
    if selected_task:
        task_list.delete(selected_task)

# Create a tkinter window
window = tk.Tk()
window.title("To-Do List")
window.geometry("300x400")
window.configure(bg="#2c3e50")  # Set background color

# Task Entry
task_entry = tk.Entry(window, bg="#34495e", fg="white", insertbackground="white")
task_entry.pack(pady=10)

# Buttons with Emoji Icons
add_button = tk.Button(window, text="➕ Add Task", command=add_task, bg="#2ecc71", fg="white")
delete_button = tk.Button(window, text="➖ Delete Task", command=delete_task, bg="#e74c3c", fg="white")

add_button.pack(pady=5)
delete_button.pack(pady=5)

# Task List
task_list = tk.Listbox(window, bg="#34495e", fg="white", selectbackground="#2980b9")
task_list.pack(expand=True, fill="both")

window.mainloop()
