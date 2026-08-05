import tkinter as tk

def make_labels():
    try:
        count = int(entry.get())
        # Clear any previous labels (optional: destroy existing ones)
        for widget in label_frame.winfo_children():
            widget.destroy()
        
        for i in range(count):
            tk.Label(label_frame, text="Hello World").pack()
    except ValueError:
        # If invalid number, show error in a label
        for widget in label_frame.winfo_children():
            widget.destroy()
        tk.Label(label_frame, text="Please enter a valid number.", fg="red").pack()

window = tk.Tk()
window.title("Many Labels")
window.geometry("300x400")

tk.Label(window, text="How many 'Hello World' labels?").pack(pady=(10, 0))
entry = tk.Entry(window)
entry.pack()

tk.Button(window, text="Create Labels", command=make_labels).pack(pady=10)

# Frame to hold the dynamic labels (makes it easier to clear them)
label_frame = tk.Frame(window)
label_frame.pack(fill="both", expand=True)

window.mainloop()
