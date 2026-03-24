import numpy as np
import time
import math
import os

def counter(func):
    def wrapper(args):
        start_time = time.perf_counter()
        func(*args)
        end_time = time.perf_counter()
        return end_time - start_time
    return wrapper

@counter
def print_arr(arr):
    print(arr)

@counter
def concatenate_arr(arr1, arr2):
    np.concatenate((arr1, arr2), axis=0)

@counter
def exp_arr(arr):
    np.exp(arr)

@counter
def dot_prod_arr(arr1, arr2):
    np.dot(arr1, arr2)

@counter
def add_const_arr(arr, const):
    arr + const

@counter
def create_arr(size):
    np.zeros(size)

@counter
def print_list(lst):
    print(lst)

@counter
def concatenate_list(lst1, lst2):
    lst1 + lst2

@counter
def exp_list(lst):
    [math.exp(x) for x in lst]

@counter
def dot_prod_list(lst1, lst2):
    [lst1[i] * lst2[i] for i in range(len(lst1))]

@counter
def add_const_list(lst, const):
    [elem + const for elem in lst]

@counter
def create_list(size):
    zeros_list = [0] * size

def get_func_time(func, *args):
    return func(args)

if __name__ == "__main__":
    size = 1000000
    cst = 5
    # list_size = arr_size
    create_arr_time = get_func_time(create_arr, size)
    create_list_time = get_func_time(create_list, size)
    add_const_arr_time = get_func_time(add_const_arr, np.zeros(size), cst)
    add_const_list_time = get_func_time(add_const_list, [0] * size, cst)
    dot_prod_arr_time = get_func_time(dot_prod_arr, np.full(size, 2), np.full(size, 3))
    dot_prod_list_time = get_func_time(dot_prod_list, [2] * size, [3] * size)
    exp_arr_time = get_func_time(exp_arr, np.ones(size))
    exp_list_time = get_func_time(exp_list, [1] * size)
    con_arr_time = get_func_time(concatenate_arr, np.ones(size), np.ones(size))
    con_list_time = get_func_time(concatenate_list, [1] * size, [1] * size)
    print_arr_time = get_func_time(print_arr, np.ones(size))
    print_list_time = get_func_time(print_list, [3] * size)
    os.system('clear')
    print("\033[1mPerformance Results - Numpy Array vs List:\033[0m\n")
    print(
        f"Print Array vs List:\nNumpy Array - {print_arr_time:.2e}[s], List - {print_list_time:.2e}[s],"
        f" \u0394(Numpy Array - List) = {print_arr_time - print_list_time:.2e}[s]\n")
    print(f"Create Array vs List:\nNumpy Array - {create_arr_time:.2e}[s], List - {create_list_time:.2e}[s],"
          f" \u0394(Numpy Array - List) = {create_arr_time - create_list_time:.2e}[s]\n")
    print(
        f"Add Constant Array vs List:\nNumpy Array - {add_const_arr_time:.2e}[s], List - {add_const_list_time:.2e}[s],"
        f" \u0394(Numpy Array - List) = {add_const_arr_time - add_const_list_time:.2e}[s]\n")
    print(
        f"Vector Product Array vs List:\nNumpy Array - {dot_prod_arr_time:.2e}[s], List - {dot_prod_list_time:.2e}[s],"
        f" \u0394(Numpy Array - List) = {dot_prod_arr_time - dot_prod_list_time:.2e}[s]\n")
    print(
        f"Exp Array vs List:\nNumpy Array - {exp_arr_time:.2e}[s], List - {exp_list_time:.2e}[s],"
        f" \u0394(Numpy Array - List) = {exp_arr_time - exp_list_time:.2e}[s]\n")
    print(
        f"Concatenate Array vs List:\nNumpy Array - {con_arr_time:.2e}[s], List - {con_list_time:.2e}[s],"
        f" \u0394(Numpy Array - List) = {con_arr_time - con_list_time:.2e}[s]\n")
