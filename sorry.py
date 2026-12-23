import math
import random
import tkinter as tk

root = tk.Tk()
root.title("I'm sorry")
root.geometry("600x700")
root.resizable(False, False)
c = tk.Canvas(root, width=600, height=700, bg="#2b2a5c", highlightthickness=0)
c.pack()
text = c.create_text(300, 70, text="I have something for you...",
                     fill="white", font=("Arial", 24, "bold"))
pleas = ["Please?", "I really mean it", "The flower is sad now", "I'll buy snacks"]
tries = 0


def grow(y=700):
    if y > 330:
        c.create_line(300, y, 300, y - 10, fill="#6fcf7f", width=10, capstyle="round")
        root.after(50, grow, y - 10)
    else:
        bloom()


def bloom():
    c.create_oval(200, 480, 300, 520, fill="#4fae66", outline="")
    c.create_oval(300, 420, 400, 460, fill="#4fae66", outline="")
    for i in range(6):
        a = math.radians(i * 60)
        x, y = 300 + 60 * math.cos(a), 300 + 60 * math.sin(a)
        c.create_oval(x - 38, y - 38, x + 38, y + 38, fill="#ff7aa2", outline="")
    c.create_oval(260, 260, 340, 340, fill="#ffd166", outline="")
    for x in (285, 315):
        c.create_oval(x - 5, 285, x + 5, 295, fill="#2b2350")
    c.create_arc(280, 310, 320, 335, start=0, extent=180, style="arc",
                 width=3, tags="mouth")
    c.itemconfig(text, text="I'm sorry")
    yes.place(x=180, y=130)
    no.place(x=340, y=130)


def forgive():
    c.itemconfig(text, text="Yay! Thank you")
    c.delete("mouth")
    c.create_arc(280, 295, 320, 325, start=180, extent=180, style="arc", width=3)
    yes.place_forget()
    no.place_forget()


def not_yet():
    global tries
    c.itemconfig(text, text=pleas[tries % len(pleas)])
    tries += 1
    no.config(font=("Arial", max(8, 16 - tries * 2)))
    no.place(x=random.randint(10, 500), y=random.randint(110, 650))


def start():
    go.place_forget()
    c.itemconfig(text, text="")
    grow()


go = tk.Button(root, text="Tap to grow", font=("Arial", 16), command=start)
yes = tk.Button(root, text="Forgive you", font=("Arial", 16), command=forgive)
no = tk.Button(root, text="Not yet", font=("Arial", 16), command=not_yet)
go.place(x=235, y=130)
root.mainloop()
