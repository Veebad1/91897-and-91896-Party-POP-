"""
Party POP!
Author: Veena Badesra
Achievement Standard: AS91896

PROGRAM PURPOSE:

Party POP! allows customers to browse and hire party equipment
for birthdays, weddings, baby showers and cocktail parties.

LIBRARIES:

    • tkinter

MINIMUM REQUIREMENTS:

    • Windows, macOS or Linux
    • Python 3.13 or later
    • Recommended screen resolution: 1200 x 900 or higher
"""

import tkinter as tk
from tkinter import messagebox


# WINDOW


window = tk.Tk()
window.title("Party POP!")
window.geometry("1200x900")
window.state("zoomed")
window.minsize(900, 700)
window.configure(bg="pink")



# LOAD IMAGES


# Category images
tables_image = tk.PhotoImage(file="images/tables.png")
chairs_image = tk.PhotoImage(file="images/chairs.png")
glassware_image = tk.PhotoImage(file="images/glassware.png")
crockery_image = tk.PhotoImage(file="images/crockery.png")
cutlery_image = tk.PhotoImage(file="images/cutlery.png")
balloons_image = tk.PhotoImage(file="images/balloons.png")


# Table images
tables1_image = tk.PhotoImage(file="images/tables1.png")
tables2_image = tk.PhotoImage(file="images/tables2.png")
tables3_image = tk.PhotoImage(file="images/tables3.png")
tables4_image = tk.PhotoImage(file="images/tables4.png")


# Chair images
chairs1_image = tk.PhotoImage(file="images/chairs1.png")
chairs2_image = tk.PhotoImage(file="images/chairs2.png")
chairs3_image = tk.PhotoImage(file="images/chairs3.png")
chairs4_image = tk.PhotoImage(file="images/chairs4.png")


# Glassware images
glassware1_image = tk.PhotoImage(file="images/glassware1.png")
glassware2_image = tk.PhotoImage(file="images/glassware2.png")
glassware3_image = tk.PhotoImage(file="images/glassware3.png")
glassware4_image = tk.PhotoImage(file="images/glassware4.png")


# Crockery images
crockery1_image = tk.PhotoImage(file="images/crockery1.png")
crockery2_image = tk.PhotoImage(file="images/crockery2.png")
crockery3_image = tk.PhotoImage(file="images/crockery3.png")
crockery4_image = tk.PhotoImage(file="images/crockery4.png")


# Cutlery images
cutlery1_image = tk.PhotoImage(file="images/cutlery1.png")
cutlery2_image = tk.PhotoImage(file="images/cutlery2.png")
cutlery3_image = tk.PhotoImage(file="images/cutlery3.png")
cutlery4_image = tk.PhotoImage(file="images/cutlery4.png")


# Balloon and decoration images
balloons1_image = tk.PhotoImage(file="images/balloons1.png")
balloons2_image = tk.PhotoImage(file="images/balloons2.png")
balloons3_image = tk.PhotoImage(file="images/balloons3.png")
balloons4_image = tk.PhotoImage(file="images/balloons4.png")



# PRODUCT INFORMATION


