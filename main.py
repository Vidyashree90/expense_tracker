import sqlite3
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ================= DATABASE SETUP =================
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT,
    amount REAL,
    category TEXT,
    date TEXT,
    payment_method TEXT
)
""")

conn.commit()
conn.close()

# ================= FUNCTIONS =================

def connect_db():
    return sqlite3.connect("expenses.db")

# Add Expense
def add_expense():
    Name = Name_entry.get()
    category = category_var.get()
    payment = payment_var.get()

    try:
        amount = float(amount_entry.get())
    except:
        messagebox.showerror("Error", "Enter valid amount")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    if Name == "" or category == "" or payment == "":
        messagebox.showerror("Error", "All fields required")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses (name, amount, category, date, payment_method)
    VALUES (?, ?, ?, ?, ?)
    """, (Name, amount, category, date, payment))

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Expense Added")
    clear_fields()
    view_expenses()

# View Expenses
def view_expenses():
    listbox.delete(0, tk.END)

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses")

    for row in cursor.fetchall():
        listbox.insert(tk.END, row)

    conn.close()

# Delete Expense
def delete_expense():
    selected = listbox.get(tk.ACTIVE)

    if not selected:
        messagebox.showerror("Error", "Select an item")
        return

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id=?", (selected[0],))

    conn.commit()
    conn.close()

    messagebox.showinfo("Deleted", "Expense Deleted")
    view_expenses()

# Total Expense
def total_expense():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) FROM expenses")

    total = cursor.fetchone()[0]
    conn.close()

    messagebox.showinfo("Total Expense", f"Total: {total if total else 0}")

# Clear fields
def clear_fields():
    Name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_var.set("Select")
    payment_var.set("Select")

# ================= UI =================

root = tk.Tk()
root.title("Expense Tracker")

# Labels
tk.Label(root, text="Name").grid(row=0, column=0)
tk.Label(root, text="Amount").grid(row=1, column=0)
tk.Label(root, text="Category").grid(row=2, column=0)
tk.Label(root, text="Payment Method").grid(row=3, column=0)

# Entries
Name_entry = tk.Entry(root)
amount_entry = tk.Entry(root)

Name_entry.grid(row=0, column=1)
amount_entry.grid(row=1, column=1)

# Dropdowns
category_var = tk.StringVar()
category_var.set("Select")
category_menu = tk.OptionMenu(root, category_var, "Food", "Travel", "Bills", "Shopping", "Entertainment")
category_menu.grid(row=2, column=1)

payment_var = tk.StringVar()
payment_var.set("Select")
payment_menu = tk.OptionMenu(root, payment_var, "Cash", "UPI", "Card")
payment_menu.grid(row=3, column=1)

# Buttons
tk.Button(root, text="Add", width=15, command=add_expense).grid(row=4, column=0)
tk.Button(root, text="View", width=15, command=view_expenses).grid(row=4, column=1)
tk.Button(root, text="Delete", width=15, command=delete_expense).grid(row=5, column=0)
tk.Button(root, text="Total", width=15, command=total_expense).grid(row=5, column=1)

# Listbox
listbox = tk.Listbox(root, width=60)
listbox.grid(row=6, column=0, columnspan=2)

view_expenses()

root.mainloop()