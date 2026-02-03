import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")
    category = input("Enter category (Food/Travel/etc): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added successfully!\n")


def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)
        print("\nDate | Category | Amount | Description")
        print("-" * 40)
        for row in reader:
            print(row)
    print()

def show_total_amount():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header

        for row in reader:
            total += float(row[2])

    print(f"\n💰 Total Amount Spent: ₹{total}\n")

def reset_budget():
    confirm = input("⚠️ Are you sure you want to delete all expenses? (yes/no): ")

    if confirm.lower() == "yes":
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "category", "amount", "description"])

        print("\n🗑️ All expenses deleted. Fresh start!\n")
    else:
        print("\n❌ Reset cancelled.\n")


def main():
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Amount")
        print("4. Reset Budget")
        print("5. Exit")


        choice = input("Choose option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total_amount()
        elif choice == "4":
            reset_budget()
        elif choice == "5":   
            print("Bye 👋")
            break
        else:
            print("Wrong choice")

main()
