import tkinter as tk

def guess():
    number = int(entry.get())

    if number == 5:
        result.config(text="You guessed correctly!")
    elif number > 5:
        result.config(text="Too high.")
    else:
        result.config(text="Too low.")

window = tk.Tk()
window.title("Guess My Number")
window.geometry("350x200")

entry = tk.Entry(window)
entry.pack(pady=10)

tk.Button(window, text="Guess", command=guess).pack()

result = tk.Label(window, text="")
result.pack(pady=10)

window.mainloop()
