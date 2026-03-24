def rotate_left(lst):
    tmp_val = lst[0]
    new_lst = lst[1:]
    new_lst.append(tmp_val)
    return new_lst

a = [1, 2, 3, 4, 5]
print(rotate_left(a))