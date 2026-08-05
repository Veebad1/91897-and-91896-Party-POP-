import tkinter as tk

def greet():
    name = name_box.get()
    town = town_box.get()
    output.config(text=f"Hello {name}, I hope the weather is good in {town}.")

window = tk.Tk()
window.title("Two Input Greeter")
window.geometry("450x220")

tk.Label(window, text="Name").pack()
name_box = tk.Entry(window)
name_box.pack()

tk.Label(window, text="Town").pack()
town_box = tk.Entry(window)
town_box.pack()

tk.Button(window, text="Submit", command=greet).pack(pady=10)

output = tk.Label(window, text="")
output.pack()

window.mainloop()
