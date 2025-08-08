
import tkinter as tk
from tkinter import messagebox, simpledialog

# Global styling
bg_color = "#f0f8ff"
button_color = "#4a7bad"
font = ("Helvetica", 12)

# Functions
def add_task():
    task = task_entry.get().strip()
    if task:
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected = task_list.curselection()[0]
        task_list.delete(selected)
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete!")

def clear_tasks():
    if messagebox.askyesno("Confirm", "Clear all tasks?"):
        task_list.delete(0, tk.END)

def edit_task():
    try:
        selected = task_list.curselection()[0]
        current_task = task_list.get(selected)
        new_task = simpledialog.askstring("Edit Task", "Edit your task:", initialvalue=current_task)
        if new_task and new_task.strip():
            task_list.delete(selected)
            task_list.insert(selected, new_task.strip())
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to edit!")

def toggle_complete():
    try:
        selected = task_list.curselection()[0]
        current_task = task_list.get(selected)
        if not current_task.startswith("✓ "):
            task_list.delete(selected)
            task_list.insert(selected, "✓ " + current_task)
            task_list.itemconfig(selected, fg="gray")
        else:
            task_list.delete(selected)
            task_list.insert(selected, current_task[2:])
            task_list.itemconfig(selected, fg="black")
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to mark!")

# Main GUI window
root = tk.Tk()
root.title("To-Do List")
root.geometry("500x600")
root.resizable(False, False)
root.configure(bg=bg_color)

# Header
header_frame = tk.Frame(root, bg=bg_color)
header_frame.pack(pady=20)

tk.Label(header_frame, text="MY TO-DO LIST", font=("Helvetica", 20, "bold"), bg=bg_color).pack()

# Input frame
input_frame = tk.Frame(root, bg=bg_color)
input_frame.pack(pady=10)

task_entry = tk.Entry(input_frame, width=30, font=font, bd=2, relief=tk.GROOVE)
task_entry.pack(side=tk.LEFT, padx=5)
task_entry.bind("<Return>", lambda e: add_task())

add_button = tk.Button(
    input_frame, text="ADD", bg=button_color, fg="white", font=font,
    relief=tk.RAISED, bd=2, command=add_task
)
add_button.pack(side=tk.LEFT)

# Buttons
button_frame = tk.Frame(root, bg=bg_color)
button_frame.pack(pady=10)

buttons = [
    ("Delete", delete_task),
    ("Clear All", clear_tasks),
    ("Edit", edit_task),
    ("Mark Complete", toggle_complete)
]

for text, cmd in buttons:
    tk.Button(
        button_frame, text=text, bg=button_color, fg="white", font=font,
        relief=tk.RAISED, bd=2, command=cmd
    ).pack(side=tk.LEFT, padx=5)

# Task list
list_frame = tk.Frame(root)
list_frame.pack(pady=10)

scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_list = tk.Listbox(
    list_frame, width=40, height=15, font=font,
    selectbackground="#a6a6a6", selectmode=tk.SINGLE,
    yscrollcommand=scrollbar.set, relief=tk.GROOVE, bd=2
)
task_list.pack()
scrollbar.config(command=task_list.yview)

# Run the app
root.mainloop()

