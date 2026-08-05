import tkinter as tk

window = tk.Tk()
window.title("Pie Repeat")
window.geometry("400x300")

for i in range(10):
    tk.Label(window, text="I want a pie for lunch.").pack()

window.mainloop()
