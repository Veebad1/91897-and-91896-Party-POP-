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

tables1_image = tk.PhotoImage(file="images/tables1.png")
tables2_image = tk.PhotoImage(file="images/tables2.png")
tables3_image = tk.PhotoImage(file="images/tables3.png")
tables4_image = tk.PhotoImage(file="images/tables4.png")


chairs1_image = tk.PhotoImage(file="images/chairs1.png")
chairs2_image = tk.PhotoImage(file="images/chairs2.png")
chairs3_image = tk.PhotoImage(file="images/chairs3.png")
chairs4_image = tk.PhotoImage(file="images/chairs4.png")

glassware1_image = tk.PhotoImage(file="images/glassware1.png")
glassware2_image = tk.PhotoImage(file="images/glassware2.png")
glassware3_image = tk.PhotoImage(file="images/glassware3.png")
glassware4_image = tk.PhotoImage(file="images/glassware4.png")

crockery1_image = tk.PhotoImage(file="images/crockery1.png")
crockery2_image = tk.PhotoImage(file="images/crockery2.png")
crockery3_image = tk.PhotoImage(file="images/crockery3.png")
crockery4_image = tk.PhotoImage(file="images/crockery4.png")

crockery1_image = tk.PhotoImage(file="images/crockery1.png")
crockery2_image = tk.PhotoImage(file="images/crockery2.png")
crockery3_image = tk.PhotoImage(file="images/crockery3.png")
crockery4_image = tk.PhotoImage(file="images/crockery4.png")

cutlery1_image = tk.PhotoImage(file="images/cutlery1.png")
cutlery2_image = tk.PhotoImage(file="images/cutlery2.png")
cutlery3_image = tk.PhotoImage(file="images/cutlery3.png")
cutlery4_image = tk.PhotoImage(file="images/cutlery4.png")

balloons1_image = tk.PhotoImage(file="images/balloons1.png")
balloons2_image = tk.PhotoImage(file="images/balloons2.png")
balloons3_image = tk.PhotoImage(file="images/balloons3.png")
balloons4_image = tk.PhotoImage(file="images/balloons4.png")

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

tables_page = tk.Frame(window, bg="pink")
chairs_page = tk.Frame(window, bg="pink")
glassware_page = tk.Frame(window, bg="pink")
crockery_page = tk.Frame(window, bg="pink")
cutlery_page = tk.Frame(window, bg="pink")
balloons_page = tk.Frame(window, bg="pink")

table1_page = tk.Frame(window, bg="pink")
table2_page = tk.Frame(window, bg="pink")
table3_page = tk.Frame(window, bg="pink")
table4_page = tk.Frame(window, bg="pink")

chairs1_page = tk.Frame(window, bg="pink")
chairs2_page = tk.Frame(window, bg="pink")
chairs3_page = tk.Frame(window, bg="pink")
chairs4_page = tk.Frame(window, bg="pink")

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

tk.Button(
    products,
    image=tables_image,
    bg="pink",
    bd=0,
    activebackground="pink",
    command=lambda: show_page(tables_page)
).grid(row=0, column=0, padx=20, pady=10)


tk.Button(
    products,
    image=chairs_image,
    bg="pink",
    bd=0,
    activebackground="pink",
    command=lambda: show_page(chairs_page)
).grid(row=0, column=1, padx=20, pady=10)


tk.Button(
    products,
    image=glassware_image,
    bg="pink",
    bd=0,
    activebackground="pink",
    command=lambda: show_page(glassware_page)
).grid(row=0, column=2, padx=20, pady=10)


tk.Button(
    products,
    image=crockery_image,
    bg="pink",
    bd=0,
    activebackground="pink",
    command=lambda: show_page(crockery_page)
).grid(row=2, column=0, padx=20, pady=10)


tk.Button(
    products,
    image=cutlery_image,
    bg="pink",
    bd=0,
    activebackground="pink",
    command=lambda: show_page(cutlery_page)
).grid(row=2, column=1, padx=20, pady=10)


