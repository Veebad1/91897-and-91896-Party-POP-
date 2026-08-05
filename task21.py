import tkinter as tk

def countdown():
    output = ""

    for i in range(10, 0, -1):
        output += str(i) + "\n"

    output += "Blast off!"

    result.config(text=output)

window = tk.Tk()
window.title("Countdown")
window.geometry("300x350")

tk.Button(window, text="Countdown", command=countdown).pack(pady=10)

result = tk.Label(window, text="")
result.pack()

window.mainloop()
