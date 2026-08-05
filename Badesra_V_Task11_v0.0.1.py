''' Author: Veena Badesra
Date: 29 June 26
Purpose: To experiment with widgets in tkinter '''

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Activity 11 - Message Boxes")
root.geometry("400x300")

def show_message():

    name = name_entry.get()

    if name == "":
        messagebox.showwarning(
            "Missing Information",
            "Please enter your name."
        )

    else:
        messagebox.showinfo(
            "Success",
            f"Welcome {name}!"
        )

title_label = tk.Label(
    root,
    text="Message Box Example",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

name_label = tk.Label(root, text="Enter your name:")
name_label.pack()

name_entry = tk.Entry(root)
name_entry.pack(pady=5)

submit_button = tk.Button(
    root,
    text="Submit",
    command=show_message
)
submit_button.pack(pady=20)

root.mainloop()
