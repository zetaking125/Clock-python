import tkinter as tk
from datetime import datetime
from art import text2art, art
root = tk.Tk()
root.title("Clock")
root.configure(bg="black")

label = tk.Label(root, font=("Courier", 8), bg="black", fg="lime", justify="left")
label.pack(padx=20, pady=20)

def tick():
    now = datetime.now().strftime("%H:%M")
    display = now if now != "11:11" else "11:11"
    label.config(text=text2art(display, font="block"))
    root.after(1000, tick)

tick()
root.mainloop()
