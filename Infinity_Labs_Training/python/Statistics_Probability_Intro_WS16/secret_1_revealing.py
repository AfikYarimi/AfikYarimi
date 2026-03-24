import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

data = np.load('secret1.npy')
x = np.unique(data)
print(x)
mu = 5
y = poisson.pmf(x, mu)
fig, ax = plt.subplots()
ax.hist(data, bins=19, density=True)
ax.plot(x, y, color='red')
plt.show()