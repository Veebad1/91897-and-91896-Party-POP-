import tkinter as tk

def calculate():
    price = float(price_box.get())
    gst = price * 0.15
    total = price + gst

    gst_label.config(text=f"GST: ${gst:.2f}")
    total_label.config(text=f"Total: ${total:.2f}")

window = tk.Tk()
window.title("GST Calculator")
window.geometry("350x220")

tk.Label(window, text="Price excluding GST").pack()

price_box = tk.Entry(window)
price_box.pack()

tk.Button(window, text="Calculate", command=calculate).pack(pady=10)

gst_label = tk.Label(window, text="")
gst_label.pack()

total_label = tk.Label(window, text="")
total_label.pack()

window.mainloop()
