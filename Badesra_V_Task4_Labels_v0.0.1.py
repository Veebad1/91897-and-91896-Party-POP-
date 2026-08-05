'''
Author: Veena Badesra
Date: 12 June 26
Purpose: To experiment with frames in tkinter
'''

import tkinter as tk
from tkinter import ttk

# Main window
root = tk.Tk()

# Title of the window
root.title("Tkinter Font Size")

# Adding a label
label = tk.Label(
    root,
    text="This is a sample line with font size 15",
    width=40,
    height=5,
    font=("Times New Roman", 15, "bold")
)

label.pack()

root.mainloop()
