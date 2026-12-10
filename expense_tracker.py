
import sqlite3
from datetime import date

DATABASE = "expenses.db"


def initialize_database():
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                expense_date TEXT NOT NULL
            )
        """)


def view_expenses():
    with sqlite3.connect(DATABASE) as connection:
        expenses = connection.execute(
            "SELECT * FROM expenses ORDER BY expense_date DESC"
        ).fetchall()

    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        expense_id, description, category, amount, expense_date = expense
        print(
            f"ID: {expense_id} | Description: {description} | "
            f"Category: {category} | Amount: ${amount:.2f} | "
            f"Date: {expense_date}"
        )


def add_expense():
    print("\n--- Add Expense ---")

    description = input("Description: ")
    category = input("Category: ")

    try:
        amount = float(input("Amount: $"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    expense_date = input(
        f"Date (YYYY-MM-DD, default {date.today()}): "
    ).strip()

    if not expense_date:
        expense_date = str(date.today())

    try:
        date.fromisoformat(expense_date)
    except ValueError:
        print("Please enter a valid date in YYYY-MM-DD format.")
        return

    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            INSERT INTO expenses (description, category, amount, expense_date)
            VALUES (?, ?, ?, ?)
        """, (description, category, amount, expense_date))

    print("Expense successfully added!")


def update_expense():
    print("\n--- Update Expense ---")

    try:
        expense_id = int(input("Enter the expense ID to update: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    with sqlite3.connect(DATABASE) as connection:
        expense = connection.execute(
            "SELECT * FROM expenses WHERE id = ?", (expense_id,)
        ).fetchone()

        if expense is None:
            print("Expense not found.")
            return

        print("\nCurrent Expense:")
        print(expense)

        description = input("New description: ").strip()
        category = input("New category: ").strip()

        try:
            amount = float(input("New amount: $"))
            if amount <= 0:
                print("Amount must be greater than zero.")
                return
        except ValueError:
            print("Please enter a valid amount.")
            return

        expense_date = input("New date (YYYY-MM-DD): ").strip()
        try:
            date.fromisoformat(expense_date)
        except ValueError:
            print("Please enter a valid date.")
            return

        connection.execute("""
            UPDATE expenses
            SET description = ?, category = ?, amount = ?, expense_date = ?
            WHERE id = ?
        """, (description, category, amount, expense_date, expense_id))

    print("Expense successfully updated!")


def delete_expense():
    print("\n--- Delete Expense ---")

    try:
        expense_id = int(input("Enter the expense ID to delete: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    with sqlite3.connect(DATABASE) as connection:
        expense = connection.execute(
            "SELECT * FROM expenses WHERE id = ?", (expense_id,)
        ).fetchone()

        if expense is None:
            print("Expense not found.")
            return

        confirm = input(
            f"Delete '{expense[1]}' (${expense[3]:.2f})? (y/n): "
        ).lower()

        if confirm == "y":
            connection.execute(
                "DELETE FROM expenses WHERE id = ?", (expense_id,)
            )
            print("Expense successfully deleted!")
        else:
            print("Deletion cancelled.")


def spending_summary():
    with sqlite3.connect(DATABASE) as connection:
        summary = connection.execute("""
            SELECT SUM(amount), AVG(amount), COUNT(*)
            FROM expenses
        """).fetchone()
        categories = connection.execute("""
            SELECT category, SUM(amount)
            FROM expenses
            GROUP BY category
            ORDER BY SUM(amount) DESC
        """).fetchall()

    print("\n--- Spending Summary ---")

    total = summary[0] if summary[0] is not None else 0
    average = summary[1] if summary[1] is not None else 0
    count = summary[2]

    print(f"Number of Expenses: {count}")
    print(f"Total Spending: ${total:.2f}")
    print(f"Average Expense: ${average:.2f}")

    print("\n--- Spending by Category ---")

    if not categories:
        print("No expenses to summarize.")
    else:
        for category, amount in categories:
            print(f"{category}: ${amount:.2f}")


def main():
    initialize_database()

    while True:
        print("\n============================")
        print("       EXPENSE TRACKER")
        print("============================")
        print("1. View Expenses")
        print("2. Add Expense")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Spending Summary")
        print("6. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            view_expenses()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            update_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            spending_summary()
        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid selection. Please try again.")


if __name__ == "__main__":
    main()
