def price_discount(price_dict):
    return {key: value * 0.9 for key, value in price_dict.items()}

prices = {"a": 10, "b": 20, "c": 30, "d": 40, "e": 50}
print(price_discount(prices))