stock_prices={
    "AAPL":180,
    "GOOGL":2800,
    "TSLA":250,
    "MSFT":320,
}
portfolio={
    "AAPL":10,
    "GOOGL":2,
    "TSLA":5,
    "MSFT":3
}

total_investment=0

print("Stock Portfolio Summary")
print("-"*30)

for stock,quantity in portfolio.items():
    price=stock_prices.get(stock,0)
    investment=price*quantity
    total_investment+=investment

    print(f"{stock}:{quantity} shares x ${price}=${investment}")

print("-"*30)
print(f"Total Investment:${total_investment}")