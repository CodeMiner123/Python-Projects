import tkinter as tk

root = tk.Tk()

root.title("Volatile NotePad")
root.geometry("700x500")

# text area

text_area = tk.Text(root, font=("", 12))
text_area.pack(expand=True, fill="both")

root.mainloop()