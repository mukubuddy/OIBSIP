import secrets
import string
import tkinter as tk
from tkinter import messagebox
import pyperclip

# Character sets
UPPER = string.ascii_uppercase
LOWER = string.ascii_lowercase
DIGITS = string.digits
SYMBOLS = string.punctuation
AMBIGUOUS = "0O1lI"

history = []


def generate_password():
    length = length_var.get()
    use_upper = upper_var.get()
    use_lower = lower_var.get()
    use_digits = digits_var.get()
    use_symbols = symbols_var.get()
    exclude_ambiguous = ambiguous_var.get()

    if length < 8:
        messagebox.showerror("Error", "Length must be at least 8")
        return

    selected = []
    if use_upper:
        selected.append(UPPER)
    if use_lower:
        selected.append(LOWER)
    if use_digits:
        selected.append(DIGITS)
    if use_symbols:
        selected.append(SYMBOLS)

    if len(selected) < 2:
        messagebox.showerror("Error", "Select at least 2 character types")
        return

    # Build pool
    pool = "".join(selected)

    if exclude_ambiguous:
        pool = ''.join(c for c in pool if c not in AMBIGUOUS)

    # Ensure at least one from each type
    password = [secrets.choice(s) for s in selected]

    while len(password) < length:
        password.append(secrets.choice(pool))

    secrets.SystemRandom().shuffle(password)
    password = ''.join(password)

    # Update UI
    password_var.set(password)
    update_strength(password)

    # Copy to clipboard
    pyperclip.copy(password)

    # Update history
    history.insert(0, password)
    if len(history) > 5:
        history.pop()

    update_history()


def update_strength(password):
    score = 0

    if len(password) >= 12:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in SYMBOLS for c in password):
        score += 1

    if score <= 2:
        strength_var.set("Weak")
    elif score == 3 or score == 4:
        strength_var.set("Medium")
    else:
        strength_var.set("Strong")


def update_history():
    history_text.set("\n".join(history))


# GUI Setup
root = tk.Tk()
root.title("🔐 Password Generator")
root.geometry("400x500")

# Variables
length_var = tk.IntVar(value=12)
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=False)
ambiguous_var = tk.BooleanVar(value=False)

password_var = tk.StringVar()
strength_var = tk.StringVar(value="Strength")
history_text = tk.StringVar()

# UI Elements
tk.Label(root, text="Password Length").pack()
tk.Spinbox(root, from_=8, to=64, textvariable=length_var).pack()

tk.Checkbutton(root, text="Uppercase", variable=upper_var).pack()
tk.Checkbutton(root, text="Lowercase", variable=lower_var).pack()
tk.Checkbutton(root, text="Numbers", variable=digits_var).pack()
tk.Checkbutton(root, text="Symbols", variable=symbols_var).pack()
tk.Checkbutton(root, text="Exclude Ambiguous (0,O,l,1)", variable=ambiguous_var).pack()

tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)

tk.Entry(root, textvariable=password_var, width=30).pack()

tk.Label(root, textvariable=strength_var, fg="blue").pack()

tk.Label(root, text="History (last 5)").pack()
tk.Label(root, textvariable=history_text, justify="left").pack()

root.mainloop()