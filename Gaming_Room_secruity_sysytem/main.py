import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("GAMING ROOM SECURITY SYSYTEM")
root.geometry("500x400")
root.configure(bg="white")

heading = tk.Label(
    root,
    text="GAMING ROOM SECURITY SYSTEM",
    font=("Arial", 18, "bold"),
    bg="#06062F",
    fg="white",
)

heading.pack(pady=30)


description = tk.Label(
    root,
    text="Welcome! Please verify your access requirements.",
    font=("Arial", 10),
    bg="black",
    fg="white"
)
description.pack(pady=10)
# Membership selection
membership_label = tk.Label(
    root, text="Valid Membership?",
    font=("Arial", 11), bg="#1e1e2e", fg="white"
)
membership_label.pack(pady=5)

membership = tk.StringVar(value="No")

membership_menu = tk.OptionMenu(root, membership, "Yes", "No")
membership_menu.pack()


payment_label = tk.Label(
    root, text="Entrance Fee Paid?",
    font=("Arial", 11), bg="#1e1e2e", fg="white"
)
payment_label.pack(pady=5)

payment = tk.StringVar(value="No")

payment_menu = tk.OptionMenu(root, payment, "Yes", "No")
payment_menu.pack()


room_label = tk.Label(
    root, text="Is the Gaming Room Open?",
    font=("Arial", 11), bg="#1e1e2e", fg="white"
)
room_label.pack(pady=5)

room = tk.StringVar(value="No")

room_menu = tk.OptionMenu(root, room, "Yes", "No")
room_menu.pack()


result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="white")
result_label.pack(pady=10)


def check_access():

    A = 1 if membership.get() == "Yes" else 0
    B = 1 if payment.get() == "Yes" else 0
    C = 1 if room.get() == "Yes" else 0

    Y = A and B and C

    logic_label.config(
        text=f"A = {A}    B = {B}    C = {C}    Y = {int(Y)}"
    )

    if Y:
        result_label.config(
            text="ACCESS GRANTED",
            fg="green"
        )

    else:
        result_label.config(
            text="ACCESS DENIED",
            fg="red"
        )
logic_label = tk.Label(
    root,
    text="A = 0    B = 0    C = 0    Y = 0",
    font=("Arial", 12, "bold"),
    bg="#1e1e2e",
    fg="white"
)

logic_label.pack(pady=10) 
check_button = tk.Button(
    root,
    text="CHECK ACCESS",
    font=("Arial", 12, "bold"),
    command=check_access,
    bg="#3498db",
    fg="white"
)

check_button.pack(pady=20)     
result_label = tk.Label(
    root,
    text="Awaiting Verification...",
    font=("Arial", 14, "bold"),
    bg="#1e1e2e",
    fg="white"
)

result_label.pack(pady=10)
root.mainloop()