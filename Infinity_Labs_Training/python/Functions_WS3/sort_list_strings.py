def sort_list_strings(str_lst):
    str_to_int_func = lambda word: int(word)
    int_to_str_func = lambda word: str(word)
    int_lst = list(map(str_to_int_func, str_lst))
    int_lst.sort()
    return list(map(int_to_str_func, int_lst))

my_lst = ["5", "6", "2", "9", "11", "1", "0"]
print(sort_list_strings(my_lst))