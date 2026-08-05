import tkinter as tk

def combine():
    food1 = box1.get()
    food2 = box2.get()
    result.config(text=food1 + food2)

window = tk.Tk()
window.title("Food Fusion")
window.geometry("400x250")

tk.Label(window, text="Favourite food 1").pack()
box1 = tk.Entry(window)
box1.pack()

tk.Label(window, text="Favourite food 2").pack()
box2 = tk.Entry(window)
box2.pack()

tk.Button(window, text="Combine", command=combine).pack(pady=10)

result = tk.Label(window, text="")
result.pack()

window.mainloop()
