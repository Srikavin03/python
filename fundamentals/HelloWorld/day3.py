def clean_expenses(expenses):
    valid = []
    rejected = []
    for row_number, expense in enumerate(expenses, start=1):
        try:
            valid.append(clean_expense(expense))
        except ValueError:
            rejected.append(row_number)
    return valid, rejected

def clean_expense(expense):
    return {
            "id": int(expense["id"]),
            "amount": float(expense["amount"].strip()),
            "category": expense["category"].strip().upper()
        }

def total_by_category(expenses):
    seen = set()
    cat = {}
    for expense in expenses:
        expense_id = expense["id"]
        price = expense["amount"]
        cat_name = expense["category"]
        if(expense_id in seen):
            continue
        cat[cat_name] = cat.get(cat_name, 0) + price
        seen.add(expense_id)
    return cat

def print_summary(totals):
    for category, amount in totals.items():
        print(f"{category} : {amount}")

    print('Grand Total: ', sum(totals.values()))


expenses = [
    {"id": "1", "amount": " 120.00 ", "category": " food "},
    {"id": "2", "amount": "oops", "category": "travel"},
    {"id": " 2 ", "amount": "80.00", "category": " travel "},
    {"id": "01", "amount": "120.00", "category": "FOOD"}
]

valid, rejected = clean_expenses(expenses)
assert len(valid) == 3
assert rejected == [2]
assert total_by_category(valid) == {"FOOD": 120.0, "TRAVEL": 80.0}
print(total_by_category(valid))

