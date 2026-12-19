# ==============================================================================
# Mini-Project: Personal Expense Tracker & Monthly Budget Analyzer
# Topic: Combining Dicts, Lists of Dicts, Aggregation, and Reporting
# ==============================================================================
# Demonstrates how dictionaries can power a real analytics workflow:
# - expenses: {category_name: [{"item": str, "amount": float}, ...]}
# - budgets:  {category_name: monthly_limit}


def add_expense(expenses, category, item, amount):
    """Log a new expense under its category dictionary key."""
    if amount <= 0:
        print(f"[Ignored] Amount must be positive for '{item}'.")
        return

    clean_category = category.strip().title()
    # Create a new list if this category hasn't been seen yet, then append the record
    expenses.setdefault(clean_category, []).append(
        {"item": item.strip(), "amount": float(amount)}
    )


def calculate_category_totals(expenses):
    """Return a dictionary mapping each category to its total spending."""
    return {
        category: sum(entry["amount"] for entry in records)
        for category, records in expenses.items()
    }


def find_largest_single_expense(expenses):
    """Find the single most expensive purchase across all categories."""
    biggest = None
    biggest_category = None

    for category, records in expenses.items():
        for entry in records:
            if biggest is None or entry["amount"] > biggest["amount"]:
                biggest = entry
                biggest_category = category

    return biggest_category, biggest


def print_budget_report(expenses, budgets):
    """Print a full spending breakdown, budget status, and simple text bar chart."""
    totals = calculate_category_totals(expenses)
    grand_total = sum(totals.values())
    total_budget = sum(budgets.values())

    print("=== Monthly Expense & Budget Report ===")
    if grand_total == 0:
        print("No expenses recorded yet.")
        return

    # Sort categories from highest spend to lowest
    for category, spent in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        limit = budgets.get(category)
        share_pct = (spent / grand_total) * 100

        # Build a visual bar scaled to 20 characters based on share of total spending
        bar_len = int(share_pct / 5)
        bar = "#" * bar_len

        if limit is None:
            status = "No budget set"
        elif spent > limit:
            status = f"OVER budget by Rs. {spent - limit:.0f}!"
        else:
            status = f"Remaining: Rs. {limit - spent:.0f}"

        print(
            f"  {category:<14} | Rs. {spent:>7.0f} ({share_pct:>5.1f}%) "
            f"| {bar:<20} | {status}"
        )

    # Identify top spending category and largest single purchase
    top_category = max(totals, key=totals.get)
    big_cat, big_entry = find_largest_single_expense(expenses)

    print("-" * 78)
    print(f"  Total Spent        : Rs. {grand_total:.2f} / Rs. {total_budget:.2f} total budget")
    print(f"  Top Spend Category : {top_category} (Rs. {totals[top_category]:.2f})")
    if big_entry:
        print(
            f"  Largest Purchase   : {big_entry['item']} "
            f"(Rs. {big_entry['amount']:.2f} in {big_cat})"
        )


if __name__ == "__main__":
    # Monthly budget limits per category
    monthly_budgets = {
        "Food": 6000,
        "Transport": 2500,
        "Education": 4000,
        "Entertainment": 2000,
        "Utilities": 3000,
    }

    # Dictionary storing lists of expense records by category
    my_expenses = {}

    # Log sample monthly transactions
    add_expense(my_expenses, "Food", "Groceries", 3200)
    add_expense(my_expenses, "Food", "College Cafeteria", 1450)
    add_expense(my_expenses, "Food", "Weekend Dinner", 1800)
    add_expense(my_expenses, "Transport", "Bus Pass", 1200)
    add_expense(my_expenses, "Transport", "Ride Share", 650)
    add_expense(my_expenses, "Education", "Python Course", 2500)
    add_expense(my_expenses, "Education", "Notebooks & Pens", 450)
    add_expense(my_expenses, "Entertainment", "Movie Tickets", 900)
    add_expense(my_expenses, "Utilities", "Internet Bill", 1600)

    # Generate the summary report
    print_budget_report(my_expenses, monthly_budgets)
