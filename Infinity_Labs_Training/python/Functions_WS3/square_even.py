def square_even(num_lst):
    return [num ** 2 for num in num_lst[::2]]

my_lst = [1, 2, 3, 4, 5, 6]
print(square_even(my_lst))