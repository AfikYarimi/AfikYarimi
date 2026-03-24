import numpy as np
import matplotlib.pyplot as plt
from quadratic_noised_data import create_quadratic_noised_data

def get_coef_quad_reg(x, y):
    X = np.concatenate((np.ones((len(x), 1)), x.reshape(len(x), -1).copy() ** 2), axis=1)
    Y = y.reshape(-1, 1).copy()
    return np.linalg.inv(X.T @ X) @ X.T @ Y



if __name__ == "__main__":
    m_expected, b_expected = 3, 200
    x, y = create_quadratic_noised_data(-30, 100,500, m=m_expected, b=b_expected)
    b, m = get_coef_quad_reg(x, y)
    print(f"Expected coef: {m_expected}, Expected Intercept: {b_expected}")
    print(f"Predicted Coef: {m[0]}, Predicted Intercept: {b[0]}")

# def get_poly_reg(x, y):
#     m, b = 1, 0
#     alpha = 0.0000001
#     for i in range(100):
#         pred = m * x ** 2 + b
#         cost_func = np.mean((y - pred) ** 2)
#         err = y - pred
#         dJ_dm = (-2 / len(x)) * np.sum(err * x ** 2)
#         dJ_db = (-2 / len(x)) * np.sum(err)
#         m = m - alpha * dJ_dm
#         b = b - alpha * dJ_db
#     return m, b

