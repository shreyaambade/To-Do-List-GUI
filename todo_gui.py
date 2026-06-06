import tkinter as tk
from tkinter import messagebox

tasks = []

def add_task():
    task = task_entry.get()
    if task:
        tasks.append(task)
        listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        tasks.pop(selected)
    except:
        messagebox.showwarning("Warning", "Select a task")

root = tk.Tk()
root.title("To-Do List")

task_entry = tk.Entry(root, width=30)
task_entry.pack()

tk.Button(root, text="Add Task", command=add_task).pack()

listbox = tk.Listbox(root, width=40)
listbox.pack()

tk.Button(root, text="Delete Task", command=delete_task).pack()

root.mainloop()
