'''
This program creates a CSV-based Expense Tracker using Python. 
It allows users to add, view, search, and analyze expenses, calculate total spending,
generate category-wise summaries, and identify the highest expense.
'''

import csv
import os

File_Name = "expenses.csv"

# Creating CSV file if it doesn't exist
def create_file():
    if not os.path.exists(File_Name):
        with open(File_Name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])


# Adding a new expense
def add_expense():
    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ")
    description = input("Enter description: ")
    amount = float(input("Enter amount: "))

    with open(File_Name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("Expense added successfully!")

# Viewing all expenses
def view_expenses():
    with open(File_Name, "r") as file:
        reader = csv.reader(file)
        next(reader)

        print("\n-----ALL EXPENSES----")

        for row in reader:
            print(
                f"Date: {row[0]} | "
                f"Category: {row[1]} | "
                f"Description: {row[2]} | "
                f"Amount: ₹{row[3]}"
            )

# Calculating total expense
def total_expense():
    total = 0

    with open(File_Name, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print(f"\nTotal Expense: ₹{total:.2f}")

# Searching expenses by category
def search_category():
    category = input("Enter category to search:").lower()
    found = False

    with open(File_Name, "r") as file:
        reader = csv.DictReader(file)

        print("\n----SEARCH RESULT----")

        for row in reader:
            if row["Category"].lower() == category:
                print(
                    f"{row['Date']} | "
                    f"{row['Description']} | "
                    f"₹{row['Amount']}"
                )
                found = True

    if not found:
        print("No expenses found in this category.")


# Category wise summmary
def category_summary():
    summary = {}

    with open(File_Name, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

    
    print("\n---- CATEGORY WISE SUMMARY ----")

    for category, amount in summary.items():
        print(f"{category}: ₹{amount:.2f}")

# finding highest expense
def highest_expense():
    highest = None

    with open(File_Name, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            amount = float(row["Amount"])

            if highest is None or amount > float(highest["Amount"]):
                highest = row

    if highest:
        print("\n---- HIGHEST EXPENSE ----")
        print("Date:", highest["Date"])
        print("Category:", highest["Category"])
        print("Description:", highest["Description"])
        print("Amount:", highest["Amount"])
    else:
        print("No expenses available.")


# Main program
create_file()

while True:

    print("\n====================")
    print("  EXPENSE TRACKER")
    print("====================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Total Expense")
    print("4. Search by category")
    print("5. Category wise Summary")
    print("6. Highest Expense")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        search_category()

    elif choice == "5":
        category_summary()

    elif choice == "6":
        highest_expense()

    elif choice == "7":
        print("Thank you for using this Expense Tracker!")
        break

    else:
        print("Invalid choice.  Please try again.")
