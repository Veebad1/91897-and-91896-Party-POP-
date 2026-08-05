import tkinter as tk

def analyse():
    message = entry.get()

    label1.config(text=f"Your message has {len(message)} characters.")

    if "e" in message:
        label2.config(text="The letter 'e' IS in your message.")
    else:
        label2.config(text="The letter 'e' IS NOT in your message.")

window = tk.Tk()
window.title("Length Analyser")
window.geometry("450x250")

entry = tk.Entry(window, width=35)
entry.pack(pady=10)

tk.Button(window, text="Analyse", command=analyse).pack()

label1 = tk.Label(window, text="")
label1.pack(pady=5)

label2 = tk.Label(window, text="")
label2.pack()

window.mainloop()
