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
    {"id": 1, "amount": 120.00, "category": "FOOD"},
    {"id": 2, "amount": 80.00, "category": "TRAVEL"},
    {"id": 3, "amount": 55.50, "category": "FOOD"}
]

expenses1 = [
    {"id": 1, "amount": 500.00, "category": "TRANSPORT"},
    {"id": 2, "amount": 80.00, "category": "FOOD"},
    {"id": 3, "amount": 1000.00, "category": "GIFT"}
]
expenses2 = [
    {"id": 1, "amount": 560.00, "category": "FOOD"},
    {"id": 2, "amount": 8000.00, "category": "SOCIAL"},
    {"id": 3, "amount": 55.50, "category": "FOOD"}
]

mixed = [
    {"category": "FOOD", "amount": 120.00, "id": 1},
    {"id": 1, "amount": 120.00, "category": "FOOD"},
    {"id": 2, "category": "TRAVEL", "amount": 80.00}
]

assert total_by_category(mixed) == {
    "FOOD": 120.00, "TRAVEL": 80.00
}

assert total_by_category(expenses) == {'FOOD': 175.50, 'TRAVEL': 80.00}
assert total_by_category(expenses1) == {'TRANSPORT': 500.00, 'FOOD': 80.00, 'GIFT': 1000.00}
assert total_by_category(expenses2) == {'FOOD': 615.50, 'SOCIAL': 8000.00}
assert total_by_category([]) == {} 

exp = total_by_category(mixed)
print_summary(exp)