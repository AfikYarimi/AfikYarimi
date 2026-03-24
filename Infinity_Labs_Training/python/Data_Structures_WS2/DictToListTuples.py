def dict_to_list_tuples(dct):
    return list(dct.items())

my_dct = {"a": 1, "b": 1, "c": 2, "d": 2, "e": 3}
print(dict_to_list_tuples(my_dct))