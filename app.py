def calculate_cart_total(prices, discount=0):
    total = sum(prices)
    return total - (total * discount / 100)

if __name__ == "__main__":
    print("Online Shopping App Running! Sample Total:", calculate_cart_total([500, 300], 10))
