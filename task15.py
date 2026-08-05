import tkinter as tk

def check_password():
    name = name_box.get()
    password = password_box.get()

    if password == "eggs2026":
        status.config(text=f"Welcome, {name}!", fg="green")
    else:
        status.config(text="Try harder.", fg="red")

window = tk.Tk()
window.title("Welcome Login")
window.geometry("350x220")

tk.Label(window, text="First Name").pack()

name_box = tk.Entry(window)
name_box.pack()

tk.Label(window, text="Password").pack()

password_box = tk.Entry(window, show="*")
password_box.pack()

tk.Button(window, text="Log in", command=check_password).pack(pady=10)

status = tk.Label(window, text="")
status.pack()

window.mainloop()
