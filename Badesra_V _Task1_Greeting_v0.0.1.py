print("Hello world, nice to meet you")

import tkinter as tk

window = tk.Tk()
window.title("My First app GUI")
window.geometry("400x150")
window.configure(bg="navy")          # <-- Add navy background to window

greeting = tk.Label(
    window,
    text="Hello world, nice to meet you",
    font=("Arial", 14),
    fg="gold"                         # <-- Gold text colour
)
greeting.pack(pady=20)

window.mainloop()