tk.Button(
    products,
    image=balloons_image,
    bg="pink",
    bd=0,
    activebackground="pink",
    command=lambda: show_page(balloons_page)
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

# TABLES PAGE 

tk.Label(
    tables_page,
    text="Tables",
    font=("Arial", 28, "bold"),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Label(
    tables_page,
    image=tables_image,
    bg="pink"
).pack()

tk.Label(
    tables_page,
    text="Price: $10 per table per day\n\nPerfect for birthdays, weddings and events.",
    font=("Arial",16),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Button(
    tables_page,
    text="← Back",
    font=("Arial", 12, "bold"),
    bg="hot pink",
    fg="white",
    command=lambda: show_page(parties_page)
).place(x=20, y=20)


# CHAIRS PAGE 

tk.Label(
    chairs_page,
    text="Chairs",
    font=("Arial",28,"bold"),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Label(chairs_page,image=chairs_image,bg="pink").pack()

tk.Label(
    chairs_page,
    text="Price: $3 per chair per day\n\nComfortable white folding chairs.",
    font=("Arial",16),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Button(
    tables_page,
    text="← Back",
    font=("Arial", 12, "bold"),
    bg="hot pink",
    fg="white",
    command=lambda: show_page(parties_page)
).place(x=20, y=20)


# GLASSWARE PAGE 

tk.Label(
    glassware_page,
    text="Glassware",
    font=("Arial",28,"bold"),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Label(glassware_page,image=glassware_image,bg="pink").pack()

tk.Label(
    glassware_page,
    text="Price: $1 per glass\n\nWine glasses, champagne flutes and tumblers.",
    font=("Arial",16),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Button(
    tables_page,
    text="← Back",
    font=("Arial", 12, "bold"),
    bg="hot pink",
    fg="white",
    command=lambda: show_page(parties_page)
).place(x=20, y=20)


# CROCKERY PAGE

tk.Label(
    crockery_page,
    text="Crockery",
    font=("Arial",28,"bold"),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Label(crockery_page,image=crockery_image,bg="pink").pack()

tk.Label(
    crockery_page,
    text="Price: $1.50 per item\n\nDinner plates, bowls and side plates.",
    font=("Arial",16),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Button(
    tables_page,
    text="← Back",
    font=("Arial", 12, "bold"),
    bg="hot pink",
    fg="white",
    command=lambda: show_page(parties_page)
).place(x=20, y=20)


#  CUTLERY PAGE 

tk.Label(
    cutlery_page,
    text="Cutlery",
    font=("Arial",28,"bold"),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Label(cutlery_page,image=cutlery_image,bg="pink").pack()

tk.Label(
    cutlery_page,
    text="Price: $0.50 per item\n\nForks, knives and spoons available.",
    font=("Arial",16),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Button(
    tables_page,
    text="← Back",
    font=("Arial", 12, "bold"),
    bg="hot pink",
    fg="white",
    command=lambda: show_page(parties_page)
).place(x=20, y=20)


# PARTY DECORATIONS PAGE

tk.Label(
    balloons_page,
    text="Party Decorations",
    font=("Arial",28,"bold"),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Label(balloons_page,image=balloons_image,bg="pink").pack()

tk.Label(
    balloons_page,
    text="Price: From $5\n\nBalloons and party decorations for every celebration.",
    font=("Arial",16),
    bg="pink",
    fg="white"
).pack(pady=20)

tk.Button(
    tables_page,
    text="← Back",
    font=("Arial", 12, "bold"),
    bg="hot pink",
    fg="white",
    command=lambda: show_page(parties_page)
).place(x=20, y=20)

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
def show_page(page):
    pages = [
        home_page,
        parties_page,
        contact_page,
        tables_page,
        chairs_page,
        glassware_page,
        crockery_page,
        cutlery_page,
        balloons_page
    ]

    for p in pages:
        p.pack_forget()

    page.pack(fill="both", expand=True)


window.mainloop()
