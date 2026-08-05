import tkinter as tk

def table():
    number = int(entry.get())
    output = ""

    for i in range(1, 13):
        output += f"{i} x {number} = {i * number}\n"

    result.config(text=output)

window = tk.Tk()
window.title("Times Table")
window.geometry("400x400")

entry = tk.Entry(window)
entry.pack(pady=10)

tk.Button(window, text="Show times table", command=table).pack()

result = tk.Label(window, text="")
result.pack()

window.mainloop()
