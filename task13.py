import tkinter as tk

def calculate():
    base_price = float(price_box.get())

    gst = base_price * 0.15
    total = base_price + gst + 120 + 450 + 680 + 200

    result.config(text=f"On-road price: ${total:.2f}")

window = tk.Tk()
window.title("Car Salesperson")
window.geometry("400x220")

tk.Label(window, text="Base car price").pack()

price_box = tk.Entry(window)
price_box.pack()

tk.Button(window, text="Calculate total", command=calculate).pack(pady=10)

result = tk.Label(window, text="")
result.pack()

window.mainloop()
