'''
Author: Veena Badesra
Date: 12 June 26
Purpose: To experiment with frames in tkinter
'''

import tkinter as tk

root = tk.Tk()
root.title("Tkinter Font Size")

# Window background color
root.configure(bg="lightblue")

label = tk.Label(
    root,
    text="This is a sample line with font size 15",
    width=40,
    height=5,
    font=("Times New Roman", 15, "bold")
)

label.pack(padx=20, pady=20)

root.mainloop()
