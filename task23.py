import tkinter as tk

def add_item():
    item = entry.get()
    listbox.insert(tk.END, item)
    entry.delete(0, tk.END)

def clear_all():
    listbox.delete(0, tk.END)

window = tk.Tk()
window.title("Shopping List")
window.geometry("400x350")

entry = tk.Entry(window)
entry.pack(pady=10)

tk.Button(window, text="Add", command=add_item).pack()

tk.Button(window, text="Clear all", command=clear_all).pack(pady=5)

listbox = tk.Listbox(window, width=30, height=10)
listbox.pack(pady=10)

window.mainloop()
