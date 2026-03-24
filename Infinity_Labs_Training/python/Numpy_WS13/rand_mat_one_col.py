import numpy as np


def rand_mat_one_col(shape):
    rand_mat = np.random.randint(0,10, size=shape)
    ones_col = np.ones((rand_mat.shape[0], 1), dtype=rand_mat.dtype)
    con_mat = np.append(rand_mat, ones_col, axis=1)
    return con_mat

my_shape = (3, 4)
print(rand_mat_one_col(my_shape))