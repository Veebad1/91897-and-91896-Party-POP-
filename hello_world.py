print("Hello World")

import tkinter as tk
window = tk.Tk()
window.title("My First GUI")
window.geometry("300x200")

greeting = tk.Label(window, text="Hello World!", font=("Arial", 18))
greeting.pack(pady=20)


window.mainloop()

