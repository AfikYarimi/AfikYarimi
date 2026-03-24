import scipy.stats as stats
import numpy as np

data = np.array([1, 2, 3, 4, 5, 6])
weights = np.array([0.15, 0.2, 0.15, 0.2, 0.15, 0.15])
weighted_mean = np.average(data, weights=weights)
weighted_variance = np.sum(weights * (data - weighted_mean)**2) / np.sum(weights)
n = 8500
t_score = (weighted_mean - 3.5) / (weighted_variance / np.sqrt(n))
t_req = 2.093
alpha = 0.05
df = n - 1
cr_t = stats.t.ppf(1 - alpha, df)
print(f"T Score is: {t_score}, T Required is: {cr_t}")
# print(weighted_mean)
print(weighted_variance)

z = -1.64
n = weighted_variance * ((z / (3.5 - weighted_mean)) ** 2)
print(n)