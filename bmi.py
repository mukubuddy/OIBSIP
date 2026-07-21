import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect("bmi_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            bmi REAL,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_record(name, bmi):
    try:
        conn = sqlite3.connect("bmi_data.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO bmi_records (name, bmi, date) VALUES (?, ?, ?)",
                       (name, bmi, datetime.now().strftime("%Y-%m-%d")))
        conn.commit()
        conn.close()
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

def get_records(name):
    conn = sqlite3.connect("bmi_data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT date, bmi FROM bmi_records WHERE name=?", (name,))
    data = cursor.fetchall()
    conn.close()
    return data

# ---------------- BMI LOGIC ----------------
def calculate_bmi(weight, height):
    return weight / (height ** 2)

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight", "blue"
    elif bmi < 25:
        return "Normal", "green"
    elif bmi < 30:
        return "Overweight", "orange"
    else:
        return "Obese", "red"

# ---------------- GUI ----------------
def calculate():
    try:
        name = name_entry.get()
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            raise ValueError

        bmi = calculate_bmi(weight, height)
        category, color = classify_bmi(bmi)

        result_label.config(
            text=f"BMI: {bmi:.2f} ({category})",
            fg=color
        )

        save_record(name, bmi)

    except ValueError:
        messagebox.showerror("Error", "Enter valid positive numbers")

def show_graph():
    name = name_entry.get()
    data = get_records(name)

    if not data:
        messagebox.showinfo("No Data", "No records found for this user")
        return

    dates = [d[0] for d in data]
    bmis = [d[1] for d in data]

    plt.plot(dates, bmis, marker='o')
    plt.title(f"{name}'s BMI Trend")
    plt.xlabel("Date")
    plt.ylabel("BMI")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# ---------------- MAIN WINDOW ----------------
init_db()

root = tk.Tk()
root.title("BMI Calculator")

tk.Label(root, text="Name").grid(row=0, column=0)
name_entry = tk.Entry(root)
name_entry.grid(row=0, column=1)

tk.Label(root, text="Weight (kg)").grid(row=1, column=0)
weight_entry = tk.Entry(root)
weight_entry.grid(row=1, column=1)

tk.Label(root, text="Height (m)").grid(row=2, column=0)
height_entry = tk.Entry(root)
height_entry.grid(row=2, column=1)

tk.Button(root, text="Calculate", command=calculate).grid(row=3, column=0)
tk.Button(root, text="Show Graph", command=show_graph).grid(row=3, column=1)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.grid(row=4, columnspan=2)

root.mainloop()