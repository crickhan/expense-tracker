# Expense Tracker

## Internship Details

**Intern ID:** CITS9940

## 1. Project Overview

The **Expense Tracker** is a Python-based application that helps users record, manage, and analyze their daily expenses using a CSV file.

It allows users to add new expenses, view all recorded expenses, calculate total spending, search expenses by category, generate category-wise summaries, and identify the highest expense. The application stores expense records in a CSV file, making it easier to maintain and review financial records.

## 2. Source Code Details / Explanation

The project is developed using Python's built-in modules, csv and os.

The source code is divided into the following components:

**CSV File Creation:** The os.path.exists() function checks whether the expenses.csv file exists. If it does not exist, the program creates it with the required column headings.

**Adding Expenses:** The add_expense() function accepts the date, category, description, and amount from the user and stores them in the CSV file.

**Viewing Expenses:** The view_expenses() function reads and displays all the recorded expense details.

**Total Expense Calculation:** The total_expense() function calculates and displays the sum of all recorded expenses.

**Category Search:** The search_category() function searches for expenses belonging to a particular category.

**Category-wise Summary:** The category_summary() function calculates the total spending for each category.

**Highest Expense:** The highest_expense() function identifies and displays the expense with the highest amount.

**Main Menu:** A loop-based menu allows users to select different operations and continue using the application until they choose to exit.

## 3. Instructions to Run

### Requirements

- Python 3.x
- No external libraries or additional installations are required.

### Execution Steps

1. Clone or download this repository.

2. Open the project folder in a code editor or terminal.

3. Run the following command:

```bash
python expense_tracker.py
```

4. Select an operation from the displayed menu.

5. Enter the required expense details when prompted.

6. The program automatically creates and updates the expenses.csv file to store the records.

**Note:** The expenses.csv file is created automatically in the program's working directory. It stores the expense records even after the program is closed.

## 4. Output

The program displays a menu of available operations and performs the selected expense-management task.

### Available Features

- Add a new expense.
- View all recorded expenses.
- Calculate total expenses.
- Search expenses by category.
- Generate category-wise summaries.
- Identify the highest expense.
- Exit the application.

### Sample Output

```text
====================
  EXPENSE TRACKER
====================
1. Add Expense
2. View All Expenses
3. Total Expense
4. Search by category
5. Category wise Summary
6. Highest Expense
7. Exit

Enter your choice: 1

Enter date (DD-MM-YYYY): 01-12-2026
Enter category: Food
Enter description: Lunch
Enter amount: 150

Expense added successfully!
```

### Generated CSV File

The program automatically creates an expenses.csv file with the following structure:

```text
Date,Category,Description,Amount
01-12-2026,Food,Lunch,150.0
```

### Execution Evidence

Screenshots demonstrating the application's menu and its expense-management operations are included below.

### Program Execution

![Expense Tracker Execution](Screenshots/expense-tracker-output.png)