products = {
    "Tables": [
        {
            "name": "Rectangle Banquet Table",
            "image": tables1_image,
            "price": 15.00,
            "description": "A long rectangle table suitable for meals, gifts and displays."
        },
        {
            "name": "Round Function Table",
            "image": tables2_image,
            "price": 18.00,
            "description": "A round table suitable for weddings, dinners and formal events."
        },
        {
            "name": "Round Folding Table",
            "image": tables3_image,
            "price": 16.00,
            "description": "A lightweight round table that is easy to transport and arrange."
        },
        {
            "name": "Small Round Table",
            "image": tables4_image,
            "price": 12.00,
            "description": "A smaller table suitable for cakes, presents and decorations."
        }
    ],

    "Chairs": [
        {
            "name": "Black Bar Stool",
            "image": chairs1_image,
            "price": 8.00,
            "description": "A tall black stool suitable for cocktail parties and bar tables."
        },
        {
            "name": "Industrial Bar Stool",
            "image": chairs2_image,
            "price": 7.50,
            "description": "A simple industrial-style stool for casual parties and events."
        },
        {
            "name": "White Folding Chair",
            "image": chairs3_image,
            "price": 4.00,
            "description": "A classic white folding chair suitable for weddings and parties."
        },
        {
            "name": "Padded Folding Chair",
            "image": chairs4_image,
            "price": 5.00,
            "description": "A comfortable folding chair suitable for longer events."
        }
    ],

    "Glassware": [
        {
            "name": "Champagne Glass",
            "image": glassware1_image,
            "price": 1.50,
            "description": "A tall champagne glass suitable for weddings and celebrations."
        },
        {
            "name": "Stemless Wine Glass",
            "image": glassware2_image,
            "price": 1.20,
            "description": "A modern stemless glass suitable for wine and cold drinks."
        },
        {
            "name": "Water Tumbler",
            "image": glassware3_image,
            "price": 1.00,
            "description": "A simple glass tumbler suitable for water, juice and soft drinks."
        },
        {
            "name": "Cocktail Glass",
            "image": glassware4_image,
            "price": 1.80,
            "description": "A stylish cocktail glass suitable for formal and themed events."
        }
    ],

    "Crockery": [
        {
            "name": "Dinner Plate",
            "image": crockery1_image,
            "price": 1.50,
            "description": "A white dinner plate suitable for main meals."
        },
        {
            "name": "Serving Platter",
            "image": crockery2_image,
            "price": 3.00,
            "description": "A rectangular serving platter suitable for snacks and desserts."
        },
        {
            "name": "Serving Bowl",
            "image": crockery3_image,
            "price": 2.50,
            "description": "A white serving bowl suitable for salads, snacks and side dishes."
        },
        {
            "name": "Gravy Boat and Saucer",
            "image": crockery4_image,
            "price": 3.50,
            "description": "A gravy boat and saucer suitable for formal meals."
        }
    ],

    "Cutlery": [
        {
            "name": "Silver Cutlery Set",
            "image": cutlery1_image,
            "price": 2.00,
            "description": "A complete silver cutlery set for one guest."
        },
        {
            "name": "Gold Cutlery Set",
            "image": cutlery2_image,
            "price": 3.00,
            "description": "An elegant gold cutlery set suitable for formal events."
        },
        {
            "name": "Dessert Spoon",
            "image": cutlery3_image,
            "price": 0.50,
            "description": "A polished dessert spoon available individually."
        },
        {
            "name": "Cake Server",
            "image": cutlery4_image,
            "price": 2.50,
            "description": "A cake server suitable for birthdays, weddings and celebrations."
        }
    ],

    "Party Decorations": [
        {
            "name": "Pink Balloon Set",
            "image": balloons1_image,
            "price": 8.00,
            "description": "A set of pink balloons suitable for birthdays and baby showers."
        },
        {
            "name": "Balloon Pump",
            "image": balloons2_image,
            "price": 10.00,
            "description": "An electric balloon pump that makes decorating faster."
        },
        {
            "name": "Colourful Balloon Bundle",
            "image": balloons3_image,
            "price": 12.00,
            "description": "A colourful balloon bundle suitable for any celebration."
        },
        {
            "name": "Pastel Balloon Garland",
            "image": balloons4_image,
            "price": 20.00,
            "description": "A pastel balloon garland suitable for photo walls and displays."
        }
    ]
}



# PAGES


home_page = tk.Frame(window, bg="pink")
parties_page = tk.Frame(window, bg="pink")
contact_page = tk.Frame(window, bg="pink")

tables_page = tk.Frame(window, bg="pink")
chairs_page = tk.Frame(window, bg="pink")
glassware_page = tk.Frame(window, bg="pink")
crockery_page = tk.Frame(window, bg="pink")
cutlery_page = tk.Frame(window, bg="pink")
decorations_page = tk.Frame(window, bg="pink")

product_page = tk.Frame(window, bg="pink")
booking_page = tk.Frame(window, bg="pink")
confirmation_page = tk.Frame(window, bg="pink")


category_pages = {
    "Tables": tables_page,
    "Chairs": chairs_page,
    "Glassware": glassware_page,
    "Crockery": crockery_page,
    "Cutlery": cutlery_page,
    "Party Decorations": decorations_page
}


all_pages = [
    home_page,
    parties_page,
    contact_page,
    tables_page,
    chairs_page,
    glassware_page,
    crockery_page,
    cutlery_page,
    decorations_page,
    product_page,
    booking_page,
    confirmation_page
]


# Stores the product currently selected
selected_product = None
selected_category = None



