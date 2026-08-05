import tkinter as tk

def calculate():
    bill = float(bill_box.get())

    tip15 = bill * 0.15
    tip20 = bill * 0.20

    label15.config(text=f"15% Tip: ${tip15:.2f}")
    label20.config(text=f"20% Tip: ${tip20:.2f}")

window = tk.Tk()
window.title("Tipper")
window.geometry("350x220")

tk.Label(window, text="Restaurant bill total").pack()

bill_box = tk.Entry(window)
bill_box.pack()

tk.Button(window, text="Calculate", command=calculate).pack(pady=10)

label15 = tk.Label(window, text="")
label15.pack()

label20 = tk.Label(window, text="")
label20.pack()

window.mainloop()
