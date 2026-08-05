"""
Party POP!
Author: Veena Badesra
Achievement Standard: AS91896
Version: v0.0.08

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



# MAIN WINDOW


window = tk.Tk()
window.title("Party POP!")
window.geometry("1200x900")
window.state("zoomed")
window.minsize(900, 700)
window.configure(bg="pink")


# COLOURS AND FONTS


BACKGROUND_COLOUR = "pink"
BUTTON_COLOUR = "hot pink"
BUTTON_HOVER_COLOUR = "deep pink"
TEXT_COLOUR = "white"
NAVIGATION_COLOUR = "floral white"



# PAGE STORAGE


all_pages = []


def create_page():


    page = tk.Frame(
        window,
        bg=BACKGROUND_COLOUR
    )

    all_pages.append(page)

    return page


def show_page(page):


    for current_page in all_pages:
        current_page.pack_forget()

    page.pack(
        fill="both",
        expand=True
    )


def clear_page(page):


    for widget in page.winfo_children():
        widget.destroy()


# MAIN PAGES


home_page = create_page()
parties_page = create_page()
contact_page = create_page()


# These pages will be completed in Part 2
tables_page = create_page()
chairs_page = create_page()
glassware_page = create_page()
crockery_page = create_page()
cutlery_page = create_page()
decorations_page = create_page()


# These pages will be completed in Part 3
product_page = create_page()
booking_page = create_page()
confirmation_page = create_page()



# BACK BUTTON FUNCTION


def create_back_button(page, back_page):
    """
    Adds a Back button to the top-left corner.
    """

    back_button = tk.Button(
        page,
        text="← Back",
        font=("Arial", 12, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        activebackground=BUTTON_HOVER_COLOUR,
        activeforeground=TEXT_COLOUR,
        bd=0,
        padx=15,
        pady=8,
        cursor="hand2",
        command=lambda: show_page(back_page)
    )

    back_button.place(
        x=20,
        y=20
    )



# SCROLLABLE PAGE FUNCTION


def create_scrollable_area(page):
    """
    Creates a canvas, scrollbar and content frame.

    Widgets added to the returned content frame
    will be able to scroll vertically.
    """

    canvas = tk.Canvas(
        page,
        bg=BACKGROUND_COLOUR,
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        page,
        orient="vertical",
        command=canvas.yview
    )

    content_frame = tk.Frame(
        canvas,
        bg=BACKGROUND_COLOUR
    )

    canvas_window = canvas.create_window(
        (0, 0),
        window=content_frame,
        anchor="nw"
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    canvas.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    def update_scroll_region(event):
        canvas.configure(
            scrollregion=canvas.bbox("all")
        )

    content_frame.bind(
        "<Configure>",
        update_scroll_region
    )

    def resize_content(event):
        canvas.itemconfigure(
            canvas_window,
            width=event.width
        )

    canvas.bind(
        "<Configure>",
        resize_content
    )

    def mouse_wheel_scroll(event):
        canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )

    canvas.bind(
        "<Enter>",
        lambda event: canvas.bind_all(
            "<MouseWheel>",
            mouse_wheel_scroll
        )
    )

    canvas.bind(
        "<Leave>",
        lambda event: canvas.unbind_all(
            "<MouseWheel>"
        )
    )

    return content_frame



# NAVIGATION BAR


navigation_bar = tk.Frame(
    window,
    bg=NAVIGATION_COLOUR,
    height=60
)

navigation_bar.pack(
    fill="x"
)


navigation_buttons = tk.Frame(
    navigation_bar,
    bg=NAVIGATION_COLOUR
)

navigation_buttons.pack(
    expand=True
)


def create_navigation_button(button_text, page):
    """
    Creates a button for the navigation bar.
    """

    button = tk.Button(
        navigation_buttons,
        text=button_text,
        font=("Arial", 12, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        activebackground=BUTTON_HOVER_COLOUR,
        activeforeground=TEXT_COLOUR,
        bd=0,
        padx=18,
        pady=9,
        cursor="hand2",
        command=lambda: show_page(page)
    )

    button.pack(
        side="left",
        padx=25,
        pady=10
    )


create_navigation_button(
    "Home",
    home_page
)

create_navigation_button(
    "Parties",
    parties_page
)

create_navigation_button(
    "Contact",
    contact_page
)



# HOME PAGE


home_content = create_scrollable_area(
    home_page
)


tk.Label(
    home_content,
    text="Welcome to Party POP!",
    font=("Arial", 32, "bold"),
    fg=TEXT_COLOUR,
    bg=BACKGROUND_COLOUR
).pack(
    pady=(70, 25)
)


tk.Label(
    home_content,
    text=(
        "Party POP! is a party hire app where customers can browse "
        "and hire equipment for birthdays, weddings, baby showers "
        "and cocktail parties.\n\n"
        "We provide tables, chairs, glassware, crockery, cutlery "
        "and party decorations.\n\n"
        "Customers must be at least 18 years old to hire equipment."
    ),
    font=("Arial", 18),
    fg=TEXT_COLOUR,
    bg=BACKGROUND_COLOUR,
    justify="center",
    wraplength=850
).pack(
    padx=30,
    pady=20
)


tk.Button(
    home_content,
    text="Browse Party Equipment",
    font=("Arial", 15, "bold"),
    bg=BUTTON_COLOUR,
    fg=TEXT_COLOUR,
    activebackground=BUTTON_HOVER_COLOUR,
    activeforeground=TEXT_COLOUR,
    bd=0,
    padx=25,
    pady=12,
    cursor="hand2",
    command=lambda: show_page(parties_page)
).pack(
    pady=(25, 80)
)


# PARTIES PAGE PLACEHOLDER


tk.Label(
    parties_page,
    text="Party Equipment",
    font=("Arial", 30, "bold"),
    fg=TEXT_COLOUR,
    bg=BACKGROUND_COLOUR
).pack(
    pady=50
)


tk.Label(
    parties_page,
    text="The equipment categories will be added in Part 2.",
    font=("Arial", 17),
    fg=TEXT_COLOUR,
    bg=BACKGROUND_COLOUR
).pack(
    pady=20
)



# CONTACT PAGE


contact_content = create_scrollable_area(
    contact_page
)


tk.Label(
    contact_content,
    text="Contact Us",
    font=("Arial", 30, "bold"),
    fg=TEXT_COLOUR,
    bg=BACKGROUND_COLOUR
).pack(
    pady=(40, 20)
)


tk.Label(
    contact_content,
    text="""Help — Frequently Asked Questions

