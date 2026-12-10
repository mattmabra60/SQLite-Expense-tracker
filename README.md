
# Expense Tracker

The Expense Tracker is a Python application that uses SQLite to store and manage personal expenses. Users can add, view, update, and delete expenses through a simple command-line interface. The application also generates spending summaries using SQL aggregate functions, allowing users to see their total spending, average expense, and spending by category.

## Instructions for Build and Use

Steps to build and/or run the software:

1. Make sure Python 3 is installed on your computer.
2. Download or clone the project and open the project folder in a terminal.
3. Run the application using `python expense_tracker.py`. The SQLite database and expenses table will automatically be created if they do not already exist.

Instructions for using the software:

1. Run the program and select an option from the main menu.
2. Use the menu to view, add, update, or delete expenses. Enter the requested information when prompted.
3. Select the Spending Summary option to view total spending, average expenses, and spending grouped by category. Select Exit when finished.

## Development Environment

To recreate the development environment, you need the following software and/or libraries with the specified versions:

* Python 3
* SQLite3 (included with Python)
* Python `sqlite3` library
* Python `datetime` library (included with Python)

## Useful Websites to Learn More

I found these websites useful in developing this software:

* (https://www.youtube.com/watch?v=jsX99U8UkOo)
* (https://www.youtube.com/watch?v=tXJtY51xHq8)
* [W3Schools SQL Tutorial](https://www.w3schools.com/sql/)

## Future Work

The following items I plan to fix, improve, and/or add to this project in the future:

* [ ] Add the ability to search for expenses by description or category.
* [ ] Add monthly spending reports to help track expenses over time.
* [ ] Improve the user interface to make the application easier to navigate.
* [ ] Add input validation to prevent empty descriptions and categories.
* [ ] Allow users to export their expense records to a CSV file.
