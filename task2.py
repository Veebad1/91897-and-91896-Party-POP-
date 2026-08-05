import tkinter as tk

window = tk.Tk()
window.title("Hello World")
window.geometry("320x120")

greeting = tk.Label(window, text="Hello World!", font=("Arial", 18))
greeting.pack(pady=20)

window.mainloop()
