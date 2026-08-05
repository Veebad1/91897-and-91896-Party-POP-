''' Author: Veena Badesra
Date: 29 June 26
Purpose: To experiment with widgets in tkinter '''

import tkinter as tk
import random

root = tk.Tk()
root.title("Activity 12 - Random Receipt Number")
root.geometry("400x300")

used_receipts = set()

def generate_receipt():

    while True:
        receipt = random.randint(100000, 999999)

        if receipt not in used_receipts:
            used_receipts.add(receipt)
            break

    receipt_label.config(
        text=f"Receipt Number: {receipt}"
    )

title_label = tk.Label(
    root,
    text="Receipt Generator",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

generate_button = tk.Button(
    root,
    text="Generate Receipt",
    command=generate_receipt
)
generate_button.pack(pady=20)

receipt_label = tk.Label(
    root,
    text="Receipt Number will appear here",
    font=("Arial", 14)
)
receipt_label.pack()

root.mainloop()
