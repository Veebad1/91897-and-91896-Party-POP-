''' Author: Veena Badesra
Date: 29 June 26
Purpose: To experiment with widgets in tkinter '''

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Activity 13 - Save Data")
root.geometry("400x350")

def save_data():

    customer_name = name_entry.get()
    item = item_entry.get()

    if customer_name == "" or item == "":
        messagebox.showerror(
            "Error",
            "Please complete all fields."
        )

    else:
        with open("party_hire_bookings.txt", "a") as file:

            file.write(
                f"Customer Name: {customer_name}\n"
            )

            file.write(
                f"Party Item: {item}\n"
            )

            file.write("---------------------\n")

        messagebox.showinfo(
            "Saved",
            "Booking saved successfully!"
        )

title_label = tk.Label(
    root,
    text="Save Booking Details",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

name_label = tk.Label(
    root,
    text="Customer Name:"
)
name_label.pack()

name_entry = tk.Entry(root)
name_entry.pack(pady=5)

item_label = tk.Label(
    root,
    text="Party Item:"
)
item_label.pack()

item_entry = tk.Entry(root)
item_entry.pack(pady=5)

save_button = tk.Button(
    root,
    text="Save Booking",
    command=save_data
)
save_button.pack(pady=20)

root.mainloop()
