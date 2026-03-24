def max_min_in_dict(dct):
    dct_keys = list(dct.keys())
    dct_vals = list(dct.values())
    max_val_index = dct_vals.index(max(dct_vals))
    min_val_index = dct_vals.index(min(dct_vals))
    print(f"Max value in the dictionary is: {dct_vals[max_val_index]}, its key is: {dct_keys[max_val_index]}")
    print(f"Min value in the dictionary is: {dct_vals[min_val_index]}, its key is: {dct_keys[min_val_index]}")

my_dct = {"a": 1, "b": 1, "c": 2, "d": 2, "e": 3}
max_min_in_dict(my_dct)