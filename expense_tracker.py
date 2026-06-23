import sys
sys.stdout.reconfigure(encoding='utf-8')

# Pre-loaded data
expenses = [
    {'date': '2026-06-20', 'amount': 150.0, 'category': 'food'},
    {'date': '2026-06-21', 'amount': 200.0, 'category': 'travel'},
    {'date': '2026-06-22', 'amount': 50.0, 'category': 'recharge'}
]

monthly_budget = 500.0

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    amount_str = input("Enter amount (₹): ")
    try:
        amount = float(amount_str)
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    category = input("Enter category (e.g., food, travel, recharge, other): ").lower()
    
    expenses.append({'date': date, 'amount': amount, 'category': category})
    print("Expense added successfully!")
    check_budget()

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return
    
    print("-" * 38)
    print(f"{'Date':<12} | {'Category':<10} | {'Amount':<8}")
    print("-" * 38)
    for exp in expenses:
        print(f"{exp['date']:<12} | {exp['category']:<10} | ₹{exp['amount']:<8.2f}")
    print("-" * 38)

def total_spent():
    # Use a list comprehension and the sum() function
    total = sum([exp['amount'] for exp in expenses])
    print(f"Total Spent: ₹{total:.2f}")
    check_budget()
    return total

def highest_category():
    if not expenses:
        print("No expenses recorded.")
        return
        
    category_totals = {}
    for exp in expenses:
        cat = exp['category']
        category_totals[cat] = category_totals.get(cat, 0) + exp['amount']
        
    highest_cat = max(category_totals, key=category_totals.get)
    print(f"Highest spending category: {highest_cat.capitalize()} (₹{category_totals[highest_cat]:.2f})")

def check_budget():
    # Calculate current total using list comprehension
    total = sum([exp['amount'] for exp in expenses])
    if total > monthly_budget:
        # Print an alert using ANSI escape codes for red text
        print("\033[91mWARNING: Budget Exceeded!\033[0m")

def set_budget():
    global monthly_budget
    amount_str = input(f"Enter new monthly budget (Current: ₹{monthly_budget:.2f}): ")
    try:
        monthly_budget = float(amount_str)
        print("Budget updated successfully!")
    except ValueError:
        print("Invalid amount. Please enter a number.")

def main():
    while True:
        print("\n--- Expense Tracker Menu ---")
        print("1. Add an Expense")
        print("2. View Expenses")
        print("3. View Total Spend")
        print("4. View Highest Spending Category")
        print("5. Set Monthly Budget")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            total_spent()
        elif choice == '4':
            highest_category()
        elif choice == '5':
            set_budget()
        elif choice == '6':
            print("Exiting Expense Tracker. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()
