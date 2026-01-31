from tkinter import *
import random

n, c = random.randint(1, 100), 0

def check():
    global c
    c += 1
    g = int(e.get())
    l.config(text="Low" if g < n else "High" if g > n else f"Correct in {c} tries")

w = Tk()
w.title("Guess Game")

Label(w, text="Guess 1–100").pack()
e = Entry(w); e.pack()
Button(w, text="Check", command=check).pack()
l = Label(w); l.pack()

w.mainloop()
