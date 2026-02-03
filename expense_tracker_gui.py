import tkinter as tk
from tkinter import messagebox
import csv
from datetime import datetime
import matplotlib.pyplot as plt


#FILE_NAME = FILE_NAME = f"expenses_{current_user}.csv"

# ---------- FUNCTIONS ----------
def get_user_file():
    return f"expenses_{current_user}.csv"


def add_expense():
    category = category_entry.get()
    amount = amount_entry.get()
    description = description_entry.get()

    if category == "" or amount == "":
        messagebox.showerror("Error", "Category and Amount are required")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    with open(get_user_file(), "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    messagebox.showinfo("Success", "Expense added successfully!")

    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)


def view_expenses():
    window = tk.Toplevel()
    window.title("All Expenses")

    text = tk.Text(window, width=60, height=20)
    text.pack()

    try:
        with open(get_user_file(), "r") as file:
            reader = csv.reader(file)
            next(reader)  # skip header

            empty = True
            for row in reader:
                text.insert(tk.END, f"{row[0]} | {row[1]} | ₹{row[2]} | {row[3]}\n")
                empty = False

            if empty:
                text.insert(tk.END, "No expenses found for this user.")

    except FileNotFoundError:
        # This should never happen if we create file at login
        text.insert(tk.END, "No expenses file found. Add some expenses first!")


def show_total():
    total = 0

    with open(get_user_file(), "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            total += float(row[2])

    messagebox.showinfo("Total Spent", f"Total Amount Spent: ₹{total}")

def show_chart():
    categories = {}
    
    with open(get_user_file(), "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            category = row[1]
            amount = float(row[2])

            categories[category] = categories.get(category, 0) + amount

    if not categories:
        messagebox.showinfo("No Data", "No expenses to show chart")
        return

    plt.figure()
    plt.pie(categories.values(), labels=categories.keys(), autopct="%1.1f%%")
    plt.title("Expense Distribution by Category")
    plt.show()


def reset_budget():
    confirm = messagebox.askyesno("Confirm", "Delete all expenses?")

    if confirm:
        with open(get_user_file(), "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "category", "amount", "description"])

        messagebox.showinfo("Reset", "All expenses deleted!")

def ai_advice():
    category_totals = {}
    total_spent = 0

    with open(get_user_file(), "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            category = row[1]
            amount = float(row[2])

            total_spent += amount
            category_totals[category] = category_totals.get(category, 0) + amount

    if total_spent == 0:
        messagebox.showinfo("AI Advisor", "No expenses found. Add some expenses first!")
        return

    advice = "🤖 AI Spending Advice:\n\n"

    for category, amount in category_totals.items():
        percentage = (amount / total_spent) * 100

        if percentage > 50:
            advice += f"⚠️ You spend {percentage:.1f}% on {category}. Try reducing it.\n"
        elif percentage > 30:
            advice += f"ℹ️ {category} takes {percentage:.1f}% of your budget. Keep an eye on it.\n"
        else:
            advice += f"✅ {category} spending looks healthy ({percentage:.1f}%).\n"

    messagebox.showinfo("AI Advisor", advice)

def register_user():
    def save_user():
        new_username = new_username_entry.get()
        new_password = new_password_entry.get()

        if new_username == "" or new_password == "":
            messagebox.showerror("Error", "Username and Password required")
            return

        # Check if username exists
        with open("users.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                if row[0] == new_username:
                    messagebox.showerror("Error", "Username already exists")
                    return

        # Save new user
        with open("users.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([new_username, new_password])

        messagebox.showinfo("Success", f"User {new_username} registered!")
        register_window.destroy()

    register_window = tk.Toplevel()
    register_window.title("Register New User")
    register_window.geometry("300x150")
    register_window.grab_set()

    tk.Label(register_window, text="New Username").pack(pady=5)
    new_username_entry = tk.Entry(register_window)
    new_username_entry.pack(pady=5)

    tk.Label(register_window, text="New Password").pack(pady=5)
    new_password_entry = tk.Entry(register_window, show="*")
    new_password_entry.pack(pady=5)

    tk.Button(register_window, text="Register", command=save_user).pack(pady=10)


def login():
    def check_login():
        username = username_entry.get()
        password = password_entry.get()

        with open("users.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                if row[0] == username and row[1] == password:
                    messagebox.showinfo("Login", "Login Successful!")
                    login_window.destroy()  # close login window
                    root.deiconify()  # show main app window

                    global current_user
                    current_user = username

                    # Create user-specific file if it doesn't exist
                    user_file = f"expenses_{current_user}.csv"
                    try:
                        with open(user_file, "x", newline="") as f:  # "x" = create only if NOT exists
                            writer = csv.writer(f)
                            writer.writerow(["date", "category", "amount", "description"])  # header
                    except FileExistsError:
                        pass  # file already exists → do nothing
 
                    return
            messagebox.showerror("Error", "Invalid Username or Password")

    login_window = tk.Toplevel()
    login_window.title("Login")
    login_window.geometry("300x150")
    login_window.grab_set()  # focus on login

    tk.Label(login_window, text="Username").pack(pady=5)
    username_entry = tk.Entry(login_window)
    username_entry.pack(pady=5)

    tk.Label(login_window, text="Password").pack(pady=5)
    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack(pady=5)

    tk.Button(login_window, text="Login", command=check_login).pack(pady=10)
    tk.Button(login_window, text="Register New User", command=register_user).pack(pady=5)

def logout():
    global current_user
    confirm = messagebox.askyesno("Logout", "Do you want to logout?")
    if confirm:
        current_user = None  # clear logged-in user
        root.withdraw()       # hide main window
        login()               # show login window again



# ---------- GUI WINDOW ----------

root = tk.Tk()
root.withdraw()  # hide main window until login
login()          # open login window

root.title("Expense Tracker")
root.geometry("350x300")

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Description").pack()
description_entry = tk.Entry(root)
description_entry.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="View Expenses", command=view_expenses).pack(pady=5)
tk.Button(root, text="Show Total", command=show_total).pack(pady=5)
tk.Button(root, text="Reset Budget", command=reset_budget).pack(pady=5)
tk.Button(root, text="Show Expense Chart", command=show_chart).pack(pady=5)
tk.Button(root, text="AI Spending Advice 🤖", command=ai_advice).pack(pady=5)
tk.Button(root, text="Logout", command=logout).pack(pady=5)



root.mainloop()
