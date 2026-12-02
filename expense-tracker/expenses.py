import csv
from datetime import datetime
from collections import defaultdict
import matplotlib.pyplot as plt

# Define the path to your CSV file
CSV_FILE = 'expenses.csv'

# Function to add a new expense
def add_expense(date, category, description, amount):
    with open(CSV_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])
    print("Expense added successfully!")

# Function to read expenses and calculate category totals
def read_expenses():
    expenses = []
    with open(CSV_FILE, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header row
        for row in reader:
            date, category, description, amount = row
            expenses.append({"date": date, "category": category, "description": description, "amount": float(amount)})
    return expenses

# Function to display summary of expenses by category
def display_summary():
    expenses = read_expenses()
    category_totals = defaultdict(float)
    
    for expense in expenses:
        category_totals[expense["category"]] += expense["amount"]
    
    print("\nExpense Summary by Category:")
    for category, total in category_totals.items():
        print(f"{category}: ${total:.2f}")

# Function to visualize expenses by category
def plot_expenses():
    expenses = read_expenses()
    category_total = defaultdict(float)
    for expense in expenses:
        category_total[expense["category"]] += expense["amount"]
    
    categories = list(category_total.keys())
    values = list(category_total.values())
    plt.figure(figsize=(8, 6))
    plt.bar(categories, values)
    plt.title("Total expenses")
    plt.xlabel("Category")
    plt.ylabel("Amount ($)")
    plt.tight_layout()
    
    plt.show()

def plot_expenses_pie():
    expenses = read_expenses()
    category_total = defaultdict(float)
    for expense in expenses:
        category_total[expense["category"]] += expense["amount"]
    categories = list(category_total.keys())
    values = list(category_total.values())
    plt.figure(figsize=(8,6))
    plt.title("Total expenses")
    plt.pie(values, labels=categories, autopct="%1.01f%%")
    plt.show()


def search_expense_by_date_range(date, date2):
    expenses = read_expenses()
    results = []
    for expense in expenses:
        if expense["date"] >= date and expense["date"] <= date2:
            results.append(expense)
    for result in results:
        print(f'{result["date"]} - {result["category"]} - {result["description"]} - {result["amount"]}')
    amount =[]
    for result in results:
        amount.append(result["amount"])
    totalsum = 0
    for x in amount:
        totalsum += x
    print(f"The total amount is {totalsum}")



def search_expense_by_date(date):
    expenses = read_expenses()
    results = []
    for expense in expenses:
        if expense["date"] == date:
            results.append(expense)
    for result in results:
        print(f'{result["date"]} - {result["category"]} - {result["description"]} - {result["amount"]}')
    amount =[]
    for result in results:
        amount.append(result["amount"])
    totalsum = 0
    for x in amount:
        totalsum += x
    print(f"The total amount is {totalsum}")


def validate_date(date_text):
    while True:
        try:
            return datetime.strptime(date_text, '%Y-%m-%d').strftime('%Y-%m-%d')
        except ValueError:
            date_text = input("Please enter a valid date (YYYY-MM-DD): ")
            continue
# Main function to interact with the user
def main():
    print("Welcome to the Expense Tracker!")
    while True:
        print("\nMenu:")
        print("1. Add a new expense")
        print("2. View expense summary")
        print("3. Plot expenses by category")
        print("4. Search expense by date")
        print("5. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            date = input("Enter the date (YYYY-MM-DD): ")
            date = validate_date(date)
            category = input("Enter the category (e.g., Food, Transport): ")
            description = input("Enter a description: ")
            amount = float(input("Enter the amount: "))
            add_expense(date, category, description, amount)
        
        elif choice == '2':
            display_summary()
        
        elif choice == '3':
            print("1. Plot expenses as histogram")
            print("2. Plot expenses as pie chart")
            choice1 = input("Choose an option:")
            
            if choice1 == '1':
                plot_expenses()
            elif choice1 == '2':
                plot_expenses_pie()
        elif choice == '4':
            print("Menu:")
            print("1. Search by date range")
            print("2. Search by date")
            choice2 = input("Choose an option:")
            if choice2 == '1':
                date = input("Enter the start date (YYYY-MM-DD): ")
                date = validate_date(date)
                date2 = input("Enter the end date (YYYY-MM-DD): ")
                date2 = validate_date(date2)
                search_expense_by_date_range(date, date2)
            elif choice2 == '2':
                date = input("Enter the date (YYYY-MM-DD): ")
                date = validate_date(date)
                search_expense_by_date(date)
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    # Create the CSV file with headers if it doesn't exist
    try:
        with open(CSV_FILE, mode='x', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])
    except FileExistsError:
        pass

    main()
