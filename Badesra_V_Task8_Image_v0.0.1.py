''' Author: Veena Badesra
Date: 19 June 26 Purpose: To experiment with
frames in tkinter '''

# importing only those functions
# which are needed
from tkinter import * 
from tkinter.ttk import *

# creating tkinter window
root = Tk()

# function
def open_something():
    new_window = Tk()
    Label(new_window, text = 'Hi its Veena', font =(
  'Verdana', 15)).pack(side = TOP, pady = 10).pack()
    

# Adding widgets to the root window
Label(root, text = 'GeeksforGeeks', font =(
  'Verdana', 15)).pack(side = TOP, pady = 10)

# Creating a photoimage object to use image
photo = PhotoImage(file = r"circle.PNG")

# here, image option is used to
# set image on button
Button(root, text = 'Click Me !', image = photo, command  = open_something).pack(side = TOP)

mainloop()
