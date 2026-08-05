import tkinter as tk

window = tk.Tk()
window.title("Royals")
window.geometry("600x250")

tk.Label(window, text="I've never seen a diamond in the flesh").pack()
tk.Label(window, text="I cut my teeth on wedding rings in the movies").pack()
tk.Label(window, text="And I'm not proud of my address").pack()
tk.Label(window, text="In the torn up town, no post code envy").pack()

window.mainloop()
