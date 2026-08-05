''' Author: Veena Badesra
Date: 29 June 26
Purpose: To experiment with widgets in tkinter '''

import tkinter as tk

root = tk.Tk()

# Customer Name Entry
name_label = tk.Label(root, text="Customer Name:")
name_label.pack()

name_entry = tk.Entry(root)
name_entry.pack()

# Quantity Entry
quantity_label = tk.Label(root, text="Quantity:")
quantity_label.pack()

quantity_entry = tk.Entry(root)
quantity_entry.pack()

# Label to display entered information
result_label = tk.Label(root, text="")
result_label.pack()

# Using get() to retrieve data
def get_details():
    customer_name = name_entry.get()
    quantity = quantity_entry.get()

    result_label.config(
        text=f"Customer: {customer_name}\nQuantity: {quantity}"
    )

submit_button = tk.Button(root,
                          text="Submit",
                          command=get_details)
submit_button.pack()

root.mainloop() 
