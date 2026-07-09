import tkinter as tk
from tkinter import messagebox

from generator import generate_password
from strength import check_strength
from file_handler import save_password


# -----------------------
# Functions
# -----------------------

def generate():
    try:
        length = int(length_entry.get())

        password = generate_password(
            length,
            upper_var.get(),
            lower_var.get(),
            digit_var.get(),
            symbol_var.get()
        )

        password_var.set(password)
        strength_var.set(check_strength(password))

    except ValueError as error:
        messagebox.showerror(
            "Error",
            str(error)
        )


def save():
    password = password_var.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Generate a password first."
        )
        return

    save_password(password)

    messagebox.showinfo(
        "Success",
        "Password saved successfully!"
    )


def copy_password():
    password = password_var.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Generate a password first."
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard!"
    )


# -----------------------
# Main Window
# -----------------------

root = tk.Tk()

root.title("Secure Password Generator")
root.geometry("500x550")
root.resizable(False, False)


# -----------------------
# Variables
# -----------------------

password_var = tk.StringVar()
strength_var = tk.StringVar()

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digit_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)


# -----------------------
# Title
# -----------------------

title = tk.Label(
    root,
    text="Secure Password Generator",
    font=("Arial", 18, "bold")
)

title.pack(pady=15)


# -----------------------
# Password Length
# -----------------------

length_label = tk.Label(
    root,
    text="Password Length",
    font=("Arial", 12)
)

length_label.pack()

length_entry = tk.Entry(
    root,
    width=15,
    justify="center"
)

length_entry.insert(0, "12")
length_entry.pack(pady=10)


# -----------------------
# Character Options
# -----------------------

tk.Checkbutton(
    root,
    text="Uppercase Letters",
    variable=upper_var
).pack(anchor="w", padx=120)

tk.Checkbutton(
    root,
    text="Lowercase Letters",
    variable=lower_var
).pack(anchor="w", padx=120)

tk.Checkbutton(
    root,
    text="Numbers",
    variable=digit_var
).pack(anchor="w", padx=120)

tk.Checkbutton(
    root,
    text="Symbols",
    variable=symbol_var
).pack(anchor="w", padx=120)


# -----------------------
# Generate Button
# -----------------------

tk.Button(
    root,
    text="Generate Password",
    command=generate,
    width=22
).pack(pady=15)


# -----------------------
# Generated Password
# -----------------------

tk.Label(
    root,
    text="Generated Password"
).pack()

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    width=35,
    justify="center"
)

password_entry.pack(pady=10)


# -----------------------
# Password Strength
# -----------------------

tk.Label(
    root,
    text="Strength"
).pack()

strength_label = tk.Label(
    root,
    textvariable=strength_var,
    font=("Arial", 12, "bold")
)

strength_label.pack(pady=5)


# -----------------------
# Buttons Frame
# -----------------------

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

tk.Button(
    button_frame,
    text="Copy Password",
    command=copy_password,
    width=15
).pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Save Password",
    command=save,
    width=15
).pack(side="left", padx=5)


# -----------------------
# Run Program
# -----------------------

root.mainloop()