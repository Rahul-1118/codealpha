# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 200
}

portfolio = {}
total_investment = 0

print("📈 Stock Portfolio Tracker")
print("Available Stocks:", ", ".join(stock_prices.keys()))

while True:
    stock_name = input("\nEnter Stock Name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not available!")
        continue

    quantity = int(input("Enter Quantity: "))

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

# Calculate total investment
print("\n📊 Portfolio Summary")
print("-" * 30)

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value

    print(
        f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}"
    )

print("-" * 30)
print(f"💰 Total Investment Value: ${total_investment}")

# Save to file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-" * 30 + "\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(
            f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}\n"
        )

    file.write("-" * 30 + "\n")
    file.write(f"Total Investment Value: ${total_investment}")

print("\n✅ Portfolio saved to portfolio.txt")
