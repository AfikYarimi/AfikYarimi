from functools import reduce


def sum_of_pos_neg(num_lst):
    add_func = lambda x, y: x + y
    pos_list= [num for num in num_lst if num > 0]
    neg_list = [num for num in num_lst if num < 0]
    return [reduce(add_func, pos_list), reduce(add_func, neg_list)]

num_list = [-4, -3, -2, -1, 0, 8, 9]
print(sum_of_pos_neg(num_list))