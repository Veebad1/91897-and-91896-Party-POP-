''' Author: Veena Badesra
Date: 29 June 26
Purpose: To experiment with widgets in tkinter '''

import tkinter as tk

# Create window
root = tk.Tk()
root.title("Activity 14 - Font Types")
root.geometry("500x300")
root.configure(bg="lightpink")

# Heading with different font
title_label = tk.Label(
    root,
    text="Party POP's Party Hire",
    font=("Comic Sans MS", 24, "bold"),
    fg="purple",
    bg="lightpink"
)
title_label.pack(pady=20)

# Another label with a different font style
subtitle_label = tk.Label(
    root,
    text="Welcome to our booking system!",
    font=("Arial", 14, "italic"),
    fg="blue",
    bg="lightpink"
)
subtitle_label.pack(pady=10)

# Button with a different font
book_button = tk.Button(
    root,
    text="Book Now",
    font=("Verdana", 12, "underline"),
    bg="purple",
    fg="white"
)
book_button.pack(pady=20)

# Run window
root.mainloop()
