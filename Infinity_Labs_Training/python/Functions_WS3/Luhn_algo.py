valid_chars = {"0": 0, "1": 0, "2": 0, "3": 0, "4": 0, "5": 0, "6": 0, "7": 0, "8": 0, "9": 0}

def luhn_algo(card_num):
    card_num_list = [int(c) for c in card_num if valid_chars.get(c) is not None]
    print(card_num_list)
    double_func = lambda index, val: val * 2 if index % 2 != 0 else val
    card_doubled = [double_func(i, value) for i, value in enumerate(card_num_list[::-1])]
    card_doubled.reverse()
    print(card_doubled)
    sub_nine = lambda num: num - 9 if num > 9 else num
    card_sub_nine = [sub_nine(i) for i in card_doubled]
    print(card_sub_nine)
    sum_val = sum(card_sub_nine)
    print(sum_val)
    if(sum_val % 10 != 0):
        return False
    return True




my_card = "4580 1234 5678 9012"
print(luhn_algo(my_card))