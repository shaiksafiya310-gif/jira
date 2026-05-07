transactions = [
    ("AAPL", "BUY", 100, 150.00, "2023-01-15"),
    ("GOOGL", "BUY", 50, 2800.00, "2023-01-20"),
    ("AAPL", "BUY", 50, 160.00, "2023-02-10"),
    ("MSFT", "BUY", 75, 300.00, "2023-02-15"),
    ("AAPL", "SELL", 75, 170.00, "2023-03-05"),
    ("GOOGL", "SELL", 20, 2900.00, "2023-03-10"),
    ("TSLA", "BUY", 40, 800.00, "2023-03-15"),
    ("MSFT", "SELL", 25, 320.00, "2023-04-01"),
    ("TSLA", "SELL", 15, 750.00, "2023-04-10"),
    ("AAPL", "BUY", 25, 155.00, "2023-04-15")
]

current_prices = {
    "AAPL": 175.00,
    "GOOGL": 2850.00,
    "MSFT": 310.00,
    "TSLA": 780.00
}

holdings = {}
investment = {}
realized_pnl = {}
volume = {}

for stock, trans_type, qty, price, date in transactions:

    if stock not in holdings:
        holdings[stock] = 0
        investment[stock] = 0
        realized_pnl[stock] = 0
        volume[stock] = 0

    volume[stock] += qty

    if trans_type == "BUY":
        holdings[stock] += qty
        investment[stock] += qty * price

    elif trans_type == "SELL":
        holdings[stock] -= qty

        avg_price = investment[stock] / (holdings[stock] + qty)

        profit = (price - avg_price) * qty

        realized_pnl[stock] += profit

        investment[stock] -= avg_price * qty

print("Current Portfolio Holdings:\n")

for stock in holdings:
    print(stock + ":", holdings[stock], "shares")

print("\nStock Performance Analysis:\n")

total_investment = 0
total_current_value = 0
total_realized = 0
total_unrealized = 0

performance = {}

for stock in holdings:

    current_value = holdings[stock] * current_prices[stock]

    unrealized_pnl = current_value - investment[stock]

    total_pnl = realized_pnl[stock] + unrealized_pnl

    performance[stock] = total_pnl

    total_investment += investment[stock]
    total_current_value += current_value
    total_realized += realized_pnl[stock]
    total_unrealized += unrealized_pnl

    print(stock + ":")

    print("- Total Investment: $", round(investment[stock], 2))
    print("- Current Value: $", round(current_value, 2))
    print("- Realized P&L: $", round(realized_pnl[stock], 2))
    print("- Unrealized P&L: $", round(unrealized_pnl, 2))
    print("- Total P&L: $", round(total_pnl, 2))

    print()

best_stock = max(performance, key=performance.get)
worst_stock = min(performance, key=performance.get)

print("Best Performing Stock:",
      best_stock,
      "($" + str(round(performance[best_stock], 2)) + ")")

print("Worst Performing Stock:",
      worst_stock,
      "($" + str(round(performance[worst_stock], 2)) + ")")

overall_pnl = total_realized + total_unrealized

return_percent = (overall_pnl / total_investment) * 100

print("\nPortfolio Summary:\n")

print("Total Investment: $", round(total_investment, 2))
print("Current Portfolio Value: $", round(total_current_value, 2))
print("Total Realized P&L: $", round(total_realized, 2))
print("Total Unrealized P&L: $", round(total_unrealized, 2))
print("Overall P&L: $", round(overall_pnl, 2))
print("Return Percentage:", round(return_percent, 2), "%")

print("\nTrading Volume (Total Shares Traded):\n")

for stock in volume:
    print(stock + ":", volume[stock], "shares")