import random as rnd
import tkinter as tk

rtooty = tk.Tk()
rtooty.title("RandomProject")
rtooty.geometry("800x600")
rtooty.resizable(False, False)
rtooty.configure(bg="black")

label = tk.Label(rtooty, text="Text", bg="#94256D", fg="#B60A7A", font=("Arial", 26))
label.pack(padx=26, pady=26)

def butt1():
    print("but1 was activated")
    onteo = rnd.randint(1,2)
    if onteo == 1:
        label.config(text="So, Hi!", fg="#FF00A6")
    else:
        label.config(text="Hello.", fg="#FF00A6")

def butt2():
    label.config(text="Text", fg="#B60A7A")

def butt3():
    colors = [
    "red", "orange", "yellow", "green", "blue",
    "purple", "pink", "brown", "black", "white",
    "cyan", "magenta", "lime", "teal", "navy",
    "maroon", "olive", "gray", "silver", "gold",
    "coral", "salmon", "turquoise", "lavender", "beige",
    "indigo", "violet", "crimson", "chocolate", "tan",
    "skyblue", "plum", "orchid", "peru", "khaki",
    "fuchsia", "darkgreen", "lightblue", "darkorange", "deeppink",
    "midnightblue", "palegreen", "rosybrown", "sienna", "slategray",
    "tomato", "hotpink", "steelblue", "wheat", "azure"
    ]
    rtooty.configure(bg=rnd.choice(colors))

def butt4():
    label.config(text="Text", fg="#B60A7A")
    rtooty.config(bg="black")

def butt5():
    rtooty.destroy()

but1 = tk.Button(rtooty, text="Click", command=butt1, font=(10), bg="#800053", fg="white")
but1.pack(pady=5)

but2 =  tk.Button(rtooty, text="Reset The Text", command=butt2, font=(10), bg="#800053", fg="white")
but2.pack(pady=5)

but3 =  tk.Button(rtooty, text="Random Background", command=butt3, font=(10), bg="#800053", fg="white")
but3.pack(pady=5)

but4 =  tk.Button(rtooty, text="Reset All", command=butt4, font=(10), bg="#800053", fg="white")
but4.pack(pady=5)

but5 =  tk.Button(rtooty, text="Close Root", command=butt5, font=(10), bg="#4A0131", fg="red")
but5.pack(pady=10)




rtooty.mainloop()
