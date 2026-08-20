stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 175,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total = 0

print("Stock Portfolio Tracker")
print("-----------------------")

print("Available Stocks:")

for stock in stocks:
    print(stock, "₹", stocks[stock])

while True:
    stock = input("Enter stock symbol: ").upper()

    if stock not in stocks:
        print("Stock not available")
        continue

    quantity = int(input("Enter quantity: "))

    investment = stocks[stock] * quantity
    total = total + investment

    portfolio[stock] = quantity

    print("Investment:", investment)

    more = input("Add another stock? (yes/no): ").lower()

    if more == "no":
        break

print("\nPortfolio")
print("---------")

for stock in portfolio:
    print(stock, ":", portfolio[stock], "shares")

print("Total Investment: ₹", total)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio\n")

    for stock in portfolio:
        file.write(stock + ": " + str(portfolio[stock]) + " shares\n")

    file.write("Total Investment: ₹" + str(total))

print("Portfolio saved successfully!")