import tkinter as tk

def count():
    output = ""

    for i in range(2, 21, 2):
        output += str(i) + " "

    result.config(text=output)

window = tk.Tk()
window.title("Counting Label")
window.geometry("400x200")

tk.Button(window, text="Count to 20", command=count).pack(pady=20)

result = tk.Label(window, text="")
result.pack()

window.mainloop()
