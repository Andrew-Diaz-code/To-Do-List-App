import tkinter as tk
from tkinter import ttk
from ToDoListFunctions import Functions

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.configure(bg='Floral White')
        self.functions = Functions(self)
#Initializes the functions.
        columns=["Task", "Priority", "Category", "Deadline", "Status"]
        self.tree=ttk.Treeview(root, columns=columns, show="headings")
#Uses ttk to initialize a treeview, that allows an easier sorting of indexes to allow a task's priority to be at the top of the task list.
#Instead of by
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.grid(row=0, column=0, columnspan=4, pady=10, padx=10)
#Since there are five columns, it goes from 0 to 4.
        addtask=tk.Button(root, text="Add Task", command=self.taskwindow).grid(row=1, column=0, pady=5, padx=5)
        completetask=tk.Button(root, text="Complete Task", command=self.complete).grid(row=1, column=1, pady=5, padx=5)
        deletetask=tk.Button(root, text="Delete Task", command=self.delete_task).grid(row=1, column=2, pady=5, padx=5)
#Initializes all the buttons that will be used alongside the todolist functions.
        x=0
        while x!=5:
            root.grid_rowconfigure(x, weight=2)
            root.grid_columnconfigure(x, weight=2)
            x+=1
        self.functions.update_list()
#Configures the grid equally for each of the categories.
    def taskwindow(self):
        self.functions.task_window()
    def complete(self):
        self.functions.complete_task()
        self.functions.update_list()
    def delete_task(self):
        self.functions.delete_task()
        self.functions.update_list()
#Each of these functions simply call the functions that are associated with deleting, completing, and showing the adding task window.
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()