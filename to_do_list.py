import tkinter as tk
from PIL import Image, ImageTk

class ToDoListApp:
    def __init__(self, master):
        self.master = master
        master.title("To-Do List")
        master.geometry("300x400")
        master.configure(bg="#2c3e50")

        # Task Entry
        self.task_entry = tk.Entry(master, bg="#34495e", fg="white", insertbackground="white")
        self.task_entry.pack(pady=10)

        # Buttons with Emoji Icons
        self.add_button = tk.Button(master, text="➕ Add Task", command=self.add_task, bg="#2ecc71", fg="white")
        self.delete_button = tk.Button(master, text="➖ Delete Task", command=self.delete_task, bg="#e74c3c", fg="white")

        self.add_button.pack(pady=5)
        self.delete_button.pack(pady=5)

        # Task List
        self.task_list = tk.Listbox(master, bg="#34495e", fg="white", selectbackground="#2980b9")
        self.task_list.pack(expand=True, fill="both")

    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.task_list.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)

    def delete_task(self):
        selected_task = self.task_list.curselection()
        if selected_task:
            self.task_list.delete(selected_task)

if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoListApp(root)
    root.mainloop()
