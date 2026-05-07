orders = [
    [
        (101, "Laptop", 999.99, 1),
        (102, "Mouse", 25.50, 2),
        (103, "Keyboard", 75.00, 1)
    ],

    [
        (101, "Laptop", 999.99, 2),
        (104, "Monitor", 299.99, 1),
        (105, "Webcam", 89.99, 1)
    ],

    [
        (102, "Mouse", 25.50, 3),
        (103, "Keyboard", 75.00, 2),
        (106, "Headphones", 199.99, 1)
    ]
]

threshold_value = 1000.00

order_totals = []

print("Order Totals:")

for i in range(len(orders)):
    total = 0

    for item in orders[i]:
        product_id, product_name, price, quantity = item
        total = total + (price * quantity)

    order_totals.append(total)

    print("Order", i + 1, "Total: $", round(total, 2))

max_price = 0
expensive_item = ""

for order in orders:
    for item in order:
        if item[2] > max_price:
            max_price = item[2]
            expensive_item = item[1]

print("\nMost Expensive Item:")
print(expensive_item, "($" + str(max_price) + ")")


product_summary = {}

for order in orders:
    for item in order:
        product_id, product_name, price, quantity = item

        if product_name in product_summary:
            product_summary[product_name] += quantity
        else:
            product_summary[product_name] = quantity

print("\nProduct Quantity Summary:")

for product in product_summary:
    print(product + ":", product_summary[product], "units")

print("\nOrders Exceeding $" + str(threshold_value) + ":")

for i in range(len(order_totals)):
    if order_totals[i] > threshold_value:
        print("Order", i + 1, ": $", round(order_totals[i], 2))

unique_products = {}

for order in orders:
    for item in order:
        product_id = item[0]
        product_name = item[1]

        unique_products[product_id] = product_name

print("\nUnique Products Ordered:")

for product_id in unique_products:
    print(product_id, ":", unique_products[product_id])