# PAGE FUNCTIONS


def show_page(page):
    """Hide every page and display the chosen page."""

    for current_page in all_pages:
        current_page.pack_forget()

    page.pack(fill="both", expand=True)


def clear_page(page):
    """Remove all widgets from a page."""

    for widget in page.winfo_children():
        widget.destroy()


def create_back_button(page, command):
    """Create a Back button in the top-left corner."""

    tk.Button(
        page,
        text="← Back",
        font=("Arial", 12, "bold"),
        bg="hot pink",
        fg="white",
        activebackground="deep pink",
        activeforeground="white",
        bd=0,
        padx=15,
        pady=8,
        command=command
    ).place(x=20, y=20)



# NAVIGATION BAR


nav_bar = tk.Frame(window, bg="floral white", height=60)
nav_bar.pack(fill="x")

button_frame = tk.Frame(nav_bar, bg="floral white")
button_frame.pack(expand=True)


def create_navigation_button(text, page):
    button = tk.Button(
        button_frame,
        text=text,
        font=("Arial", 12, "bold"),
        bg="hot pink",
        fg="white",
        activebackground="deep pink",
        activeforeground="white",
        bd=0,
        padx=15,
        pady=8,
        command=lambda: show_page(page)
    )

    button.pack(side="left", padx=25, pady=10)


create_navigation_button("Home", home_page)
create_navigation_button("Parties", parties_page)
create_navigation_button("Contact", contact_page)



# HOME PAGE


tk.Label(
    home_page,
    text="Welcome to Party POP!",
    font=("Arial", 32, "bold"),
    fg="white",
    bg="pink"
).pack(pady=(70, 25))


tk.Label(
    home_page,
    text=(
        "Party POP! is a party hire app where customers can browse and "
        "hire equipment for birthdays, weddings, baby showers and cocktail "
        "parties.\n\n"
        "We provide tables, chairs, glassware, crockery, cutlery and party "
        "decorations. Customers must be at least 18 years old to hire equipment."
    ),
    font=("Arial", 18),
    fg="white",
    bg="pink",
    justify="center",
    wraplength=850
).pack(pady=20)


tk.Button(
    home_page,
    text="Browse Party Equipment",
    font=("Arial", 15, "bold"),
    bg="hot pink",
    fg="white",
    activebackground="deep pink",
    activeforeground="white",
    bd=0,
    padx=20,
    pady=12,
    command=lambda: show_page(parties_page)
).pack(pady=30)



# PARTIES PAGE


tk.Label(
    parties_page,
    text="Party Equipment",
    font=("Arial", 30, "bold"),
    fg="white",
    bg="pink"
).pack(pady=35)


category_frame = tk.Frame(parties_page, bg="pink")
category_frame.pack(pady=10)


categories = [
    ("Tables", tables_image),
    ("Chairs", chairs_image),
    ("Glassware", glassware_image),
    ("Crockery", crockery_image),
    ("Cutlery", cutlery_image),
    ("Party Decorations", balloons_image)
]


