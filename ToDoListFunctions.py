import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import datetime as dt
import csv as c
class Functions:
    def __init__(self, app):
        self.app=app
        self.tasks=[]
        self.completed=[]
        self.tolist()
#Initializes the "self.tasks" for a task list that will help sort, based on priority; as well as a function that allows tasks to be saved and re-appear.
    def tolist(self):
        try:
            with open("tasklist.csv", "r", newline='') as tofile:
                tread=c.DictReader(tofile)
                for i in tread:
                    self.tasks.append(i)
        except FileNotFoundError:
            pass
#initializes if there's a previous task list.
    def save_task(self):
        heading = ["Task", "Priority", "Category", "Deadline", "Status"]
        if len(self.tasks) >= 0:
            with open("tasklist.csv", "w", newline='') as tlist:
                twriter = c.DictWriter(tlist, fieldnames=heading)
                twriter.writeheader()
                for i in self.tasks:
                    twriter.writerow(i)
    # Function saves tasks to a file.
    # Occurs if the user has no task list to load.
    # Function saves tasks to a file that repopulates the tree, when called.
    def task_window(self):
        taskwindow= tk.Toplevel(self.app.root)
        taskwindow.title("Add Task")
        tk.Label(taskwindow, text="Task:").grid(row=0, column=0)
        task=tk.StringVar()
        tentry=tk.Entry(taskwindow, textvariable=task).grid(row=0, column=1)
        plabel=tk.Label(taskwindow, text="Priority:").grid(row=1, column=0)
        priority=tk.StringVar()
        prior= ttk.Combobox(taskwindow, textvariable=priority, values=["High", "Medium", "Low"])
        prior.grid(row=1, column=1)
        clabel=tk.Label(taskwindow, text="Category:").grid(row=2, column=0)
        category= tk.StringVar()
        cate= ttk.Combobox(taskwindow, textvariable=category, values=["Personal", "Shopping", "School/Work"])
        cate.grid(row=2, column=1)
#Ttk comboboxes are used for both category and priority since those have set values associated.
        dlabel=tk.Label(taskwindow, text="Deadline-Input in this way: (YYYY-MM-DD HH:MM)").grid(row=3, column=0)
        deadl= tk.StringVar()
        tk.Entry(taskwindow, textvariable=deadl).grid(row=3, column=1)
        adtask=tk.Button(taskwindow, text="Add Task", command=lambda: self.add_task(task, priority, category, deadl)).grid(row=4, columnspan=2, pady=5)
        self.taskwindow=taskwindow
#Addtask initializes as a tk button with specific function associated(add_task function) with values grabbed by initializing
#task,priority, category, and deadline. Task window is initialized with self, so it can be used as window for adding.
    def add_task(self, task, priority, category, deadline):
        add ={"Task": task.get(),"Priority": priority.get(),"Category": category.get(),"Deadline": deadline.get(),"Status": "Incomplete"}
#Each variable requires a ".get()" to properly retrieve values. Status will change when clicked as completed.
        if add["Priority"]:
            pass
        elif not add["Priority"]:
            messagebox.showerror("Error! Must set the priority level.")
            return
        if add["Category"]:
            pass
        elif not add["Category"]:
            messagebox.showerror("Error! Must select a category.")
            return
#Error messages that occur when priority or category have not been selected when attempting to add a task.
        try:
            if add["Deadline"]:
                check=dt.datetime.now()
                deadline = dt.datetime.strptime(add["Deadline"], "%Y-%m-%d %H:%M")
                if check>deadline:
                    messagebox.showerror("Error! The deadline must be later than the current time.")
                    return
#This specific error occurs when the deadline is less than the current time and date.
        except:
            messagebox.showerror("Error! Please use YYYY-MM-DD HH:MM, when inputting the datetime.")
            return
#This specific error occurs when the string has not been inputted as asked.
        self.tasks.append(add)
        self.save_task()
        self.sort_tasks()
        self.update_list()
        self.taskwindow.destroy()
#Updates the task list and destroys the task window.
    def sort_tasks(self):
        pass
#Function allows tasks to be properly sorted.
    def complete_task(self):
        task=self.app.tree.selection()
        index=self.app.tree.index(task)
        a=0
        while a!=len(self.tasks):
            if a==index:
                self.tasks[index]["Status"] = "Completed"
                completed_task = self.tasks.pop(index)
                self.tasks.append(completed_task)
                self.sort_tasks()
                self.update_list()
                self.save_task()
                break
            a+=1
# Grabs the index of the value and checks that with the task's index.
#Function allows a task to be marked as completed.
    def delete_task(self):
        delete=self.app.tree.selection()
        index=self.app.tree.index(delete)
        a=0
        while a!=len(self.tasks):
            if a==index:
                self.tasks.pop(index)
                self.sort_tasks()
                self.update_list()
                self.save_task()
                break
            a+=1
# Grabs the index of the value and checks that with the task's index.
#Function deletes tasks by being clicked and deletes from the task list as well.
    def update_list(self):
        l=len(self.tasks)
        for i in self.app.tree.get_children():
            self.app.tree.delete(i)
#This is used to prevent the duplication, after clicking "complete task".
#Ran into errors where task would pop up completed, while still showing incomplete.
#As in, there were two of the same task, one marking complete, while the other was incomplete.
        if l>0:
            for i in self.tasks:
                self.app.tree.insert("", "end", values=(i["Task"], i["Priority"], i["Category"], i["Deadline"], i["Status"]))
#Tree is updated based off the sorting of self.tasks. Only works, if there is a task already added.