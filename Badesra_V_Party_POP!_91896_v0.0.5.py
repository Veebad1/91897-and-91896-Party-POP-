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


# Load images
tables_image = tk.PhotoImage(file="images/tables.png")
chairs_image = tk.PhotoImage(file="images/chairs.png")
glassware_image = tk.PhotoImage(file="images/glassware.png")
crockery_image = tk.PhotoImage(file="images/crockery.png")
cutlery_image = tk.PhotoImage(file="images/cutlery.png")
balloons_image = tk.PhotoImage(file="images/balloons.png")

# Function to change pages
def show_page(page):
    home_page.pack_forget()
    parties_page.pack_forget()
    contact_page.pack_forget()

    page.pack(fill="both", expand=True)


# Navigation Bar
nav_bar = tk.Frame(window, bg="floral white", height=50)
nav_bar.pack(fill="x")


# Centre navigation buttons
button_frame = tk.Frame(nav_bar, bg="floral white")
button_frame.pack(expand=True)


# Pages
home_page = tk.Frame(window, bg="pink")
parties_page = tk.Frame(window, bg="pink")
contact_page = tk.Frame(window, bg="pink")


# Home Page
greeting = tk.Label(
    home_page,
    text='''Welcome to Party POP!

    The purpose of my program is to create a party hire app
    where people can loan out party equipment, which includes birthday
    parties, cocktail parties, baby showers, and weddings. My app will
    provide tables and chairs, glassware, crockery, cutlery, and party
    products for hire. The way my app will decide the price of loaning out
    the equipment will be by the hour for tables and chairs, etc. Equipment
    like balloons will be a one-time purchase. My main audience is people
    aged 18 and over,as my program requires the customers to be over 18 to
    be able to hire the equipment.''',
    font=("Arial", 24, "bold"),
    fg="floral white",
    bg="pink"
)
greeting.pack(pady=40)


# Parties Page
party_label = tk.Label(
    parties_page,
    text="Party Equipment",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="pink"
)
party_label.pack(pady=20)


products = tk.Frame(parties_page, bg="pink")
products.pack(pady=20)


# Equipment images

tk.Label(
    products,
    image=tables_image,
    bg="pink"
).grid(row=0, column=0, padx=20, pady=10)


tk.Label(
    products,
    image=chairs_image,
    bg="pink"
).grid(row=0, column=1, padx=20, pady=10)


tk.Label(
    products,
    image=glassware_image,
    bg="pink"
).grid(row=0, column=2, padx=20, pady=10)


tk.Label(
    products,
    image=crockery_image,
    bg="pink"
).grid(row=2, column=0, padx=20, pady=10)


tk.Label(
    products,
    image=cutlery_image,
    bg="pink"
).grid(row=2, column=1, padx=20, pady=10)


tk.Label(
    products,
    image=balloons_image,
    bg="pink"
).grid(row=2, column=2, padx=20, pady=10)


# Equipment names

tk.Label(
    products,
    text="Tables",
    bg="pink",
    fg="white",
    font=("Arial", 14, "bold")
).grid(row=1, column=0)


tk.Label(
    products,
    text="Chairs",
    bg="pink",
    fg="white",
    font=("Arial", 14, "bold")
).grid(row=1, column=1)


tk.Label(
    products,
    text="Glassware",
    bg="pink",
    fg="white",
    font=("Arial", 14, "bold")
).grid(row=1, column=2)


tk.Label(
    products,
    text="Crockery",
    bg="pink",
    fg="white",
    font=("Arial", 14, "bold")
).grid(row=3, column=0)


tk.Label(
    products,
    text="Cutlery",
    bg="pink",
    fg="white",
    font=("Arial", 14, "bold")
).grid(row=3, column=1)


tk.Label(
    products,
    text="Party Decorations",
    bg="pink",
    fg="white",
    font=("Arial", 14, "bold")
).grid(row=3, column=2)


# Contact Page
contact_label = tk.Label(
    contact_page,
    text="Contact Us",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="pink"
)

contact_label = tk.Label(
    contact_page,
    text="Contact Us",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="pink"
)
contact_label.pack(pady=20)

contact_info = tk.Label(
    contact_page,
    text="""Help - Frequently Asked Questions

How do I book equipment?
Go to the Parties page and choose the equipment you would like to hire. Click "Book Now", complete the booking form, and submit it.

How do I return equipment?
Go to the Parties page and select the equipment you are returning. Click "Return Item", complete the return form, and then drop the equipment back to our store.

Need more help?

We'd love to help with your party!

Phone: 09 123 4567
Email: info@partypop.co.nz

Business Hours
Monday - Friday: 9:00 am - 5:00 pm
Saturday: 10:00 am - 2:00 pm
Sunday: Closed

Address
123 Party Lane
Auckland 1010
""",
    font=("Arial", 16),
    fg="white",
    bg="pink",
    justify="center",
    wraplength=700  
)
contact_info.pack(pady=20)

# Navigation Buttons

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


# Start on Home page
show_page(home_page)


window.mainloop()
