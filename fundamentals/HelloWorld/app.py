# #ex:1
# name = "Srikavin"
# city = "Chennai"
# profession = "Senior Software Developer"

# print(f"I am {name} working as {profession} in {city}")



#ex:2

def multiply(price, quantity):
    return price * quantity

def calculate_discount(total):
    if total >= 1000:
        return total * 0.10
    if total >= 500:
        return total * 0.05
    return 0

assert multiply(100, 3) == 300
assert multiply(250, 2) == 500
assert multiply(1000, 3) == 3000
assert multiply(525, 4) == 2100
assert calculate_discount(500) == 25
assert calculate_discount(1000) == 100
assert calculate_discount(2500) == 250
assert calculate_discount(499) == 0
assert round(calculate_discount(999), 2) == 49.95


items_count = int(input("Enter number of items: "))
items = []
for _ in range(items_count):
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    items.append(multiply(price, quantity))

print(items)
total = sum(items)
discount = calculate_discount(total)
discounted_amount = total - discount

print(f"Original total: {total:.2f}, Discount amount: {discount:.2f}, Final total: {discounted_amount:.2f}")

