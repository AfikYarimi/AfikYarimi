import numpy as np

def transpose_mat(mat):
    return mat.T.copy()

def mul_mat(mat1, mat2):
    return mat1 @ mat2

def dot_prod(mat1, mat2):
    return np.dot(mat1, mat2)

def mag_vec(vec):
    return np.linalg.norm(vec)

def normalize_vec(vec):
    mag = mag_vec(vec)
    return vec / mag

def softmax(vec):
    exp_vec = np.exp(vec)
    return exp_vec / np.sum(exp_vec)

def index_max_val(mat):
    return np.argmax(np.abs(mat))

if __name__ == "__main__":
    v1 = np.arange(0.0, 10.0 ,1)
    v2 = np.arange(0.0, 10.0, 10)
    v3 = v1 + v2
    mat1 = np.ones((10, 10))
    mat2 = mat1 + v1
    mat3 = mat2 + v1 * 2
    print(mat3)
    print(transpose_mat(mat3))
    print(mul_mat(mat2, mat3))
    print(dot_prod(mat2, mat3))
    print(mag_vec(v1))
    norm_vec = normalize_vec(v1)
    print(norm_vec)
    print(mag_vec(norm_vec))
    soft_vec = softmax(v1)
    print(soft_vec)
    print(np.sum(soft_vec))
    print(mul_mat(mat2, mat3))
    print(index_max_val(mul_mat(mat2, mat3)))
