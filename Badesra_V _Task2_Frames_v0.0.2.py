'''
Author: Veena Badesra
Date: 8 June 26
Purpose: To experiment with frames in tkinter
'''

import tkinter as tk

from tkinter import ttk

#Create a GUI window

root = tk.Tk()

# Create style
s=ttk.Style()

#Configure style
s.configure('mainFrame.TFrame', background = 'blue')
s.configure('mainFrame2.TFrame', background = '#9FC088')

#Step 1 Create the main window frame
mainframe = ttk.Frame(root, width = 400, height= 400, style = 'mainFrame2.TFrame')
mainframe.grid()





#resizable method
root.resizable(width= False, height= False)
root.mainloop()
