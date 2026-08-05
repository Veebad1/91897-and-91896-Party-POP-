import tkinter as tk

def calculate():
    x = float(box1.get())
    y = float(box2.get())

    add.config(text=f"x + y = {x + y}")
    subtract.config(text=f"x - y = {x - y}")
    multiply.config(text=f"x * y = {x * y}")
    divide.config(text=f"x / y = {x / y}")
    modulus.config(text=f"x % y = {x % y}")

window = tk.Tk()
window.title("Calculator")
window.geometry("400x300")

tk.Label(window, text="First number").pack()
box1 = tk.Entry(window)
box1.pack()

tk.Label(window, text="Second number").pack()
box2 = tk.Entry(window)
box2.pack()

tk.Button(window, text="Calculate", command=calculate).pack(pady=10)

add = tk.Label(window, text="")
add.pack()

subtract = tk.Label(window, text="")
subtract.pack()

multiply = tk.Label(window, text="")
multiply.pack()

divide = tk.Label(window, text="")
divide.pack()

modulus = tk.Label(window, text="")
modulus.pack()

window.mainloop()
