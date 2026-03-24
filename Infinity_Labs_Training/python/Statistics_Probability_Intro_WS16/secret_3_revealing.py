import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
import seaborn as sns
from scipy.optimize import curve_fit


def normal_pdf(x, mu, sigma):
    return stats.norm.pdf(x, loc=mu, scale=sigma)

data = np.load('secret3.npy')
print(np.min(data))
fig, ax = plt.subplots()
sns.kdeplot(data, ax=ax)
dist = stats.expon
x_data = np.linspace(5, 30, len(data))
params, covariance = curve_fit(normal_pdf, x_data, data)
plt.show()
a = 5
