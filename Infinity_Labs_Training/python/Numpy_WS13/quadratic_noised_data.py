import numpy as np
import matplotlib.pyplot as plt

def create_quadratic_noised_data(start, stop, num, m=1, b=0):
    x_axis = np.linspace(start, stop, num, endpoint=True)
    y_axis = m * (x_axis ** 2) + b
    noise = np.random.normal(0.0, 120, size=y_axis.shape)
    y_axis = y_axis + noise
    return x_axis, y_axis

if __name__ == "__main__":
    x, y = create_quadratic_noised_data(-30, 100,500)
    plt.plot(x, y)
    plt.show()