import tkinter as tk

# Mini Tool
# Author: Your Name
# Date: 24/05/2026

def add_task():
    task = entry.get()

    if task == "":
        status.config(text="Please enter a task.", fg="red")

    elif len(task) < 3:
        status.config(text="Task too short.", fg="orange")

    else:
        for word in [task]:
            listbox.insert(tk.END, word)

        status.config(text="Task added.", fg="green")
        entry.delete(0, tk.END)

window = tk.Tk()
window.title("Mini Tool")
window.geometry("450x350")

tk.Label(window, text="Enter a task").pack(pady=10)

entry = tk.Entry(window, width=30)
entry.pack()

tk.Button(window, text="Add Task", command=add_task).pack(pady=10)

listbox = tk.Listbox(window, width=35, height=8)
listbox.pack()

status = tk.Label(window, text="")
status.pack(pady=10)

window.mainloop()
