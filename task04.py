import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("My Favourite Quote")
window.geometry("400x150")

# First label: the quote
quote_label = tk.Label(
    window,
    text="Success is not final, failure is not fatal: It is the courage to continue that counts.",
    font=("Arial", 12),
    justify="center"
)
quote_label.pack(pady=(20, 5))

# Second label: the author (in italics)
author_label = tk.Label(
    window,
    text="— Winston S. Churchill",
    font=("Arial", 12, "italic"),
    fg="gray30"
)
author_label.pack()

# Run the application
window.mainloop()
