# ----------------------------------------------
# TASK 2: Stock Portfolio Tracker
# ----------------------------------------------

# Hardcoded stock prices (you can add more)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 410
}

print("📈 STOCK PORTFOLIO TRACKER")
print("----------------------------------")
print("Available stocks and prices:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print("----------------------------------")

portfolio = {}
total_investment = 0

while True:
    stock_name = input("Enter stock name (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("❌ Stock not found! Please choose from the list above.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
    except ValueError:
        print("❌ Please enter a valid number!")
        continue

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    investment = quantity * stock_prices[stock_name]
    total_investment += investment

    print(f"Added: {quantity} shares of {stock_name} (${investment})")
    print("----------------------------------")

print("\n📊 FINAL PORTFOLIO SUMMARY")
print("----------------------------------")

for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    print(f"{stock} - {qty} shares | Value: ${value}")

print("----------------------------------")
print(f"💰 TOTAL INVESTMENT VALUE: ${total_investment}")
print("----------------------------------")

# OPTIONAL: Save to file
save = input("Do you want to save the result to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_summary.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("----------------------------------\n")
        for stock, qty in portfolio.items():
            value = qty * stock_prices[stock]
            file.write(f"{stock} - {qty} shares | Value: ${value}\n")
        file.write("----------------------------------\n")
        file.write(f"TOTAL INVESTMENT VALUE: ${total_investment}\n")
    print("✅ Summary saved to portfolio_summary.txt!")
else:
    print("👍 File not saved. Program completed!")
