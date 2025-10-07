#Stock Portfolio Tracker :-

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 330,
    "GOOGL": 140,
    "AMZN": 130
}

portfolio = {}
total_value = 0

print("=== Stock Portfolio Tracker ===")
print("Available stocks:", ", ".join(stock_prices.keys()))
print("Enter 'done' when finished.\n")

# Get user input 
while True:
    stock = input("Enter stock symbol: ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print(" Stock not found. Please choose from the available list.")
        continue

    try:
        quantity = int(input(f"Enter quantity for {stock}: "))
    except ValueError:
        print(" Please enter a valid number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity

# Calculate investment
print("\n=== Portfolio Summary ===")
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    total_value += value
    print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}")

print(f"\n Total Investment Value: ${total_value}")

# Option to save results
save_option = input("\nDo you want to save the results? (yes/no): ").lower()

if save_option == "yes":
    file_type = input("Save as .txt or .csv? ").lower()
    
    if file_type == "txt":
        with open("portfolio_summary.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("=======================\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${qty * stock_prices[stock]}\n")
            f.write(f"\nTotal Investment: ${total_value}\n")
        print(" Saved as 'portfolio_summary.txt'")

    elif file_type == "csv":
        import csv
        with open("portfolio_summary.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Value"])
            for stock, qty in portfolio.items():
                writer.writerow([stock, qty, stock_prices[stock], qty * stock_prices[stock]])
            writer.writerow([])
            writer.writerow(["Total Investment", "", "", total_value])
        print(" Saved as 'portfolio_summary.csv'")

    else:
        print(" Invalid file type. Results not saved.")

print("\nThank you for using the Stock Portfolio Tracker❤️!")
