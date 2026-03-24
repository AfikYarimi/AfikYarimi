def MinBillsAndCoins(total_money):
    bills_coins = [200, 100, 50, 20, 10, 5, 2, 1]
    for i in bills_coins:
        if int(total_money / i) != 0:
            print("Bill / Coin Value:", i, "Number of Bill / Coin needed:", int(total_money / i))
        total_money = int(total_money % i)
        if total_money == 0:
            break
print("2056:")
MinBillsAndCoins(2056)
print("512:")
MinBillsAndCoins(512)