for index, (category_name, category_image) in enumerate(categories):
    row = (index // 3) * 2
    column = index % 3

    tk.Button(
        category_frame,
        image=category_image,
        bg="pink",
        activebackground="pink",
        bd=0,
        cursor="hand2",
        command=lambda name=category_name: show_page(category_pages[name])
    ).grid(row=row, column=column, padx=30, pady=(10, 5))

    tk.Label(
        category_frame,
        text=category_name,
        font=("Arial", 15, "bold"),
        fg="white",
        bg="pink"
    ).grid(row=row + 1, column=column, pady=(0, 20))



# CATEGORY PAGE FUNCTION


def create_category_page(category_name):
    page = category_pages[category_name]

    create_back_button(
        page,
        lambda: show_page(parties_page)
    )

    tk.Label(
        page,
        text=category_name,
        font=("Arial", 30, "bold"),
        fg="white",
        bg="pink"
    ).pack(pady=40)

    product_frame = tk.Frame(page, bg="pink")
    product_frame.pack(pady=10)

    for index, product in enumerate(products[category_name]):
        row = (index // 2) * 3
        column = index % 2

        tk.Button(
            product_frame,
            image=product["image"],
            bg="pink",
            activebackground="pink",
            bd=0,
            cursor="hand2",
            command=lambda item=product, category=category_name:
                open_product(item, category)
        ).grid(row=row, column=column, padx=50, pady=(10, 5))

        tk.Label(
            product_frame,
            text=product["name"],
            font=("Arial", 15, "bold"),
            fg="white",
            bg="pink"
        ).grid(row=row + 1, column=column)

        tk.Label(
            product_frame,
            text=f"${product['price']:.2f} each per day",
            font=("Arial", 13),
            fg="white",
            bg="pink"
        ).grid(row=row + 2, column=column, pady=(0, 25))


for category in category_pages:
    create_category_page(category)



# PRODUCT PAGE


def open_product(product, category_name):
    global selected_product
    global selected_category

    selected_product = product
    selected_category = category_name

    clear_page(product_page)

    create_back_button(
        product_page,
        lambda: show_page(category_pages[selected_category])
    )

    tk.Label(
        product_page,
        text=product["name"],
        font=("Arial", 30, "bold"),
        fg="white",
        bg="pink"
    ).pack(pady=(45, 20))

    tk.Label(
        product_page,
        image=product["image"],
        bg="pink"
    ).pack(pady=10)

    tk.Label(
        product_page,
        text=product["description"],
        font=("Arial", 17),
        fg="white",
        bg="pink",
        justify="center",
        wraplength=700
    ).pack(pady=20)

    tk.Label(
        product_page,
        text=f"Price: ${product['price']:.2f} each per day",
        font=("Arial", 18, "bold"),
        fg="white",
        bg="pink"
    ).pack(pady=10)

    tk.Button(
        product_page,
        text="Hire Now",
        font=("Arial", 15, "bold"),
        bg="hot pink",
        fg="white",
        activebackground="deep pink",
        activeforeground="white",
        bd=0,
        padx=25,
        pady=12,
        command=open_booking_form
    ).pack(pady=25)

    show_page(product_page)



# BOOKING FORM


def create_form_label(parent, text, row):
    tk.Label(
        parent,
        text=text,
        font=("Arial", 13, "bold"),
        fg="white",
        bg="pink",
        anchor="e",
        width=16
    ).grid(row=row, column=0, padx=10, pady=8)


def create_form_entry(parent, row):
    entry = tk.Entry(
        parent,
        font=("Arial", 13),
        width=30
    )

    entry.grid(row=row, column=1, padx=10, pady=8)

    return entry


def open_booking_form():
    clear_page(booking_page)

    create_back_button(
        booking_page,
        lambda: show_page(product_page)
    )

    tk.Label(
        booking_page,
        text="Equipment Hire Form",
        font=("Arial", 28, "bold"),
        fg="white",
        bg="pink"
    ).pack(pady=(40, 10))

    tk.Label(
        booking_page,
        text=f"Booking: {selected_product['name']}",
        font=("Arial", 17, "bold"),
        fg="white",
        bg="pink"
    ).pack(pady=10)

    form_frame = tk.Frame(booking_page, bg="pink")
    form_frame.pack(pady=15)

    create_form_label(form_frame, "Full name:", 0)
    name_entry = create_form_entry(form_frame, 0)

    create_form_label(form_frame, "Age:", 1)
    age_entry = create_form_entry(form_frame, 1)

    create_form_label(form_frame, "Phone number:", 2)
    phone_entry = create_form_entry(form_frame, 2)

    create_form_label(form_frame, "Email address:", 3)
    email_entry = create_form_entry(form_frame, 3)

    create_form_label(form_frame, "Quantity:", 4)
    quantity_entry = create_form_entry(form_frame, 4)

    create_form_label(form_frame, "Hire date:", 5)
    hire_date_entry = create_form_entry(form_frame, 5)

    create_form_label(form_frame, "Return date:", 6)
    return_date_entry = create_form_entry(form_frame, 6)

    tk.Label(
        booking_page,
        text="Enter dates as DD/MM/YYYY",
        font=("Arial", 11),
        fg="white",
        bg="pink"
    ).pack()

    tk.Button(
        booking_page,
        text="Submit Booking",
        font=("Arial", 14, "bold"),
        bg="hot pink",
        fg="white",
        activebackground="deep pink",
        activeforeground="white",
        bd=0,
        padx=20,
        pady=10,
        command=lambda: submit_booking(
            name_entry,
            age_entry,
            phone_entry,
            email_entry,
            quantity_entry,
            hire_date_entry,
            return_date_entry
        )
    ).pack(pady=20)

    show_page(booking_page)



# FORM VALIDATION AND SUBMISSION

def submit_booking(
    name_entry,
    age_entry,
    phone_entry,
    email_entry,
    quantity_entry,
    hire_date_entry,
    return_date_entry
):
    name = name_entry.get().strip()
    age_text = age_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    quantity_text = quantity_entry.get().strip()
    hire_date = hire_date_entry.get().strip()
    return_date = return_date_entry.get().strip()

    # Check all fields are completed
    if (
        name == ""
        or age_text == ""
        or phone == ""
        or email == ""
        or quantity_text == ""
        or hire_date == ""
        or return_date == ""
    ):
        messagebox.showerror(
            "Missing Information",
            "Please complete every field."
        )
        return

    # Check age
    try:
        age = int(age_text)
    except ValueError:
        messagebox.showerror(
            "Invalid Age",
            "Age must be a whole number."
        )
        return

    if age < 18:
        messagebox.showerror(
            "Age Requirement",
            "You must be at least 18 years old to hire equipment."
        )
        return

    # Check quantity
    try:
        quantity = int(quantity_text)
    except ValueError:
        messagebox.showerror(
            "Invalid Quantity",
            "Quantity must be a whole number."
        )
        return

    if quantity <= 0:
        messagebox.showerror(
            "Invalid Quantity",
            "Quantity must be greater than zero."
        )
        return

    # Check email
    if "@" not in email or "." not in email:
        messagebox.showerror(
            "Invalid Email",
            "Please enter a valid email address."
        )
        return

    total_price = selected_product["price"] * quantity

    # SUCCESS MESSAGE
    messagebox.showinfo(
        "Booking Successful",
        f" Thank you, {name}!\n\n"
        f"Your booking for\n"
        f"{selected_product['name']}\n\n"
        f"has been submitted successfully!\n\n"
        f"Estimated Total: ${total_price:.2f}"
    )

    show_confirmation(
        name,
        phone,
        email,
        quantity,
        hire_date,
        return_date,
        total_price
    )

# CONFIRMATION PAGE


def show_confirmation(
    name,
    phone,
    email,
    quantity,
    hire_date,
    return_date,
    total_price
):
    clear_page(confirmation_page)

    tk.Label(
        confirmation_page,
        text="Booking Submitted!",
        font=("Arial", 30, "bold"),
        fg="white",
        bg="pink"
    ).pack(pady=(60, 25))

    confirmation_text = (
        f"Thank you, {name}!\n\n"
        f"Product: {selected_product['name']}\n"
        f"Quantity: {quantity}\n"
        f"Hire date: {hire_date}\n"
        f"Return date: {return_date}\n"
        f"Phone: {phone}\n"
        f"Email: {email}\n\n"
        f"Estimated price per day: ${total_price:.2f}"
    )

    tk.Label(
        confirmation_page,
        text=confirmation_text,
        font=("Arial", 17),
        fg="white",
        bg="pink",
        justify="center"
    ).pack(pady=20)

    tk.Button(
        confirmation_page,
        text="Back to Parties",
        font=("Arial", 14, "bold"),
        bg="hot pink",
        fg="white",
        activebackground="deep pink",
        activeforeground="white",
        bd=0,
        padx=20,
        pady=10,
        command=lambda: show_page(parties_page)
    ).pack(pady=25)



# CONTACT PAGE


tk.Label(
    contact_page,
    text="Contact Us",
    font=("Arial", 30, "bold"),
    fg="white",
    bg="pink"
).pack(pady=(35, 15))


tk.Label(
    contact_page,
    text="""Help - Frequently Asked Questions

How do I book equipment?
Go to the Parties page and choose a category. Select the equipment you
would like to hire, click "Hire Now", complete the form and submit it.

How do I return equipment?
Return the hired equipment to our store by the return date entered
on your booking form.

Need more help?

Phone: 09 123 4567
Email: info@partypop.co.nz

Business Hours
Monday - Friday: 9:00 am - 5:00 pm
Saturday: 10:00 am - 2:00 pm
Sunday: Closed

Address
123 Party Lane
Auckland 1010

Thank you for choosing Party POP!""",
    font=("Arial", 15),
    fg="white",
    bg="pink",
    justify="center",
    wraplength=750
).pack(pady=10)






show_page(home_page)

window.mainloop()
