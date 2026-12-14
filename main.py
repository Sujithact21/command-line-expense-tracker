import csv
import os

FILE = "expenses.csv"

if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        csv.writer(f).writerow(["Date", "Category", "Amount", "Note"])

def add_expense():
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category: ")
    try:
        amount = float(input("Amount: "))
        if amount <= 0 or not category or not date:
            print("Invalid input!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    note = input("Note: ")
    with open(FILE, "a", newline="") as f:
        csv.writer(f).writerow([date, category, amount, note])
    print("Expense saved!")

def summary():
    month = input("Enter month (YYYY-MM): ")
    total = 0
    categories = {}
    largest = None

    with open(FILE) as f:
        for row in csv.DictReader(f):
            if row["Date"].startswith(month):
                amount = float(row["Amount"])
                total += amount
                categories[row["Category"]] = categories.get(row["Category"], 0) + amount
                if largest is None or amount > float(largest["Amount"]):
                    largest = row

    print("Total spent:", total)
    print("Category totals:", categories)
    print("Largest expense:", largest)

while True:
    print("\n1. Add Expense\n2. Monthly Summary\n3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        summary()
    elif choice == "3":
        break
    else:
        print("Invalid choice!")
      
