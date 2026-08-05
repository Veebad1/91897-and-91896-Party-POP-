import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("Joke Time")
window.geometry("300x150")

# First label: the question
question_label = tk.Label(
    window,
    text="What goes clip?",
    font=("Arial", 14)
)
question_label.pack(pady=(20, 10))

# Second label: the punchline
punchline_label = tk.Label(
    window,
    text="A one-legged horse.",
    font=("Arial", 12, "italic"),
    fg="darkred"
)
punchline_label.pack(pady=(0, 20))

# Run the application
window.mainloop()
