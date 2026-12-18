import csv

portfolio = []

print("=" * 40)
print(" STOCK PORTFOLIO PERFORMANCE TRACKER")
print("=" * 40)

while True:
    ticker = input("\nEnter Stock Ticker Symbol: ").upper()

    buy_price = float(input("Enter Buy Price: "))
    quantity = int(input("Enter Quantity: "))
    current_price = float(input("Enter Current Stock Price: "))

    investment = buy_price * quantity
    current_value = current_price * quantity
    profit_loss = current_value - investment

    print("\n----- STOCK DETAILS -----")
    print("Ticker:", ticker)
    print("Investment:", investment)
    print("Current Value:", current_value)

    if profit_loss > 0:
        print("Profit:", profit_loss)
    elif profit_loss < 0:
        print("Loss:", abs(profit_loss))
    else:
        print("No Profit No Loss")

    portfolio.append([
        ticker, buy_price, quantity,
        current_price, investment,
        current_value, profit_loss
    ])

    again = input("\nAdd another stock? (yes/no): ").lower()

    if again != "yes":
        break

with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Ticker", "Buy Price", "Quantity",
        "Current Price", "Investment",
        "Current Value", "Profit/Loss"
    ])

    writer.writerows(portfolio)

print("\nPortfolio saved successfully!")