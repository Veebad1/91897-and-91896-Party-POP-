''' Author: Veena Badesra
Date: 29 June 26
Purpose: To experiment with widgets in tkinter '''

import tkinter as tk
from tkinter import messagebox

# Create window
root = tk.Tk()
root.title("Activity 10 - Data Validation")
root.geometry("400x300")

# Function to validate data
def validate_data():

    name = name_entry.get()
    age = age_entry.get()

    # Check if name is empty
    if name == "":
        messagebox.showerror(
            "Error",
            "Please enter your name."
        )

    # Check if name contains only letters
    elif not name.isalpha():
        messagebox.showerror(
            "Error",
            "Name must contain letters only."
        )

    # Check if age is empty
    elif age == "":
        messagebox.showerror(
            "Error",
            "Please enter your age."
        )

    # Check if age is a number
    elif not age.isdigit():
        messagebox.showerror(
            "Error",
            "Age must be a number."
        )

    # Check age range
    elif int(age) < 1 or int(age) > 120:
        messagebox.showerror(
            "Error",
            "Age must be between 1 and 120."
        )

    else:
        messagebox.showinfo(
            "Success",
            "All information is valid!"
        )

# Heading
title_label = tk.Label(
    root,
    text="Data Validation Example",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

# Name Entry
name_label = tk.Label(
    root,
    text="Enter your name:"
)
name_label.pack()

name_entry = tk.Entry(root)
name_entry.pack(pady=5)

# Age Entry
age_label = tk.Label(
    root,
    text="Enter your age:"
)
age_label.pack()

age_entry = tk.Entry(root)
age_entry.pack(pady=5)

# Validate Button
validate_button = tk.Button(
    root,
    text="Validate",
    command=validate_data
)
validate_button.pack(pady=20)

# Run window
root.mainloop()
