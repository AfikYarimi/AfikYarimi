def get_first_not_in_two(first_str, sec_str):
    dct_sec_letters = {}
    ret_str = ""
    for c in sec_str:
        dct_sec_letters.update({c: 1})
    for c in first_str:
        if dct_sec_letters.get(c, None) is None:
            ret_str += c
    return ret_str

print(get_first_not_in_two('lorem ipsum', 'lmnop'))
