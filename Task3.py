import tkinter as tk
import re

def check_strength():
    pwd = entry.get()
    msg = "Weak Password"

    if (len(pwd) >= 8 and
        re.search(r"[A-Z]", pwd) and
        re.search(r"[a-z]", pwd) and
        re.search(r"[0-9]", pwd) and
        re.search(r"[!@#$%^&*]", pwd)):
        msg = "Strong Password"
    elif len(pwd) >= 6:
        msg = "Medium Password"

    result.config(text=msg)

win = tk.Tk()
win.title("Password Checker")
win.geometry("400x200")
win.configure(bg="#111")

tk.Label(win, text="Enter Password:", fg="#39ff14", bg="#111", font=("Arial", 12)).pack(pady=10)
entry = tk.Entry(win, show="*", font=("Arial", 12), width=30, bg="#222", fg="#39ff14", insertbackground="#39ff14")
entry.pack()

tk.Button(win, text="Check", command=check_strength, bg="#39ff14", fg="#111", font=("Arial", 12)).pack(pady=10)
result = tk.Label(win, text="", fg="orange", bg="#111", font=("Arial", 12))
result.pack()

win.mainloop()