How do I book equipment?

Go to the Parties page and choose an equipment category.
Select the product you want, click "Hire Now", complete
the booking form and submit it.

How do I return equipment?

Return the hired equipment to our store by the return date
entered on your booking form.

Need more help?

Phone: 09 123 4567
Email: info@partypop.co.nz

Business Hours

Monday–Friday: 9:00 am–5:00 pm
Saturday: 10:00 am–2:00 pm
Sunday: Closed

Address

123 Party Lane
Auckland 1010

Thank you for choosing Party POP!""",
    font=("Arial", 15),
    fg=TEXT_COLOUR,
    bg=BACKGROUND_COLOUR,
    justify="center",
    wraplength=750
).pack(
    padx=30,
    pady=(10, 70)
)



# LOAD CATEGORY AND PRODUCT IMAGES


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

cutlery1_image = tk.PhotoImage(file="images/cutlery1.png")
cutlery2_image = tk.PhotoImage(file="images/cutlery2.png")
cutlery3_image = tk.PhotoImage(file="images/cutlery3.png")
cutlery4_image = tk.PhotoImage(file="images/cutlery4.png")

balloons1_image = tk.PhotoImage(file="images/balloons1.png")
balloons2_image = tk.PhotoImage(file="images/balloons2.png")
balloons3_image = tk.PhotoImage(file="images/balloons3.png")
balloons4_image = tk.PhotoImage(file="images/balloons4.png")



# PRODUCT DATA


product_data = {
    "Tables": [
        ("Rectangle Banquet Table", tables1_image, 15.00),
        ("Round Function Table", tables2_image, 18.00),
        ("Round Folding Table", tables3_image, 16.00),
        ("Small Round Table", tables4_image, 12.00)
    ],

    "Chairs": [
        ("Black Bar Stool", chairs1_image, 8.00),
        ("Industrial Bar Stool", chairs2_image, 7.50),
        ("White Folding Chair", chairs3_image, 4.00),
        ("Padded Folding Chair", chairs4_image, 5.00)
    ],

    "Glassware": [
        ("Champagne Glass", glassware1_image, 1.50),
        ("Stemless Wine Glass", glassware2_image, 1.20),
        ("Water Tumbler", glassware3_image, 1.00),
        ("Cocktail Glass", glassware4_image, 1.80)
    ],

    "Crockery": [
        ("Dinner Plate", crockery1_image, 1.50),
        ("Serving Platter", crockery2_image, 3.00),
        ("Serving Bowl", crockery3_image, 2.50),
        ("Gravy Boat and Saucer", crockery4_image, 3.50)
    ],

    "Cutlery": [
        ("Silver Cutlery Set", cutlery1_image, 2.00),
        ("Gold Cutlery Set", cutlery2_image, 3.00),
        ("Dessert Spoon", cutlery3_image, 0.50),
        ("Cake Server", cutlery4_image, 2.50)
    ],

    "Party Decorations": [
        ("Pink Balloon Set", balloons1_image, 8.00),
        ("Balloon Pump", balloons2_image, 10.00),
        ("Colourful Balloon Bundle", balloons3_image, 12.00),
        ("Pastel Balloon Garland", balloons4_image, 20.00)
    ]
}


category_pages = {
    "Tables": tables_page,
    "Chairs": chairs_page,
    "Glassware": glassware_page,
    "Crockery": crockery_page,
    "Cutlery": cutlery_page,
    "Party Decorations": decorations_page
}


# Party Page

clear_page(parties_page)

parties_content = create_scrollable_area(parties_page)

tk.Label(
    parties_content,
    text="Party Equipment",
    font=("Arial", 30, "bold"),
    fg=TEXT_COLOUR,
    bg=BACKGROUND_COLOUR
).pack(pady=(40, 20))


category_grid = tk.Frame(
    parties_content,
    bg=BACKGROUND_COLOUR
)

category_grid.pack(pady=20)


categories = [
    ("Tables", tables_image),
    ("Chairs", chairs_image),
    ("Glassware", glassware_image),
    ("Crockery", crockery_image),
    ("Cutlery", cutlery_image),
    ("Party Decorations", balloons_image)
]


for index, category in enumerate(categories):
    category_name = category[0]
    category_image = category[1]

    row = (index // 3) * 2
    column = index % 3

    tk.Button(
        category_grid,
        image=category_image,
        bg=BACKGROUND_COLOUR,
        activebackground=BACKGROUND_COLOUR,
        bd=0,
        cursor="hand2",
        command=lambda name=category_name:
            show_page(category_pages[name])
    ).grid(
        row=row,
        column=column,
        padx=35,
        pady=(10, 5)
    )

    tk.Label(
        category_grid,
        text=category_name,
        font=("Arial", 15, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).grid(
        row=row + 1,
        column=column,
        pady=(0, 25)
    )




# Category Page

def build_category_page(category_name):
    page = category_pages[category_name]

    clear_page(page)

    content = create_scrollable_area(page)

    tk.Button(
        content,
        text="← Back",
        font=("Arial", 12, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        activebackground=BUTTON_HOVER_COLOUR,
        activeforeground=TEXT_COLOUR,
        bd=0,
        padx=15,
        pady=8,
        cursor="hand2",
        command=lambda: show_page(parties_page)
    ).place(x=20, y=20)

    tk.Label(
        content,
        text=category_name,
        font=("Arial", 30, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=(60, 25))

    product_grid = tk.Frame(
        content,
        bg=BACKGROUND_COLOUR
    )

    product_grid.pack(pady=10)

    for index, product in enumerate(product_data[category_name]):
        product_name = product[0]
        product_image = product[1]
        product_price = product[2]

        row = (index // 2) * 3
        column = index % 2

        tk.Button(
            product_grid,
            image=product_image,
            bg=BACKGROUND_COLOUR,
            activebackground=BACKGROUND_COLOUR,
            bd=0,
            cursor="hand2",
            command=lambda name=product_name,
                           image=product_image,
                           price=product_price,
                           category=category_name:
                open_product_page(
                    name,
                    image,
                    price,
                    category
                )
        ).grid(
            row=row,
            column=column,
            padx=50,
            pady=(10, 5)
        )

        tk.Label(
            product_grid,
            text=product_name,
            font=("Arial", 15, "bold"),
            fg=TEXT_COLOUR,
            bg=BACKGROUND_COLOUR
        ).grid(
            row=row + 1,
            column=column
        )

        tk.Label(
            product_grid,
            text=f"${product_price:.2f} each per day",
            font=("Arial", 13),
            fg=TEXT_COLOUR,
            bg=BACKGROUND_COLOUR
        ).grid(
            row=row + 2,
            column=column,
            pady=(0, 25)
        )


def open_product_page(
    product_name,
    product_image,
    product_price,
    category_name
):
    clear_page(product_page)

    content = create_scrollable_area(product_page)

    tk.Button(
        content,
        text="← Back",
        font=("Arial", 12, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        bd=0,
        padx=15,
        pady=8,
        command=lambda: show_page(
            category_pages[category_name]
        )
    ).place(x=20, y=20)

    tk.Label(
        content,
        text=product_name,
        font=("Arial", 30, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=(70, 20))

    tk.Label(
        content,
        image=product_image,
        bg=BACKGROUND_COLOUR
    ).pack(pady=15)

    tk.Label(
        content,
        text=f"Price: ${product_price:.2f} each per day",
        font=("Arial", 18, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=20)

    tk.Label(
        content,
        text="The Hire Now button and booking form will be added in Part 3.",
        font=("Arial", 15),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR,
        wraplength=700,
        justify="center"
    ).pack(pady=(10, 70))

    show_page(product_page)


# Build all six category pages
for category_name in category_pages:
    build_category_page(category_name)


# SELECTED PRODUCT INFORMATION


selected_product_name = ""
selected_product_image = None
selected_product_price = 0.0
selected_category_name = ""



# PRODUCT PAGE


def open_product_page(
    product_name,
    product_image,
    product_price,
    category_name
):
    global selected_product_name
    global selected_product_image
    global selected_product_price
    global selected_category_name

    selected_product_name = product_name
    selected_product_image = product_image
    selected_product_price = product_price
    selected_category_name = category_name

    clear_page(product_page)

    content = create_scrollable_area(product_page)

    tk.Button(
        content,
        text="← Back",
        font=("Arial", 12, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        activebackground=BUTTON_HOVER_COLOUR,
        activeforeground=TEXT_COLOUR,
        bd=0,
        padx=15,
        pady=8,
        cursor="hand2",
        command=lambda: show_page(
            category_pages[selected_category_name]
        )
    ).place(x=20, y=20)

    tk.Label(
        content,
        text=selected_product_name,
        font=("Arial", 30, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=(70, 20))

    tk.Label(
        content,
        image=selected_product_image,
        bg=BACKGROUND_COLOUR
    ).pack(pady=15)

    tk.Label(
        content,
        text=f"Price: ${selected_product_price:.2f} each per day",
        font=("Arial", 18, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=15)

    tk.Label(
        content,
        text=(
            "This item is suitable for birthdays, weddings, "
            "baby showers and other special events."
        ),
        font=("Arial", 16),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR,
        wraplength=700,
        justify="center"
    ).pack(pady=15)

    tk.Button(
        content,
        text="Hire Now",
        font=("Arial", 15, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        activebackground=BUTTON_HOVER_COLOUR,
        activeforeground=TEXT_COLOUR,
        bd=0,
        padx=25,
        pady=12,
        cursor="hand2",
        command=open_booking_form
    ).pack(pady=(20, 80))

    show_page(product_page)


# BOOKING FORM


def create_form_label(parent, text, row):
    tk.Label(
        parent,
        text=text,
        font=("Arial", 13, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR,
        width=16,
        anchor="e"
    ).grid(
        row=row,
        column=0,
        padx=10,
        pady=9
    )


def create_form_entry(parent, row):
    entry = tk.Entry(
        parent,
        font=("Arial", 13),
        width=30
    )

    entry.grid(
        row=row,
        column=1,
        padx=10,
        pady=9
    )

    return entry


def open_booking_form():
    clear_page(booking_page)

    content = create_scrollable_area(booking_page)

    tk.Button(
        content,
        text="← Back",
        font=("Arial", 12, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        activebackground=BUTTON_HOVER_COLOUR,
        activeforeground=TEXT_COLOUR,
        bd=0,
        padx=15,
        pady=8,
        cursor="hand2",
        command=lambda: show_page(product_page)
    ).place(x=20, y=20)

    tk.Label(
        content,
        text="Equipment Hire Form",
        font=("Arial", 30, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=(65, 10))

    tk.Label(
        content,
        text=f"Booking: {selected_product_name}",
        font=("Arial", 17, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=10)

    tk.Label(
        content,
        text=f"${selected_product_price:.2f} each per day",
        font=("Arial", 14),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=(0, 15))

    form_frame = tk.Frame(
        content,
        bg=BACKGROUND_COLOUR
    )

    form_frame.pack(pady=10)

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
        content,
        text="Enter dates as DD/MM/YYYY",
        font=("Arial", 11),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=5)

    tk.Button(
        content,
        text="Submit Booking",
        font=("Arial", 14, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        activebackground=BUTTON_HOVER_COLOUR,
        activeforeground=TEXT_COLOUR,
        bd=0,
        padx=22,
        pady=11,
        cursor="hand2",
        command=lambda: submit_booking(
            name_entry,
            age_entry,
            phone_entry,
            email_entry,
            quantity_entry,
            hire_date_entry,
            return_date_entry
        )
    ).pack(pady=(20, 80))

    show_page(booking_page)


# BOOKING VALIDATION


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

    if "@" not in email or "." not in email:
        messagebox.showerror(
            "Invalid Email",
            "Please enter a valid email address."
        )
        return

    total_price = selected_product_price * quantity

    messagebox.showinfo(
        "Booking Successful",
        f"Thank you, {name}!\n\n"
        f"Your booking for {selected_product_name} "
        f"has been submitted successfully."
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

    content = create_scrollable_area(confirmation_page)

    tk.Label(
        content,
        text="Booking Confirmed!",
        font=("Arial", 30, "bold"),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR
    ).pack(pady=(60, 25))

    confirmation_text = (
        f"Thank you, {name}!\n\n"
        f"Product: {selected_product_name}\n"
        f"Quantity: {quantity}\n"
        f"Hire date: {hire_date}\n"
        f"Return date: {return_date}\n"
        f"Phone: {phone}\n"
        f"Email: {email}\n\n"
        f"Estimated total per day: ${total_price:.2f}"
    )

    tk.Label(
        content,
        text=confirmation_text,
        font=("Arial", 17),
        fg=TEXT_COLOUR,
        bg=BACKGROUND_COLOUR,
        justify="center"
    ).pack(pady=20)

    tk.Button(
        content,
        text="Back to Parties",
        font=("Arial", 14, "bold"),
        bg=BUTTON_COLOUR,
        fg=TEXT_COLOUR,
        activebackground=BUTTON_HOVER_COLOUR,
        activeforeground=TEXT_COLOUR,
        bd=0,
        padx=22,
        pady=11,
        cursor="hand2",
        command=lambda: show_page(parties_page)
    ).pack(pady=(20, 80))

    show_page(confirmation_page)


# Footer


footer = tk.Frame(window, bg="hot pink", height=40)
footer.pack(side="bottom", fill="x")

footer_label = tk.Label(
    footer,
    text="© 2026 Party POP! | Created by Veena Badesra",
    font=("Arial", 10),
    bg="hot pink",
    fg="white"
)
footer_label.pack(pady=10)

show_page(home_page)

window.mainloop()
