# ===== PERSONAL EXPENSE TRACKER =====

expenses = []

# Set monthly budget
monthly_budget = float(input("Enter Monthly Budget: "))

# Function to validate amount
def validate_amount():
    while True:
        amount = float(input("Enter Amount: "))
        if amount > 0:
            return amount
        else:
            print("Amount must be positive!")

# Function to add expense
def add_expense():
    description = input("Enter Description: ")
    category = input("Enter Category (Food/Travel/Bills/Entertainment/Other): ")
    amount = validate_amount()
    date = input("Enter Date (DD-MM-YYYY): ")

    expense = {
        "Description": description,
        "Category": category,
        "Amount": amount,
        "Date": date
    }

    expenses.append(expense)

    print("Expense Added Successfully!")
    print("Running Total:", sum(exp["Amount"] for exp in expenses))

# Function to view expenses
def view_expenses():
    if not expenses:
        print("No Expenses Found!")
        return

    print("\n===== ALL EXPENSES =====")

    for i, exp in enumerate(expenses, start=1):
        print(i,
              exp["Description"],
              exp["Category"],
              exp["Amount"],
              exp["Date"])

# Function for category summary
def category_summary():
    summary = {}

    for exp in expenses:
        category = exp["Category"]

        if category in summary:
            summary[category] += exp["Amount"]
        else:
            summary[category] = exp["Amount"]

    print("\n===== CATEGORY SUMMARY =====")

    for category, total in summary.items():
        print(category, ":", total)

# Function to get top category
def get_top_category():
    summary = {}

    for exp in expenses:
        category = exp["Category"]

        if category in summary:
            summary[category] += exp["Amount"]
        else:
            summary[category] = exp["Amount"]

    if summary:
        top_category = max(summary, key=summary.get)
        return top_category, summary[top_category]

    return None, 0

# Function for budget report
def budget_report():

    total_spent = sum(exp["Amount"] for exp in expenses)

    remaining = monthly_budget - total_spent

    used_percent = (total_spent / monthly_budget) * 100

    print("\n========= BUDGET REPORT =========")
    print("Total Spent   : Rs.", total_spent)
    print("Budget Limit  : Rs.", monthly_budget)
    print("Remaining     : Rs.", remaining)
    print("Used          :", round(used_percent, 2), "%")

    if used_percent >= 100:
        print("WARNING: Budget Exceeded!")

    elif used_percent >= 80:
        print("WARNING: You have used more than 80% of your budget!")

    category, amount = get_top_category()

    if category:
        print("Top Category  :", category, "(Rs.", amount, ")")

# Main Menu
while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Budget Report")
    print("5. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_expense()

    elif choice == 2:
        view_expenses()

    elif choice == 3:
        category_summary()

    elif choice == 4:
        budget_report()

    elif choice == 5:

        # Save expenses to file
        file = open("expenses.txt", "w")

        for exp in expenses:
            file.write(str(exp) + "\n")

        file.close()

        print("Expenses Saved Successfully!")
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")