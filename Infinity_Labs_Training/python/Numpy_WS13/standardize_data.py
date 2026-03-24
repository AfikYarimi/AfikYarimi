import numpy as np
import matplotlib.pyplot as plt

def stan_col_data(data):
    stand_data = np.zeros(data.shape)
    for i in range(data.shape[1]):
        mean = np.nanmean(data[:, i])
        std = np.nanstd(data[:, i])
        if std == 0:
            return None
        stand_data[:, i] = (data[:, i] - mean)/std
    return stand_data

def stan_row_data(data):
    stand_data = np.zeros(data.shape)
    for i in range(data.shape[0]):
        mean = np.nanmean(data[i,:])
        std = np.nanstd(data[i,:])
        if std == 0:
            return None
        stand_data[i, :] = (data[i, :] - mean)/std
        np.nan_to_num(stand_data, copy=False, nan=0.0)
    return stand_data
    
def print_mean_std(data, std_data):
    print(f"Mean of the original data is: {np.nanmean(data):.2f}, Variance: {np.nanstd(data):.2f}")
    print(f"Mean of the standardize data is: {np.mean(std_data):.2f}, Variance: {np.std(std_data):.2f}\n")

if __name__ == "__main__":
    file_path = 'data.csv'
    data = np.loadtxt(file_path, delimiter=',')
    stan_col_data = stan_col_data(data)
    print_mean_std(data, stan_col_data)
    incomplete_data = np.genfromtxt('incomplete_data.csv', delimiter=',')
    stan_row_data = stan_row_data(incomplete_data)
    print_mean_std(incomplete_data, stan_row_data)