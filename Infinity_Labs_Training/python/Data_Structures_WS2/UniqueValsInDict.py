def unique_vals_in_dict(dictionary):
    unique_val = set()
    for element in dictionary.values():
        unique_val.add(element)
    return unique_val

dct = {"a": 1, "b": 1, "c": 2, "d": 2, "e": 3}
print(unique_vals_in_dict(dct))