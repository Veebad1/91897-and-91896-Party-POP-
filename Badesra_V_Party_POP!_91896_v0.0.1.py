"""
Party POP!
Author: Veena Badesra
Achievement Standard: AS91896

PROGRAM PURPOSE:

Party POP! is a program that allows users to browse
and hire party equipment for events such as birthdays,
weddings, baby showers and cocktail parties.

INSTALLATION:

    1. Install Python 3.13 or later.
    2. Save the file as PartyPOP.py.
    3. Open the file in a Python editor like IDLE
    4. Click Run to start the program.

LIBRARIS:

    • tkinter

MINIMUM REQUIREMENTS:

    • Windows, macOS or Linux
    • Python 3.13 or later
    • Recommended screen resolution:
      1200 × 900 or higher

"""





import tkinter as tk


# Style of windows
window = tk.Tk()
window.title("Party POP!")
window.geometry("1200x900")
window.state("zoomed")
window.bind("<Escape>", lambda event: window.attributes("-fullscreen", False))
window.minsize(400, 400)
window.configure(bg="pink")          

#Nav Bar - to navigate around the program

nav_bar = tk.Frame(window, bg="floral white", height=50)
nav_bar.pack(fill="x")

# Buttons - to use the nav bar
home_btn = tk.Button(nav_bar, text="Home", bg="hot pink", fg="white",
                     bd=0, font=("Arial", 12, "bold"))
home_btn.pack(side="left", padx=20, pady=10)

parties_btn = tk.Button(nav_bar, text="Parties", bg="hot pink", fg="white",
                        bd=0, font=("Arial", 12, "bold"))
parties_btn.pack(side="left", padx=20)

games_btn = tk.Button(nav_bar, text="Games", bg="hot pink", fg="white",
                      bd=0, font=("Arial", 12, "bold"))
games_btn.pack(side="left", padx=20)

contact_btn = tk.Button(nav_bar, text="Contact", bg="hot pink", fg="white",
                        bd=0, font=("Arial", 12, "bold"))
contact_btn.pack(side="left", padx=20)

# Greeting - greets the customer
greeting = tk.Label(
    window,
    text="Welcome to Party POP!",
    font=("Arial", 14),
    fg="floral white",
    bg="pink"
)
greeting.pack(pady=20)

window.mainloop()
