def remove_non_str(lst):
    remove_list = []
    for element in lst:
        if type(element) != str:
            remove_list.append(element)
    for element in remove_list:
        lst.remove(element)
    return lst

a = [1, "Hello", 2, 3, "World"]
b = remove_non_str(a)
print(a)
print(b)