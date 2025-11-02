import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("Digital Clock")

date = strftime("%D").replace("/", " - ")
 

def time():
    current_time = strftime(f"%H:%M:%S %p \n {date}")
    label.config(text = current_time)
    label.after(1000, time)

label = tk.Label(root, font = ("Consolas", 50, "bold"), background = "#0F0F0F", foreground = "#00FFEF")

label.pack(anchor = "center")

time()

root.mainloop()

