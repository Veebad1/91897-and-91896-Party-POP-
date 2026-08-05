import tkinter as tk
import random

def mood():
    number = random.randint(1, 3)

    if number == 1:
        result.config(text="☺ Happy", fg="green")
    elif number == 2:
        result.config(text="— Neutral", fg="blue")
    else:
        result.config(text="☹ Sad", fg="red")

window = tk.Tk()
window.title("Mood Randomiser")
window.geometry("350x200")

tk.Button(window, text="Roll my mood", command=mood).pack(pady=20)

result = tk.Label(window, text="")
result.pack()

window.mainloop()
