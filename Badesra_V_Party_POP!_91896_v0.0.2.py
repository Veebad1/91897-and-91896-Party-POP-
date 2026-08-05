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

LIBRARIES:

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


# Function to change pages
def show_page(page):
    home_page.pack_forget()
    parties_page.pack_forget()
    games_page.pack_forget()
    contact_page.pack_forget()

    page.pack(fill="both", expand=True)


# Nav Bar - to navigate around the program
nav_bar = tk.Frame(window, bg="floral white", height=50)
nav_bar.pack(fill="x")

# Frame to centre the buttons
button_frame = tk.Frame(nav_bar, bg="floral white")
button_frame.pack(expand=True)


# Pages
home_page = tk.Frame(window, bg="pink")
parties_page = tk.Frame(window, bg="pink")
games_page = tk.Frame(window, bg="pink")
contact_page = tk.Frame(window, bg="pink")


# Home page
greeting = tk.Label(
    home_page,
    text="Welcome to Party POP!",
    font=("Arial", 24, "bold"),
    fg="floral white",
    bg="pink"
)
greeting.pack(pady=40)


# Parties page
party_label = tk.Label(
    parties_page,
    text="Party Equipment",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="pink"
)
party_label.pack(pady=40)


# Games page
games_label = tk.Label(
    games_page,
    text="Games",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="pink"
)
games_label.pack(pady=40)


# Contact page
contact_label = tk.Label(
    contact_page,
    text="Contact Us",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="pink"
)
contact_label.pack(pady=40)


# Buttons - to use the nav bar
home_btn = tk.Button(
    button_frame,
    text="Home",
    bg="hot pink",
    fg="white",
    bd=0,
    font=("Arial", 12, "bold"),
    command=lambda: show_page(home_page)
)
home_btn.pack(side="left", padx=20, pady=10)

parties_btn = tk.Button(
    button_frame,
    text="Parties",
    bg="hot pink",
    fg="white",
    bd=0,
    font=("Arial", 12, "bold"),
    command=lambda: show_page(parties_page)
)
parties_btn.pack(side="left", padx=20, pady=10)

games_btn = tk.Button(
    button_frame,
    text="Games",
    bg="hot pink",
    fg="white",
    bd=0,
    font=("Arial", 12, "bold"),
    command=lambda: show_page(games_page)
)
games_btn.pack(side="left", padx=20, pady=10)

contact_btn = tk.Button(
    button_frame,
    text="Contact",
    bg="hot pink",
    fg="white",
    bd=0,
    font=("Arial", 12, "bold"),
    command=lambda: show_page(contact_page)
)
contact_btn.pack(side="left", padx=20, pady=10)


# Show the Home page first
show_page(home_page)

window.mainloop()
